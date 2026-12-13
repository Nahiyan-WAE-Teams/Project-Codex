# Phase 03 — Tactical Tablet and Contact Intelligence

**Status:** Planned  
**Depends on:** Phase 00, Phase 01; Phase 02 contact/perception interfaces where available

## Objective

Build the protagonist's physical advanced tablet and a trustworthy intelligence pipeline for tactical maps, contacts, objectives and discovered installations.

## Scope

- Physical tablet open/close/interaction presentation.
- Touch-friendly tablet UI.
- Tactical map and objective overlays.
- Contact registry and classification.
- Source attribution, timestamps, confidence and staleness.
- Last-known position behaviour.
- Reconnaissance/CCTV/mission-intel data adapters.
- Facility/base intelligence.
- Tablet state and mission integration.

## Critical rule

The tablet must never reveal every enemy automatically. Contacts must originate from player observation, valid reconnaissance, connected surveillance, mission intelligence or other explicitly designed sources.

## Execution tasks

1. Define contact data model and stable contact IDs.
2. Define source types, confidence and contact classification transitions.
3. Implement contact registry independently from tablet UI.
4. Implement observation event ingestion and validation.
5. Implement staleness/expiry and last-known position behaviour.
6. Build tablet interaction state and safe input/camera transitions.
7. Build tactical map with player, objectives, known facilities and contacts.
8. Build contact detail panel showing source and freshness.
9. Integrate mission objectives and extraction data.
10. Add placeholder test data only inside a clearly labelled test scene; never ship fake contacts.
11. Test source loss, stale data, duplicate reports and mission reload.
12. Verify touch readability and performance on target device.

## Acceptance criteria

- [ ] Tablet is accessed through an intentional player interaction.
- [ ] Tablet UI is usable on phone display.
- [ ] Contact records include source and timestamps.
- [ ] Confirmed/tracked/last-known/suspected states display distinctly.
- [ ] Lost surveillance changes contact freshness correctly.
- [ ] Tablet does not query hidden enemy transforms.
- [ ] Map, objectives and discovered facility information are mission-driven.
- [ ] Tablet closes cleanly and restores gameplay input.
- [ ] UI state does not corrupt mission state.

## Stop condition

Do not mark enemy tracking complete until information provenance and stale-contact behaviour are verified.
