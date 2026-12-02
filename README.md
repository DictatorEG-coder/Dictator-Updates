# Dictator Updates

Central public distribution metadata and release-asset repository for Dictator Android applications.

## Responsibilities

- Host public, versioned APK release assets.
- Publish one machine-readable manifest per app and update channel.
- Provide a single predictable update source for compatible Dictator apps.
- Validate manifests automatically before changes are accepted.

Application source code remains in each application's own repository.

## Layout

```
apps/<app-id>/<channel>.json
schemas/update-manifest.schema.json
scripts/validate_manifests.py
.github/workflows/validate.yml
docs/RELEASE-PROCESS.md
PROJECT_STATE.md
docs/TEST_STATUS.md
```

## Current rollout

The first integration target is **تحميل (tahmeel)**. Its stable manifest is intentionally unpublished until the existing application package ID, signing identity, release version, and updater implementation have been verified.

## Update security

Clients must:
1. Fetch the manifest over HTTPS.
2. Validate the expected app ID and channel.
3. Reject version downgrades and incompatible minimum versions.
4. Download only the declared APK asset.
5. Verify SHA-256 before handing the APK to Android's package installer.
6. Rely on Android package-signature continuity to reject APKs signed with a different key.

SHA-256 detects corruption; it does not replace Android APK signature verification.

No personal access token, signing key, keystore, or other secret belongs in this public repository or in an APK.

## Publishing

See [Release process](docs/RELEASE-PROCESS.md). A release is not considered published merely because a build succeeded. Publication requires a verified signed APK and an approved release workflow.
