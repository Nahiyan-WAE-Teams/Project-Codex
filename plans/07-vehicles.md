# Phase 07 — Vehicles and Helicopter Mission Systems

**Status:** Planned  
**Depends on:** Foundation, player interaction, world/physics conventions

## Objective

Implement vehicles that serve authored tactical gameplay and fit Android performance constraints.

## Scope

- Vehicle entry/exit interactions.
- Ground vehicle driving and camera.
- Vehicle damage/health where mission-relevant.
- Mission transport and route integration.
- Helicopter-related insertion, extraction, surveillance or enemy-support sequences.
- Vehicle audio and feedback.

## Scope control

Do not assume full unrestricted helicopter flight simulation. First define the specific player-facing use cases. Helicopter systems may be scripted/mission-controlled if that delivers the intended gameplay reliably.

## Execution tasks

1. Define vehicle types and mission use cases.
2. Select physics/control approach for ground vehicles.
3. Implement one representative vehicle and interaction lifecycle.
4. Implement camera, input and mobile control scheme.
5. Implement collision/damage rules if needed.
6. Define helicopter sequence scope and whether player control is required.
7. Integrate vehicle events with mission objectives and radio communications.
8. Test enter/exit, blocked routes, reset and scene transitions.
9. Profile physics and visual effects on target device.

## Acceptance criteria

- [ ] Player can enter and exit vehicles safely.
- [ ] Vehicle controls are usable on touchscreen.
- [ ] Vehicle collision and reset behaviour are stable.
- [ ] Mission events can start/end vehicle sequences.
- [ ] Helicopter role is implemented according to an approved scope.
- [ ] Vehicle systems meet measured performance budget.

## Stop condition

Do not expand the vehicle roster until one representative ground vehicle and one approved helicopter use case pass testing.
