---
name: proceed-with-the-recommendation
tier: featured
description: "Executes a selected recommendation, or walks the user-approved plan or checklist in order. Use when the user picks an option, says go ahead with the recommended one, approves the plan, or asks to work through every item in a list of compatible actions. Route and verify each approved change before moving on. Hold any destructive step the user has not authorized. Standalone, with inline fallbacks. Guidance for all 7 Laws."
origin: https://github.com/naimkatiman/continuous-improvement
---

# Proceed With The Recommendation

## Overview

Use the user’s reply to determine the scope. A selection from alternatives authorizes a single direction. An approved plan may contain several compatible actions. Check the outcome of each authorized change before moving on.

## The 7 Laws (inline summary)

This skill is the execution engine for the continuous-improvement framework. Mirrored from `continuous-improvement/SKILL.md` so this file stands alone if that companion is not installed:

1. **Research Before Executing** — what exists, what constrains, what breaks, simplest path. If you can't answer, research first.
2. **Plan Is Sacred** — state WILL build / Will NOT build / Verification / Fallback before any edit.
3. **One Thing at a Time** — finish and verify one item before the next. No "also quickly add" drive-bys. Parallel only when items share no state.
4. **Verify Before Reporting** — "Done" requires actual output checked, not assumed. "Should work" is not verification.
5. **Reflect After Every Session** — what worked / what failed / what you'd do differently / rule to add / a genuine next action, if needed.
6. **Iterate Means One Thing** — one change → verify → next. Never bundle untested edits.
7. **Learn From Every Session** — capture patterns as instincts; corrections weaken, confirmations strengthen.

The Loop: `Research → Plan → Execute → Verify → Reflect → Learn → Iterate`. Skipped step = the step you needed most.

## Composition Map

This skill is the orchestrator for the other companions in this repo. It does not duplicate them — it calls them.

| Phase | Companion invoked | 7 Laws alignment |
|---|---|---|
| Pre-flight check that the files, plugins and MCP servers the list names exist | inline | Law 1: Research Before Executing |
| Plan restatement + tagging + routing decision | `superpowers:writing-plans` (if plan > 3 items or > 150 LOC) else inline | Law 2: Plan Is Sacred |
| Per-item specialist routing | `superpowers:*` / `simplify` / `schedule` / `loop` / `security-review` / `documentation-lookup` / `update-config` / `commit-commands:*` (see routing table) | Law 3: One Thing at a Time |
| Per-item verification | `superpowers:verification-before-completion` or inline smallest-check | Law 4: Verify Before Reporting |
| Long-running or autonomous execution (PRD-style, multi-iteration) | `oh-my-claudecode:ralph` if installed, else the inline story loop in the routing table | Laws 3 + 6 at scale |
| End-of-run reflection | Write a Reflection block + append to `~/.claude/instincts/<hash>/observations.jsonl` | Laws 5 + 7: Reflect, Learn |
| Iterate if user course-corrects | Restart from Phase 2 with the corrected list | Law 6: Iterate Means One Thing |

## When to Use

Use this skill when the immediately preceding turn offered a choice or proposed a plan, and the user responds to it. A number or label selects that option. “The recommended one” selects the uniquely marked recommendation. A bare “yes” with no clear referent needs one short clarification. If the user clearly approves a single proposal, proceed with it.

For an approved additive checklist, “do the whole list” means carry out its compatible steps in order. If “all” would combine mutually exclusive alternatives, ask which direction the user wants. Routine work inside an already chosen direction continues without a new menu. Any required permission still applies.

## Fast-Path: `--once` Mode

For single-item, low-risk confirmations, the seven-phase flow below is overkill — a long plan and retrospective can cost more time than the change. `--once` is an opt-in fast path that runs **Phase 1 (Pre-Flight) + Phase 3 (Execute) + Phase 4 (Verify) only**. Phase 0 (P-MAG), Phase 2 (Plan), Phase 6 (Reflect) and the longer completion summary are skipped. A change-caused verification failure can be repaired and checked once within the approved item.

### When `--once` applies

Invoke `--once` only when ALL of the following hold:

- The user approved **exactly one** item, either a single proposal or one selection from alternatives.
- The item is tagged **`safe`** in Phase 1 (not `caution`, not `needs-approval`).
- The item is fully verifiable with a single smallest check (one typecheck, one curl, one read-back, one command output snippet).
- The user explicitly added `--once` to the trigger or invoked `/proceed-with-the-recommendation --once`.

