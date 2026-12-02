# Central release process

## 1. Build in the app repository

The app repository owns source code, tests, versioning, and the signed APK build. CI must complete successfully before a release candidate is considered.

## 2. Verify release identity

Before publication, confirm:
- The manifest `appId` matches the app folder (for example, `tahmeel`).
- `packageName` exactly matches Android's application ID (currently `app.tahmeel`).
- `versionCode` is greater than the currently published version.
- APK is signed with the same signing identity used by the installed app.
- Upgrade installation succeeds over the previous public build.
- APK file size and SHA-256 are calculated from the exact final artifact.

Never replace or regenerate an existing production signing key as part of routine release work.

## 3. Publish to this repository

The approved release workflow will:
1. Transfer the verified APK from the app build to this repository.
2. Create a versioned GitHub Release and upload the APK asset.
3. Update only that app's channel manifest with the release URL, version, SHA-256, size, and notes.
4. Run manifest validation.
5. Publish stable metadata only after all required checks pass.

Cross-repository write access must use a dedicated, narrowly scoped GitHub App installation token or fine-grained credential stored only as an Actions secret. Never place it in source files, logs, or APKs.

## 4. Client behavior

The Android app checks its own manifest over HTTPS, confirms the app key and Android package name, compares integer version codes, downloads the APK, verifies its exact byte count and SHA-256, then launches Android's package installer with the required user confirmation.

Android's package manager remains responsible for enforcing APK signing-certificate continuity. A matching SHA-256 alone is not proof that an APK is from the legitimate developer.

## 5. Rollback

Keep prior GitHub Release assets immutable. To roll back, publish a new higher versionCode containing the previous known-good application code; do not instruct clients to downgrade.
