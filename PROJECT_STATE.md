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

## Manifest contract
- `appId` is the repository folder key (for example, `tahmeel`).
- `packageName` is the exact Android application ID (currently `app.tahmeel`).
- Release assets use versioned GitHub Release tags in this repository, prefixed `tahmeel-v`.
- The stable manifest is intentionally unpublished until a verified signed APK is ready.

## Security invariants
- Never commit keystores, signing passwords, personal access tokens, or private credentials.
- Never embed GitHub secrets in APKs.
- SHA-256 is an integrity check, not an authenticity/signature substitute.
- Android package signature continuity must be preserved.
- Do not publish stable metadata before a signed APK and upgrade test are verified.
- Keep workflow permissions least-privilege.

## Current state
- Repository confirmed public; default branch: `main`.
- Initial repository structure, manifest contract, validator, and CI workflow are committed.
- تحميل stable release is not published yet.
- No APK has been uploaded by this initialization.
- تحميل PR #16 branch now points its native updater at the central manifest and parses the central manifest format.
- App PR remains draft and unmerged; its CI run is in progress.
- Central manifest validation step completed successfully in GitHub Actions run `46973157841`; final job conclusion is pending at last check.

## Pending
- Confirm central validator workflow final conclusion.
- Confirm app PR CI final results and address any compile/test failures.
- Inspect the installed/public APK certificate and prove the existing signing key is the same one used by release builds.
- Configure narrowly scoped cross-repository publishing credentials as GitHub Actions secrets only after the publishing workflow is designed.
- Implement and test the release publisher.
- Test update discovery, download, hash verification, package verification, and Android install prompt on-device.
- Do not publish stable metadata until all release gates pass.

## Workflow
SPEC → PLAN → BUILD → TEST → REVIEW → SHIP.
No PR merge or stable release without explicit user approval.
