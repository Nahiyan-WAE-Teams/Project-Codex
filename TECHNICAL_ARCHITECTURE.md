# PROJECT CODEX — Technical Architecture

**Status:** Proposed architecture baseline; validate during implementation  
**Engine:** Godot 4  
**Language:** GDScript  
**Primary target:** Android

## 1. Architecture goals

- Modular systems with clear ownership and contracts.
- Scene/resource reuse without overengineering.
- Data-driven mission and content definitions.
- Deterministic, inspectable world state.
- Android-conscious rendering, memory and CPU usage.
- Testable gameplay logic separated from presentation.
- No feature may rely on undocumented global state.

## 2. Engine and renderer strategy

Use Godot 4 with GDScript. Begin Phase 00 by recording the exact editor/engine version and checking Android editor capabilities on the actual device.

Renderer decision is provisional:
- Compatibility renderer is the initial conservative baseline candidate.
- Compare Compatibility and Mobile renderer on a representative test scene if the device/editor supports both reliably.
- Do not select Forward+ for the target Android baseline without evidence that it works acceptably on the device.
- Record the final choice and reasons in `progress/DECISIONS.md`.

The Android editor is documented as early access and has known limitations. The official documentation currently states that it can create, develop and export projects on Android, but specific limitations and renderer recommendations must be rechecked against the installed version. Phase 00 must verify the real workflow rather than assuming documentation and installed build are identical.

## 3. Proposed repository structure

The structure below is a target, not an instruction to create empty directories immediately. Add folders when a phase needs them.

```text
PROJECT_CODEX/
├── AGENTS.md
├── PLANS.md
├── GOALS.md
├── GAME_DESIGN.md
├── TECHNICAL_ARCHITECTURE.md
├── BUILD_LOG.md
├── README.md
├── plans/
├── progress/
├── project.godot
├── assets/
│   ├── audio/
│   ├── materials/
│   ├── models/
│   ├── textures/
│   ├── fonts/
│   └── ui/
├── scenes/
│   ├── player/
│   ├── weapons/
│   ├── enemies/
│   ├── interactables/
│   ├── vehicles/
│   ├── environments/
│   ├── missions/
│   └── ui/
├── scripts/
│   ├── core/
│   ├── player/
│   ├── combat/
│   ├── ai/
│   ├── tablet/
│   ├── communications/
│   ├── hacking/
│   ├── world/
│   ├── vehicles/
│   ├── missions/
│   └── save/
├── data/
│   ├── missions/
│   ├── weapons/
│   ├── enemies/
│   ├── devices/
│   └── dialogue/
└── tests/
```

Keep scene-specific resources near their owning scene when that makes dependencies easier to understand. Avoid creating a directory tree far ahead of actual use.

## 4. System ownership and boundaries

### Core/session layer
Owns application startup, session lifecycle, global configuration and scene transitions. Keep autoloads few and narrowly scoped.

### Mission world state
Owns authoritative state for mission objectives, alarms, doors, power circuits, surveillance devices, extraction and scripted events. UI reads state and requests actions; it does not become the authority.

### Player layer
Owns player movement, camera, interaction and equipment state. Does not own enemy AI, mission progression or tablet intelligence.

### Playable character identity and selection
Owns the selected protagonist identity for a campaign. A small data definition identifies the male or female visual/voice presentation and references the corresponding full-body model, first-person arms/viewmodel, compatible skeleton/animation mapping and equipment fit data. Gameplay attributes are shared and must not be duplicated or independently tuned by character variant.

Persist the selected character ID in versioned campaign save data. Resolve the identity before loading the player scene so the correct body, arms, voice presentation and equipment are instantiated consistently. Mission systems consume a stable player interface and must not branch gameplay rules on character gender.

Both variants must satisfy the same animation contract. If skeletons differ, use explicit retargeting/mapping resources and automated validation rather than assuming bone-name compatibility. Full-body animation and first-person viewmodel animation must remain synchronised for weapon state transitions.

### Combat layer
Owns weapon state, firing, hit detection, damage application and impact response. Damage receivers expose a stable interface and do not depend on UI.

### AI layer
Owns enemy perception, state transitions, navigation and tactical response. AI knowledge must be derived from actual perception or valid communication events, not direct omniscient reads of player state.

### Intelligence/contact layer
Owns contact records, source attribution, confidence, timestamps, last-known position and expiry/staleness. Tablet UI displays this data; it does not invent contacts.

### Tablet UI layer
Owns presentation and user input for map, objectives, contacts, feeds and messages. It requests data from gameplay services and must not bypass permission or information-source rules.

