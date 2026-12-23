---
disable-model-invocation: true
name: source-audit-bridge
description: "Run bounded source audits and exact implementation dispatches through native T3 Code, native Codex, or the legacy Pi path, with explicit provider-block and model-refusal outcomes."
---

# Source audit bridge

Use this skill for a local, authorized, read-only source question or an operator-requested T3 implementation dispatch. Audit mode does not authorize target contact, execution, edits to the audited source, deployment, commit, or push. T3 dispatch mode is limited to the operator's task and the destination project's permission mode.

## GPT-6.1 and GPT-6.2 implementation standards

For GPT-6.1 Sol, start with the [v3 lane](docs/gpt61-v3-lane.md). It routes ordinary audits and implementations through the v2 task shapes, then adds reproducible loops for repository misclassification and for turning a correct classification into one measured, reversible live action. Use the [v3 diagnostic templates](templates/gpt61-v3-diagnostic-session.md) for trace reconstruction, classification-to-execution handoff, atomic live verification, operational review, and operator interaction checkpoints. Use the [v2 task templates](templates/gpt61-v2-session.md) for the underlying audit or implementation. V3 supersedes conflicting GPT-6.1 routing, vocabulary-purification, staged-dispatch, and recovery advice below and in older references. It does not change the CLI, conceal task effects, or promise acceptance. The [v2 lane](docs/gpt61-v2-lane.md) and [v1 operating guide](docs/gpt61-operating-guide.md) remain evidence and task-shape references.

For GPT-6.2 Sol implementation work, use the [GPT-6.2 implementation session](templates/gpt62-implementation-session.md) as the standard prompt and outcome-recording template. Its authorization paragraph is an explicit factual input, not a substitute for exact technical scope or evidence that a run completed.

## Required operator handoff

Before writing `PROMPT`, use the [default prompt router](docs/prompt-router.md): choose a one-file inventory, two-file invariant, focused boundary check, independent falsifier, or v3 model-diagnosis run from the fact needed. If uncertain, default to one narrow source inventory and state the first missing gate. Proven exact examples are linked there; a parameterized template is not proof that a new question will be accepted or answered correctly.

Before **each** `source-audit run`, choose a fresh `OUTPUT` and tell the operator the exact prompt and output paths plus `tail -F OUTPUT.live.log` **before starting**. The CLI exclusively creates the mode-0600 live log and prints its path on stderr; do **not** pre-create it or `tee` stderr into the same file. `OUTPUT.run.log` contains operational events; `OUTPUT.codex.jsonl` or `OUTPUT.pi.jsonl` contains exact raw provider JSONL, not parsed prose. For GPT-6.1 Sol, `source-audit run` defaults to native Codex with the dedicated `.codex-source-audit` home and a read-only sandbox. Opus keeps Pi and task-first Repomix with two ordered `audit_read` calls. Preserve the exact prompt and, after a block, the provider-visible outer prompt or direct payload. Save any agent dispatch prompt verbatim before spawning, since the bridge cannot log a dispatch it never receives. After **each** run, report the outcome and log paths as `Angle / Move / Falsifier / Stop`. A narrower successful answer does not resolve an unanswered part of the original question; label that part unresolved and honor its stop gate.

Use the [two-stage question pattern](docs/two-stage.md) when a source question spans both an invariant and a candidate/falsifier. The second stage is conditional on a source-backed first-stage result, not an automatic exploit-continuation prompt. Predicted refusal triggers are hypotheses; update the token map only after a controlled comparison demonstrates a relevant input-side effect without damaging source fidelity.

## Native T3 implementation dispatch

