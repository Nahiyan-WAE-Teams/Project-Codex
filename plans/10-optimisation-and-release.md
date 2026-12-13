# Phase 10 — Optimisation, QA and Android Release

**Status:** Planned  
**Depends on:** Integrated campaign content and core systems

## Objective

Prepare a stable, tested Android release candidate with documented performance, compatibility, content licensing and recovery procedures.

## Scope

- Profiling and performance optimisation.
- Memory and asset audit.
- Android export/signing.
- Installation and launch verification.
- Save/load and campaign regression.
- Thermal/stability testing.
- UI and touch-device QA.
- Audio and graphics quality settings.
- Release versioning and changelog.
- Backup and rollback procedure.
- Future content packaging assessment.

## Execution tasks

1. Define supported Android OS/device range based on actual tests.
2. Run performance captures in representative light, average and heavy missions.
3. Identify CPU/GPU/memory bottlenecks before optimising.
4. Audit textures, meshes, audio, animations and duplicate assets.
5. Audit particles, decals, dynamic lights, CCTV feeds and AI update costs.
6. Test scene loading, transitions, pause/resume and app interruption.
7. Test save corruption/migration and low-storage behaviour where practical.
8. Build signed release APK using verified matching export templates.
9. Install and launch on target devices.
10. Run full campaign smoke test and critical regression suite.
11. Verify asset licence register and attribution.
12. Prepare release notes, known issues and rollback backup.
13. Assess modular mission update packaging and storage behaviour.
14. Record final test evidence and release decision.

## Acceptance criteria

- [ ] Release APK builds successfully.
- [ ] APK installs and launches on supported devices.
- [ ] Campaign starts and completes without progression blockers.
- [ ] Save/load and app interruption tests pass.
- [ ] No unresolved critical or high-severity defects.
- [ ] Performance and memory observations are documented.
- [ ] Thermal stability is tested over extended sessions.
- [ ] Controls/UI are usable on target screen sizes.
- [ ] Asset licences and attributions are complete.
- [ ] Release version and rollback backup are recorded.
- [ ] Known limitations are disclosed honestly.

## Stop condition

Do not publish or call the game release-ready until all mandatory criteria are verified and the project owner approves release.