### Communications layer
Owns channels, transmission queue, priority, event triggers, dialogue playback and signal availability. Support characters are data/voice/dialogue entities, not field NPCs.

### Hacking layer
Owns hacking sessions, network graph representation, puzzle state and access outcomes. A validated action requests a change from the authoritative mission/world subsystem.

### Environment layer
Owns mission-local weather, lighting, time-of-day and ambient audio settings. Avoid expensive global updates where a mission-specific static configuration is sufficient.

### Mission framework
Owns mission definitions, objective state, triggers, checkpoints, extraction, completion/failure and progression. Mission data should be separable from mission presentation.

### Save layer
Owns versioned persistent data, validation, safe write strategy and migration. Do not serialize transient scene nodes wholesale; persist explicit data models.

## 5. Communication patterns

Preferred:
- Signals for event notification between decoupled nodes.
- Explicit method calls for clear ownership and synchronous requests.
- Resources for immutable/reusable definitions.
- Small data objects for contacts, mission state and dialogue events.

Avoid:
- A single giant GameManager.
- Deep chains of hard-coded node paths.
- Cyclic dependencies between UI and gameplay.
- UI nodes directly mutating unrelated systems.
- Global polling every frame when event-driven updates suffice.

Document signal names, payloads and ownership for cross-system interfaces.

## 6. Proposed data models

### Contact record
Fields should include:
- Stable contact ID.
- Position/region.
- Classification (confirmed, tracked, last-known, suspected, unknown activity).
- Source ID/type.
- Confidence/quality.
- Observation timestamp.
- Last update timestamp.
- Expiry/staleness policy.
- Optional descriptive metadata.

### Player character definition
Fields should include:
- Stable character ID (for example, player_male / player_female).
- Display name and selection/preview presentation references.
- Full-body model and material references.
- First-person arms/hands and viewmodel compatibility references.
- Skeleton/retarget profile and animation-set mapping.
- Voice/dialogue presentation references where authored.
- Equipment fit/variant mapping.
- Shared gameplay profile reference. Character definitions must not introduce gender-specific gameplay stats.

The campaign save stores the selected stable character ID, not raw scene-node references.

### Mission definition
Fields should include:
- Mission ID/version.
- Operation and sequence.
- Scene/environment reference.
- Briefing and dialogue references.
- Initial world-state configuration.
- Objective definitions.
- Enemy group definitions.
- Intelligence sources.
- Equipment rules.
- Extraction/failure rules.
- Performance/content tags.

### Device definition
Fields should include:
- Device ID/type.
- Mission-world binding.
- Access requirements.
- Available actions.
- Security policy.
- Resulting world-state changes.
- Feedback/audio/UI references.

Use Godot Resources or validated data files where practical. Choose format based on editor workflow and maintainability.

## 7. Tactical tablet and intelligence flow

Expected flow:

```text
Player / CCTV / Recon / Mission Intel
                |
                v
        Observation Events
                |
                v
          Contact Registry
                |
       +--------+---------+
       |                  |
       v                  v
  Staleness Rules    Source Validation
       |                  |
       +--------+---------+
                |
                v
         Tablet Presentation
```

A source reports an observation. The contact registry validates and updates the record. The tablet renders the record with source and freshness. When the source is lost, the record transitions to tracked/last-known or expires according to design. Never expose hidden enemy transforms directly to the tablet.

## 8. Communications architecture

Radio dialogue should be event-driven and prioritised:
- Critical mission warning.
- Objective update.
- Contact/intelligence report.
- Player request/response where supported.
- Optional character dialogue.

A transmission includes speaker, channel, priority, trigger, conditions, subtitle/audio references and interruption policy.

Channel quality/availability is mission state. Loss of connection affects new updates, not already received intelligence. The support team remains remote and never instantiates as a companion.

## 9. Hacking architecture

Proposed modules:
- Hacking session manager.
- Network graph and node definitions.
- Access/puzzle controller.
- Device adapters for CCTV, doors, alarms and power.
- Security response director.
- Hacking UI scenes.

Use adapters/interfaces so the hacking subsystem does not directly manipulate arbitrary scene nodes. The mission-world state remains authoritative. Validate access, apply action, publish resulting events and update UI from the returned state.

Security escalation should be data-driven per facility. Avoid one universal timer that makes every mission behave identically.

## 10. Combat and impact architecture

Separate:
- Weapon configuration/data.
- Weapon runtime state.
- Firing implementation (hitscan or projectile per weapon).
- Hit query and collision filtering.
- Damage receiver and damage calculation.
- Surface/material response.
- Decal/particle/audio presentation.
- Destructible object state.

