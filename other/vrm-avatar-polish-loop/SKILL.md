---
name: vrm-avatar-polish-loop
description: Repair, tune, validate, and hand off VRM, MMD/Ammo, or Blender-authored avatar visual and secondary-motion problems through immutable originals, verified backups, isolated candidates, engine-specific topology audits, bounded comparison, fail-closed evidence, independent visual/claim review, and explicit promotion gates. Use for long-running or multi-issue 3D avatar work involving hair, bangs, twin tails, skirts/cloth, hand-body collisions, bust physics, mouth/viseme motion, mesh clipping, stiff or jelly motion, runtime-versus-Blender decisions, candidate loops, or final evidence/checkpoint/handoff closure.
---

# VRM Avatar Polish Loop

## Objective

Produce visible, stable avatar improvements without overwriting the accepted model or confusing automated evidence with human acceptance. Keep every experiment reversible and every claim tied to one exact source/capture epoch.

## Automatic user-friendly entry

1. Before proposing a fix or editing, invoke `review-loop` in `companion-preflight` mode when installed.
2. Keep that pass read-only. Orient across the whole relevant model: source formats, licence/privacy, dependencies, meshes, materials, armatures, bones, weights, morphs/shape keys, expressions, physics, colliders, toggles, accessories/props, runtime integration, and existing evidence.
3. Do not ask implementation questions until orientation is complete. First distinguish a from-zero build from an existing-artifact workflow. For an explicit from-zero build, replace file inventory with a zero-artifact requirements/environment preflight and then continue to consequential clarification. Only when an existing artifact is intended but no artifact or location was supplied, ask one blocking locator/input question.
4. Then use `clarify-then-build` when installed. Ask only choices that materially change scope, privacy/publication, accepted appearance/behavior, source authority, production target, promotion, or irreversible work. Decide reversible implementation details autonomously and record assumptions.
5. Build only an isolated candidate after the direction is clear.
6. After candidate verification, invoke `review-loop` in `final-gate` mode before any completion or promotion claim.
7. When this skill invokes `review-loop`, pass an owner context naming this skill as host and preserving the already locked artifact-mutation, runtime, and promotion-execution owners; name `review-loop` only as review owner. The reviewer must not invoke this skill recursively and must return its gate result to the host. It does not acquire the caller's other roles.
8. When an active `review-loop` invokes this skill, inherit its mode, frozen scope/epoch, and owner context; skip Steps 1, 4, and 6; never ask the user directly; and return domain findings plus consequential questions to the recorded reviewer/clarification owner. Remain read-only unless an explicit accepted handoff transfers artifact-mutation or runtime ownership for an exact scope and epoch. Promotion execution is never transferred implicitly. One role has at most one owner, and the reviewer remains the final-gate owner after any build handoff. Never create reciprocal `review-loop` recursion.

Fallbacks:

- Without `review-loop`, perform one complete read-only inventory, evidence triage, and coverage pass before clarification; after building, perform two role-separated frozen-epoch passes but label them self-review rather than independent review.
- Without `review-loop`, a fallback may produce and review a local release bundle only. Mark every push, pull request, release, visibility change, deployment, Pages action, or package publication `BLOCKED` until `review-loop` or an explicitly equivalent outbound-history, metadata, destination, and host-automation side-effect gate completes. Missing reviewer tooling never downgrades the privacy gate.
- Without `clarify-then-build`, restate the outcome, split unknowns into consequential versus reversible, ask at most three consequential questions, and use safe defaults for the rest.
- Without Blender or the active engine, perform format-level inventory and mark visual, rig, pose, physics, or runtime acceptance unresolved rather than passing it.

## Load references selectively

- Read `references/evidence-contracts.md` before designing backups, candidates, live runners, receipts, promotion, or terminal closure.
- Read `references/field-guide.md` when diagnosing hair, skirt, bust, mouth, clipping, long search loops, GPU coordination, or recurring failure modes.

