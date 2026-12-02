#!/usr/bin/env python3
"""Validate Dictator update manifests without third-party dependencies."""
from __future__ import annotations

import json
import re
import sys
from datetime import datetime
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
MANIFESTS = sorted((ROOT / "apps").glob("*/*.json"))
HEX_256 = re.compile(r"^[a-fA-F0-9]{64}$")
APP_ID = re.compile(r"^[a-z0-9][a-z0-9_-]{1,63}$")
PACKAGE = re.compile(r"^[A-Za-z][A-Za-z0-9_]*(?:\\.[A-Za-z][A-Za-z0-9_]*)+$")
REQUIRED = {
    "schemaVersion", "appId", "packageName", "appName", "channel", "published",
    "latestVersion", "versionCode", "minimumSupportedVersionCode",
    "releaseNotes", "publishedAt", "apk",
}


def fail(path: Path, message: str) -> None:
    raise ValueError(f"{path.relative_to(ROOT)}: {message}")


def validate(path: Path) -> None:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        fail(path, f"invalid JSON: {exc}")

    if not isinstance(data, dict):
        fail(path, "manifest root must be an object")
    if set(data) != REQUIRED:
        fail(path, f"keys mismatch; missing={sorted(REQUIRED - set(data))}, extra={sorted(set(data) - REQUIRED)}")
    if data["schemaVersion"] != 1:
        fail(path, "schemaVersion must be 1")
    if not isinstance(data["appId"], str) or not APP_ID.fullmatch(data["appId"]):
        fail(path, "invalid appId")
    if path.parent.name != data["appId"]:
        fail(path, "appId must match the directory name")
    if not isinstance(data["packageName"], str) or not PACKAGE.fullmatch(data["packageName"]):
        fail(path, "invalid Android packageName")
    if data["channel"] not in {"stable", "beta"} or path.stem != data["channel"]:
        fail(path, "channel must match the manifest filename (stable.json or beta.json)")
    if not isinstance(data["appName"], str) or not data["appName"].strip():
        fail(path, "appName must be a non-empty string")
    if not isinstance(data["published"], bool):
        fail(path, "published must be boolean")
    if not isinstance(data["releaseNotes"], str):
        fail(path, "releaseNotes must be a string")

    apk = data["apk"]
    if not isinstance(apk, dict) or set(apk) != {"url", "sha256", "sizeBytes"}:
        fail(path, "apk must contain exactly url, sha256, sizeBytes")

    if not data["published"]:
        if any(data[k] is not None for k in ("latestVersion", "versionCode", "minimumSupportedVersionCode", "publishedAt")):
            fail(path, "unpublished manifest must not declare release version metadata")
        if any(apk[k] is not None for k in ("url", "sha256", "sizeBytes")):
            fail(path, "unpublished manifest must not declare an APK")
        return

    if not isinstance(data["latestVersion"], str) or not data["latestVersion"].strip():
        fail(path, "published manifest requires latestVersion")
    for key in ("versionCode", "minimumSupportedVersionCode"):
        if type(data[key]) is not int or data[key] < 1:
            fail(path, f"published manifest requires positive integer {key}")
    if data["minimumSupportedVersionCode"] > data["versionCode"]:
        fail(path, "minimumSupportedVersionCode cannot exceed versionCode")
    if not isinstance(data["publishedAt"], str):
        fail(path, "published manifest requires publishedAt")
    try:
        datetime.fromisoformat(data["publishedAt"].replace("Z", "+00:00"))
    except ValueError:
        fail(path, "publishedAt must be an ISO-8601 date-time")
    if not isinstance(apk["url"], str):
        fail(path, "published manifest requires an APK URL")
    parsed = urlparse(apk["url"])
    if parsed.scheme != "https" or parsed.netloc != "github.com":
        fail(path, "APK URL must be an HTTPS GitHub release URL")
    if not isinstance(apk["sha256"], str) or not HEX_256.fullmatch(apk["sha256"]):
        fail(path, "APK SHA-256 must be 64 hexadecimal characters")
    if type(apk["sizeBytes"]) is not int or apk["sizeBytes"] < 1:
        fail(path, "APK sizeBytes must be a positive integer")


def main() -> int:
    if not MANIFESTS:
        print("ERROR: no app manifests found under apps/<app-id>/")
        return 1
    errors = 0
    for path in MANIFESTS:
        try:
            validate(path)
            print(f"OK: {path.relative_to(ROOT)}")
        except ValueError as exc:
            errors += 1
            print(f"ERROR: {exc}", file=sys.stderr)
    print(f"Validated {len(MANIFESTS)} manifest(s); errors: {errors}")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
