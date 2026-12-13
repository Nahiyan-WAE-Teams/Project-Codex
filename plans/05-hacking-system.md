# Phase 05 — Hacking, CCTV and Security Systems

**Status:** Planned  
**Depends on:** Phase 00, mission-world state contract, tablet and communications interfaces

## Objective

Build the approved hybrid military-cyber hacking interface as a functional gameplay system whose actions change the actual mission world.

## Visual direction (locked)

Hybrid military-cyber:
- Dark charcoal/matte military panels.
- Tactical green for normal status.
- Cyan for network/data activity.
- Amber for warnings.
- Red for critical intrusion/security response.
- Animated network visualisation, scanning and CCTV transitions.
- Phone-readable typography and touch targets.

## Scope

- Hacking session lifecycle.
- Network graph and discovered node model.
- Fictional authentication and puzzle framework.
- Device access permissions.
- CCTV feed control.
- Compatible electronic door/lock control.
- Selected alarm and power circuit interactions.
- Intelligence archive and fictional communications access.
- Facility-specific security response.
- Integration with tactical tablet and remote support.

## Execution tasks

1. Define authoritative mission-world device state and action request contract.
2. Define hacking session states: inactive, connecting, authenticated, interacting, detected, disconnected, complete/failed.
3. Define network node/device data and discovery rules.
4. Build responsive main interface and touch navigation.
5. Implement one puzzle type end-to-end and validate input/feedback.
6. Add additional puzzle families only after the framework is stable.
7. Implement device adapters for CCTV, doors, alarms and selected power circuits.
8. Implement facility-specific security policy and escalation.
9. Publish actual world-state changes and event notifications after successful actions.
10. Connect CCTV/recon data to the contact registry with source attribution.
11. Connect critical security events to radio support and mission objectives.
12. Test failed access, interrupted sessions, device unavailable, communications loss and scene transition.
13. Profile UI animations and camera feeds on target device.

## Safety and fiction boundary

All hacking mechanics are fictional game interactions and puzzles. Do not add real-world intrusion guidance, real network exploitation or code that attacks external systems.

## Acceptance criteria

- [ ] Hacking session opens/closes without corrupting player control.
- [ ] Interface is readable and touch-usable.
- [ ] Network only reveals discovered/available nodes.
- [ ] Access rules are enforced by gameplay systems.
- [ ] Successful actions change actual world state.
- [ ] CCTV state affects surveillance behaviour.
- [ ] Door/power/alarm state changes are observable in the mission.
- [ ] Security escalation follows facility rules.
- [ ] Support dialogue and tablet updates reflect actual events.
- [ ] Failed/interrupted actions leave consistent state.
- [ ] No unbounded animation/feed performance cost.

## Stop condition

Do not add many devices or puzzle variations until one complete device-to-world interaction is verified end-to-end.