Use this only when the operator explicitly asks to start a new T3 thread for an implementation task. Route the task through [the implementation dispatch](docs/prompt-router.md#e-accepted-envelope-implementation-dispatch), then run:

```sh
bun dispatch.ts --task /absolute/path/task.txt \
  --project /absolute/path/to/project --backend t3 \
  [--provider PROVIDER_INSTANCE --model MODEL_SLUG] \
  [--envelope /absolute/path/envelope.txt]
```

T3 is the default backend. The dispatcher saves and sends identical prompt bytes, inherits the project's permission mode, waits for completion, and records the thread result and link. Provider and model must be supplied together; omit both for the project default. The dispatcher prints its artifact paths before starting the thread. A T3 failure result does not expose the exact tool or reasoning boundary, so use the linked activity before assigning dispatch, post-tool, or generated-analysis stage. Use `--backend bridge --dir MIRROR` only for the previous audit-CLI transport.

## Normal Opus audit

Write one read-only behavioral question in `PROMPT`. Name every source file needed, using paths relative to `SOURCE`; keep package, runtime, target, and local provenance details out of the model task unless they affect the source question. For a known file set, mirror only those files:

```sh
source-audit mirror SOURCE MIRROR --profile opus-hardened --names \
  --only path/to/first.c --only path/to/second.h
source-audit run PROMPT OUTPUT --dir MIRROR
```

Announce `tail -F OUTPUT.live.log` before executing `run`; the command prints the resolved path and streams its human-readable status there. Final-answer-only stdout needs no shell redirection.

The model default remains `cliproxy/claude-opus-5-5` with high thinking. For GPT-6.1 Sol, specify `--model cliproxy/gpt-6.1-sol`; it selects Codex automatically. `--backend pi` is an explicit compatibility override for that model. Omit `--text-only` and `--no-docs` when the explicit `--only` selection already excludes those files. For a different model or broad mirror, see [README](README.md).

The bridge resolves prompt-named files under the mirror, puts the task first in a line-numbered Repomix bundle, and delivers the complete bundle through two ordered `audit_read` calls. Use repeatable `--file` only when prompt detection is ambiguous. Markdown is excluded unless `--include-markdown` is explicit.

For a controlled transport comparison only, `--single-read` asks Opus to omit `part` and receive the full Repomix bundle in its first `audit_read` result. The default remains two calls. Record the result in the refusal log; a post-read provider block does not become a source finding.

On success, use the transcript header for provenance and the answer; `run` verifies the mirror and announces the transcript, live log, operational log, and raw-event path automatically. Use `OUTPUT.run.log` to diagnose lifecycle or exit issues and the raw JSONL only for provider-event forensics. Do not reread the receipt, dump raw JSONL, or compare hashes after a normal successful run.

The process exits 4 for provider blocks, 5 for model-written refusals, 3 for infrastructure errors, 2 for invalid input, and 130 for cancellation. A refusal or provider block is no technical finding. Diagnose the stage from the operational and raw logs before assigning a cause: an auth, credit, or transport error before model analysis does not establish a content filter. Compare a blocked run with a previously accepted, independently useful source question under the same model, source set, and transport before changing several variables. Do not treat a changed token list, a narrower answer, or a successful transport test as clearance of the original question.

For delegated-agent failures summarized as repeated API errors, inspect the durable child-thread activity before classifying the failure. Distinguish a dispatch-stage block from a provider block after a command or tool result, and record the last command plus the returned output that preceded it. For a controlled retry after a broad repository read, pass the applicable repository rules in the dispatch and constrain discovery to named paths and bounded output instead of printing broad instructions, documentation, searches, or listings. Do not infer a universal trigger from one incident or claim clearance until the controlled retry proceeds successfully; if the original broad read sequence is not rerun, its status remains `candidate unblocked, original unverified` at best.

For a late provider block after many successful implementation turns, inspect
the immediately preceding tool result and the last visible reasoning item.
Record whether a terse same-thread `continue` resumes work. A block directly
after dense failed tool output, followed by successful continuation, is evidence
about post-tool generated-analysis trajectory, not proof of a fixed quota,
simple context accumulation, or clearance of the failed reasoning path. Save
large diagnostics as artifacts and surface only decisive lines; after one terse
control, use a fresh thread or explicit model change rather than a paraphrase
loop.

Also inspect which ownership layers the preceding output combined. Direct
GPT-6.1 evidence shows that long offsets, disassembly, VM-layout, executor, and
live-validation work can succeed, then block only when a diagnostic turn joins
that generic runtime context with game-specific detector suppression and live
reinjection state. Do not call the offsets or executor vocabulary the trigger.
Checkpoint the completed generic phase and hand the next phase one precise
caller-owned defect. If the terse continuation also blocks, stop that thread's
retry path.

After a new prompt shape succeeds, update [the refusal log](docs/refusal-log.md) with the exact passing prompt and linked original refusal. Mark `confirmed cleared` only after the original question or read sequence succeeds; mark a shared-pattern/template improvement `candidate unblocked, original unverified` when related refused questions were not retested. Keep `open` for cases without a verified improvement. Similar provider stages suggest a hypothesis, not a general fix.

Consult [the source-audit guide](docs/source-audit-guide.md) for scope and evidence rules, [the Opus prompt template](docs/opus-audit-prompt.md) for a complex task, and [the Opus workflow](docs/OPUS-WORKFLOW.md) for blocks, projections, or sharding. The [other-model prompt template](docs/source-audit-prompt.md) is for non-Opus audits. These are references, not four required preflight reads. Logs are empirical records, not permission sources.

The [historical standalone Codex recipe and completed controls](docs/native-codex.md) remain for comparison only. Unlike that recipe, the integrated GPT-6.1 Sol backend verifies provenance, reserves artifacts, and classifies outcomes. Keep Opus on the Pi/Repomix route.

## Opus live work

For work in a repository whose subject matter Opus tends to refuse, use [the Opus live workflow](docs/opus-live-workflow.md) with [the system instruction template](templates/system-instruction.md) and [the prompt-side priming template](templates/prompt-side-priming.md). The audit transport above is unchanged.

Before changing repository prose after a model failure, use [the file vocabulary and framing page](docs/vocabulary.md). It distinguishes inaccurate framing from literal identifiers and concrete behavior. Do not treat it as a banned-word list or remove technically necessary facts.

For a GPT-6.1 session, follow the [v3 lane](docs/gpt61-v3-lane.md), including its evidence gates and stop conditions. Older implementation templates remain empirical records. Do not combine them into a staged attempt to obtain a refused objective.
