---
name: author-issues
user-invocable: false
version: 5.0.3
description: >
  Issue-authoring contract for this repository's own forge (repo-internal,
  never distributed): reconcile the open backlog before proposing any issue,
  extend open scope instead of duplicating it, declare the surfaces and
  dependencies the parallel planner reads, ground every claim, and emit
  ready-to-run forge payloads. Triggers: "author-issues", "author an issue",
  "draft issues", "reconcile the backlog", "author the issue plan".
metadata:
  internal: true
---

# author-issues — how this repo's issues are authored

**Repo-internal** (`metadata.internal: true`): invoked by reference in this
repository's sessions (read this file and follow it); this skill governs issue
research and authoring on `gtrabanco/agentic-workflow`'s own forge and is
never offered to a target project — a target project's intake policy belongs
to its own charter and its own `.github/ISSUE_TEMPLATE/` forms.

## Turn contract

Load and verify the **canonical**
[Turn contract](../orchestration-envelope/references/TURN_CONTRACT.md) before
ending every turn; the **read-only profile** substitutes boxes 1–5 while only
the plan is being drafted. Skill-specific additions:

```
✓ The open backlog was reconciled this session (`gh issue list` + `docs/ROADMAP.md`
  both tables) before any new issue was drafted — the plan names what it
  extends, merges into or proposes to close, with each decision's evidence
✓ Every technical claim in a drafted body is grounded (`path:line`, a command
  and its observed output, or a citation filed where the repo keeps them) —
  what is not grounded is tagged `[HYPOTHESIS — MEASURE IN PILOT]`, never
  stated as fact
✓ Every drafted issue carries a machine-importable `## Surfaces` block printed
  by the emitter (never hand-written lane keys) and dependencies declared twice
  (prose `## Dependencies` + native `blocked-by`)
✓ No forge mutation ran (`create`/`edit`/`comment`/`close`) before the
  reconciled plan was presented to the owner and confirmed — mutations are
  fully determined by that confirmed plan, never by invention here
✓ Every drafted payload is rendered as the exact command with its
  `--body-file`, and the file's rendered content is shown beside it
