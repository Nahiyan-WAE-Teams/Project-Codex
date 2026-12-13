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

## 2026-12-13 — GitHub CI baseline\n\n**Status:** CI workflow and repository validation added on branch `docs/project-blueprint`; execution on GitHub Actions has not yet been observed. No Godot project exists yet, so the Godot validation job is intentionally conditional and will remain skipped until `project.godot` is committed.\n\n### Changes\n- Added `.github/workflows/ci.yml` for push, pull-request and manual validation.\n- Added `scripts/ci/validate_repository.py` for required-document and phase-plan checks.\n- Added `CI.md` documenting CI policy, test growth and the final-release boundary.\n- Added a pinned Godot-version requirement at `.ci/godot-version.txt` once Phase 00 selects the engine version.\n- Updated roadmap, architecture and Phase 00 requirements to use CI during development and defer Android packaging.\n\n### Build restriction\n- No APK/AAB export, Android build artifact upload or release publishing is present in the development workflow.\n- Final Android packaging requires a separate, manually authorised release workflow after all 20 missions, integrated systems, optimisation and device acceptance tests pass.\n\n### Verification\n- Repository files and workflow configuration were reviewed before commit.\n- The first GitHub Actions run failed during initial workflow validation. The conditional Godot check was revised so project detection occurs in a step and engine setup is skipped when no project.godot exists. A successful run of the revised workflow is still pending; do not mark CI as verified.\n- Godot headless validation is pending creation of `project.godot` and selection of the exact Godot version.\n\n## Entry template

### YYYY-MM-DD — Short task name
- **Status:**
- **Branch/commit:**
- **Files changed:**
- **Implementation:**
- **Tests run:**
- **Results/evidence:**
- **Known limitations:**
- **Next approved action:**
