# Phase 04 — Remote Support and Communications

**Status:** Planned  
**Depends on:** Phase 00, Phase 01 and mission-state/event interfaces

## Objective

Implement a remote support network that communicates with the lone field operative through radio, secure channels and tablet messages.

## Locked design boundary

Support characters are remote-only. They do not physically appear in missions, follow the protagonist, fight alongside him or spawn as companion NPCs.

## Initial support roles

- Intelligence Officer.
- Mission Controller.
- Reconnaissance Specialist.
- Communications Specialist.

Character names, biographies, final voice cast and narrative arcs remain open design decisions.

## Scope

- Radio channel model.
- Transmission queue and priority.
- Event-driven dialogue triggers.
- Speaker identity and character voice profiles.
- Subtitles and audio playback.
- Secure text/data messages on tablet.
- Signal quality, interference and communication loss/restoration.
- Dialogue interruption and critical-message priority.
- Mission briefing/debriefing communication hooks.

## Execution tasks

1. Define communication event schema and channel ownership.
2. Define transmission priority and queue rules.
3. Implement channel availability and signal state.
4. Implement event-driven dialogue selection and condition checks.
5. Implement speaker presentation, subtitles and audio playback.
6. Implement tablet data messages separately from voice transmissions.
7. Connect objective, contact, alarm, hacking, injury and extraction events.
8. Add optional dialogue cooldowns and anti-repetition rules.
9. Implement lost-link behaviour: no new remote updates while disconnected; preserve previously received intelligence.
10. Test simultaneous events, interruptions, mission reload and missing audio assets.
11. Verify no support companion actor is instantiated in the field.
12. Document dialogue asset/licensing and localisation requirements.

## Acceptance criteria

- [ ] Each support role has a distinct defined responsibility.
- [ ] Communications trigger from actual mission events.
- [ ] Critical warnings take priority over optional chatter.
- [ ] Subtitles remain readable and synchronised.
- [ ] Signal loss/restoration changes communication availability.
- [ ] Tablet messages and radio transmissions are distinguishable.
- [ ] Support characters never spawn as field companions.
- [ ] Repeated triggers do not create uncontrolled dialogue spam.
- [ ] Communication state survives relevant scene transitions.

## Stop condition

Do not create the full campaign voice catalogue until the communication framework and dialogue authoring format are approved.
