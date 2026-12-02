# PROJECT_STATE.md

## Project
Dictator-Updates — central public Android update distribution repository.

## Approved architecture
- Public repository: `DictatorEG-coder/Dictator-Updates`.
- Application source remains in its own repository.
- This repository owns public release assets and per-app/channel JSON manifests.
- GitHub Actions validates manifest structure.
- No private server or paid hosting is required.

## Rollout target
1. تحميل (tahmeel) first.
2. Verify the app's application ID, current signing certificate identity, versionCode/versionName, and updater code.
3. Integrate manifest lookup and SHA-256 verification.
4. Test upgrade installation on a device before publishing a stable release.
5. Reuse the central contract for other Dictator apps only after the first integration passes.

## Security invariants
- Never commit keystores, signing passwords, personal access tokens, or private credentials.
- Never embed GitHub secrets in APKs.
- SHA-256 is an integrity check, not an authenticity/signature substitute.
- Android package signature continuity must be preserved.
- Do not publish stable metadata before a signed APK and upgrade test are verified.
- Keep workflow permissions least-privilege.

## Current state
- Repository confirmed public; default branch: `main`.
- Initial repository structure and manifest contract being established.
- تحميل stable release is not published yet.
- No APK has been uploaded by this initialization.
- No app code has been modified by this initialization.

## Pending
- Inspect current تحميل repository and open PR #16.
- Confirm package ID, signing key continuity, updater implementation, and release version.
- Design the cross-repository publishing credential with minimum permissions.
- Implement and test تحميل integration.
- Add release automation only after source and signing details are verified.

## Workflow
SPEC → PLAN → BUILD → TEST → REVIEW → SHIP.
No PR merge or stable release without explicit user approval.
