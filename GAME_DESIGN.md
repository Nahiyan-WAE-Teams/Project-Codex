# PROJECT CODEX — Game Design Document

**Version:** 0.1 pre-production baseline  
**Genre:** 3D tactical first-person shooter  
**Mode:** Offline single-player  
**Target:** Android  
**Campaign target:** 20 missions

## 1. High concept

PROJECT CODEX is an original tactical military FPS in which one field operative infiltrates hostile facilities and operational zones to gather intelligence, sabotage systems, recover information and complete high-risk objectives.

The player is not a one-person army with omniscient information. Success depends on observation, preparation, positioning, equipment, tactical judgement and controlled use of force.

## 2. Design pillars

1. **Information is power:** reconnaissance, surveillance, intelligence and communication create tactical advantages.
2. **The player operates alone in the field:** remote specialists assist through radio and data channels, never as physical companions.
3. **Actions have consequences:** alarms, failed hacks, discovered bodies, gunfire and mission decisions can change the situation.
4. **Combat has weight:** weapons, impacts, movement, damage and sound should feel deliberate and readable.
5. **Multiple approaches:** missions should support stealth, direct action and mixed tactics when authored for them.
6. **Readable tactical technology:** the tablet and hacking interface must be visually distinctive but usable on a phone.
7. **Production discipline:** each mission and system must be authored, tested and integrated rather than represented by a placeholder.

## 3. Protagonist

### 3.1 Playable character selection

At the start of a new campaign, the player chooses one of two playable protagonist presentations: **male or female**. Both are canonical field operatives within the same campaign framework.

Selection requirements:
- Both options use realistic, adult human character models consistent with the global asset quality standard. No stylised, toy-like or visibly mismatched models.
- Both options receive equal gameplay capabilities: movement speed, acceleration, stamina, health, damage, weapon handling, hitbox/hurtbox dimensions for gameplay purposes, interaction reach and equipment capacity.
- Both options play the same 20-mission campaign, with the same objectives, mission routes, difficulty, unlocks and progression rules.
- The selection is stored in the campaign save and remains consistent through mission transitions, checkpoints and reloads.
- The player can preview both characters before confirming a new campaign. The initial implementation locks the choice for that campaign; changing it later requires a deliberate new-campaign/restart flow, not an accidental mid-mission model swap.
- Character-specific voice/dialogue presentation may differ where authored, but neither character receives less content, weaker information or a gameplay advantage.
- All tactical clothing, armour, weapons and equipment must fit and deform correctly on both body variants. Equipment must not float, clip badly or change protection values based on character selection.

First-person presentation:
- The selected protagonist's first-person arms/hands and weapon viewmodel must match the chosen character and equipment.
- The full-body world model must be available for shadows, reflections, third-person/cinematic shots, vehicles and other contexts where the body is visible.
- First-person viewmodels and full-body models must share compatible animation/state contracts so weapon actions remain synchronised.
- If a mission uses a cinematic camera, it must show the selected protagonist rather than a fixed gender-specific character.

Character selection is a visual/narrative identity choice, not a class or stat system. Do not introduce gender-based gameplay bonuses or penalties.

## 3.2 Protagonist identity

The protagonist is the only playable field operative. Name, biography, appearance, voice and detailed narrative history remain to be developed in the campaign-writing phase.

Gameplay identity:
- Trained in infiltration, observation and weapons handling.
- Carries a physical advanced tactical tablet.
- Receives remote intelligence and mission direction.
- Uses field equipment and mission-specific tools.
- Can be injured, detected, cut off from communications and forced to adapt.

The protagonist does not have a companion squad. No support character follows, fights beside or physically joins the protagonist in missions.

## 4. Core gameplay loop

1. Receive mission briefing and available intelligence.
2. Review objectives, equipment and known map information.
3. Enter the mission environment.
4. Observe patrols, terrain, access points and surveillance.
5. Use the tablet, radio, equipment and environment to improve the plan.
6. Infiltrate, investigate, hack, sabotage, recover or engage according to objectives.
7. React to dynamic security and enemy behaviour.
8. Complete primary objectives and optional objectives where possible.
9. Reach extraction or another authored mission completion condition.
10. Receive debriefing, progression and unlocks.

## 5. Player controls and interaction

The Android control scheme must support:
- Movement joystick.
- Camera/look input.
- Fire, aim, reload and weapon switch.
- Crouch and sprint.
- Contextual interaction.
- Tablet access.
- Contextual equipment use.

Controls must be configurable for sensitivity, button placement and size where practical. Avoid placing critical controls under device system gestures. Tablet use should temporarily limit combat actions and expose the player to tactical risk, unless a mission-specific safe interaction is authored.

## 6. Combat design

Weapon families, exact weapon list and balance are TBD during the combat phase. Avoid using real-world brand/model assets without checking intellectual property and asset licences.

Required combat feedback:
- Distinct weapon handling and firing behaviour.
- Recoil and reload states.
- Muzzle flash and appropriate sound.
- Hit confirmation and damage response.
- Surface-specific impact audio/effects.
- Limited, managed decals and debris.
- Selected object damage, such as breakable glass or mission equipment.

Ballistics implementation should be selected per weapon and performance requirement. Hitscan is acceptable for appropriate weapons; projectile simulation is appropriate when travel time or trajectory matters. Do not use one implementation merely for visual novelty.

## 7. Enemy behaviour and awareness

Enemy AI uses clear states such as:
- Idle/guard.
- Patrol.
- Suspicious observation.
- Investigate.
- Search.
- Combat.
- Reposition/retreat.
- Return to duty where appropriate.

