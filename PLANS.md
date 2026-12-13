# PROJECT CODEX — Master Roadmap

**Status:** Pre-production / documentation baseline  
**Engine:** Godot 4  
**Language:** GDScript  
**Primary platform:** Android  
**Mode:** Offline, single-player  
**Launch campaign target:** 20 missions  
**Development constraint:** Android-first workflow; project owner has no desktop PC available  
**Branch for initial documentation:** `docs/project-blueprint`

## 1. Product direction

Build an original, full 3D tactical first-person shooter inspired by the design principles of classic tactical military games. The game should reward reconnaissance, preparation, controlled combat, stealth, environmental awareness and intelligent use of information.

The product must be a cohesive, complete game, not a sequence of disconnected prototypes. Development still proceeds through verified vertical slices and controlled phases. “No demo” means the final product must not be a demo; it does not mean skipping engineering validation.

## 2. Locked decisions

- Project name: **PROJECT CODEX**.
- Godot 4 and GDScript.
- Android as the primary target.
- Offline, single-player campaign.
- 20 authored missions targeted for launch.
- More missions and content may arrive in later updates.
- One playable protagonist operates alone in the field.
- Support characters remain remote and communicate by radio/secure channels only. They never physically accompany or follow the protagonist.
- Protagonist carries a physical advanced tactical tablet.
- Tablet intelligence is constrained by actual in-game information sources. No omniscient enemy wallhack.
- Hacking visual direction: hybrid military terminal plus advanced cyber visualisation.
- Open-source/CC0 assets are preferred only after verifying the licence for each asset.
- Approximate 2 GB installed size is a planning target, not a quota.

## 3. Roadmap and phase gates

| Phase | Name | Main outcome | Gate |
|---|---|---|---|
| 00 | Project foundation | Reproducible Godot/Android/Git workflow and CI baseline | Project opens, imports and runs a minimal test scene on the available device; GitHub CI validates the project; Android export constraints are documented without producing an APK |
| 01 | Player and combat | First-person controller, interactions and weapon framework | Movement, touch controls, firing, reload, damage and impacts pass test scene criteria |
| 02 | Enemy AI | Perception, navigation, patrol, search and combat | Enemies respond consistently to visibility, sound/gameplay stimuli and player actions |
| 03 | Tactical tablet | Physical tablet interaction, map and contact intelligence | Tablet only displays contacts supported by valid intelligence sources |
| 04 | Remote communications | Radio, support roles, contextual dialogue and signal loss | Dialogue responds to mission events; remote team never spawns as field companions |
| 05 | Hacking and surveillance | Hybrid hacking UI, puzzles, CCTV and world-state changes | Hacking actions change actual world state and trigger security consequences |
| 06 | World and environments | Modular environments, weather, lighting and audio | Environment systems work in a representative performance-tested level |
| 07 | Vehicles | Ground vehicles and helicopter-related gameplay | Vehicle handling/interactions meet defined mission use cases and device budgets |
| 08 | Mission framework | Data-driven objectives, triggers, extraction, saves and progression | A complete mission can start, progress, fail/succeed, save and transition reliably |
| 09 | Campaign production | 20 launch missions and campaign narrative | All missions pass content, progression, stability and performance checklists |
| 10 | Optimisation and release | Android release candidate | Export, install, launch, save, resume and campaign smoke tests pass on target devices |

Phases may have dependencies and limited overlap only when explicitly documented. A phase gate must not be bypassed because a feature appears visually complete.

## 4. Phase execution rules

Each phase has a dedicated plan in `plans/`. The active plan must define:
- Scope and exclusions.
- Dependencies and prerequisites.
- Architecture and affected files.
- Implementation tasks in dependency order.
- Acceptance criteria.
- Verification commands and manual test procedures.
- Performance and memory considerations.
- Risks and fallback options.
- Deliverables and status.

GitHub Actions is the automated CI environment for pushes and pull requests. CI validates repository structure, then performs pinned-version Godot headless import/parser checks and automated tests as the project becomes available. CI must never export or package Android builds during development. Android APK/AAB packaging is deferred to a separate, manually authorised final release process after the complete game passes its release gates.\n\nBefore coding, the agent inspects the repository and presents the execution approach. Code changes require explicit approval. After implementation, the agent reports actual changed files and tests, updates documentation and stops at the phase boundary.

## 5. Campaign structure (provisional)

The following operation names are a planning framework, not final story canon:

1. **Operation Blackout** — Missions 1–5: infiltration, reconnaissance and intelligence gathering.
2. **Operation Iron Veil** — Missions 6–10: enemy installations and infrastructure.
3. **Operation Silent Thunder** — Missions 11–15: deep-cover operations and complex objectives.
4. **Operation Final Horizon** — Missions 16–20: strategic high-risk operations and campaign resolution.

Each mission must have a distinct location identity, briefing, primary objective, optional objectives, enemy composition, intelligence opportunities, tactical alternatives, escalation logic and extraction/failure conditions.

## 6. Content expansion strategy

Future updates should add self-contained mission/content packs where technically practical. Investigate Godot PCK/ZIP content packaging, version compatibility, integrity checks, storage requirements and offline installation behaviour before committing to a DLC architecture. Do not promise seamless in-game downloads until a working implementation is tested.

## 7. Project status discipline

The project is currently in pre-production. Documentation and architecture are being established. No gameplay system is considered implemented merely because it is described here.

Use statuses: Planned, In progress, Implemented-unverified, Verified, Blocked. Record evidence for Verified status in `progress/BUILD_LOG.md` and test records.

## 8. CI and build policy\n\n- Development CI: `.github/workflows/ci.yml`.\n- CI runs on pushes, pull requests and manual dispatch.\n- No development APK/AAB exports, build artifacts or release publishing.\n- Android packaging is reserved for the complete release candidate and must use a separate manual release gate.\n- Real Android-device verification remains mandatory where acceptance criteria require it; hosted CI cannot substitute for hardware testing.\n\n## 9. Immediate next action

Complete Phase 00. First inspect the current Godot Android editor version, device compatibility, renderer options, storage access, Git workflow and Android export-template path. Produce a reproducible project skeleton only after those checks. Do not begin full combat or campaign implementation before the foundation gate is passed.