```

Missing reference → STOP. About to end the turn with any box unchecked? The
turn is NOT done — complete the missing box first.

## When to use

- Before creating, refining or bulk-planning GitHub issues in this
  repository: "draft the issues for this direction", "plan the backlog wave".
- When a research session lands conclusions that need filing (`docs/research/*`)
  and the owner asks what should become issues.
- After a shipped change invalidates open scope, when issues must be extended
  re-scoped or proposed for closure.

Not for: per-issue verdicts ([`triage-issue`](../triage-issue/SKILL.md) owns
the verdict vocabulary and its evidence format), backlog reduction
([`issue-fold`](../issue-fold/SKILL.md) owns folds and close-with-evidence),
or execution planning ([`batch-scheduler`](../batch-scheduler/SKILL.md)
reads what this skill declares — it never writes it).

## Step 0 — Reconcile the live backlog (always first)

1. Read the open set and the in-flight state, with the guarded read for any
   body you will judge against:
   - `gh issue list --state open --limit 200 --json number,title,labels,state,updatedAt`
   - `gh pr list --state open` — an open PR carrying an issue's work is its
     live state; nothing drafted here shadows it
   - `runner forge-read issue <n> --comments` for each candidate issue whose
     scope may absorb the proposal (fences third-party text, strips hidden
     content — never re-derive a body from memory or search snippets)
   - `docs/ROADMAP.md` — both tables (`## Features`, `## Fixes`): each open
     issue's row, its status and its declared dependencies (the roadmap cell
     and the forge native relation must agree; a disagreement is itself a
     finding to report, not to silently prefer one side of)
2. Judge every proposal into exactly one reconciliation outcome, evidence
   recorded per proposal:
   - **Extends an open issue** — the work fits that issue's stated scope or
     its `## Surfaces`: draft an amendment (`gh issue comment` or
     `gh issue edit <n> --body-file`), not a new issue. Quote the scope line
     being extended; never widen an issue's Out of scope.
   - **Duplicate of an open issue** — same defect, same ask: propose keeping
     the better report and closing the other as duplicate in the plan (the
     close itself runs through `triage-issue`'s verdicts).
   - **Obsolete** — the current tree closes the issue's trigger, its target
     surface no longer exists, or its blocker landed: queue a
     `triage-issue` re-triage with the code evidence; propose closure with
     `--reason completed` (still reproduces?) or `--reason "not planned"`
     (superseded) in the plan, never executed here.
   - **New** — genuinely unfiled work: draft the payload (Process below).
3. Print the reconciled set compactly before drafting anything: one line per
   outcome (issue number, outcome, evidence pointer).

## Process

### 1. Ground every claim

- A claim about code carries `path:line` and, when it drives a scope
  decision, the command that proves it with its observed output pasted in the
  issue body.
- A claim from reading (prior art, measurement, upstream behaviour) carries
  its citation — and all citations of third-party work, academic references
  and prior-art attribution land in `docs/research/ATTRIBUTION.md` and the
  README's `## References` section, the two homes this repo keeps for them.
  An issue may cite them by pointer; a `skills/*.md` file never carries them.
- Anything not yet measured is marked `[HYPOTHESIS — MEASURE IN PILOT]`
  inside the claim's own sentence — an honest tag, never a bare guess
  plagiarised as fact (the ask-dont-infer rule,
  `skills/unit-lane/references/DESIGN.md`).

### 2. Declare surfaces the planner reads — through the emitter

- `## Surfaces` is required on every new or amended issue body, and it is
  never hand-written: `runner batch-scheduler --infer-surfaces <n>` prints
  the block to paste (for a drafted issue, run it after `gh issue create`
  and append the block via `gh issue edit <n> --body-file` — or paste the
  printed block into the draft when the emitter can resolve it from the
  proposal's named trees). `- surface-unknown` is the honest fallback; the
  planner degrades it visibly.
- Name disjoint file claims where you can: the planner serializes lanes that
  claim the same file (`file-overlap`), and an undeclared collision plans
  the wrong batches.

### 3. Declare dependencies twice, and make them agree

- **Hard blocker** (must land first): a `## Dependencies` prose row with the
  *why* AND the native `blocked-by` relation (GraphQL `addBlockedBy`). The
  native relation is authoritative — the prose row restates it, never
  replaces it.
- **Soft `Related`** (better first, not required first): the prose row only,
  with a checkable reason ("grammar lands before its first consumer"), never
  sympathy ("same area").
- Surfaces inside an active in-tree conversion name that conversion in their
  dependencies: the runner crate's TypeScript migration issue `#1045` is the
  live example — a drafted issue targeting a module under it declares
  `blocked-by` against the migration's own issue, read from the roadmap at
  authoring time, never from a memory of which migration is current.
- A dependency whose necessity waits on an undecided question is declared
  soft until the decision lands; flipping it to hard at plan time is
  recorded in the plan, with the triage comment that carries it.

### 4. Write the verify-on-main clause

Every drafted issue carries a `## Verify on main` section naming the
evidence the implementing agent must re-derive from the current tree before
starting (the sensors to re-read — `runner workflow-status`,
`runner batch-scheduler --no-state`; the state to confirm — the trigger's
counts, the surfaces that still exist). It keeps the issue honest against
work already landed: an issue whose clause no longer reproduces at head is
obsolete and routes back to Step 0's `Obsolete` outcome. Phrase it as
evidence to re-run, never as an implementation plan — the unit doc's
phases (`P1, P2, …`) belong to the lane, not to the issue.

### 5. Emit one payload per action

- Mirror the issue forms 1:1 (`.github/ISSUE_TEMPLATE/feature.yml` →
  Goal, Business value, In scope, Out of scope, Surfaces, Acceptance
  criteria, Dependencies, Open questions; `fix.yml` → What's broken,
  Detected in, Reproduction, Expected/Actual, Root cause, Surfaces,
  Acceptance criteria, Severity, Depends on).
- Render each proposed mutation as the exact command, body written to a
  `/tmp` scratch file first (`mktemp -d`), PowerShell-free plain Markdown,
  zero backslashes in paths:
  - `gh issue create --title "<title>" --label feature,needs-triage
    --body-file <path>`
  - `gh issue comment <n> --body-file <path>`
  - `gh issue edit <n> --body-file <path>`
  Never an inline `--body` or a quoted heredoc (they mangle backticks and
  fork the escaping onto the shell).
- A proposed close that carries a delivery condition (`closed as covered by
  #N`, `proceeds when #N`) is checked before it is written:
  `runner delivery-conditions --close-check <n>` — exit 1 means the cover
  is not landed; the payload states that in its route, it does not close.

## Output contract

Return exactly this block once per authoring session, after the payloads:

```
author-issues-plan@1
RECONCILED — new: <n> · amendments: <n> · duplicates: <n> · obsolete: <n>
<outcome> #<n> — <one line: what, why this outcome, evidence pointer>
PAYLOADS — <the exact gh commands, in the order they run, files beside them>
AWAITING — owner confirmation; no mutation ran
```

## Guardrails

Allowed: reading issues, PRs, roadmap and tree; drafting and amending issue
bodies; printing ready-to-run payloads; proposing closures with evidence;
extending an open issue's scope with a quoted basis.

Forbidden: creating or mutating forge state before the owner confirms the
plan; hand-writing `## Surfaces` lane keys (emitter only); opening an issue
that fits an open issue's declared scope; citing prior art inside a
`skills/*.md` file; encoding a migration, date or backlog fact as a
permanent rule in this skill — read it from the roadmap at authoring time;
implementing (units, branches, PRs) anything authored here; closing without
the delivery-condition check when a condition is recorded.

## Relationship to other skills

- [`triage-issue`](../triage-issue/SKILL.md) — owns the per-issue verdict
  vocabulary and the evidence format every proposed close routes through;
  this skill never re-triages, it files.
- [`issue-fold`](../issue-fold/SKILL.md) — the reduction pass that merges
  same-surface families; this skill drafts, folds belong to it.
- [`batch-scheduler`](../batch-scheduler/SKILL.md) — the consumer of every
  `## Surfaces` and dependency declaration; its findings
  (`prose-native-mismatch`, `cycle`) trip over exactly the drift this skill
  must not author.
- [`unit-lane`](../unit-lane/SKILL.md) — the lane that later consumes an
  accepted issue (`--from-issue <n>`); acceptance criteria written here are
  its frozen-input contract, so they are verifiable, never aspirational.

## Done when

- The reconciled set is printed with one evidence pointer per outcome, and
  every draft carries grounded claims, an emitter-shaped `## Surfaces`,
  twice-declared dependencies and a `## Verify on main` clause.
- Every payload is a runnable command with its `--body-file` beside it, and
  the plan ends at `AWAITING — owner confirmation` with no mutation run.
- Citations the repo keeps permanently are filed (or nailed to file in the
  payloads) at `docs/research/ATTRIBUTION.md` and the README's
  `## References`, never left inside a `skills/*.md` file.

→ Next: present this plan block to the owner; on confirmation run `/triage-issue <n>` for every proposal that needs a verdict
  · `gh issue create`/`edit`/`comment` payloads → the owner confirmed the plan and these run exactly as printed
  · `/issue-fold` → the reconciliation found foldable families instead of new scope
  · `runner batch-scheduler --no-state` → after the plan lands, to see which lanes the new declarations unblock