Project-specific case studies may exist in a private local edition. Do not load them by default, treat them only as historical evidence, and exclude them completely from public packages. Never publish or recursively stage the local skill directory. Build a clean release from three scoped manifests and fail closed on every additional file within each scope: (1) `skills/vrm-avatar-polish-loop/` permits only `SKILL.md`, `agents/openai.yaml`, `references/evidence-contracts.md`, and `references/field-guide.md`; (2) `skills/review-loop/` permits only `SKILL.md`, `agents/openai.yaml`, and `references/evidence-and-state.md`; (3) repo metadata permits only the already-reviewed `README.md`, `LICENSE`, `docs/skills/vrm-avatar-polish-loop.md`, and `docs/skills/review-loop.md`. Existing unrelated repository files remain untouched and are not part of this release manifest.

These manifests authorize only the contents of a local release bundle. They do not authorize Git reachability, remote metadata, publication, or host-side automation. External release still requires the complete privacy/publication and host-automation side-effect gate.

## Non-negotiable rules

1. Preserve original and production assets. Default to additive/create-new-only work.
2. Treat persistent/file mutation and ephemeral runtime mutation as orthogonal layers. For each applicable layer, lock exactly one result before work starts. The file layer is either `N/A + reason` for no persistent mutation, or a verified backup plus an isolated additive/copy-on-write candidate, unchanged originals, and clean reopen or equivalent format validation. The runtime layer is either `N/A + reason` for no runtime mutation, (A) owned-state snapshot plus reverse rollback and restored-state proof, or (B) process-isolated disposal with frozen inputs, zero shared mutable state, full teardown, unchanged production, and clean-process reopen. A workflow that creates or edits a file-backed candidate and then opens, evaluates, or mutates it in a runtime must satisfy both layers. Evidence for one layer never waives the other. Do not mutate if an applicable layer lacks its contract.
3. Freeze a byte-identified control before constructing candidates.
4. Keep hair, skirt, collision, bust, mouth, outfit/prop toggles, and integrated behavior in separate lanes until each has attributed evidence.
5. Do not relax a locked gate after seeing a failure.
6. Do not repin or rewrite a historical runner/receipt to match later sources. Create a new additive epoch.
7. Do not infer cloth contact from a hand path, rendered mouth output from command intent, or mesh clearance from a single image.
8. Do not promote from tests, telemetry, agents, or frame review alone. Require explicit user approval for the exact candidate.
9. Never call the whole model fixed or perfect while a material visible requirement remains rejected or unresolved.
10. Keep a fixed visible top-level progress count; nest newly discovered work instead of moving progress backward.

## Route complementary skills

Use only relevant skills that are installed. If a named skill is unavailable, follow the same evidence-first principle directly and record the fallback:

- Use `review-loop` for automatic read-only orientation and post-candidate convergence/final-gate review.
- Use `clarify-then-build` after orientation so the user answers only consequential choices.
- Use `vrm-springbone-physics` for runtime SpringBone centers, local axes, collider groups, teleport/reset, and three-vrm behavior.
- Use `blender-motion-state-inspection` before editing Blender rigs, poses, or animation state.
- Use `rigging` when evidence shows a bone/constraint/weight topology defect.
- Use `cloth-sim` when the target is authored cloth simulation or a baked garment shape rather than SpringBone-style runtime cloth.
- Use `hair-groom` only for authored strand/curve/particle grooming, not as a substitute for auditing an existing VRM hair rig.
- Use `ammo-mmd-physics-hacks` for Ammo.js/MMD-specific instability.
- Use `verification-before-completion` before any completion claim.

Treat companion-skill numeric presets, bone-name heuristics, global collider edits, and prevalence claims as hypotheses. Exact topology and ownership from the current asset override generic advice.

Do not open Blender merely because a runtime candidate looks imperfect. First establish whether the failure is parameter/routing, rest-pose/topology, mesh intersection, or art-direction related.

## Fixed twelve-stage workflow

Keep these stages visible and never renumber them during the project.

### Stage 1 — reconstruct scope and acceptance

Read every available handoff, amendment, original asset note, and durable checkpoint. If none exists, reconstruct scope from the assets and user report and mark missing authority explicitly. Build one issue matrix containing:

- visible complaint;
- representative pose/motion/view;
- likely owner mesh/bone/joint/collider/expression;
- safety constraints and protected prior fixes;
- required evidence;
- acceptance authority.

Ask only questions that change direction or promotion. Infer reversible implementation details from the asset and handoff.

### Stage 2 — lock authority and identity

Identify and hash every authority that exists or is required for this project:

- original source package;
- production model;
- frozen control;
- runtime and renderer sources;
- current checkpoint/handoff.

Use `N/A + reason` for genuinely absent layers such as a production runtime in a Blender-only project. Stop if a claimed production/control pair exists but is not the expected bytes. Record deliberate non-actions and protected processes/apps.

For an unopened Blender or other multi-file package, lock traversal limits **before any directory walk, metadata inventory, hash, or copy**: maximum entries, depth, total bytes, per-file bytes, elapsed time, memory, I/O, free-space reserve, and output/temp bytes. Enumerate and hash as a bounded stream, never follow links during the initial inventory, and stop immediately with `BLOCKED` on any limit or link cycle. Within those limits, Stage 2 records only the source package/root inventory and byte/hash manifest. Do not open an untrusted `.blend` merely to complete authority discovery. Materialize the frozen source package and already declared sibling dependencies as ordinary new files in a new immutable ingress epoch and verify source/ingress byte and hash equality. Canonicalize every source and destination, require every destination to remain inside ingress, reject or separately approve symlinks/junctions/reparse points, and prove no destination shares hardlink/file identity with source, production, user-home, or another project root. The full dependency-closure manifest (linked libraries, external textures, fonts, caches, packed status, resolved path, byte count, and SHA-256) must then be produced from that ingress epoch inside the isolated Stage 3 Phase A environment and frozen before Phase B. Reject missing, changed, or undeclared dependencies unless explicitly accepted into a new ingress epoch and re-audited.

### Stage 3 — create reversible backups

Before edits, back up only the files in scope plus required authorities. Verify every copy. Record rollback instructions and never overwrite a prior checkpoint.

Treat third-party `.blend` files as untrusted and use two phases. Before each phase, lock RAM, CPU, GPU/VRAM, wall-time, child-process, file-count, read-byte, temp-byte, output-byte, and free-space-reserve limits; exceeding any limit triggers teardown/cleanup and `BLOCKED`. Phase A must be headless, no-render, and no-GPU by default, with verification that no target GPU compute process or VRAM allocation appeared. Phase A opens exactly one frozen ingress epoch selected as `immutable` or `derived` in an OS/filesystem-isolated disposable environment with network denied and embedded Python auto-run disabled (for example Blender `--disable-autoexec`); `none` is `BLOCKED` for this untrusted-file branch. Lock two separate read allowlists: (1) pinned Blender/tool/runtime roots required to launch, including exact shared-library, Python, OCIO, font, and necessary system-resource roots; and (2) that exact read-only ingress model/dependency root. For `derived`, only the derived model/dependency root is readable; its nested original identity is provenance metadata, not a second readable or authority branch. Allow writes only to explicit disposable profile, temp, and output roots. Deny user-home, unrelated project roots, original source/production roots, and network access. If Blender requests an undeclared dependency, deny and record it. After independent verification, either map the original absolute path to an immutable ingress copy through a locked sandbox namespace/path-virtualization rule, or create a new versioned **derived-ingress epoch**. The derived epoch must record the exact source-to-derived path mapping, all hashes, the semantic difference, and a lower claim ceiling; after freezing, it becomes the sole model/dependency read root for a fresh Phase A run. If neither route is possible, mark it `BLOCKED` after one attempt; do not loop through identical re-epochs or grant temporary original-root access. Phase A performs the full dependency closure plus a static census of text blocks, handlers, drivers, Freestyle scripts, custom properties, and links, and forbids render, manual text execution, or functional verdicts while executable logic is disabled. If that isolation is unavailable, mark Phase A `BLOCKED` rather than opening the file normally. Phase B inherits or tightens every Phase A boundary, quota, and both read allowlists; ingress stays read-only and writes remain limited to the disposable profile/temp/output roots. Keep global auto-exec disabled and move only exact-hash reviewed/allowlisted code into a clean disposable sandbox for explicit execution. Alternatively, every executable surface reachable by the Phase B action must be enumerated, reviewed, hash-allowlisted, and isolated first. Any new capability, dependency root, import, executable path, or writable location must be reviewed and allowlisted before use; otherwise Phase B is `BLOCKED`. If either phase genuinely needs GPU, apply Stage 10 GPU ownership, VRAM headroom, quota, process attribution, and cleanup contracts before launch. A toggle that depends on disabled code is `unsupported in Phase A`, not broken.

