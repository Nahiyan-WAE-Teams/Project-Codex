# PROJECT CODEX — AI Agent Instructions

> These instructions govern every AI coding agent working in this repository.

## 1. Project identity and authority

- Project: **PROJECT CODEX**.
- Genre: original, offline, single-player, 3D tactical first-person shooter.
- Engine: Godot 4.
- Primary language: GDScript.
- Primary target: Android.
- Development constraint: the project owner primarily works from an Android phone without a desktop PC.
- Launch campaign target: 20 authored missions, with future mission packs planned.
- The approximate 2 GB installed-size figure is a content-planning target, not a quota or a reason to add waste.
- The protagonist is the only field operative controlled by the player. Support personnel remain remote and communicate by radio or digital channels only.

The canonical product requirements live in `GOALS.md`, `GAME_DESIGN.md`, and `TECHNICAL_ARCHITECTURE.md`. The ordered roadmap lives in `PLANS.md`; the active task's detailed execution contract lives in its file under `plans/`.

If documents conflict, do not silently choose. Report the conflict and request a decision. Record approved changes in `progress/DECISIONS.md` (create it if absent).

## 2. Mandatory read-before-work procedure

Before planning or editing:
1. Read this file.
2. Read the relevant sections of `GOALS.md`, `PLANS.md`, and the applicable design/architecture documents.
3. Read the active phase plan in `plans/`.
4. Inspect the actual repository tree and relevant existing files.
5. Check the current branch and working-tree state when Git access is available.
6. Identify dependencies, affected systems, compatibility risks and acceptance tests.
7. Present a concise implementation plan and wait for explicit approval before making code changes when the task requires approval.

Never assume that conversation history is available or more authoritative than repository documentation.

## 3. Scope control

- Implement only the approved task and its necessary dependencies.
- Do not start the next phase automatically.
- Do not create unrelated features, refactor unrelated systems, rename public APIs or reorganize directories without approval.
- Do not overwrite user work or discard changes.
- Do not make destructive Git operations, force-push, reset, clean or delete files unless explicitly authorized.
- Prefer a focused branch and reviewable commits.
- If scope must change, explain why, list the impact and request approval.

## 4. Engineering standards

- Use Godot 4 and GDScript unless an approved decision changes the stack.
- Use typed GDScript where it improves clarity and static checking.
- Prefer small, cohesive scenes, scripts and resources over monolithic managers.
- Give each system a clear owner, API and lifecycle.
- Use signals/events for decoupled communication where appropriate.
- Keep gameplay rules separate from UI presentation.
- Use data-driven Resources/configuration for reusable mission, weapon, device and enemy definitions where appropriate.
- Avoid unnecessary autoload singletons. Every autoload must have a documented responsibility.
- Avoid hard-coded cross-scene node paths when an explicit reference, signal or stable interface is more robust.
- Handle missing references, invalid state, scene changes and resource cleanup deliberately.
- Do not add native plugins/GDExtensions without checking Android ABI support, licence, maintenance and build requirements.
- Do not introduce a dependency solely because it makes one small task easier.

## 5. Truthfulness and implementation status

Never describe a feature as complete because a script or scene exists.

Use these status meanings:
- **Planned:** documented, not implemented.
- **In progress:** implementation has started.
- **Implemented, unverified:** code exists but acceptance tests have not passed.
- **Verified:** specified tests were run and passed; state the environment and evidence.
- **Blocked:** progress depends on a documented issue or decision.

Never invent test results, profiler measurements, asset licences, Android compatibility, FPS, memory figures or successful exports. Clearly separate static inspection, editor validation, desktop testing and actual Android-device testing.

## 6. Required implementation loop

For each approved task:
1. Restate the goal and boundaries.
2. Inspect the relevant project files.
3. List intended file additions/changes.
4. Implement the smallest coherent change.
5. Run available formatting, parsing, import, headless/editor or automated checks.
6. Test the behaviour in the target scene/context where possible.
7. Inspect the diff for accidental changes.
8. Update relevant documentation, phase status and `progress/BUILD_LOG.md`.
9. Report changed files, commands/tests actually run, results, known limitations and remaining work.
10. Stop at the approved boundary.

If Godot or the target device is unavailable, do not claim runtime verification. Provide the exact manual test procedure instead.

## 7. Definition of done

