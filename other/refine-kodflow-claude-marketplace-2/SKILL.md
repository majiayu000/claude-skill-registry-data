---
name: refine
description: >-
  Turn a settled plan, an existing contract or a short description into a
  contract for /goal: `.claude/goals/<slug>.md`, checked by a program, each
  criterion paired with the command that proves it, then the /goal line to
  type. One or two changes need no file, only the line.
when_to_use: >-
  Use when the approach is settled and the work goes to /goal, or to check a
  contract edited by hand. Not to question a plan
  (kodflow-workflow:challenge), nor to make one (kodflow-workflow:plan).
argument-hint: "[<slug> | <path> | <description>] [--from-plan] [--slug <name>]"
model: inherit
effort: medium
allowed-tools:
  - "Read(**/*)"
  - "Read(/${CLAUDE_PLUGIN_ROOT}/skills/**)"
  - "Glob(**/*)"
  - "Grep(**/*)"
  - "Edit(.claude/goals/*.md)"
  - "Bash(bash \"${CLAUDE_PLUGIN_ROOT}\"/skills/plan/scripts/artifacts.sh:*)"
  - "Bash(bash \"${CLAUDE_PLUGIN_ROOT}\"/skills/challenge/scripts/validate-goal-prompt.sh:*)"
  - "Bash(bash \"${CLAUDE_PLUGIN_ROOT}\"/skills/_shared/scripts/detect-models.sh:*)"
  - "Bash(bash \"${CLAUDE_PLUGIN_ROOT}\"/skills/docs/scripts/docs.sh:*)"
  - "Bash(git rev-parse:*)"
  - "Bash(git ls-files:*)"
  - "Bash(date -u:*)"
  - "Bash(mkdir -p:*)"
  - "Bash(cp -n:*)"
  - "Skill(kodflow-workflow:challenge)"
  - "Skill(kodflow-workflow:challenge *)"
  - "Skill(kodflow-review:review)"
  - "Skill(kodflow-review:review *)"
  - "AskUserQuestion"
---

# /refine — from a settled plan to the /goal line

<request>
$ARGUMENTS
</request>

`/goal` reads no file: its condition is the text typed after it. This skill
writes the contract, proves its form with a program, and prints the line that
makes the work start from it. It implements nothing and leaves the plan as it is.

| Plan | Skill |
|---|---|
| approach still arguable, risk high or critical, or an earlier attempt failed | `kodflow-workflow:challenge`, which writes the contract itself |
| approach settled, or the plan already has `review: review` or `review: challenge:converged` | this one |
| contract edited by hand | this one, which checks it |

## Step 1 — Mode

One word or a path: pass it, quoted, to the finder. No argument: pass `-`. Run
it with this command alone in its call.

```bash
bash "${CLAUDE_PLUGIN_ROOT}"/skills/plan/scripts/artifacts.sh "<slug or path>"
```

It prints ROOT, SLUG, PLAN, CONTEXT, GOAL, ISSUE and GOAL_NEWER, one
`KEY: value` per line. Exit 3: nothing is found, and RECENT names the newest
plans. Exit 2: the argument is neither a name nor a `.md` path; say so and stop.

ROOT is only where the plan and the contract are. Read the code, and run every
command and verifier, in the current work tree (`git rev-parse --show-toplevel`),
even when ROOT is another folder.

| Argument and state | Mode |
|---|---|
| several words | DESCRIBE |
| PLAN found, and no GOAL or GOAL_NEWER 0 | COMPILE from the plan |
| GOAL found, and no PLAN or GOAL_NEWER 1 | CHECK: copy the contract to `.history` (command in step 5), check its CONTEXT against the code and validate it (step 5), repair only what the validator refuses, change nothing else |
| only CONTEXT found | stop: "research without a plan: run `/kodflow-workflow:plan --context=<slug>`" |
| one word or a path, nothing found | stop: "No plan or contract named <argument>", then the RECENT lines |
| no argument | the newest plan: name it, then the rows above |

- A stop is the end of the run: print the message and nothing else. A plan with a
  close name is for the user to choose, never for you.
- The context is read when there is one, never required.
- `--from-plan`: COMPILE even when the contract is the newer file.
- `--slug <name>`: the name of the contract in DESCRIBE. Without it, take three
  to five words of the description, in lower case, joined by hyphens. Run the
  finder on that name: when it is taken, choose another.
- `--full` means `--from-plan`; `--bare` and `--from-contract` mean the argument
  alone; `--lenses`, `--triplet`, `--square` and `--auto` do nothing. Say so in
  one line and go on.

## Step 2 — A small job: one line, no file

DESCRIBE with one or two changes: write no file. Find the command that proves
each change (`verifiers.md`), run it once and see it fail. Then print one line of
600 characters at most, in the user's language, then what only a person can
judge, if anything, and stop:

```
/goal <end state>: after the last change this conversation shows `<command>` with <expected result> and `<command>` with <expected result>; <what must not change>; or stop after 20 turns
```

Go on to the contract only for more than two changes, a normed domain
(`../_shared/standards.md` §1), or a risk the line cannot carry.

## Step 3 — Is it ready?

COMPILE only. Read the review, risk and status fields of the plan's front matter.

| Plan | Do |
|---|---|
| `review: review` or `review: challenge:converged` | compile |
| no review, risk low, medium or missing | compile, and say in one line that nobody reviewed the plan; say nothing of a missing review for a `review-fixes-*` plan, which comes out of a review |
| no review with risk high or critical, or `challenge:rewritten-unreviewed`, or `challenge:review-incomplete` | ask once: Debate it first, `kodflow-workflow:challenge` (recommended) / Review it first, `kodflow-review:review --plan <PLAN>` / Compile as it is |

A plan with `status: draft` is not approved: say it in the same line or question.

Compiling adds no criterion and no scope. A gap found while compiling is
reported to the user, not filled.

Two steps that contradict each other, or a step outside the Scope of the plan:
ask which side holds before writing. The answer is a line of CONSTRAINTS,
decided by the user.

## Step 4 — What binds the work

- `.claude/constraints.md`, if it exists: read it. The active C-NNN entries bind
  the work; an entry marked superseded does not. Copy the MUST and MUST NOT
  entries the work touches into CONSTRAINTS, with their ID. Same for the entries
  of CLAUDE.md.
- The project's documents that concern the subject (the `ok` entries of
  `bash "${CLAUDE_PLUGIN_ROOT}"/skills/docs/scripts/docs.sh compute`) and its
  ADRs. A contradiction goes in CONSTRAINTS with its `file:line`, and the user
  is told.
- Normed domain: each `Missing` row of the conformance matrix becomes a
  criterion with its clause, or a stated non-goal under Out. A BLOCKED row goes
  in CONSTRAINTS with the clause it waits on, and the user is told. No matrix
  and no source: stop as `../_shared/standards.md` §3 says.

## Step 5 — Write

An existing contract is copied before any change to it, in every mode:

```bash
mkdir -p "<ROOT>/.claude/goals/.history"
cp -n "<GOAL>" "<ROOT>/.claude/goals/.history/<slug>-<date -u +%Y%m%dT%H%M%SZ>.md"
```

Read `../challenge/prompt.md`, the one definition of the format, and
`verifiers.md`. Write `<ROOT>/.claude/goals/<slug>.md`:

| Section | COMPILE, from the plan | DESCRIBE, from the sentence and the repository |
|---|---|---|
| CONTEXT | Overview, absolute path of the plan | what the sentence says is wrong, checked in the code |
| OBJECTIVE | the end state of the title | the end state, one sentence |
| SCOPE | Scope, In and Out | In: files found by search. Out: everything else |
| TASKS | one per step, with its S-label | the smallest set of named changes |
| CONSTRAINTS | Constraints, Decisions taken by the user, BLOCKED rows, `Models:` line | rules of step 4, `Models:` line |
| ACCEPTANCE, VERIFY | rows tagged [final-state] | from `verifiers.md` |
| STOP | the fixed text | the fixed text |

- **`Models:` line**: copy it from the plan. Without one, write the whole line that
  `../challenge/prompt.md` gives, with the CLAUDE_TOP_UNGATED that
  `bash "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/detect-models.sh` prints.
- **A `review-fixes-*` plan**: one TASK per finding with its `file:line`, grouped
  by file when they do not fit. VERIFY comes from the Evidence line when it holds
  a command, otherwise from the project's test command. The patches stay in the
  plan, cited by path.
- **A plan in another layout**: map its sections by meaning.

Compare each statement of CONTEXT about the code (a file, a symbol, a value, a
behaviour) with the file it names: one search or one read each. A false one comes
first in step 6, with the `file:line` that contradicts it. In COMPILE and
DESCRIBE, correct it. In CHECK the text is the user's: leave it, and ask whether
to correct it.

Then run the validator:

```bash
bash "${CLAUDE_PLUGIN_ROOT}"/skills/challenge/scripts/validate-goal-prompt.sh "<ROOT>/.claude/goals/<slug>.md"
```

Repair what the FAIL lines name and run it again, three passes at most. Never
delete a criterion or a verifier to make it pass. Still failing: print the FAIL
lines, print no `/goal` line, and say what the plan lacks.

## Step 6 — Hand over

Print what the user must know first: the false statements of CONTEXT, the gaps,
the contradictions, the unreviewed plan, one line each. Then, last and in this order:

1. the absolute path of the contract, and of the former one in `.history` if any;
2. the output of the validator, verbatim;
3. the `/goal` line, as the section "Hand over" of `../challenge/prompt.md`
   gives it, with what only a person can judge below it. The user types the line:
   never start the work yourself.