**Untrusted-authoring capability boundary (Phase A and Phase B):** run under a disposable least-privilege identity and fresh profile with no host account, credential/key store, browser/session, cloud-agent, or user-home attachment. Pass an allowlisted environment and ordered argument vector containing no secrets; use a fixed clean working directory; close all nonessential inherited handles and file descriptors. Deny host clipboard, desktop/window-station or accessibility control, credential stores, registry/config hives outside the disposable profile, host IPC namespaces (named pipes, local sockets, shared memory, COM/RPC/D-Bus equivalents), loopback as well as external network, raw disks, removable media, camera, microphone, and every unnecessary device. Phase A child-process allowance defaults to zero. Any required descendant in either phase must be separately hash/argument/capability allowlisted and contained in one OS job/process namespace with process-count limits, no breakaway, kill-on-close, and full descendant telemetry/teardown. Mount or expose only the already declared tool roots, immutable/derived ingress, disposable profile/temp, and create-new output roots.

Verify enforcement with synthetic canaries and harmless denied probes for every claimed boundary; never probe with real credentials or private data. Record sandbox/policy identity, effective principal, mounts, environment-key allowlist, argument vector, inherited-handle policy, child tree, listener/network state, denied-probe results, output census, and teardown. Observation without mechanical denial is not isolation. If the platform cannot enforce the required capability boundary, mark untrusted Blender opening `BLOCKED`; do not lower the gate after inspection. This is bounded containment, not a claim that Blender or the sandbox is exploit-proof.

### Stage 4 — audit topology and contracts

First lock an engine/capability matrix. Use `N/A + reason` only for an out-of-scope branch. For an active runtime branch, choose exactly one valid isolation mode: (A) transactional snapshot plus reverse rollback and restored-state proof, or (B) process-isolated disposal with frozen inputs, zero shared mutable state, full teardown, unchanged production hashes, and clean-process reopen verification. If neither mode is available, mark the branch `BLOCKED`:

| Branch | Required topology | Reset/candidate model |
|---|---|---|
| VRM SpringBone | joints, centers, gravity, colliders/groups, manager/update order, expressions | selected mode A rollback, or mode B process teardown + unchanged production + clean reopen |
| MMD/Ammo | rigid-body modes, joints/constraints, collision groups/masks, solver/world reset, PMX morph/material ownership | selected mode A Ammo/world rollback, or mode B process teardown + unchanged production + clean reopen |
| Blender-authored/static | armatures, constraints, modifiers, vertex groups, shape keys, cloth caches, file version | copy-on-write `.blend` candidate; never rely on in-memory rollback alone |

**Composite-work rule:** the rows select the mechanism for each layer, not one mechanism for the whole project. If a file-backed Blender/PMX/VRM candidate is created and a runtime subsequently loads or mutates that candidate, require the file-layer COW/backup/reopen proof **and** exactly one runtime isolation result. Neither receipt substitutes for the other.

Inventory:

- meshes, materials, morphs, expressions, bones, constraints, and weights;
- SpringBone joint/chain count and manager order;
- collider shape, dimensions, ownership, and group routing;
- rest pose, local axes, centers, gravity spaces, and update order;
- mouth/viseme binding census;
- outfit, accessory, prop, toy, and toggle dependency graph, including materials, morphs, bones/constraints, custom properties, drivers, collection/object visibility, viewport/render flags, modifiers/Geometry Nodes, actions/NLA, library overrides, collisions, and default/reset state;
- runtime modes, watchers, and capture interfaces.

Do not add a spring bone to every visible hair strand unless this audit proves the existing topology cannot represent the desired motion.

### Stage 5 — isolate ownership

Map each complaint to exact owners. Protect previously accepted local fixes. Prefer exact chain/joint/collider lists over name heuristics, especially with Chinese/Japanese bone names.

Separate:

- local fringe/headset hair from long hair;
- skirt damping from limb collision and central body depth;
- bust dynamics from garment clipping;
- mouth command/current state from rendered morph output.
- visible toggle state from hidden-but-still-driving, colliding, or constrained state.

### Stage 6 — design telemetry and negative controls

Measure the actual output surface:

- joint endpoints, local/world rotations, cumulative turn, tortuosity, settle, symmetry, and reset;
- skirt displacement, curvature, contact response, release, and remote-panel motion;
- bust width/height/phase/clipping;
- mouth bound per-primitive morph influence and lifecycle epoch;
- toggle default/reset state, dependency ordering, illegal combinations, and pairwise or exhaustive state transitions. Pairwise evidence supports pairwise interactions only; do not claim higher-order combination safety without exhaustive coverage, an appropriate covering array, or dependency proof;
- posed mesh triangles or distances when a real intersection claim needs them.

For every PASS gate, add a negative control that proves the gate can fail.

### Stage 7 — build the smallest candidate

Use the smallest engine-appropriate candidate with exact ownership and validation before mutation. For runtime state, use the locked isolation mode: transactional rollback with restored-state proof, or disposable fresh-process teardown with no shared mutable state, unchanged production hashes, and clean-process reopen of the frozen control. For Blender/PMX file edits, use a verified copy-on-write candidate with its frozen dependencies and reopen it in a clean process rooted at the candidate; do not treat in-memory undo as rollback proof. Preserve or intentionally remap relative dependency layout, then run a negative control with network disabled and the original root mechanically inaccessible or ACL-denied. Read-only access qualifies only when filesystem tracing proves zero original-root reads. Any unexpected out-of-root read/write or fallback fails the candidate. Reject broad colliders, global joint edits, or per-strand re-rigs unless narrow mechanisms are falsified.

### Stage 8 — verify offline

Use test-first implementation. Run the applicable parser, ownership, transaction or reopen, schedule, schema, source-pin, output-root, engine-reset, and failure-cleanup tests. For untrusted authoring, also test the capability-policy schema, synthetic denied-capability controls, zero/default or exact child-process allowlist, no-breakaway process-tree cleanup, and launcher/failure cleanup. Treat offline green as authorization for one bounded live or matched-render comparison, not acceptance.

### Stage 9 — bound search and stop drift

Define before search:

- maximum trials and time;
- immutable thresholds;
- feasible-region criteria;
- negative-control gates;
- stop conditions;
- what materially new mechanism would justify reopening.

When gains diminish or the remaining complaint lies outside the tuned mechanism, stop the loop and preserve negative evidence.

### Stage 10 — run bounded live or rendered A/B

When a live runtime/GPU exists, before launch:

1. obtain exclusive GPU/runtime ownership;
2. verify exact conflicting processes/listeners are absent;
3. reserve transient VRAM headroom;
4. use the same base model identity and keep motion, pose, view, lighting, timing, and warmup identical; the declared candidate delta is the only intended difference;
5. create a new output root;
6. record exact runner/source hashes, ordered process arguments, and exactly one ingress discriminator: `none` with `N/A + reason` when no ingress-derived artifact underlies the claim, `immutable` with the immutable identity, or `derived` with the complete derived mapping; include any lowered claim ceiling;
7. clean up on success or failure;
8. verify process/listener/GPU release and production/control hashes afterward.

For CPU-only, Blender-only, static, or offline-rendered work, substitute a deterministic matched render/pose comparison and record live-runtime fields as `N/A + reason`.

Never kill unrelated processes by broad substring. Preserve unrelated user apps and work unless explicitly in scope.

### Stage 11 — adjudicate each issue

Keep claim levels separate:

1. static/code;
2. offline tests;
3. live telemetry;
4. geometric evidence;
5. static-frame visual review;
6. motion visual review;
7. user acceptance;
8. promotion.

For each issue choose one honest verdict:

- accepted improvement;
- keep candidate-only;
- non-regressing but insufficient;
- rejected;
- unresolved/unsupported.

Test an integrated candidate only after standalone attribution. Record interference or exact equality.

### Stage 12 — terminal review and handoff

1. Rerun relevant regressions at exact final hashes.
2. Keep real known failures visible and adjudicate their scope.
3. Lock review authority. When an independent reviewer is available, obtain code/provenance/claim review from one who did not author the candidate and only sees the frozen evidence epoch; do not mislabel it visual review. When unavailable, record `independent review unsupported`, perform role-separated self-review, lower the claim ceiling, and allow candidate-only closure. Mark the gate `BLOCKED` only when the user or promotion contract explicitly requires independence.
4. Record actual visual-review authorities separately.
5. Write a detailed handoff with every stage, decision transition, error, rejected direction, and restart rule.
6. Write an evidence inventory.
7. Hash final documents and create a checkpoint.
8. If the project has a canonical ledger, append it only through its locked interface; otherwise record `N/A + reason`.
9. Create a detached terminal seal when hashes/checkpoints would otherwise form a self-reference cycle; otherwise record `N/A + reason`.
10. Run a final read-only audit.
11. Verify production/control unchanged and any used runtime/listeners/GPU quiescent.
12. Stop the bounded keep-awake guard if this workflow started one.