Enemy awareness is based on authored perception rules and actual world information. The game should communicate suspicion and alert escalation through animation, sound, radio and UI feedback.

Avoid omniscient AI that knows the player's exact location without a valid detection or communication path.

## 8. Tactical tablet

The tablet is a diegetic, physical piece of protagonist equipment and a signature gameplay feature.

Primary pages:
- Tactical map.
- Contact intelligence.
- Facility/base information.
- Objectives and extraction.
- Reconnaissance and CCTV feeds.
- Remote team status.
- Communications/messages.
- Intelligence archive.
- Equipment status.

Contact classifications:
- **Confirmed:** currently observed by a valid friendly or player-controlled source.
- **Tracked:** a recent contact with a source and timestamp.
- **Last known:** position of a contact no longer currently observed.
- **Suspected:** uncertain report or inference.
- **Unknown activity:** unclassified signal/event requiring investigation.

Each contact stores source, confidence, timestamp, position and status. The UI must distinguish live observation from stale information. Enemy markers are not globally visible by default.

Tablet data sources can include:
- Player observation.
- Friendly reconnaissance.
- Mission briefing intelligence.
- Connected CCTV.
- Discovered sensors or terminals.
- Fictional intercepted communications.
- Mission-specific equipment.

## 9. Remote support and communications

All support characters are remote. Their locations may be shown in briefings or narrative scenes, but they do not enter the mission world as companion actors.

Initial roles:
- **Intelligence Officer:** interprets recovered information, identifies installations and supplies analysis.
- **Mission Controller:** briefs objectives, tracks progress and coordinates extraction.
- **Reconnaissance Specialist:** reports aerial/remote observation and contact updates.
- **Communications Specialist:** monitors signal quality, channel availability and fictional electronic interference.

Communication presentation is adaptive:
- Cinematic, character-driven dialogue during story events.
- Concise tactical calls during active gameplay.
- Secure text/data updates on the tablet.
- Emergency transmissions for critical events.

Dialogue triggers must be event-driven and prioritised. Important warnings must not be buried under optional chatter. Communications may be degraded or lost by mission design; the player retains last-known data and must adapt.

## 10. Hacking and surveillance

Visual direction: **hybrid military-cyber**.

Visual language:
- Dark charcoal/matte military panels.
- Restrained tactical green for normal status.
- Cyan for data/network activity.
- Amber for caution.
- Red for detected intrusion or critical alert.
- Readable typography and touch-sized controls.
- Animated network links, scanning and camera transitions, used sparingly.

Interaction families:
- Network reconnaissance.
- Fictional authentication/logic puzzles.
- CCTV access and control.
- Electronic doors/locks.
- Selected alarms and power circuits.
- Intelligence archives.
- Fictional communications intelligence.

Security response can include logging, investigation, access restriction, alarm, lockdown and reinforcement. Exact response depends on facility design and mission state.

Hacking outcomes must modify actual mission-world state. UI-only success is unacceptable.

## 11. Mission structure

Each mission design record must specify:
- Mission ID and title.
- Operation/campaign position.
- Location and time/weather.
- Narrative briefing.
- Player insertion and extraction.
- Primary objectives.
- Optional objectives.
- Enemy roles and patrol logic.
- Surveillance and intelligence sources.
- Hacking opportunities.
- Available equipment.
- Dynamic events and escalation.
- Failure and recovery rules.
- Completion/debriefing.
- Required assets and performance risks.

## 12. Campaign framework

Provisional operations:
- Operation Blackout (1–5): infiltration and intelligence.
- Operation Iron Veil (6–10): enemy installations and infrastructure.
- Operation Silent Thunder (11–15): deep-cover operations.
- Operation Final Horizon (16–20): strategic high-risk operations.

These are structural placeholders until the narrative and mission briefs are authored. Each mission must have a distinct gameplay identity.

## 13. Environments and world simulation

Potential environment categories:
- Military installations.
- Industrial facilities.
- Forest/jungle outposts.
- Desert installations.
- Urban zones.
- Snow/cold-weather sites.
- Underground facilities.
- Coastal sites.

Weather, time of day, lighting, audio and destructibility are selected per mission. Do not implement global simulation features unless they improve gameplay and fit the performance budget.

## 14. Vehicles

Ground vehicles may support driving, transport, mission access and scripted interactions. Helicopters may support insertion, extraction, surveillance or enemy support sequences. Full unrestricted flight simulation is not assumed; scope must be defined by mission requirements and device performance.

## 15. Progression and replay

Define campaign progression, mission unlocks, difficulty, equipment availability, collectibles/intelligence and replay rules during the mission framework phase. Save data must be versioned and resilient to interrupted saves.

## 16. UI and accessibility

- Touchscreen-first layout.
- Readable text at phone scale.
- Adjustable sensitivity and control layout where practical.
- Clear audio/visual indicators for critical state changes.
- Avoid colour-only communication; pair colours with labels/icons/shapes.
- Provide scalable HUD density where practical.

## 17. Open design questions

Do not silently invent final answers for:
- Protagonist identity and narrative arc.
- Enemy factions and story setting.
- Final weapon roster.
- Exact mission titles and detailed objectives.
- Art style fidelity and asset budget.
- Difficulty model.
- Voice cast/language and localisation scope.
- Monetisation/distribution model.
- Final performance target FPS and graphics presets.

Resolve these through explicit design decisions and record them in `progress/DECISIONS.md`.