A feature is done only when:
- Its documented acceptance criteria are met.
- It works in the intended gameplay context.
- It integrates with dependent systems.
- Expected failure/edge cases are handled.
- UI and feedback communicate its state.
- Relevant tests pass, with evidence recorded.
- Android-specific behaviour is tested on a device when required, or explicitly marked unverified.
- Documentation and status are accurate.

A phase is not complete while a required acceptance criterion is unverified or blocked.

## 8. Mobile performance and reliability

The initial target device class is an Android phone with 6 GB RAM. This is a test target, not a guarantee that every proposed effect or scene will run well.

- Profile on real target hardware early and repeatedly.
- Track frame time/FPS, memory, loading, thermal behaviour, crashes and scene-transition stability where measurable.
- Avoid unbounded particles, decals, audio voices, AI update loops and render-to-texture feeds.
- Use pooling only where profiling justifies it.
- Use visibility, distance and update-rate controls deliberately.
- Design scalable quality settings.
- Budget memory for the whole scene, not only individual assets.
- Prefer reliable frame pacing and stable gameplay over unsupported performance claims.

## 9. Asset and licensing rules

For every third-party asset, record:
- Name and author.
- Original source URL.
- Exact licence/version.
- Attribution requirements.
- Whether commercial use and modification are allowed.
- Modifications made.
- Repository path.

“Free download” does not mean unrestricted use. Do not commit assets with unclear provenance or incompatible terms. Prefer CC0 or clearly compatible licences after checking the actual asset's terms. Do not copy assets from commercial games.

### 9.1 Mandatory visual quality standard

All production assets must follow a realistic, grounded modern-military visual direction. This is global, not character-only: humans, weapons, attachments, vehicles, helicopters, buildings, interiors, terrain, vegetation, props, electronics, effects, UI and audio presentation must be visually coherent.

Reject Minecraft-like block models, Roblox-like proportions, cartoonish/toy-like presentation and deliberately simplistic low-poly art. Optimised realistic meshes are allowed only when the final rendered result remains credible. Do not accept an asset from a thumbnail alone; inspect the actual model and materials.

For animated characters, a static human mesh is not sufficient. Require a suitable skeleton, skin weights, deformation quality, animation compatibility and first/third-person requirements as applicable. For vehicles and weapons, inspect moving parts, pivots, rigging and animation support rather than assuming a GLB is interactive.

### 9.2 Approved licence policy

Prefer CC0-1.0. The asset pipeline may also accept CC BY 4.0, MIT, Apache-2.0, BSD-2-Clause and BSD-3-Clause only after verifying the exact asset's licence evidence and obligations. CC BY requires complete attribution. Reject non-commercial, personal-use-only, unknown/ambiguous, unapproved custom and share-alike licences unless separately approved after legal review.

For every asset, explicitly verify and record commercial use, redistribution, modification and attribution requirements. Verify dependencies individually. "Free" is not a licence. Do not assume catalogue-wide terms apply to every model. Keep restricted raw assets out of public GitHub.

### 9.3 Asset acceptance stages

Track each asset separately as discovered, licence-verified, downloaded, inspected, engine-imported, integrated, device-accepted and production-approved. Each transition requires evidence. Discovery is not acquisition; acquisition is not integration; import is not Android acceptance.

See ASSET_QUALITY_STANDARD.md and ASSET_PIPELINE.md for the full acceptance checklist.

## 10. Security and repository hygiene

- Never commit API keys, passwords, access tokens, signing keys, private URLs or personal data.
- Do not echo secrets in logs.
- Keep generated builds, caches and temporary exports out of Git unless explicitly required.
- Review `.gitignore` before adding generated files.
- Do not alter repository settings, secrets, collaborators or release configuration unless explicitly authorized.

## 11. Documentation maintenance

When a decision or implementation changes:
- Update the relevant design/architecture document.
- Update the phase plan and status if affected.
- Add a concise entry to `progress/BUILD_LOG.md` for completed work.
- Record material architectural decisions in `progress/DECISIONS.md`.
- Record reproducible defects in `progress/BUGS.md` if that file exists.
- Never rewrite historical build-log entries to make progress appear better.

## 12. Communication format

Every completion report must contain:
- **Status**
- **What changed**
- **Files changed**
- **Verification performed**
- **Results/evidence**
- **Known limitations**
- **Next approved action**

Be precise, candid and concise. Flag contradictions and risky assumptions early. Do not use enthusiasm as a substitute for evidence.
