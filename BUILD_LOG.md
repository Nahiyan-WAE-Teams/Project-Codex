# PROJECT CODEX — Build Log

This log records verified repository and implementation work. It must not be used as a wish list.

## Status legend

- **Planned:** documented, not started.
- **In progress:** work has begun.
- **Implemented, unverified:** files/code exist but acceptance criteria are not yet proven.
- **Verified:** tests were run and passed; evidence is recorded.
- **Blocked:** progress depends on a documented issue or decision.

## 2026-12-13 — Documentation baseline

**Status:** Documentation created on branch `docs/project-blueprint`; game implementation has not started.

### Repository setup
- Confirmed repository: `Nahiyan-WAE-Teams/Project-Codex`.
- Confirmed default branch: `main`.
- Confirmed repository is public and connected GitHub integration has push permission.
- Initial repository had no committed files.
- Created `AGENTS.md` on `main` as the initial commit.
- Created branch `docs/project-blueprint` from `main` for the remaining project documentation.

### Documentation scope
- [x] AI agent operating rules.
- [x] Master development roadmap.
- [x] Product goals and completion criteria.
- [x] Game design baseline.
- [x] Technical architecture proposal.
- [x] Build log initialization.
- [x] Architecture/product decision register (`progress/DECISIONS.md`).
- [x] Detailed phase execution plans (Phases 00–10).
- [ ] Review documentation branch and merge to main.
- [ ] Phase 00 technical validation on target Android device.

### Important technical caveat
Godot Android editor support and export behaviour are version-dependent. The exact installed editor version, renderer compatibility, export templates and APK installation workflow have not yet been tested on the target phone. Do not report the Android production pipeline as verified.

### Game implementation status
No player controller, weapon system, enemy AI, tablet, radio, hacking, mission, vehicle or environment gameplay system is implemented or verified by this documentation commit.

## 2026-12-13 — GitHub CI baseline

**Status:** CI workflow and repository validation added on branch `docs/project-blueprint`; execution on GitHub Actions has not yet been observed. No Godot project exists yet, so the Godot validation job is intentionally conditional and will remain skipped until `project.godot` is committed.

### Changes
- Added `.github/workflows/ci.yml` for push, pull-request and manual validation.
- Added `scripts/ci/validate_repository.py` for required-document and phase-plan checks.
- Added `CI.md` documenting CI policy, test growth and the final-release boundary.
- Added a pinned Godot-version requirement at `.ci/godot-version.txt` once Phase 00 selects the engine version.
- Updated roadmap, architecture and Phase 00 requirements to use CI during development and defer Android packaging.

### Build restriction
- No APK/AAB export, Android build artifact upload or release publishing is present in the development workflow.
- Final Android packaging requires a separate, manually authorised release workflow after all 20 missions, integrated systems, optimisation and device acceptance tests pass.

### Verification
- Repository files and workflow configuration were reviewed before commit.
- The first GitHub Actions run failed during initial workflow validation. The conditional Godot check was revised so project detection occurs in a step and engine setup is skipped when no project.godot exists. A successful run of the revised workflow is still pending; do not mark CI as verified.
- Godot headless validation is pending creation of `project.godot` and selection of the exact Godot version.

## Entry template

### YYYY-MM-DD — Short task name
- **Status:**
- **Branch/commit:**
- **Files changed:**
- **Implementation:**
- **Tests run:**
- **Results/evidence:**
- **Known limitations:**
- **Next approved action:**

## 2026-12-13 — Asset acquisition pipeline

**Status:** Implemented on docs/project-blueprint; remote asset retrieval and GitHub Actions execution are pending verification.

### Changes
- Added assets/manifest.json with a CC0-1.0-only policy; no assets have been selected yet.
- Added scripts/assets/fetch_assets.py for pinned SHA-256 downloads, HTTPS host allowlists, size limits and safe ZIP extraction.
- Added .github/workflows/assets.yml for manual or manifest-change asset staging.
- Added ASSET_PIPELINE.md with source, licence, storage and import policy.
- Updated ordinary CI to validate the asset manifest without downloading anything.

### Restrictions
- No blanket scraping or automatic catalogue mirroring.
- Quaternius QAL, CC-BY, GPL and unclear licences are not accepted by this first pipeline.
- Downloaded assets are uploaded as a 14-day workflow artifact, not silently committed as binary files.
- No APK/AAB export or Android packaging was added.

### Verification
- Manifest and workflow configuration have been committed.
- A real remote asset download and successful GitHub Actions run have not yet been observed.
- The manifest is empty, so no game assets have been downloaded.


## 2026-12-13 — Poly Haven live asset resolver

- Added `scripts/assets/prepare_polyhaven.py` to resolve explicitly selected model IDs against Poly Haven's public catalogue and file APIs.
- Added `assets/polyhaven-selection.json` with the first three model candidates: Modular Industrial Pipes 01, Barrel 02 and Barrel 03.
- Resolver selects an explicit GLTF variant, checks the publisher-reported download size and MD5 when supplied, computes SHA-256 from the downloaded bytes, and emits a generated checksum-pinned manifest plus resolution report.
- Added per-redirect HTTPS host allowlisting for Poly Haven downloads.
- Updated the existing downloader to reuse only cached files whose SHA-256 matches the generated manifest before safe extraction.
- Updated the asset workflow to resolve, pin, validate, extract and upload a 14-day review artifact. It does not commit downloaded binaries or generate APKs.
- The first live workflow run is queued. No asset download or import is claimed complete until that run and artifact are inspected.