### Trigger phrases for `--once`

- `/proceed-with-the-recommendation --once`
- `/proceed --once` (a phrase this skill reads in a message; the plugin ships no `/proceed` command)
- "proceed once with that"
- "just do that one"
- Any standard trigger phrase plus the literal `--once` suffix anywhere in the user message

### What runs under `--once`

| Phase | Status under `--once` |
|---|---|
| Phase 0 — P-MAG | **Skipped.** Reason: single-item runs do not accumulate enough state to need a past-mistake gate; running it twice on the same surface within minutes is wasted ceremony. |
| Phase 1 — Pre-Flight | **Runs.** Restate the one item, tag it `safe`, route it. |
| Phase 2 — Plan | **Skipped.** Reason: a one-line item does not need a `docs/plans/` artifact. |
| Phase 3 — Execute | **Runs.** Route to the preferred skill or inline fallback. |
| Phase 4 — Verify | **Runs.** Smallest check, with the output snippet quoted verbatim. |
| Phase 5 — Iterate | If the change caused an ordinary failed check, fix the cause within the approved item and retry once. Report a remaining failure. Ask only if resolving it would change the outcome or require new permission. |
| Phase 6 — Reflect | **Skipped.** No Reflection block, no `observations.jsonl` append, no `Will NOT repeat:` carry-forward. |
| Phase 7 — User-facing close | **Skipped.** On success report `Done: <item>. Verified: <check + output>.` On failure report the unverified result. |

### Hard preconditions (refuse `--once` if any fail)

`--once` MUST refuse and fall back to the full flow if:

- More than one item was approved. Use the full flow for a multi-item run.
- The item is tagged `caution` or `needs-approval`. P-MAG is the gate that catches "we already broke this last week"; skipping it on caution-tagged work is exactly the failure pattern the gate was built for.
- The item touches `>3` files, `>150` LOC, or any of `.github/`, `bin/`, `lib/`, `src/`, `third-party/`. Those surfaces have explicit invariants (`verify:all`, the third-party vendor contract, the `.mts` build pipeline) that the seven-phase flow protects.
- The item is destructive (deploy, force-push, DB drop, secret rotation, file delete that is not a generated artifact). These always route through the full flow regardless of size.

If a precondition fails, emit one line: `--once refused: <reason>. Falling back to full proceed flow.` and continue with Phase 0.

### What you give up

`--once` trades the longer reflection for a short, verified report. Concrete losses per skipped phase:

- **No P-MAG read** — past mistakes from prior sessions are not surfaced. Acceptable on single-file safe edits; risky on anything touching code paths the operator has corrected before.
- **No Reflect block** — the run does not append to `observations.jsonl`. Mulahazah will not learn from this iteration.

`--once` is the right call when the work is genuinely smaller than the ceremony. For anything larger, the seven-phase flow is the discipline.

### Example

Prior turn (last item from a five-item recommendation block):

> 5. Run `npm run verify:docs-substrings` and confirm green before committing.

Operator: `/proceed --once`

Under `--once`, the entire response is two lines:

```
Routed to: inline (Bash). Item: "Run npm run verify:docs-substrings and confirm green." Tag: safe.
Done: ran `npm run verify:docs-substrings`. Verified: `OK docs-substrings: all 150 substring assertion(s) match their target files.`
```

The verification line completes the fast path.

## Phase 0: Acknowledge (Past Mistake Acknowledgment Gate / P-MAG)

First resolve the user's selection or the scope of their approved checklist. Use these three rules to carry relevant previous corrections into that work.

### Rule 1 — Acknowledge before context (right context from the beginning)

Run `node "${CLAUDE_PLUGIN_ROOT}/scripts/scan-past-mistakes.mjs"` (source: `scripts/scan-past-mistakes.mjs`) at the project root. Scan three surfaces for corrections relevant to the approved work:

- `~/.claude/instincts/<project-hash>/observations.jsonl` — last N (default 10) entries with `type: failure` or `correction` (legacy `event` field also matched for pre-2026-05-06 rows)
- `~/.claude/projects/<project-hash>/memory/feedback_*.md` — every file whose frontmatter declares `type: feedback`; the canonical home of the operator's named corrections (e.g. `feedback_past_mistake_gate.md`, `feedback_no_git_add_all_on_windows.md`)
- `<project-root>/CLAUDE.md` "## Past Mistakes" table rows (if present)

