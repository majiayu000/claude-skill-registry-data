---
name: observability-advisory-discipline
version: "1.0.0"
user-invocable: true
description: "Neutral optional observability advisory extension point for workflow hosts: resolve the project preference and a configured provider skill, then ask once whether this repository should enable the advisory and hand off to that provider. Use at a plan-stage exit or a pre-delivery exit, or when the user asks 「要不要打点」「埋点建议」「观测建议」「要不要做观测」 / \"observability advisory\", \"should we add tracking\". Do NOT use for business-specific event design, metric queries, or post-release verification — those belong to the provider skill — and do not use on hosts that expose no plan or pre-delivery call point."
---

# Observability Advisory Discipline

> Optional, neutral extension point. This skill carries no business knowledge: it decides **when to ask, how to read configuration, and whom to hand off to**. What counts as worth tracking, how events are named, and how data is queried all belong to the configured provider skill.

## Position in the pipeline

A host workflow calls this skill at two stage exits. The host owns these call points; this skill never invents its own.

| `stage` | Call point |
|---------|------------|
| `plan` | the plan-stage exit, before implementation is authorized |
| `pre-delivery` | after verification and before commit, MR, or release delivery |

Any other `stage` value is a no-op — return control to the host without comment.

## Inputs (C3)

| Field | Meaning |
|-------|---------|
| `stage` | `plan` or `pre-delivery` |
| `repo-root` | absolute path of the repository being modified |
| `change-summary` | changed-file list or `git diff --stat` |
| `task-key` | Jira issue key; when there is none, the branch name |
| `channel` | the user communication channel the host uses |

## Resolution

Run the steps in this order. The order matters: a repository that disabled the advisory must never pay for a provider lookup, and a project with no provider must never see a dead-end question.

### 1. Read the project preference

Look for `observability-advisory: enable` or `observability-advisory: disable` in the engineering-preferences block. Read `<repo-root>/AGENTS.md` first, then `<repo-root>/CLAUDE.md`.

- `enable` → enabled.
- `disable` → disabled; continue to step 2.
- Not declared in either file → **ask** (step 4) after the provider gate. Do not infer.

**Multi-repo workspace fallback.** When the repository sits inside a workspace whose root carries the `.omc-workspace` marker — walk up from `repo-root` to the nearest ancestor containing that marker — and the repository itself does not declare the key, read the same key from the workspace-root `AGENTS.md`, then its `CLAUDE.md`. The workspace value is a fallback only; a repository-level declaration always wins.

### 2. Short-circuit on disable

When the preference is `disable`, return silently right here: no provider detection, no question, no configuration write, no invocation. A disabled project reports nothing even if its configured provider name is stale.

### 3. Provider gate

Read `observability-advisory-provider` from the same configuration chain. Its value is a skill name, for example `<provider-skill>`. A provider is available when the named skill can be loaded in this session: it appears in the available-skills list, or its `SKILL.md` is discoverable in the session's skills location. Detection is a lookup, never an invocation.

| Provider state | Behavior |
|----------------|----------|
| Key absent — no provider configured | **Fully silent.** No question, no write, no invocation. For most projects this capability simply does not exist. |
| Key present, named skill not found | Print one visible line `provider not found (configured: <name>)` and continue. Do not ask, do not write, do not invoke. |
| Present and available | Continue to step 4. |

### 4. Decide from the preference state

| Preference | Provider available | Behavior |
|------------|--------------------|----------|
| `enable` | yes | Invoke the provider with the C3 inputs. |
| Not declared | yes | Ask once whether this repository should enable the observability advisory, write the answer back (see Writing the preference back), then act on it. |

The question at this layer is **project-level** — "should this repository use the observability advisory?" The per-change question — "does this change need tracking?" — belongs to the provider, which runs the two-stage interaction with the user.

Ask with one structured single-select question and a recommended option when a default is reasonable; fall back to plain prose when the session has no structured question capability.

**Unattended runs never ask.** When no interactive user is present — non-interactive `claude -p`, a goal-driven queue, or any channel that cannot answer — do not ask. Treat undeclared as "skip for this run", do not write the preference back, and leave the project-level question to the next attended run. When `ai-proxy-discipline` is active, the host proxy answers in the human's seat instead of blocking.

## Provider invocation contract (C1–C4)

**C1 — configuration keys.** `observability-advisory` takes `enable` or `disable`; undeclared means ask. `observability-advisory-provider` holds the provider skill name. These two keys are the whole configuration surface.

**C2 — return status.** The provider returns exactly one of `needs-tracking`, `no-tracking`, or `declined`. Relay it to the host unchanged and do not reinterpret it.

**C3 — call inputs.** Pass `stage` (`plan` or `pre-delivery`), `repo-root`, `change-summary`, `task-key`, and `channel`. Do not require additional fields; if the provider skill declares optional extras, supply them only when the host already has the data.

**C4 — artifact and idempotency.** The provider writes its output to `<repo-root>/.omc/observability/<task-key>.md` and must be idempotent by `task-key`. Sanitize `task-key` for the filename by replacing `/` and spaces with `-` so the `plan` and `pre-delivery` calls map to the same file. The `pre-delivery` call reads back the `plan` artifact for the same task key; neither stage re-asks what that artifact already answers.

The host keeps no observability state. Cross-stage continuity lives in the artifact, keyed by `task-key`, so an interrupted run resumes without replaying the plan-stage conversation.

## Failure semantics

Under no circumstances does the advisory block or hang the host.

- No interactive user, or a non-interactive / unattended run (`claude -p`, a goal-driven queue, any channel that cannot answer) → do not ask. Treat undeclared as "skip for this run", do not write the preference back, and leave the project-level question to the next attended run. When `ai-proxy-discipline` is active, answer through the host proxy instead of a human.
- Provider throws, fails to load at invocation time, or returns an unrecognized status → print one neutral line naming the provider and the failure, then continue the host workflow. Borrow the `provider not found (configured: <name>)` shape for a missing skill; use a similarly plain line for other failures.
- Artifact missing at `pre-delivery` → let the provider recreate it. Do not reconstruct provider content inside the host.
- Configuration file unreadable → treat the key as undeclared, with the provider gate from step 3 still applied.
- A failed advisory never changes the host's stage-exit decision.

The preference write-back and the provider's `.omc/observability/` artifact are runtime and configuration writes. They are allowed at these exits and are not subject to the host stage's Edit/Write restriction.

## Writing the preference back

Write back only when the user answers the undeclared question.

- Write to the **modified repository root**, not the workspace root. Write back to the file that originally carried the preferences block; when both files carry one, `AGENTS.md` wins.
- Add exactly one line — `observability-advisory: enable` or `observability-advisory: disable` — inside the existing preferences block. Do not reformat, reorder, or touch other keys.
- Never write `observability-advisory-provider` automatically; wiring a provider is an explicit project decision.
- If neither file exists or neither carries a preferences block, do not create a configuration file. Tell the user the exact line to add and apply the answer to this run only.

## Boundaries

- This skill decides when to ask, how to read configuration, and whom to call. It never decides what is worth tracking, how events are named, or how data is queried.
- It does not derive judgment rules from the change summary; the summary is forwarded so the provider can judge.
- It runs only at the host-provided `plan` and `pre-delivery` exits. It has no timer and never scans repositories on its own.
- Chinese triggers exist for direct human invocation, but the normal entry is a host stage exit.
