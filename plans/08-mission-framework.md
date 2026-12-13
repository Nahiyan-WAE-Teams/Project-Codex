# Phase 08 — Mission Framework, Save and Progression

**Status:** Planned  
**Depends on:** Core gameplay systems and mission-world state

## Objective

Create a reusable data-driven mission framework supporting objectives, events, extraction, failure, checkpoints and campaign progression.

## Scope

- Mission definition schema.
- Mission startup and teardown.
- Objective state and dependencies.
- Triggers and scripted events.
- Optional objectives.
- Extraction and failure conditions.
- Checkpoints and mission restart.
- Save/load and campaign progression.
- Mission briefing and debriefing.
- Versioned save data.

## Execution tasks

1. Define mission resource/schema and validation.
2. Define objective types, dependencies and state transitions.
3. Implement mission lifecycle manager with explicit ownership.
4. Implement event/trigger system with duplicate-trigger protection.
5. Implement extraction and failure rules.
6. Implement checkpoint/restart behaviour.
7. Design versioned save model and migration policy.
8. Implement safe save writes and corrupted/missing save handling.
9. Implement campaign unlock/progression.
10. Create one complete representative mission using the framework.
11. Test interrupted sessions, reload, duplicate events, failed objectives and scene transitions.
12. Document mission authoring workflow.

## Acceptance criteria

- [ ] Mission loads from validated data.
- [ ] Objectives progress in correct order and handle optional branches.
- [ ] Triggers fire only under intended conditions.
- [ ] Mission success/failure and extraction are reliable.
- [ ] Checkpoint/restart behaves predictably.
- [ ] Save/load preserves required campaign state.
- [ ] Invalid save data is handled safely.
- [ ] A complete representative mission can be replayed.
- [ ] Mission authoring does not require copying large amounts of bespoke manager code.

## Stop condition

Do not author all 20 missions until the representative mission passes full lifecycle and save/load testing.