Pass `--json` for machine consumption, or override paths via `--observations <path>`, `--memory-dir <dir>`, `--claude-md <path>` (the auto-detection derives all three from the project root via the standard `<hash>` convention). If the script outputs `No prior mistakes recorded — proceed.`, all three surfaces were empty and Rule 1 is satisfied.

When a recorded correction affects the selected work, use its evidence: `Past mistake observed: <quote>. Source: <file:line>.` Omit unrelated history from the reply.

### Rule 2 — Clearance gate (don't proceed until the mistake is gone)

Hold an item only when the unresolved issue is a prerequisite for the selected work. For example, residue from a prior fix (a stale artifact still in use) can block the selected change, its required verification step was never run, or a `needs-approval` operation is required for this item. Report the precise dependency: `BLOCKED on prior mistake: <specific issue>. Required clearance: <action and evidence>.` Continue independent approved work. An unrelated queued approval or an unselected alternative stays outside this run.

### Rule 3 — Negative prompt (determine not to do it again)

For a relevant recorded failure, cite a specific prior session or file when using `Will NOT repeat: <pattern>`. Generic promises (“will not skip verification”) do not qualify. If there is no relevant record, omit this field and proceed.

When a relevant correction was recorded, use its evidence in any Phase 6 reflection.

## Phase 1: Pre-Flight (Law 1 — Research)

**If** the recommendation list references files, plugins, or MCP servers not obviously present in the current repo, **then** confirm each one exists before restating the list: read the file, and list the plugins and MCP servers the agent has installed. Otherwise skip.

For a decision composed under `wild-risa-balance`, resolve which option the user selected. Execute only the selected direction. Keep the other alternatives outside the plan. Apply the same rule when the user chooses one idea from an explicitly requested portfolio.

For an approved additive checklist, retain the item order and any exclusions. Carry out authorized routine steps without another confirmation. Identify any step that still needs a missing fact or explicit permission and ask for that directly. The later phases apply only to the approved scope.

## Phase 2: Plan (Law 2 — Plan Is Sacred)

If the list has **>3 items OR touches >150 LOC**, call `superpowers:writing-plans` to generate a bite-sized task breakdown. Save the plan to `docs/plans/YYYY-MM-DD-<slug>.md`.

Otherwise, state the approved change, its verification and the fallback. Include a past-failure note only when Rule 3 identified a relevant record.

Create a `TodoWrite` list mirroring the plan.

## Phase 3: Execute (Law 3 — One Thing at a Time)

For each approved item in its original order:

1. For a `needs-approval` item, stop that item and ask directly for permission. Independent items already approved as part of the same checklist can continue.
2. Match to a preferred skill via the routing table below; if not installed, apply the inline fallback. Never silent no-op.
3. Finish this item completely before touching the next. No "also quickly add" drive-bys — log them as deferred follow-ups instead.

### Routing Table (with Inline Fallbacks)

Run `node "${CLAUDE_PLUGIN_ROOT}/scripts/route-recommendation.mjs" "<item>"` (source: `scripts/route-recommendation.mjs`) to match a single recommendation item to its preferred chain + inline fallback. Default mode prints the matched row; `--json` for programmatic consumption; `--list` enumerates every row. The programmatic source of truth is `scripts/route-recommendation.routes.json` — the table below is the human-readable documentation that mirrors it. If they drift, the routes.json file wins.

Rows whose **Preferred skill** is not bundled with the `continuous-improvement` plugin carry a `(Reference behavior — does not require <skill>.)` marker on the fallback cell. The marker makes the soft-dependency contract visible at point of use: the inline fallback is fully self-contained and runs without that skill installed. Rows whose preferred skill ships with the plugin (`tdd-workflow`, `deploy-receipt`, `continuous-improvement`) carry no marker — the dedicated skill is always available.

