---
name: feature
description: 'Open a feature as a tracked issue with checkable acceptance criteria, plus a branch
  named after it. Run again on the same subject to add what changed as a comment, never
  a duplicate.'
when_to_use: 'When starting something the project does not do yet, or when the discussion changes
  what it is. For wrong existing behaviour use kodflow-workflow:fix.'
argument-hint: <what the feature is> [--no-branch] [--local] [--status]
model: inherit
effort: medium
allowed-tools:
- Bash(git status:*)
- Bash(git show:*)
- Bash(git diff:*)
- Bash(git log:*)
- Bash(git rev-parse:*)
- Bash(git ls-files:*)
- Bash(gh repo view:*)
- Bash(gh issue list:*)
- Bash(gh issue view:*)
- Bash(glab issue list:*)
- Bash(glab issue view:*)
- Bash(jq:*)
- Bash(bash "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/detect-tracker.sh:*)
- Bash(bash "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/tracker-state.sh:*)
- Bash(git fetch origin:*)
- Bash(git remote set-head:*)
- Bash(git branch --no-track:*)
- Bash(date:*)
- Bash(ls:*)
- Read(**/*)
- Glob(**/*)
- Grep(**/*)
- Edit(.claude/issues/*.md)
- mcp__github__*
- mcp__gitlab__*
- AskUserQuestion
- Skill(*)
- Agent(*)
- mcp__context7__*
- WebFetch(*)
---

# /feature — open feature work, keep the trail

$ARGUMENTS

Two things must be true when this finishes: the feature is written down where
the project tracks work, and there is a branch whose name links it to that
record. Everything else is in service of those two.

Read `../_shared/tracker.md` before creating, commenting or branching — it owns
destination resolution, the comment protocol, the branch rules and the issue
template, and `/fix` follows the same ones. `--status` and `--help` do not need it.

---

## Arguments

| Pattern | Action |
|---------|--------|
| `<description>` | Open (or extend) the feature and cut its branch |
| `--no-branch` | Record it, do not touch git |
| `--local` | Force a local draft; do not contact any forge |
| `--status` | Show what is tracked for the current branch or subject, change nothing |
| `--help` | Print the help block and stop |

## --help

```
════════════════════════════════════════════════════════════════
  /feature — open feature work, keep the trail
════════════════════════════════════════════════════════════════

Usage: /feature <what the feature is> [options]

  --no-branch   record only, no git
  --local       local draft, never contact a forge
  --status      show what is tracked, change nothing
  --help        this help

Destination, first that answers:
  note store (an MCP server that can create and search notes) → GitLab issue → GitHub issue → .claude/issues/

Re-running on the same subject appends a comment. It never rewrites
the original body — that record is the point.

Next:   /kodflow-workflow:search (open points) → /kodflow-workflow:plan
        → /kodflow-workflow:challenge <slug> or /kodflow-workflow:refine → /goal
════════════════════════════════════════════════════════════════
```

**If the arguments contain `--help`:** print it and STOP.

---

## Phases

### 0 — Locate

Collected just before you read this; do not run it again. If a command is shown
instead of its output, run it once.

!`bash "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/tracker-state.sh || true`

Resolve the destination per `../_shared/tracker.md` §1, and check whether this
subject is already tracked per §3 — `BRANCH_ISSUE`, then the `LEDGER` lines,
then a search of the note store when there is one, then of
the open issues on the forge (not under `--local`). **Always search before
creating.** The state is that of the moment the skill loaded, and its `LEDGER` lines
are cut. When none of them is this subject, and after a branch change, run
`bash "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/tracker-state.sh --all`: it gives them all.

Found, and the same subject → this is a re-run, go to phase 4. Not found → phase 1.

### 1 — Make the feature describable

A feature nobody can test is not a feature, it is a wish. Before writing
anything, the description must carry:

| | |
|---|---|
| **What** | the capability, in one sentence, from the user's side |
| **Why** | the problem it solves — not "because it would be nice" |
| **Acceptance** | how someone else confirms it works, as checkable statements |
| **Out of scope** | what this deliberately does not cover |

If the argument gives you all four, use it. If it does not, **ask once** with
`AskUserQuestion` for the missing pieces — one question, options drawn from what
the codebase suggests, plus free text. Do not interrogate; one round, then work
with what you have and record the gaps under *Still open*.

Ambition check, once, briefly: if the feature as described cannot be verified,
say so and propose the smallest version that can. Then follow the user's call.

### 1.5 — Have the specialists check it

**Normed domain first** (`../_shared/standards.md`): probe the normative source,
build the conformance matrix for the clauses the feature touches, and put it in
the issue body. A specialist on a domain row gets the clause text and the
block of §7 in its brief.

**Mandatory whenever the feature touches a technology with an installed
specialist.** Read only the start of `../_shared/specialists.md`, from "## The table" to
"## Who delivers a change" (about 80 lines). Read "Briefing well" only when the
brief asks for a commit or hands over a standard. Dispatch every match in one
message.

The brief:

```
A feature is about to be opened. Judge it in <your technology>, not in general.

<what / why / acceptance / out of scope, verbatim>
<the files or packages it will touch>

Answer three things:
1. Does the platform already provide this? Name the API, flag or built-in if so
   — the cheapest feature is the one already written.
2. Are the acceptance criteria checkable in this technology? A criterion nobody
   can write a test for is the defect to catch now, not after implementation.
3. What will bite? The version constraint, the footgun, the thing that looks
   fine and is not.

Return `consulted` (documentation you actually checked) and `unverified`
(anything you could not confirm). A claim about this technology with an empty
`consulted` list is a memory claim — mark it.
```

What comes back changes the issue before it is published:

- **already provided** → say so and ask whether to continue. Opening work the
  platform already does is the most expensive mistake available here, and it is
  the cheapest to catch.
- **an uncheckable criterion** → rewrite it until it is checkable, or record it
  explicitly as a gap.
- **a version constraint** → into the body, with the source that says so.

Feature is prose, no technology named, no match: say so and continue. Do not
manufacture a match to have someone to ask.

### 2 — Show it before publishing

Print the exact title and body, in the form of `../_shared/tracker.md` §8 (the
project's issue template when it has one). Publishing is outward-facing and the
body is what a colleague reads first. Acceptance criteria follow the rule of §8:
a result and how to see it. Nothing is created before an explicit yes.

### 3 — Create

Note store and/or issue per `../_shared/tracker.md` §1. Only the local
destination also gets a ledger (§2), with a first `### <date> — opened` section.

Report the issue number and URL. If a note was written, report its id too — and
only if a tool call actually returned one.

### 4 — Extend (re-run)

The subject already exists. Nothing is rewritten.

1. Read the issue body and its comments (or the note, or the ledger) —
   what was already understood.
2. Determine what this run adds: a sharpened requirement, a decision, a scope
   change, an answered question.
3. **Nothing new?** Say so and stop. A comment that restates the issue is noise
   in the trail you are trying to keep readable.
4. Show the comment and the issue it goes to, and wait for a yes, as in phase 2.
   Then post it (§3 shape), and append a dated section to the note, or to the
   ledger for the local destination.

### 5 — Branch

Per `../_shared/tracker.md` §4: `feature/<iid>-<slug>` from the default branch,
without switching to it. Skip entirely under `--no-branch`.

### 6 — Hand off

Print `Issue #<iid>, branch <branch>.` (only what exists) and the closing line of
`../_shared/tracker.md` §8 (`Closes` or `Refs`), then only the rows that apply,
the first one recommended:

| State | Next |
|-------|------|
| Unknown technology or open question | `/kodflow-workflow:search "<the Still open items>"` |
| Ready to design | `/kodflow-workflow:plan "<title> (issue #<iid>, branch <branch>)"`, with `ledger <path>` in place of `issue #<iid>` for a local subject, and no `branch` when none was created |
| A plan exists and its approach is arguable | `/kodflow-workflow:challenge <slug of the plan>` |
| Small and obvious | dispatch the implementation subagent on `<branch>`; with no branch (`--no-branch`), first ask which one to use or to create |

Always give `/kodflow-workflow:challenge` the slug: with none, it debates the
most recent plan, which may belong to another subject.

---

## Guardrails

Everything in `../_shared/tracker.md` §5 and §8, plus:

| Action | Status |
|--------|--------|
| Open a feature with no acceptance criteria | **FORBIDDEN** — ask, or record the gap explicitly |
| Start implementing | **FORBIDDEN** — this skill opens work, it does not do it |
| Guess a note-store tool name | **FORBIDDEN** — absent means fall through to the forge |
