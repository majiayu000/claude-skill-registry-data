---
name: challenge
description: >-
  Adversarial debate of an existing plan: three opposed lenses, every installed
  specialist its technology matches, and Codex when present. Rewrites the plan
  between rounds, asks what only you can settle, and ends with a validated /goal
  contract in .claude/goals/<slug>.md.
when_to_use: >-
  Use when a plan exists and its approach is still arguable, or when an earlier
  attempt failed. Not without a plan (kodflow-workflow:plan), nor when the steps
  are settled (kodflow-workflow:refine).
argument-hint: <plan slug|file|description> [--rounds N] [--no-codex] [--dry-run]
model: inherit
effort: medium
allowed-tools:
- Read(**/*)
- Glob(**/*)
- Grep(**/*)
- Bash(git status:*)
- Bash(git show:*)
- Bash(git diff:*)
- Bash(git log:*)
- Bash(git rev-parse:*)
- Bash(git ls-files:*)
- Bash(bash "${CLAUDE_PLUGIN_ROOT}"/skills/challenge/scripts/validate-goal-prompt.sh:*)
- Bash(bash "${CLAUDE_PLUGIN_ROOT}"/skills/docs/scripts/docs.sh:*)
- Bash(bash "${CLAUDE_PLUGIN_ROOT}"/skills/plan/scripts/artifacts.sh:*)
- Bash(command -v:*)
- Bash(wc:*)
- Bash(jq:*)
- Bash(date:*)
- Bash(mkdir:*)
- Bash(cp -n:*)
- Edit(.claude/plans/*.md)
- Edit(.claude/goals/*.md)
- Agent(*)
- Workflow(kodflow-workflow:panel)
- AskUserQuestion
- mcp__context7__*
- WebFetch(*)
- Bash(bash "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/detect-models.sh:*)
- Bash(codex exec:*)
- Bash(codex doctor:*)
---

# /challenge — debate the plan, lock the directive

<request>
$ARGUMENTS
</request>

A plan that has never been argued with is a first draft. This skill spends a
bounded number of rounds trying to break one, rewrites it between rounds, and
ends with a directive `/goal` can execute without re-deriving anything.

Four things make it worth running instead of just thinking harder:

- **The reviewers are independent.** They run as separate agents with their own
  context. A reviewer that shares your context agrees with you.
- **The lenses contradict.** An architect and an operator want different things
  from the same plan; where they disagree is where the plan is actually weak.
- **The specialists are mandatory, not optional.** Every installed specialist
  whose technology the plan touches joins the panel, and each must cite the
  documentation it checked before asserting how that technology behaves. A
  generalist cannot tell you that the API you planned against moved two releases
  ago; the specialist that just read the release notes can.
- **Difficulty becomes a question, not an assumption.** The moment the debate
  cannot settle something, you are asked — immediately, not in a summary at the
  end.

## Never

| Never | Because |
|---|---|
| start implementing the plan | this skill ends with a contract |
| settle a difficulty for the user, or keep it for the end | ask when it appears, three options, one recommended |
| defend the plan against an accepted objection | reviewers argue, the plan changes |
| drop an objection, accepted or rejected, from the record | it is what the next reader trusts |
| name a reviewer that did not run, Codex included, or leave out a matched specialist that is not installed | the plan went unreviewed from that angle |
| run more rounds than `--rounds` | the check of the last difference is not a round |
| delete a criterion or a verifier to satisfy the validator, or hand over what it refused | repair, three passes at most, then back to `/kodflow-workflow:plan` |
| pad the contract toward 4,000 characters | the shortest text that carries it |
| write in the project under `--dry-run` | the plan, the record and the contract stay in the scratch directory |

After a compaction, read `debate.md` again before the next dispatch, and the
`## Debate record` of the plan: it names the round, the state and the scratch
directory.

## This skill or refine

| Plan | Skill |
|---|---|
| approach still arguable, risk high or critical, or an earlier attempt failed | this one, which writes the contract itself |
| approach settled, or the plan already has `review: review` or `review: challenge:converged` | `kodflow-workflow:refine` |
| contract edited by hand | `kodflow-workflow:refine`, which checks it |

---

## Arguments

| Pattern | Action |
|---------|--------|
| `<slug>` | Debate `.claude/plans/<slug>.md` |
| `<path>` | Debate that file |
| `"<description>"` | Debate a plan given inline (structured first) |
| *(none)* | Debate the most recent `.claude/plans/*.md` |
| `--rounds N` | Cap the debate at `N` rounds (default 3, max 6); `--concurrency N` is accepted for it |
| `--no-codex` | Claude panel only, even if the Codex CLI is installed |
| `--dry-run` | Debate and show the directive; write nothing |
| `--help` | Print the help block and stop |

`--rounds` is how many times the plan may be argued and rewritten. Three is the
default because rounds four and beyond mostly re-litigate settled points.

## --help

```
════════════════════════════════════════════════════════════════
  /challenge — debate the plan, lock the directive
════════════════════════════════════════════════════════════════

Usage: /challenge [plan] [options]

  --rounds N        round cap (default 3, max 6)
  --no-codex        Claude panel only
  --dry-run         show the directive, write nothing
  --help            this help

Rounds stop early when a round produces no accepted objection.

Output: .claude/goals/<slug>.md — <= 4000 chars, validated by
        challenge/scripts/validate-goal-prompt.sh before you see it.
        Sections: CONTEXT OBJECTIVE SCOPE TASKS CONSTRAINTS
                  ACCEPTANCE VERIFY STOP

        Then one /goal line to type, which names that file.

Chain:  /kodflow-workflow:plan → /challenge → /goal
════════════════════════════════════════════════════════════════
```

**If the request is exactly `--help`:** print it and STOP.

---

## Phase map

| Phase | What | Module |
|-------|------|--------|
| 0 | Load the plan; refuse to debate nothing | this file |
| 1 | Detect the panel — which reviewers are actually available | `debate.md` |
| 2 | Rounds: argue → triage → ask → rewrite | `debate.md` |
| 3 | Compose the `/goal` directive | `prompt.md` |
| 4 | Validate mechanically, repair, re-validate | `prompt.md` |
| 5 | Hand over | this file |

---

## Phase 0 — load the plan

Resolve the argument to a plan: pass a slug or a path, quoted, or `-` when there
is none, to the finder, with this command alone in its call.

```bash
bash "${CLAUDE_PLUGIN_ROOT}"/skills/plan/scripts/artifacts.sh "<slug or path>"
```

It prints ROOT, SLUG, PLAN, CONTEXT, GOAL, ISSUE and GOAL_NEWER, one `KEY: value`
per line. Exit 3: nothing is found, and RECENT names the newest plans. Exit 2:
the argument is neither a name nor a `.md` path; say so and stop.

ROOT is only where the plan and the contract are. Read the code, and run every
command and verifier, in the current work tree (`git rev-parse --show-toplevel`),
even when ROOT is another folder.

Hand CONTEXT to the reviewers as a project record. A front matter field or a
section the plan lacks counts as empty: say so.

Read the project's constraint ledger too
(`CLAUDE.md` and `.claude/constraints.md`) — a plan that violates a recorded
`MUST` is wrong before any reviewer opens it, and that check costs nothing.
Same for the project's documents (the `ok` entries of
`bash "${CLAUDE_PLUGIN_ROOT}"/skills/docs/scripts/docs.sh compute`)
and the ADRs that concern the plan, each checked for a later ADR that amends or
supersedes it. A superseded ADR is replaced by the one in force; a partly
amended one is handed with its amendment, naming what of the earlier text still
holds. Hand them to every reviewer, and treat a
contradiction with one as a finding citing `file:line`. Every brief also
names the reference sources per technology topic of the plan (`debate.md`);
on a normed topic that source is the clause text at its version, probed first
(`../_shared/standards.md`), and an unavailable source is put to the user
before round 1, not debated around.

**If there is no plan**, do not invent one to have something to debate. Say so,
list the RECENT plans and point at `/kodflow-workflow:plan`. A description given inline is acceptable: structure it into
a plan first, in the format of `../plan/plan-template.md`, write it to
`.claude/plans/<slug>.md`, show it, and debate that.

An incident or a single decision with no plan is not debated: say so in one
line, answer it directly with at most two reviewers holding opposite positions,
and give a recommendation. No contract is written.

Read `../_shared/tracker.md` §1 only if the plan came from a `/feature` or `/fix`
subject — the debate outcome is worth a comment on that issue: the one the plan
or the request names, never the one of the checked-out branch by default.

## Phase 2 — each round is one Workflow call

Read `debate.md` first. Before round 1, write the `## Debate record` section in
the plan (state in progress, round, scratch path, panel); update it before you
ask the user anything and at the end of each round. Under `--dry-run` it goes in
the scratch copy. Then each round calls the Workflow tool with name
`kodflow-workflow:panel` and the arguments listed in its section 2.1, as an
object: it briefs every reviewer, runs them in parallel and numbers their
objections. `/challenge` is the user's request for that workflow. Dispatch the
reviewers by hand, one Agent call each, only when the tool is absent or the call
is refused or fails, and say so in the panel line.

## Phases 3-4 — the contract

Finish the Debate record and set `review:` in the plan first (`debate.md`,
"Recording"), then compose and validate as `prompt.md` says, with these commands.
The `Models:` line is copied from the plan; without one, resolve it:

```bash
bash "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/detect-models.sh
```

An existing contract is kept, then the new one is checked:

```bash
mkdir -p "<ROOT>/.claude/goals/.history"
cp -n "<GOAL>" "<ROOT>/.claude/goals/.history/<slug>-<date -u +%Y%m%dT%H%M%SZ>.md"
bash "${CLAUDE_PLUGIN_ROOT}"/skills/challenge/scripts/validate-goal-prompt.sh "<ROOT>/.claude/goals/<slug>.md"
```

## Phase 5 — hand over

Print, in this order:

1. **State**: `converged`, `rewritten-unreviewed` or `review-incomplete`, the
   rounds used, the reviewers who did not run.
2. **What changed** — the material differences between the plan that went in and
   the plan that came out, one line each. If nothing changed, say that plainly:
   a plan that survived three rounds untouched is a real result.
3. **What you decided** — each question asked and the option taken.
4. **What is still open** — objections accepted but deliberately not addressed,
   and why, and the findings of the last difference check.
5. **The contract**: its path, the validator's output and the `/goal` line, as
   the section "Hand over" of `prompt.md` gives them. The user types the line.
   Under `--dry-run`, print the contract itself and no line.

When the plan came from a tracked subject, offer to post the summary as a
comment on its issue. That is where the reasoning belongs for anyone who was not
in the room.

---

## Related

- `../plan/SKILL.md` — produces what this debates
- `../refine/SKILL.md` — the contract from a settled plan, without a debate
- `../feature/SKILL.md`, `../fix/SKILL.md` — where a debated plan's subject lives