| Recommendation type | Preferred skill | Inline fallback |
|---|---|---|
| Long-running / PRD-style autonomous execution | `oh-my-claudecode:ralph` | Split the PRD into stories, each with acceptance criteria a test, build or lint run can prove (`intent-driven-development` writes them), and run this skill once per story, highest priority first: prove each criterion with its own fresh run, commit that story alone, note what you learned, then take the next. A story that will not fit is split, never marked passed with a TODO, and the loop does not stop to summarise between stories. This plugin ships no loop script: for an unattended run use upstream snarktank/ralph or the host's `/loop` or `/goal`. (Reference behavior — does not require `oh-my-claudecode`.) |
| Implement feature / add capability | `superpowers:brainstorming` → `superpowers:writing-plans` | Restate goal → list 3 design options → pick one → outline files to touch → build. (Reference behavior — does not require `superpowers`.) |
| Fix bug / investigate failure | `superpowers:systematic-debugging` | Hypothesis → add logs/tests → reproduce → smallest fix → verify with the failing repro. (Reference behavior — does not require `superpowers:systematic-debugging`.) |
| Write tests / add coverage | `superpowers:test-driven-development` or `tdd-workflow` | RED (failing test) → GREEN (minimal code) → REFACTOR; one test, one behavior |
| Refactor / dead code cleanup | `simplify` | Find dupes/unused exports, delete in place, re-run type check and smallest test. (Reference behavior — does not require `simplify`.) |
| Over-engineering check on a diff | `simplicity-review` (bundled), in apply mode | Walk the reuse ladder (existing file, stdlib, native feature, installed dependency, one line) over the current diff, make one simplification at a time, rerun the existing tests unmodified after each one and undo any change that fails. Never flags input validation, data-loss handling, security, or accessibility. |
| Security review / auth audit | `security-review` | Scan for hardcoded secrets, unsanitized input, missing authz, SQL string concat, open CORS. (Reference behavior — does not require `security-review`.) |
| Code review before merge | `superpowers:requesting-code-review` or `code-review` | Read diff top-to-bottom, flag CRITICAL / HIGH / MEDIUM. (Reference behavior — does not require `code-review`.) |
| Verify before shipping | `superpowers:verification-before-completion` | Smallest check that proves correctness: typecheck + one test + one curl. (Reference behavior — does not require `superpowers:verification-before-completion`.) |
| Multiple independent tasks | `superpowers:dispatching-parallel-agents` | Launch N parallel `Agent` tool calls in one message; reconcile results after. (Reference behavior — does not require `superpowers:dispatching-parallel-agents`.) |
| Merge / close branch | `superpowers:finishing-a-development-branch` | Verify clean tree, rebase on main, green CI, open PR with summary + test plan. (Reference behavior — does not require `superpowers:finishing-a-development-branch`.) |
| Post-merge deploy receipt (auto-deploy projects) | `deploy-receipt` (companion in this repo) | Confirm deployed SHA == merge SHA via provider CLI, GitHub Deployments API, or version-endpoint curl, plus a 200 from a documented healthcheck. INCOMPLETE receipt blocks the merge from being reported as done. |
| Schedule a follow-up | `schedule` | Tell user the exact action + cadence; if no scheduler, write a dated TODO/memory entry. (Reference behavior — does not require `schedule`.) |
| Recurring poll / interval task | `loop` | Tell user the cadence + how to re-run manually. (Reference behavior — does not require `loop`.) |
| Library / API docs lookup | `documentation-lookup` | Use `WebFetch` against the official docs URL, cite what changed. (Reference behavior — does not require `documentation-lookup`.) |
| Frontend / UI design work | `frontend-design:frontend-design` | Build smallest vertical slice first, verify in browser before styling. (Reference behavior — does not require `frontend-design`.) |
| Settings / hooks / permission change | `update-config` | Edit `~/.claude/settings.json` with a minimal patch; restart session. (Reference behavior — does not require `update-config`.) |
| Commit and push | `commit-commands:commit` or `commit-commands:commit-push-pr` | `git add <specific files>` → commit with `type(scope): outcome` → push when asked. (Reference behavior — does not require `commit-commands`.) |
| Continuous-improvement analysis / instinct update | `continuous-improvement` (core 7-Laws skill) | Run the 7-Laws Reflection block manually; append to `observations.jsonl` |
| Spec-first contract before code | `agent-skills:spec-driven-development` | Restate the contract as a testable spec; downstream tests/code regenerate from it. (Reference behavior — does not require `agent-skills`.) |
| Source-first reading before writing | `agent-skills:source-driven-development` | Read the existing implementation top-to-bottom first; never write blind. (Reference behavior — does not require `agent-skills`.) |
| Curate context window before answering | `agent-skills:context-engineering` → `context-budget` | Trim irrelevant context; keep only the load-bearing files in scope. (Reference behavior — does not require `agent-skills`.) |
| Slice atomic increment with safe deploy | `agent-skills:incremental-implementation` | Smallest reviewable change; ship behind a flag if the full scope is too big. (Reference behavior — does not require `agent-skills`.) |
| Refine vague request into ranked options | `agent-skills:idea-refine` → `superpowers:brainstorming` | Compress N ideas to 1 with explicit scoring criteria. (Reference behavior — does not require `agent-skills`.) |
| Fan out N agents on isolated worktrees with shared contract | `superpowers:dispatching-parallel-agents` → `ruflo-swarm:swarm-init` | Use the swarm contract: fixed roles + base ref + shared contract test; reconcile results after. Freeze the candidate list and the contract test before the fan-out, halt instead of editing the contract mid-run, name the winner from the measured rubric, and merge nothing. (Reference behavior — does not require `ruflo-swarm`.) |
| Stream live observation of long agent runs | `ruflo-swarm:monitor-stream` | Push-based event log; poll fallback if the MCP server is offline. (Reference behavior — does not require `ruflo-swarm`.) |
| Visual regression / browser-level diff | `oh-my-claudecode:visual-verdict` | Playwright screenshot diff against staging baseline. (Reference behavior — does not require `oh-my-claudecode`.) |
| Multi-session retrospective across a sprint | `continuous-improvement` (core 7-Laws skill) | Record what worked, what failed and one next action if needed. If the goal is met, finish with the evidence. |
| Long autonomous run with quality gates | `oh-my-claudecode:ultragoal` → `oh-my-claudecode:ralph` | PRD-shaped autonomous loop with verify-between-iterations: the story loop in the first row of this table. (Reference behavior — does not require `oh-my-claudecode`.) |
| Product-management work (PRD, user stories, acceptance criteria, OKRs, experiments, personas, JTBD, lean canvas, market sizing, competitive analysis, meetings family, launch checklist) | Install phuryn/pm-skills via Claude Code marketplace — see docs/THIRD_PARTY.md | Out-of-band install (`claude plugin marketplace add phuryn/pm-skills` + the eight `pm-*@pm-skills` plugins). Inline fallback: keep the work shape (problem → user → goal → metric → scope; Given/When/Then per story; objective + 3-5 measurable KRs; we-believe / we'll-know hypothesis; TAM/SAM/SOM bottom-up; cross-cutting meetings agenda/brief/recap/synthesize) without depending on a specific routing target. |

## Phase 4: Verify (Law 4 — Verify Before Reporting)

Before moving to the next item, run the smallest check that proves correctness:

- Code change → typecheck + the one targeted unit test
- Migration → apply to dev DB, read back schema
- Config → parse + one consuming command
- UI → start dev server, visit the page in a browser
- API → one curl with expected status and body

Emit one line per item: `Done: <item>. Verified: <actual check + output snippet>. Routed to: <skill|inline>.`

"Should work" is NOT verification. If verification is impossible, explicitly mark the item as unverified and explain why — do not claim done.

**Verification is per-item and non-transitive.** A later item's broader check (e.g. an end-to-end test exercising a mid-stack route) never retroactively verifies an earlier item. If item #2 has a 3-minute typecheck and item #3 would exercise the same code path, you still run #2's typecheck before moving on. Coverage-at-the-suite-level is not a substitute for per-item proof.

## Phase 5: Iterate (Law 6 — One Change → Verify → Next)

If verification fails:
- Fix the smallest thing
- Re-verify
- Do NOT move on to the next item until this one is green

If the user course-corrects mid-loop, stop cleanly and restart from Phase 2 with the updated list. Never carry forward silently.

## Phase 6: Reflect (Laws 5 + 7 — Reflect, Learn)

When a reflection is requested or useful for learning from the run, use the Reflection block. Include a next action only when the evidence identifies useful unfinished work:

```
## Reflection
- What worked: <concrete behaviors that saved time or caught bugs>
- What failed: <concrete slips, skipped verifications, missed approvals>
- What I'd do differently: <specific change for next time>
- Rule to add: When <situation>, <action>. Evidence: <what happened, with a log time or file path>.
- Saved as: <instinct id, as ci_instincts or the file shows it> | not saved: <reason> | nothing to save
- Next action (if needed): <one evidence-backed next step; omit when the goal is met>
```

Save the rule before you print the block, with the Law 7 steps of the core `continuous-improvement` skill: check `ci_instincts` for a duplicate, call `ci_create_instinct` (or write `<id>.yaml` in the project's instinct directory), then confirm the id and write it in `Saved as`. A block with that line empty is not finished. If no rule would have caught the problem, write `None` and `nothing to save`.

Record only follow-up findings supported by the work. If the goal is met, record that and stop. A reflection does not automatically become a recommendation list, a user decision, or permission to expand scope.

If an `~/.claude/instincts/<project-hash>/observations.jsonl` exists, append this reflection as one JSONL line. This feeds the instinct system (Law 7) per the core `continuous-improvement` skill.

## Phase 7: End-of-Run Summary (User-Facing Close)

Give the verified outcome in one or two sentences. Name the check and its actual result. Mention remaining work when it matters to the user's goal. For a completed goal, finish without another menu.

Follow the user's steering preference. With milestone steering, continue the approved work until a milestone needs their decision. If a remaining choice would change the outcome and needs the user's judgment, show three concise alternatives when available. If fewer are viable, use only those. Mark exactly one option recommended and explain why it fits the goal. Treat the alternatives as separate paths. An approved checklist instead consists of compatible steps. Ask directly for a missing fact or required permission.

Choose the format that fits the task. Use WILD/RISA only for an explicitly requested broad portfolio. A verified result can stand on its own.

## Stop Conditions (Hard Halt)

Hold only the work that depends on a missing permission, an unanswered material decision or an unresolved prerequisite. Continue independent approved work. Prior-mistake residue still present can hold the affected item under P-MAG Rule 2. A destructive or external step still requires the applicable authorization.

Leave unrelated work outside the plan. If the user changes direction, stop the affected work and follow the corrected scope. If context is exhausted, hand off the current state.

### Definitions (close common rationalization routes)

- **Drive-by** = a change unrelated to the selected outcome. Necessary implementation and tests can involve files the user did not name. Respect explicit file and scope limits. Leave unrelated changes out.
- **Prior explicit authorization** (for destructive actions) = the user named the specific destructive action ("yes deploy to prod", "force-push the rebase", "drop the old table") in this turn or a prior turn. General urgency cues ("I'm in a hurry", "ship today", "just do it") are NOT authorization for any specific destructive action. Hold the affected step until authorized.
- **"Routed" item** = one that was successfully handled by a preferred skill. "Inline fallback" items are NOT second-class — they get the same verification and summary treatment.

## Scope and permission checks

- "I'll deploy to check" — run local verification instead
- "Skip verification for speed" — smallest check is 30 seconds; unacceptable shortcut
- "Batch these into one commit" — one concern per commit, always
- "Also fix this drive-by thing, it's only 3 lines" — log as deferred, do NOT silently implement
- Verify whether a proposed fix is necessary for the selected outcome and within explicit file limits.
- "User will probably be fine with me doing X" — X was not in the list
- "The later step will test this anyway" — no. Verification is per-item and non-transitive.
- "#3 will exercise the same code as #2 end-to-end, so #2's typecheck is redundant" — no. Run #2's typecheck before moving on.
- "User said they're in a hurry, that counts as authorization" — no. Urgency is not authorization. Hold the affected step.
- "I'll proceed past the needs-approval item since the user seems in a hurry" — hold that item and continue independent approved work.

## Common Mistakes

Common execution errors: (Stop Conditions and Red Flags above already cover the rest — `needs-approval` halts, drive-by edits, urgency-as-authorization, transitive-verification rationalization.)

| Mistake | Fix |
|---|---|
| Skipping verification on "easy" items | Every item gets the smallest proof. "Should work" is not verification (Law 4). |
| Adding new items not in the list | Log as deferred follow-up. Even one drive-by line is out of scope. |
| Treating alternatives as a checklist | Carry out the selected direction and leave the others untouched. |
| Asking for a new choice after a completed task | Report the verified result and stop. |

## Installation

```bash
mkdir -p ~/.claude/skills/proceed-with-the-recommendation
curl -L https://raw.githubusercontent.com/naimkatiman/continuous-improvement/main/skills/proceed-with-the-recommendation.md \
  -o ~/.claude/skills/proceed-with-the-recommendation/SKILL.md
```

Restart the Claude Code session so the registry picks it up. **No other plugins required** — the skill falls back to inline behavior for any specialist that is not present.

## Pairs best with (all in this repo)

- `SKILL.md` (core) — the 7 Laws of AI Agent Discipline; this skill is its execution engine
- `superpowers.md` — routing table the agent reads to pick a skill for each kind of task

Install them together for the full continuous-improvement experience, or use this skill alone — it is self-contained.

## Worked Example

A concrete trace covering the most-failed paths: a `needs-approval` halt, a verification failure-and-retry, and the Phase 7 close. Use this to calibrate output shape — don't copy the wording.

**Prior turn (an additive checklist of compatible actions):**
```
1. Add input validation to the /api/users POST handler
2. Drop the unused `legacy_users` table
3. Refactor the duplicated paginate() helper in lib/db.ts and lib/api.ts
```

**This turn (user):** “Do the checklist. Leave the table in place until I explicitly approve deleting it.”

**Phase 1 — Restated:**
```
1. Add input validation to /api/users POST  → safe → Inline fallback (security-review pattern)
2. Drop legacy_users table                  → needs-approval → STOP at this item
3. Refactor duplicated paginate()           → safe → Routed to `simplify`
```

**Phase 2 — Plan (inline, ≤3 items):**
- Item 1: WILL add zod schema for body, reject 400 with field-level errors. Will NOT change response shape on success. Verification: one curl with bad payload → 400. Fallback: revert if existing tests break. Will NOT repeat: shipping a POST handler without input validation the way `/api/orders` did 2026-04-15.
- Item 2: needs-approval — stop and ask the user before touching D1.
- Item 3: WILL extract `paginate()` to `lib/pagination.ts`, update both callsites. Will NOT change behavior. Verification: typecheck + the existing paginate unit test green. Fallback: revert if test count drops. Will NOT repeat: extracting a shared helper without diffing both callsite signatures first (the lib/api.ts vs lib/db.ts drift from this same example).

**Phase 3 — Execute item 1:**
Edit `routes/users.ts` adding zod schema. Run `curl -X POST .../api/users -d '{}'` → returns `400 {"errors":[{"field":"email","msg":"required"}]}`. ✓
**Phase 4 verification line:** `Done: input validation. Verified: curl bad-payload → 400 with field error. Routed to: inline.`

**Phase 3 — Execute item 2:**
HALT. Item 2 is `needs-approval`. Emit:
> Item 2 (drop `legacy_users` table) is destructive — D1 schema change. Need explicit "drop the legacy_users table" from you before I touch this. Continuing to item 3 in the meantime.

The user explicitly approved item 3 as part of the same checklist; it is independent of the blocked deletion.

**Phase 3 — Execute item 3:**
Extract `paginate()`, update callsites. Run `npx tsc --noEmit` → ❌ fails: `lib/api.ts` had a slightly different signature (`limit?: number` vs `limit: number = 20`). Phase 5 kicks in:
- Fix the smallest thing: keep the more permissive `limit?: number` signature in the extracted helper.
- Re-run typecheck → ✓ clean.
- Run the targeted unit test → ✓ green.

**Phase 4 verification line:** `Done: paginate refactor. Verified: tsc clean + paginate.test.ts → 1 passing. Routed to: simplify.`

**Phase 6 — Reflection (where useful):**
- What worked: stopping at item 2 instead of guessing on the destructive op.
- What failed: missed the signature mismatch in plan — should have grepped both callsites first.
- What I'd do differently: pre-check signature compatibility before extracting shared helpers.
- Rule to add: When extracting a helper used in 2+ places, diff the signatures first. Evidence: this session's failed `tsc` on item 3 (`lib/api.ts` vs `lib/db.ts`).
- Saved as: diff-signatures-before-extracting-helper
**Phase 7 — Close:** Input validation now returns HTTP 400 for a missing email, and the pagination test and typecheck pass. The `legacy_users` table remains in place pending the user's explicit authorization.
