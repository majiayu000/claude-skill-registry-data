---
name: engineering-rigor
description: "Rigor habits for engineering work: 24 standing principles plus benchmark-checklist, arena, interrogate, no-prose and unslop. Use when verifying work, measuring a number, running parallel attempts, reviewing a diff adversarially, or pruning agent-facing prose."
---

# Engineering rigor

Vendored from [backnotprop/pstack](https://github.com/backnotprop/pstack) (MIT, © 2026 Lauren Tan) at commit `240423f`, 2026-12-23, and adapted for Hermes. Cursor/Claude tool names and model pins are replaced with `delegate_task`, `todo_list`, and a plain statement that a panel runs on the parent model unless the `advanced-delegation` plugin is installed. Full change list and upstream paths: [SOURCES.md](SOURCES.md).

## The 24 principles

One rule each. Apply them by name; the full text lives upstream and is not vendored file-by-file to keep this folder to a usable size.

| Rule | Group | Apply when |
|---|---|---|
| `laziness-protocol` | core | Bias toward deletion and the smallest change that solves the problem. |
| `foundational-thinking` | core | Choose core types and data structures before writing logic; get the data right and the code becomes obvious. |
| `redesign-from-first-principles` | core | Redesign as if the requirement had been a foundational assumption, not a bolt-on. |
| `attack-the-premise` | core | Two or more fixes sharing one premise keep failing: write the premise and test it directly. |
| `subtract-before-you-add` | core | Remove dead weight and redundant validators first, then build on the simpler base. |
| `minimize-reader-load` | core | Count layers between question and answer and hidden state in the reader's head. |
| `outcome-oriented-execution` | core | Planned rewrites and migrations: converge on the target, keep no throwaway compatibility states. |
| `experience-first` | core | User delight over implementation convenience; fewer polished features over more rough ones. |
| `exhaust-the-design-space` | core | Build 2-3 competing prototypes and compare before committing. |
| `build-the-lever` | core | Build the tool that does the work or proves it (codemod, script, generator, skill) instead of doing it by hand. |
| `model-the-domain` | architecture | Encode the domain in a structure instead of scattered conditionals. |
| `boundary-discipline` | architecture | Concentrate guards at system boundaries; trust internal types; keep business logic pure. |
| `type-system-discipline` | architecture | Make illegal states unrepresentable, brand semantic primitives, parse at boundaries, exhaust variants. |
| `make-operations-idempotent` | architecture | Converge to the same end state regardless of partial prior runs. |
| `migrate-callers-then-delete-legacy-apis` | architecture | Move callers and delete the old API in the same wave; no compatibility layers. |
| `separate-before-serializing-shared-state` | architecture | Eliminate the sharing first; serialize only when one shared writer is a real invariant. |
| `prove-it-works` | verification | Verify against the real artifact (run it, read the value, inspect the diff), never a proxy or "it compiles". |
| `fix-root-causes` | verification | Trace each symptom to the first place the system went wrong; a guard is a fix only for legitimate states. |
| `sequence-verifiable-units` | verification | Break multi-step work into units that each end verifiable, and order delivery so the sequence proves itself. |
| `test-behavior-not-implementation` | verification | Assert what users can observe, so tests fail when behavior breaks and pass when internals change. |
| `explain-the-number` | verification | Before trusting or reporting a measured number, name its limiter and rule out that it measured something else. |
| `guard-the-context-window` | delegation | Route bulk to subagents; keep summaries in the main thread, not raw payloads. |
| `never-block-on-the-human` | delegation | Proceed, present the result, let the human correct after the fact; confirm only irreversible actions. |
| `encode-lessons-in-structure` | meta | Encode a rule as a lint, type, runtime check, or script instead of more text. |

## Skills

| Skill | Use when |
|---|---|
| `benchmark-checklist` | You produced a performance number: a before/after, a regression claim, a harness, or a library choice. Vets it before you report or act on it. |
| `arena` | One attempt at a non-trivial artifact would lock in the wrong shape, or you want a bakeoff of approaches with a pick and graft. |
| `interrogate` | You have a diff or design and want adversaries to break it; only findings a run proves survive. |
| `no-prose` | Docs, rules, or skills are bloated or repeat what code already enforces; prune by blinded ablation. |
| `unslop` | You are editing prose that may read as generated. |

`interrogate` runs the `arena` skill's phases with four changes; `no-prose` step 3 runs `eval-playbook.md`. Both are in this folder.

## Hermes notes

- **Model routing.** Without the `advanced-delegation` plugin, every child runs on the parent model, so `arena`/`interrogate` panels are single-model. Say so in the output rather than implying a cross-vendor review.
- **Delegation limits.** A one-shot run (`hermes chat -q`) caps children at 2 by default and parallelism at 3; `subagent_auto_approve` is off, so give workers read-only lenses and expect blocked commands to come back blocked.
- **Todo list.** `todo_list` is deferred in Hermes: `tool_search` for the schema, then `tool_call`.
- **Skill index.** Hermes injects every installed skill into its index, so keep this folder to what you use. Do not bulk-install the upstream pack.
- **Not vendored here:** `poteto-mode` (a Cursor router with playbooks and model pins), `setup-pstack` (writes rules for other harnesses), `make-bot-ui`, `ketchup*`, and `create-verification-skill` (needs its feature-map template and a maintainer loop).