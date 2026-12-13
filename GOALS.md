# PROJECT CODEX — Product Goals and Acceptance Targets

**Document status:** Initial product baseline  
**Implementation status:** Requirements only; not evidence of completed features.

## 1. Product goal

Deliver an original 3D tactical FPS for Android, playable offline as a single-player campaign. The game should combine deliberate first-person combat, stealth, reconnaissance, intelligent opposition, a tactical tablet, remote radio support, interactive hacking and authored mission environments.

## 2. Player experience goals

The player should feel like a capable but vulnerable field operative who must gather information, choose routes, manage risk and adapt when plans fail.

The game should reward:
- Reconnaissance before engagement.
- Understanding patrols and facility layouts.
- Using the environment and available tools.
- Choosing stealth, direct combat or mixed approaches.
- Managing ammunition, health and mission equipment.
- Making meaningful use of intelligence from the tablet and remote support.
- Recovering from unexpected events rather than relying on a single scripted solution.

## 3. Core product requirements

### 3.1 Player identity and combat
- New campaign character selection: male or female realistic playable protagonist.
- Both character choices have identical gameplay statistics, hitbox/hurtbox rules, equipment capacity and campaign access.
- Selected character identity persists through saves, checkpoints, mission transitions and cinematics.
- Character-specific full-body and first-person arms/hands assets are correctly matched.
- Same 20 missions, objectives, progression and rewards for both choices.
- 
- Responsive first-person movement and camera.
- Touchscreen-first control layout, configurable for device ergonomics.
- Weapon switching, firing, reload, recoil and weapon feedback.
- Consistent hit detection and damage rules.
- Material-specific impact effects/audio for supported materials.
- Body-region hit responses where appropriate.
- Interaction system for doors, terminals, equipment, vehicles and mission objects.

### 3.2 Enemy AI
- Patrol, observation, detection, investigation, search, combat and repositioning behaviours.
- Enemy communication and coordinated alert responses where designed.
- Detection influenced by relevant gameplay variables such as distance, line of sight, player movement and environmental conditions.
- Clear feedback to the player when detection or alert states change.
- AI must remain performant with mission-scale enemy counts.

### 3.3 Tactical tablet
The protagonist carries an advanced physical military tablet. It provides:
- Tactical map and discovered facility information.
- Mission objectives and extraction information.
- Confirmed contacts, suspected contacts and last-known positions.
- CCTV/reconnaissance feeds when a valid source is available.
- Remote team status and incoming intelligence.
- Collected documents, intercepted fictional communications and mission clues.
- Equipment status and selected tactical functions.

The tablet must not reveal enemies without a legitimate information source. Every contact should track source, confidence/classification, timestamp and last-known position. Stale information must visibly age or become uncertain.

### 3.4 Remote support
Support personnel are remote-only characters. They never spawn as companions, squadmates or follower NPCs in the field.

Initial roles:
- Intelligence Officer.
- Mission Controller.
- Reconnaissance Specialist.
- Communications Specialist.

Communication methods:
- Radio voice transmissions.
- Secure tactical channels.
- Tablet messages/data updates.
- Mission briefings and debriefings.

Dialogue should react to mission state, player actions, discoveries, injuries, alarm state, communications availability and extraction. Avoid repetitive chatter; prioritize critical information.

### 3.5 Hacking and surveillance
Use the approved hybrid military-cyber visual direction: restrained military interface surfaces combined with advanced network visualisation, camera feeds, scanning effects and readable status indicators.

Required interactions may include:
- Network discovery and device identification.
- Fictional authentication and logic puzzles.
- CCTV feed access/control.
- Compatible electronic doors and locks.
- Selected alarms and power circuits.
- Intelligence archives and fictional communications.
- Security escalation and countermeasures.

A successful action must update the mission's actual world state. A disabled camera must stop its detection function; a changed door state must affect the real door.

### 3.6 World and mission content
- Distinct authored environments and interiors.
- Weather and day/night where mission design benefits from them.
- Lighting, ambient and spatial audio.
- Selected interactive/destructible world objects.
- Ground vehicles and helicopter-related mission sequences where feasible.
- Mission objectives, optional objectives, checkpoints, extraction, failure and replay.
- Reliable offline save and campaign progression.

## 4. Campaign goals

- Target 20 authored launch missions.
- Four provisional five-mission operations.
- Meaningful mission-to-mission progression.
- Distinct objectives, environments, enemy arrangements and tactical choices.
- Optional objectives and intelligence rewards where appropriate.
- No filler missions created solely to reach the mission count.
- Future mission updates should be designed as modular content additions.

## 5. Quality goals

### Functional quality
- No fake or decorative-only gameplay systems presented as functional.
- Mission objectives and interactions must have reliable state transitions.
- Save/load must preserve the intended campaign and mission state.
- Failures, interruptions and scene changes must not leave systems in invalid states.

### Visual/audio quality
- Consistent art direction.
- Readable UI on phone-sized displays.
- Clear weapon, movement, impact and environmental feedback.
- Distinctive audio for critical events and communications.
- Visual effects must be scalable and performance-budgeted.

### Technical quality
- Modular, maintainable GDScript and scene architecture.
- Reusable data-driven definitions where useful.
- Controlled memory, draw calls, particles, decals and active AI updates.
- Repeatable GitHub Actions CI for repository validation, Godot headless import/parser checks and automated gameplay tests.\n- Android packaging deferred until the complete game is ready for final release; no development APK/AAB builds.
- No untracked third-party asset licensing.

## 6. Target device and performance goals

Initial reference device: Android phone with 6 GB RAM, Qualcomm Snapdragon 662-class platform (verify exact device and GPU characteristics during Phase 00). The target device is a development baseline, not a guarantee that every feature will run at a desired frame rate.

Phase 00 must define measurable performance targets after establishing a representative test scene. Track:
- Frame time and sustained FPS.
- Peak and steady-state memory.
- Loading and scene-transition time.
- Thermal behaviour during extended play.
- Crash/recovery behaviour.
- Battery impact where measurable.

Set graphics presets only after profiling. Avoid publishing performance claims without test evidence.

## 7. Scope boundaries

Not currently in scope:
- Multiplayer or online PvP.
- Mandatory online authentication.
- Live-service backend.
- Real-world hacking instructions or real network intrusion functionality.
- AI squad companions physically following the protagonist.
- A J2ME/JAR build.
- A custom engine replacing Godot.
- C# unless a future approved technical decision changes the language.
- Unlicensed assets copied from commercial games.

## 8. Completion definition

The product is ready for release only when:
1. All 20 launch missions are playable from campaign start through ending.
2. Core gameplay systems work and integrate.
3. Critical bugs and progression blockers are resolved.
4. Saves, loading and mission transitions pass verification.
5. The complete release candidate is packaged as an Android build, then installs and launches on supported target devices. No APK/AAB is produced during development.
6. Performance and memory targets are measured and documented.
7. Assets have verified licences and required attribution.
8. Release packaging, versioning and recovery procedures are documented.

A planned feature is not a completed feature. Evidence is required.
