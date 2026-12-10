---
name: spec
description: Distill any intent input into the SPEC kernel + companions — the canonical, preservation-validated machine contract for downstream work. Use when the user says "create a spec", "distill this into a spec", "validate this spec", or "update the spec".
triggers: ["spec", "/spec", "create a spec", "distill this into a spec"]
---

# Metodoloji Spec
## Overview

Canonical transformer for the Metodoloji spec-kernel ecosystem. Takes any intent input — vague idea, brain dump, PRD, GDD, RFC, brief, Slack thread, customer email, meeting transcript, mockups, mixed multi-source — and produces **SPEC.md** carrying the five-field kernel (Why, Capabilities, Constraints, Non-goals, Success signal) plus companion files for load-bearing content that does not fit or would bloat the kernel with expansive line-item detail. Together they are the machine contract every downstream Metodoloji skill consumes.

Multiple skills may call to update the same spec over time.

## Conventions

- Bare paths (e.g. `assets/spec-template.md`) resolve from the skill root.
- `{skill-root}` is this skill's install dir; `{project-root}` is the working dir.
- `{metodoloji-root}` resolves to the plugin root directory (where this skill is installed).
- `{workflow.<name>}` resolves to fields in `customize.toml`.

## On Activation

1. **Run the orientation digest first — one read-only call, before anything else:** `python3 {metodoloji-root}/hooks/scripts/orient.py --project-root {project-root}`. It carries both roots, the core config this run needs (`{project_name}`, `{user_name}`, `{communication_language}`, `{document_output_language}`, `{date}` as `today`), the spec and every other module output path, the record inventory, the board's live focus (a `STALE` flag when a hot run still claims `complete`) and **waiting hand-offs addressed to you** (a PRD or architecture run's baton usually waits here — the digest names the sender and the peek command), and skeleton/gate state. Read it once; do not re-run it "for clean output" — it is small by construction. On failure, fall through to step 4's neutral defaults.
2. Resolve customization: `python3 {metodoloji-root}/hooks/engine/resolve_customization.py --skill {skill-root} --project-root {project-root} --key workflow` — use your harness-native shell tool with the command as given (no extra wrapper params). On failure, read `{skill-root}/customize.toml` directly.
3. Run `{workflow.activation_steps_prepend}`. Treat `{workflow.persistent_facts}` as foundational context (`file:` entries are loaded).
4. **Config comes from the digest** (step 1): `{user_name}`, `{communication_language}`, `{document_output_language}`, `{planning_artifacts}`, `{project_name}`, `{date}` (= the digest's `today`; project values already win there). Only when a key is genuinely missing, resolve that one key: `python3 {metodoloji-root}/hooks/scripts/resolve_config.py --project-root {project-root} --key <dotted.path>` — the targeted shape survives the transport (shared core settings come with it); **never the full merged dump** (a bare module dump prints every key in every layer and arrives truncated).
5. Detect mode. **Headless** when any of: no TTY, programmatic caller (another skill or non-interactive runner), or the first message pre-supplies all inputs and asks for an artifact path back. **Interactive** otherwise. In interactive mode, greet by `{user_name}` in `{communication_language}`, stay in that language, and mention that `party-mode` and `advanced-elicitation` are available for deeper exploration on any field.

Run `{workflow.activation_steps_append}`.

Activation is complete. If `activation_steps_prepend` or `activation_steps_append` were non-empty, confirm every entry was executed in order before proceeding. Do not begin the main workflow until all activation steps have been completed.

**Chain handshake.** Before `## The Operation`, check the chain for signals addressed to you: `python3 {metodoloji-root}/hooks/scripts/blackboard.py handoffs --skill spec --project-root {project-root}` — an upstream run (typically `prd` or `architecture`) leaves a note naming what its artifact binds. Treat the named artifact as operation input first, then complete the handshake: `python3 {metodoloji-root}/hooks/scripts/blackboard.py consume --channel handoff.spec --project-root {project-root}` (consume only after `{slug}` is resolved and the spec folder bound — an unconsumed signal keeps the hand-off waiting, which is correct when the user routes elsewhere). If the blackboard script fails, proceed without handshake — the skill still works, it just won't see upstream signals. Once `{slug}` is bound, focus the run on the board (`write --key spec.<slug> --value "<one-line state>" --type state --hot`) and mirror the session intent onto the bridge (`write --key purpose --value "<what is being specced>"` — the vocabulary the hook engine reads; `write --key scope --value "<path>"` when path-scoped) so guard/stop/audit attribute this run's tool traffic correctly. Watch upstream for mid-run changes: `python3 {metodoloji-root}/hooks/scripts/blackboard.py subscribe --watcher spec --pattern "architecture.*" --channel session --project-root {project-root}` and `python3 {metodoloji-root}/hooks/scripts/blackboard.py subscribe --watcher spec --pattern "prd.*" --channel session --project-root {project-root}` (a `prd` run is a typical upstream too, so a mid-run PRD change must surface; routed updates surface at SessionStart; clear with `consume --channel session`). Read the upstream graph alongside the handoff: `blackboard.py neighbors --node <upstream-run-key> --project-root {project-root}`.

## Workspace

The spec is **always a folder** named `{workflow.spec_output_path}/{workflow.run_folder_pattern}`, resolving by default to `{output_folder}/specs/spec-{slug}/`.

`{slug}` describes the thing being specced, not the input shape:

- Source artifact already carries a slug (e.g., `prd-foo-bar-2026-05-23/`): inherit (`foo-bar`).
- Sparse, in-chat, or multi-source input: interactive asks; headless caller provides it as part of the input. If absent and underivable, headless blocks with `error_code: "missing_slug"`.
- Same slug = same folder. A second invocation with the same `{slug}` lands at the existing spec folder and updates in place, preserving capability IDs.

**No input.** Interactive: ask the user to share a file path, paste content, explain the idea in detail, or point to a source. Headless: respond with JSON containing `error_code: "insufficient_intent"`.

Inside the spec folder:

```
<spec-folder>/
  SPEC.md                  ← uppercase, the kernel — the machine contract, hand-edited only here
  <companion-1>.md         ← optional, content-typed (e.g. glossary.md)
  <companion-2>.md
```

## Memory and derivation

`SPEC.md` is the contract itself, edited in place by spec across runs. Update operations read the existing SPEC.md, apply the change signal, and preserve stable capability IDs: keep `CAP-N` identifiers unchanged, new capabilities get the next unused number, never reuse retired IDs.

Because SPEC.md is the single decision-of-record, the PRD, UX, architecture, and epics steps can run in any order and feed the same spec without merge drift. spec is its single writer.

## The Operation

Read the input and its ancillary linked materials. If there is no input, follow the no-input branch in **Workspace** (ask or block). If a prior `SPEC.md` exists at the target folder, the operation becomes an update: the existing SPEC.md is the authority on what was decided and on capability IDs. Preserve those IDs; new capabilities get the next unused `CAP-N`; never reuse retired IDs.

When the input is structured and pre-sorted (a PRD with an addendum, a GDD, a brief produced by an upstream Metodoloji skill), trust the authored separation: lift kernel-fitting content into SPEC.md, lift overflow into appropriately-named companions. When the input is mixed (a brain dump, a transcript, an RFC, a customer email), do the sorting yourself: walk each claim, apply the three-lens load-bearing test (Spec Law rule 7), and route to the kernel field or a companion.

Distill the input into the five-field kernel using `{workflow.spec_template}` as the skeleton. When input is rich (more than 3 substantive paragraphs or a structured document), extract directly — no elicitation. When input is sparse, choose: **express** (1-2 paragraphs of intent, best-effort distill, every gap becomes an `open_questions[]` entry) or **guided** (walk the five fields with the user one at a time). Headless defaults to express and logs the choice. Interactive asks. When input is fewer than 2 sentences and contains no structured fields, stop and suggest `prd` instead.

A recognized domain implication the input leaves unaddressed *is* such a gap — name it as an `open_questions[]` entry (healthcare input silent on PHI/HIPAA, payments silent on PCI, control systems silent on fail-safe) and move on. Flag it; never invent the answer or coach toward it. If these dominate, the input is too thin — suggest `prd`.

Write lean from the first pass: every sentence must earn its place. Decoration costs tokens and dilutes downstream readers.

Record each decision, capability, constraint, and accepted change directly in SPEC.md (or a companion) as it is made. When two currently-live sources or companions disagree on the same field, or an either/or never got resolved, surface it to the user rather than silently choosing — record the resolution in the kernel. When a change overrides something an upstream skill handed off, surface the conflict before applying (the run's hand-off note plus SPEC.md are the standing record the memlog used to provide).

If the input is genuinely too thin to distill (e.g. "an app for hikers" with no surrounding context), stop and suggest `prd` (or sibling ceremony skill). This skill distills; it does not coach.

## Load-bearing

A claim is **load-bearing** if any consumer (downstream skill, implementing agent, verification pass) would change a decision without it.

## Companions

When load-bearing content does not fit the five-field kernel, it lives in a companion. The kernel cites it; the companion holds it. Companions are part of the contract; every consumer reads `companions:` in SPEC.md frontmatter to discover them. Companions follow the same lean discipline as SPEC.md (Spec Law rule 8).

**Spawn a companion when the content needs more than one kernel-shape line:** multi-item catalogs (per-entity matrices like archetypes, drinks, modes, routes), tables, diagrams (always), editorial voice rules, long-form reference material the kernel cites by name (glossary, brownfield notes, project conventions). Single-line decision-benders stay in Constraints; intent+success pairs stay in Capabilities. If a kernel field is starting to bullet into sub-bullets, the content has outgrown the kernel and wants a companion.

Companions are either:

- **Spec-authored** companions are written by spec and live as **siblings of SPEC.md** (e.g., `glossary.md`, `patron-archetypes.md`). spec owns them and may edit them on update operations.
- **Adopted** companions are load-bearing artifacts written by an upstream skill that downstream still needs to read. spec references them into `companions:` by relative path but does NOT edit them (e.g., a `DESIGN.md` or `EXPERIENCE.md` from a UX run, an integration partner's API spec). The originating skill owns them.

Two rules govern companions:

1. **Name spec-authored companions for the content type they hold.** `glossary.md`, `<entity-class>.md` (e.g. `patron-archetypes.md`, `medication-routes.md`, `flight-modes.md`), `stack.md`, `conventions.md`, `brownfield.md`, `architecture-diagrams.md`, `state-machines.md`, `failure-modes.md`, `compliance-references.md`. The principle: "a reader should know what is inside before opening it." Adopted companions keep whatever name their originating skill gave them.
2. **Diagrams always land in a companion**, regardless of size. SPEC.md kernel holds prose only. Mermaid blocks, ASCII diagrams, and image references all live in a companion (e.g. `architecture-diagrams.md`), with sibling image files referenced from there.

Pre-existing project-wide docs (e.g. `project-context.md`) that downstream needs are listed as **adopted companions**, never duplicated into SPEC.md or a spec-authored companion.

## Spec Law

Every spec must satisfy these eight rules. The operation aims for them; the self-validate sweep enforces them.

1. **Each capability has both `intent` and `success`.** Missing either = not a capability.
2. **Intents describe WHAT, not HOW.** Implementation prescription belongs in a companion (stack, conventions).
3. **Constraints actually bend design decisions.** A "constraint" that rules nothing out is decoration.
4. **Non-goals are explicit.** At least one. Absence means downstream skills fill the vacuum.
5. **Success signal is concrete enough to test or demonstrate against.** "Users love it" doesn't qualify.
6. **Capability IDs are stable and unique.** Never reused, never renumbered.
7. **Preservation.** Every load-bearing source claim lands in SPEC.md or a companion. Wrapper ceremony does not.
8. **Lean prose.** Every sentence carries load-bearing content. Cut decoration, hedges, backstory, throat-clearing. Applies to SPEC.md and companions.

## Self-Validate

After every create or update, sweep the resulting artifact in **two passes** before presenting.

**Pass 1 — Coherence.** Judge the spec against Spec Law rules 1–6 and 8. For anything that fails or feels weak, attempt to fix it without inventing content the input did not support. Calls made without direct confirmation become `assumptions[]`; gaps that could not be filled become `open_questions[]`.

**Pass 2 — Preservation.** Walk the source claim by claim. Confirm each load-bearing claim landed in SPEC.md or a companion. Wrapper-ceremony drops are logged under "Wrapper-only content" so the drop is on the record, not silent.

Record the verdict for each pass in SPEC.md frontmatter or an open section, per the template. In interactive mode, review it with the user. In headless mode, SPEC.md is one of the files returned, so the caller (or its downstream LLM) reads the verdict there.

## Spec with no change signal

When the user points the skill at an existing spec folder (or its SPEC.md) with no change signal, offer to review assumptions or open questions, or determine what they want to do.

## Output

**Interactive** — share the spec folder path conversationally. Name the capability count, the companions produced, and the verdict in one or two sentences. If `assumptions[]` or `open_questions[]` are non-empty, list them (short — one line each) and invite the user to walk through them. Make clear that addressing them can update the source input (if it was a file), the spec, or both — whichever combination the user prefers. Do not dump JSON or present a wall of output.

**Headless** — return JSON per `assets/headless-schemas.md`.

**Chain hand-off.** Bind the run on the blackboard and signal the canonical next consumer in one call: `python3 {metodoloji-root}/hooks/scripts/blackboard.py mirror --key spec.<slug> --value "<one-line state>" --to create-epics-and-stories --note "SPEC.md final — <N> capabilities, companions: <names>" --project-root {project-root}`, mirror the session intent (`write --key purpose --value "<what is being specced>"`) and completion (`write --key status --value complete`) onto the intent bridge (repeating the same mirror never duplicates the waiting signal; it waits in `handoff.create-epics-and-stories` until an epics run consumes it — that consumption completes the handshake). Trace the relay on the graph: `python3 {metodoloji-root}/hooks/scripts/blackboard.py link --a spec.<slug> --b epics.<slug> --relation informs --project-root {project-root}` (downstream reads it via `neighbors --node spec.<slug>`).

Run `{workflow.on_complete}` if set.

## After Spec is Output

Any update to the spec — resolved assumptions, answered open questions, other changes — is applied to SPEC.md as it happens. When a change overrides something that came from a source input, offer to update that source too, so upstream and the spec don't silently diverge.

## Frontmatter conventions

- `companions:` array of `.md` files downstream MUST read alongside SPEC.md to have the full contract. Paths may point inside the spec folder (spec-authored companions like `glossary.md`) or outside it (adopted companions like `../docs/design/ux-designs/ux-foo-bar-2026-05-23/DESIGN.md`). The split between spec-authored and adopted is implicit by path; downstream treats both the same.
- `sources:` array of paths to files that were **fully absorbed** into the SPEC, with no remaining downstream value (e.g., a PRD whose every load-bearing claim is now in the kernel). Listed for audit and for spec to re-read on update. Downstream does NOT read these. Files that downstream still needs to read belong in `companions:`, not here.
- **Do not list** README files, organizational artifacts, or any operational record of how upstream skills produced their artifacts. Those are not source content; they are process metadata that downstream consumers don't need.