A terminal evidence program may close with a candidate-only or rejected verdict. Say so directly.

## Diagnosis rules by symptom

### Hair floats, flies outward, or looks rigid

Check rest/local axes, center space, collider membership, stiffness/drag/gravity, chain symmetry, manager order, reset/teleport, and body/clothes contact. Do not immediately add more bones or globally raise damping.

### Skirt looks like jelly, an umbrella, or a board

Separate high-frequency oscillation, large low-frequency panel motion, rest silhouette, gravity, limb collision, and central mesh depth. Use narrow pleat routing and remote-lift negative controls.

### Hand penetrates or drags the skirt

Verify which skirt chains actually own the hand collider. Measure cloth response and release in the same epoch. A signed hand-plane crossing alone is not a physical PASS.

### Bust spreads or collapses while walking

Check the stock chain, lateral/vertical motion, garment/body clipping, phase coherence, and reset. Use a replacement lane protected by the selected isolation contract: verified rollback, or process teardown plus unchanged-production and clean-reopen proof. Non-regression is not automatically visible improvement.

### Mouth does not move while speaking

Verify audio lifecycle, viseme commands, expression bindings, bound primitives, and actual rendered morph variation. Reject upstream-moving/output-frozen cases and mixed playback epochs.

### User sees no difference after completion

Check whether the work is candidate-only and production was never promoted. Explain this immediately; do not imply a saved candidate changed the normal model.

## Research and model delegation

Use web research only for unstable or specialized facts and prefer primary sources. Treat real-world hair/cloth parameters as priors, not direct VRM constants; solver scale, time step, mass model, and authoring differ.

If the environment supports them and the user allows them, use bounded subagents for independent, non-overlapping work: code review, visual review of frozen frames, evidence inventory, or physics research. Keep one root owner for shared edits, live capture, final claims, and promotion.

If a suitable local LLM is available, use it only when text synthesis or hypothesis generation can help. Skip it for hashes, deterministic tests, immutable provenance, or physical/visual acceptance.

## User communication

- Give short milestone updates and keep working unless explicitly stopped.
- Show the fixed stage number; do not move it backward.
- Store detailed reasoning in handoffs/checkpoints rather than flooding chat.
- When GPU or a live runtime is used, state ownership and release it explicitly when done.
- Give time estimates as bounded ranges and revise them when evidence changes.
- Never promise completion time for an unbounded search; impose a bound first.

## Completion criteria

Before saying complete, verify:

- original/production/control identities, plus one explicit ingress discriminator: `none` with `N/A + reason`, `immutable` with artifact identity, or `derived` with mapping, hashes, semantic-difference flag, and claim ceiling;
- file-mutation result: exactly one of (a) genuine no-persistent-mutation `N/A + reason`, or (b) verified backup equality plus an isolated additive/COW candidate, frozen dependency identity, unchanged originals, and clean reopen or applicable format validation;
- runtime-mutation result: exactly one of (a) genuine no-runtime-mutation `N/A + reason`, (b) verified transactional rollback with restored-state proof, or (c) process-isolated disposal with full teardown, unchanged production, and clean-process reopen;
- when both file and runtime layers are used, both preceding results are mandatory and must identify the same candidate/dependency epoch;
- candidate/source hashes;
- focused and full regression results;
- live/render receipt and cleanup integrity, or `N/A + reason`;
- issue-by-issue claim boundaries;
- code/docs versus static-frame versus motion visual verdicts recorded separately, with `N/A + reason` for a genuinely inapplicable rung;
- explicit promotion approval or explicit no-promotion;
- detailed handoff, evidence inventory, checkpoint, and detached seal where applicable;
- runtime/listener/GPU/keep-awake terminal state for resources actually used, with explicit `N/A` reasons otherwise.
