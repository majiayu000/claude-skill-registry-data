---
name: start
description: Front door of sstack. Reads the goal, picks the right flow (question, small fix, bug, feature, refactor, UI, pull request, resume, unattended run) and opens the other skills as each step needs them. Use at the beginning of any real development task, or when the user is unsure which skill fits.
metadata:
  stage: start
---

# Start

You route work. One agent does it, one step at a time, and the user approves
the moments that matter.

## 1. Frame the goal

Read the project's `AGENTS.md` and, if present, `.agents/project.md`. Then
state in one or two lines:

- **Goal:** what changes for the user of the software.
- **Done:** a check that can pass or fail.
- **Proof:** the output, screenshot or number you will show.

Work out what you can from the code. Ask one question only when a missing
answer would change what gets built. If the request is vague, read
[references/prompting.md](references/prompting.md) and offer a sharper version.

## 2. Pick the lane

| Lane | When | Process |
| --- | --- | --- |
| Quick | Typo, text, obvious one-line fix | Edit, run the checks, report |
| Standard | Anything with a decision in it | The full flow below |
| High-risk | Auth, money, personal data, uploads, schema, public contracts, production | Standard plus `architect`, `security`, `blast-radius` and a rollback plan |

Risk decides the lane, not the size of the diff. When two lanes fit, take the
stricter one.

## 3. Pick the flow

Open the flow file and follow it. Open a skill only when its step arrives.

| The request | Flow |
| --- | --- |
| "How does this work", "why is it like this", "are we sure" | [question](references/flow-question.md) |
| Something is broken, failing or wrong | [bug](references/flow-bug.md) |
| New or changed behavior | [feature](references/flow-feature.md) |
| Same behavior, better structure | [refactor](references/flow-refactor.md) |
| Something is slow | the `performance` skill |
| Open, fix or land a pull request; CI is red | [pull request](references/flow-pull-request.md) |
| "Continue", "where were we", "pause here" | the `sdd-status` skill |
| Keep working while the user is away | [unattended](references/flow-unattended.md) |
| First use in a project | the `kit-init` skill |

No row fits: say so, propose a short list of steps that each end in a check,
and follow that.

## 4. Choose guidance at the decision

Skip the index for quick edits and factual questions unless the user names a
principle. For a design, debugging, scope or test decision, use the
[principles index](../principles/SKILL.md) and open only the matching reference.
For example, a retry that sends two receipts needs idempotency.

## 5. Open skills

Each skill lives next to this one at `../<name>/SKILL.md`. Read that file and
follow it. Reuse guidance already read for this step. Repeat verification after
a relevant change. Independent reviewers always run their own checks.

Tool names differ between agents. Once per session, read the page for yours:
[Claude Code](references/tool-claude-code.md) or
[Codex](references/tool-codex.md).

Choose stack skills for the code being changed. Skip them for a text-only edit
or a file you only read. Use `typescript-best-practices` for TypeScript logic,
`react-best-practices` for React behavior, `ui-quality` for UI changes,
`tailwind-tokens` for Tailwind styling, `rust-best-practices` for Rust and
`tauri-best-practices` for Tauri integration.

## Rules that hold in every flow

- **One agent per session.** Never spawn agents unless the user explicitly requests it for this task.
  Use skills in this session. Independent tool calls may run in parallel.
  Never delegate recursively. Follow the [delegation limits](references/delegation.md).
- **Loops end.** Every loop follows [references/loops.md](references/loops.md):
  a pass/fail goal, and a stop after three failed tries.
- **Ask first** before a commit, push, deploy, new dependency, schema change,
  non-local database, or message to another person. Reversible local edits
  inside the approved scope need no question.
- **Evidence, not confidence.** Report a check as passed only if you ran it in
  this session. Say "not verified" for the rest.
- **Name the skills you used** and each principle that changed a decision, with
  the change.

## Report

Result first, then what changed, the real check results, what is not verified,
and the next step.