Use collision layers/masks intentionally. Pool only high-frequency objects after measuring allocation/CPU costs. Apply hard limits and cleanup policies to decals, debris, particles and audio voices.

## 11. AI architecture

Use explicit state machines or a similarly inspectable behaviour model. Separate:
- Perception acquisition.
- Knowledge/memory of contacts.
- Decision/state transitions.
- Navigation and movement.
- Combat execution.
- Team/security communication.

Update distant or inactive AI at reduced rates where safe. Avoid all enemies running expensive perception checks every frame. Navigation must be tested on representative multi-level and obstacle-heavy environments.

## 12. Rendering, assets and mobile budgets

- Use texture import settings appropriate for Android hardware.
- Prefer compressed textures supported by target devices.
- Limit simultaneous dynamic lights and shadow casters.
- Use baked/static lighting where appropriate.
- Use LOD and visibility/distance controls.
- Keep screen-space effects modest and optional.
- Render CCTV feeds only when needed; limit simultaneous live feeds.
- Bound particle, decal, debris and audio counts.
- Use asset streaming or mission/scene segmentation where beneficial.
- Measure memory and frame time on device.

Do not decide final polygon, texture, draw-call or enemy-count limits until Phase 00/01 representative profiling establishes a baseline.

## 13. Android workflow and export

Phase 00 must verify:
- Exact Godot Android editor version.
- Device storage permissions.
- Project creation/import.
- GDScript parsing and debugging.
- Compatibility/Mobile renderer behaviour.
- Export template availability and version matching.
- Android export preset and signing requirements.
- Ability to install and launch a test APK.
- Git clone/pull/commit workflow from Termux or another Android Git client.
- Backup/recovery procedure.

The official Android editor documentation notes early-access status and limitations. Do not assume all desktop editor features are available on Android. Do not assume export works until a test APK is built and installed.

## 14. Testing strategy

Test layers:
1. Static inspection and GDScript parse/import checks.
2. Unit-style tests for deterministic gameplay logic where practical.
3. Scene-level functional tests.
4. Mission integration tests.
5. Android device tests.
6. Extended stability/thermal tests.
7. Save/load and interrupted-session tests.

Each test record must identify build/commit, device, engine version, steps, expected result, actual result and evidence.

## 15. Continuous integration and build policy\n\nGitHub Actions is the automated CI environment. The initial workflow is `.github/workflows/ci.yml`; its structural validator is `scripts/ci/validate_repository.py`. Once `project.godot` exists, CI requires `.ci/godot-version.txt` and uses that exact Godot 4 version for headless editor import and GDScript parser validation. Add deterministic unit and scene/integration tests as their systems are implemented, using `tests/run_tests.gd` as the initial test-runner convention.\n\nDevelopment CI must not export Android packages, create APK/AAB files, upload build artifacts or publish releases. Android packaging is deferred to a separate, manually authorised final release workflow after all campaign, integration, quality and device gates pass. Keep export templates out of ordinary CI unless a separately approved release task requires them. Hosted CI does not replace real-device testing for touch input, GPU behaviour, memory, thermal stability or battery impact.\n\n## 16. Versioning and content updates

Use Git for source and documentation. Avoid committing generated import caches or large build outputs unless required. Establish Git LFS or another asset-storage policy only after checking storage limits and workflow support.

Future content packs may use PCK/ZIP or another validated packaging approach. Define manifest/version/dependency/integrity rules before promising downloadable updates.

## 17. External technical references

Use official documentation as the primary reference and check version-specific pages before implementation:
- Godot Android editor: https://docs.godotengine.org/en/stable/tutorials/editor/using_the_android_editor.html
- Godot system requirements: https://docs.godotengine.org/en/latest/about/system_requirements.html
- Godot renderer overview: https://docs.godotengine.org/en/latest/tutorials/rendering/renderers.html
- Godot project export: https://docs.godotengine.org/en/latest/tutorials/export/exporting_projects.html
- Godot Android build/export details: https://docs.godotengine.org/en/stable/tutorials/export/exporting_projects.html

If a referenced URL changes or is invalid, find the current official equivalent and update this list. Do not treat documentation as proof that the installed device workflow has passed.

## 18. Architecture decision process

Any material change to engine version, renderer, language, save format, global state ownership, asset packaging or mission data model requires a written decision containing:
- Current problem.
- Options considered.
- Trade-offs.
- Compatibility/migration impact.
- Validation plan.
- Approval status.
