# Phase 00 — Project Foundation

**Status:** Planned  
**Depends on:** Repository documentation baseline  
**Does not authorize:** Full gameplay implementation

## Objective

Establish a reproducible Godot 4 project and Android-first development workflow on the actual target phone. Resolve technical unknowns before building systems on top of an unverified foundation.

## Scope

- Inspect current repository and branch.
- Confirm exact device model, Android version, available storage and GPU/renderer capabilities as observable.
- Confirm installed Godot Android editor version.
- Test project creation, import, GDScript parsing and debugging.
- Compare Compatibility and Mobile renderer on a representative minimal scene where supported.
- Verify Git workflow from Android/Termux.
- Document Android export-template, preset and signing requirements for the eventual final release; do not build or export an APK during development.
- Establish project directories, naming conventions, ignore rules and backups.
- Record baseline performance.

## Out of scope

- Full player controller.
- Weapons or enemy AI.
- Campaign mission implementation.
- Hacking/tablet/communications gameplay.
- Large asset imports.
- Final graphics quality commitments.

## Execution tasks

1. Inspect repository contents and current branch; do not overwrite existing files.
2. Record Godot editor version and Android device details.
3. Verify storage access and choose a stable project directory.
4. Create a minimal Godot 4 project with GDScript.
5. Create one minimal 3D test scene with a camera, a few meshes, basic lighting and simple movement or camera input.
6. Run the scene in the editor and inspect errors.
7. Test Compatibility renderer. Test Mobile renderer if the installed editor/device supports it reliably. Record visual correctness, crashes and performance.
8. Decide initial renderer based on observed results, not assumptions.
9. Configure Git from the Android environment; verify clone, status, commit and push using a harmless documentation change or branch.
10. Install matching Godot export templates and configure Android export.
11. Build a test APK, install it on the phone and launch it. If the editor cannot export, document the exact blocker and evaluate a remote/cloud build path without changing engine.
12. Record baseline frame time/FPS, memory if measurable, import time, APK size and thermal observations.
13. Add a project-specific `.gitignore`, README and directory skeleton.
14. Update this plan, BUILD_LOG and DECISIONS with actual findings.

## Acceptance criteria

- [ ] Exact Godot version recorded.
- [ ] Project opens and imports without unresolved errors.
- [ ] GDScript test script parses and runs.
- [ ] Minimal 3D scene runs on target device.
- [ ] Renderer decision is supported by device test evidence.
- [ ] Git workflow is repeatable from Android.
- [ ] Backup/recovery procedure documented.
- [ ] Android export templates and signing path are understood.
- [ ] Test APK installs and launches, or a concrete blocker and approved alternative are documented.
- [ ] Baseline performance observations are recorded.
- [ ] No gameplay feature is falsely marked complete.

## Required report

List device/editor versions, project files, renderer comparison, Git commands tested, CI run result, documented final export requirements, measured observations, unresolved blockers and recommended next action.

## Stop condition

Stop after the foundation gate. Do not begin Phase 01 without explicit approval.
