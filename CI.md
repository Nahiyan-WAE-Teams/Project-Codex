# PROJECT CODEX — Continuous Integration

**Status:** Initial CI workflow configured; first GitHub Actions run pending.

## Policy

- GitHub Actions is the continuous integration and automated validation environment.
- CI runs on pushes, pull requests and manual workflow dispatch.
- CI does not create Android packages during normal development.
- No APK, AAB, Android export, build artifact or release publishing step is permitted in the development workflow.
- Android packaging is reserved for the complete release candidate after the 20-mission campaign and required systems pass their gates.
- The release workflow, when eventually authorised, must be separate from this CI workflow and manually gated.

## Current checks

1. Repository/documentation structure validation using a dependency-free Python script.
2. Once project.godot exists, install the exact pinned Godot 4 version from .ci/godot-version.txt.
3. Run a headless editor import to catch project import and GDScript parsing errors.
4. Run tests/run_tests.gd when the project test runner is introduced.

The Godot validation job runs its project-detection step on every CI run. If project.godot is absent, the engine-install/import/test steps are skipped. Once a Godot project is committed, .ci/godot-version.txt becomes mandatory. The version must match the engine version selected and recorded during Phase 00. Do not guess or silently float the engine version.

## Test growth

As systems are implemented, add deterministic unit tests and scene/integration tests. Keep tests headless where practical. Tests must exercise gameplay logic and world-state consequences, not merely confirm that scripts exist. Add Android-device test evidence separately because GitHub-hosted runners cannot establish real-device touch, GPU, thermal or battery behaviour.

## Workflow

- Workflow: .github/workflows/ci.yml
- Structural validator: scripts/ci/validate_repository.py
- Asset manifest validator: scripts/assets/fetch_assets.py --validate-only
- Asset acquisition workflow: .github/workflows/assets.yml
- Godot version pin (created during Phase 00): .ci/godot-version.txt
- Test runner convention: tests/run_tests.gd

## Asset acquisition

The separate workflow .github/workflows/assets.yml downloads only individually approved assets under the commercial-safe allowlist (CC0-1.0, CC BY 4.0, MIT, Apache-2.0, BSD-2-Clause and BSD-3-Clause). It requires explicit verified commercial-use, redistribution and modification permissions, attribution records, pinned SHA-256 hashes, HTTPS URLs, explicit host allowlists and source/licence evidence. Non-commercial, personal-use-only, unknown and unapproved share-alike/custom terms fail closed. It safely stages files as a 14-day workflow artifact; it does not commit binaries to Git. The ordinary CI workflow validates the manifest only and never downloads assets.

## Security and permissions

The workflow requests read-only repository contents permission. It does not access secrets, sign packages, publish releases or modify repository contents.
