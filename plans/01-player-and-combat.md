# Phase 01 — Player and Combat Framework

**Status:** Planned  
**Depends on:** Phase 00 verified foundation

## Objective

Implement the core first-person player and a maintainable combat framework suitable for Android touch controls.

## Scope

- First-person character movement and camera.
- Touchscreen input mapping and configurable controls.
- Sprint/crouch and movement state.
- Interaction ray/query framework.
- Weapon data and runtime state.
- Firing, reload, recoil, switching and ammunition.
- Hitscan/projectile decision per weapon.
- Hit detection, damage receivers and damage feedback.
- Surface-specific impact response for selected materials.
- One representative test range and test targets.

## Out of scope

- Full campaign weapon roster.
- Advanced enemy combat AI.
- Multiplayer.
- Final weapon art/animation catalogue.
- Destructible environment at large scale.

## Execution tasks

1. Inspect Phase 00 architecture and establish player/combat API contracts.
2. Define input actions and touchscreen layout; support safe button placement and sensitivity configuration.
3. Implement player movement and camera as independent, testable components.
4. Add interaction detection and contextual interaction interface.
5. Define weapon configuration data separately from runtime weapon state.
6. Implement one representative weapon end-to-end before adding more.
7. Implement reload, ammunition, firing modes if required, recoil and weapon feedback.
8. Select hitscan or projectile behaviour based on weapon requirements; document trade-offs.
9. Implement collision filtering, hit regions and damage receiver contract.
10. Implement surface response lookup for concrete, metal, wood, glass and soil where relevant.
11. Add bounded impact audio, particles and decals with cleanup limits.
12. Add test targets and a reproducible combat test scene.
13. Profile on the target phone and tune update frequency, effects and physics queries.
14. Document interfaces and update BUILD_LOG.

## Acceptance criteria

- [ ] Player movement and camera behave consistently on touch input.
- [ ] Sensitivity and control layout are usable on phone display.
- [ ] Player can interact with a test object.
- [ ] A weapon can fire, reload and switch state correctly.
- [ ] Ammunition and reload interruption rules are correct.
- [ ] Hit detection applies damage once per intended hit.
- [ ] Damage receivers handle invalid/dead states safely.
- [ ] Material impacts produce distinguishable responses.
- [ ] Effects and decals have explicit limits and cleanup.
- [ ] No critical parser/runtime errors in test scene.
- [ ] Target-device performance is measured and recorded.

## Stop condition

Do not begin enemy AI or campaign content until the player/combat contracts are reviewed and Phase 01 is approved complete.
