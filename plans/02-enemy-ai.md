# Phase 02 — Enemy AI and Tactical Awareness

**Status:** Planned  
**Depends on:** Phase 00 and Phase 01

## Objective

Create enemy agents that perceive, investigate, search and engage the player using explicit, testable rules without omniscient knowledge.

## Scope

- Enemy scene/component structure.
- Navigation and path following.
- Patrol routes and guard behaviour.
- Vision/perception and optional sound/event stimuli.
- Suspicion and alert state.
- Investigation and search behaviour.
- Combat/repositioning/retreat behaviours where appropriate.
- Enemy communication and facility alert integration.
- Reduced update rates for distant/inactive agents where safe.

## Out of scope

- Multiplayer bots.
- Complex squad tactics beyond mission needs.
- Enemy behaviours not supported by mission design.

## Execution tasks

1. Define AI state machine and transition conditions.
2. Define perception inputs, occlusion checks and collision layers.
3. Implement patrol and navigation on a representative test map.
4. Implement suspicion accumulation and decay.
5. Implement investigate and search states using last-known player information.
6. Implement combat engagement and safe repositioning.
7. Implement communication events that share only information an enemy could legitimately know.
8. Integrate alarm/security director without direct UI dependencies.
9. Add debug visualisation for perception, navigation and state transitions.
10. Test corner cases: lost line of sight, blocked path, player leaves area, scene reset, enemy disabled.
11. Profile multiple active enemies on target hardware and define safe update budgets.
12. Document AI knowledge rules and update BUILD_LOG.

## Acceptance criteria

- [ ] Enemies patrol authored routes.
- [ ] Detection requires valid perception conditions.
- [ ] Losing sight does not instantly erase last-known information.
- [ ] Enemies investigate and search plausible locations.
- [ ] Alert state changes are consistent and communicated.
- [ ] Navigation handles representative obstacles.
- [ ] AI does not read hidden player position as omniscient knowledge.
- [ ] Multiple enemies run within measured device budget.
- [ ] Debug tooling can explain why an enemy changed state.

## Stop condition

Do not begin full mission production until AI behaviours are stable, measurable and reviewed.
