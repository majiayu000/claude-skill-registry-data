---
name: review
description: 'Evidence-bound review of a PR, an MR, a branch, a local diff or a plan: every finding cites file:line and a counterexample, linters, build and tests run for real. The full level adds a manifest that a script checks before any approval.'
when_to_use: 'Use when a review must hold up before a merge: acceptance criteria traced to a test, normed or cross-service code, a plan gate (--plan <slug>), or a review-and-fix cycle (--loop, --full). For a quick bug pass use the built-in /code-review; for vulnerabilities only, /security-review; to find the cause of one bug, /kodflow-review:debug.'
argument-hint: '[<PR#>|!<MR>|<branch>|<path>|--staged] [--deep] [--loop [N]] [--plan <slug>] [--comment] [--full [--merge]]'
model: inherit
effort: high
allowed-tools:
- Bash(bash "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/review-setup.sh:*)
- Bash(bash "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/review-tiers.sh:*)
- Bash(bash "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/review-manifest.sh:*)
- Bash(bash "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/review-verify-manifest.sh:*)
- Bash(bash "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/route-agent.sh:*)
- Bash(bash "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/tracker-state.sh:*)
- Bash(git blame:*)
- Bash(git cat-file:*)
- Bash(git diff:*)
- Bash(git log:*)
- Bash(git ls-files:*)
- Bash(git merge-base:*)
- Bash(git rev-parse:*)
- Bash(git show:*)
- Bash(git status:*)
- Read(**/*)
- Read(/${CLAUDE_PLUGIN_ROOT}/skills/**)
- Glob(**/*)
- Grep(**/*)
- Read(//**/kodflow-review-[0-9]*/**)
- Edit(//**/kodflow-review-[0-9]*/**)
- Edit(.claude/plans/*.md)
- mcp__github__get_commit
- mcp__github__get_file_contents
- mcp__github__issue_read
- mcp__github__list_commits
- mcp__github__list_pull_requests
- mcp__github__pull_request_read
- mcp__github__search_code
- mcp__github__search_issues
- mcp__gitlab__get_file_contents
- mcp__gitlab__get_issue
- mcp__gitlab__get_merge_request
- mcp__gitlab__get_merge_request_notes
- mcp__gitlab__get_pipeline_job_output
- mcp__gitlab__list_issue_discussions
- mcp__gitlab__list_merge_requests
- mcp__gitlab__list_pipeline_jobs
- mcp__gitlab__list_pipelines
- mcp__gitlab__mr_discussions
- mcp__context7__*
- Agent(*)
- Workflow(kodflow-review:review-fanout)
- AskUserQuestion
- TaskCreate(*)
- TaskUpdate(*)
- TaskList(*)
- TaskGet(*)
hooks:
  Stop:
    - hooks:
        - type: command
          command: bash "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/review-stop-gate.sh
          timeout: 120
---

# /review — evidence-bound code review

Typed as `/kodflow-review:review`; the bare `/review` is a Claude Code command.

Every finding shows the code it rests on and a case that fails. Two levels:

| Level | When | What runs |
|---|---|---|
| **targeted** | the default, and any request for one pass, the worst bugs only, or named specialists | setup, the installed scanners, two to four reviewers, each finding read again against the cited code, a short table. No manifest, and never an approval |
| **full** | `--deep`, `--loop`, `--full`, or a change to security (authentication, authorisation, cryptography, secrets), a migration or a protocol | the same, on every file and every changed function or hunk, then the manifest, its verifier and the verdict |

The first line of every report: `Level: targeted; not run: <list>`, or
`Level: full, run <TS>; not run: <list, or none>`.
The list of a targeted review starts with "manifest, verifier".
When the change itself raised the level, say what in it did.

**Host.** Run this skill in the main session, which delegates the reviewers. When
it must be delegated whole, use `general-purpose` with `[general-purpose-ok]` in
the prompt, never `kodflow-specialists:developer-specialist-review`: its command
scope excludes the verifier, the build and the tests.

## The request

<request>
$ARGUMENTS
</request>

- `--help`: print the usage block of `output.md` and stop.
- `--plan <slug>`, or a path under `.claude/plans/`: read `scenarios/plan-gate.md`
  and stop there. No diff, no tools, no manifest; ignore the setup below.
- `--full`: read `full.md` first; it calls the steps below.
- Any other option: `output.md`.

Setup, run just before you read this:

```!
bash "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/review-setup.sh --session "${CLAUDE_SESSION_ID}" 2>&1 <<'KODFLOW_REVIEW_REQUEST'
$ARGUMENTS
KODFLOW_REVIEW_REQUEST
true
```

If a command is shown above instead of its output, run it once, with the request
on its standard input, and any short word when the session has no id. "Target not
found" for a request written as a sentence: run it again with the target alone, or
with nothing for the current branch. "Limited to <path>, from the first word" when
that word was only part of a sentence: run it again with nothing.

Below, `<Base>`, `<Head>`, `<Tree>` and `<Scratch>` are the values printed above,
`<run.env>` is the path on the last line, and `<TS>` is the name of the scratch
folder. Never compute a base, a head or a list of files again. The Bash blocks of
the other files start with `. <run.env>`, which gives the same values to the shell.

## Gates (they hold at every step)

1. No confirmed finding without `file:line` of code you opened, plus the
   counterexample of its category (input and wrong output, source to sink,
   interleaving, benchmark, contract difference). Weak evidence, or no place,
   moves it to Needs Verification with its severity; only a cited line that is
   absent or says the opposite, or a traced guard, cited by its `file:line`, that makes the
   trigger impossible, removes it, and the removal is logged.
2. A CRITICAL or HIGH in Needs Verification caps the score at 3 and blocks `--loop`.
3. No approval at the targeted level, and none at the full level unless
   `review-verify-manifest.sh` exits 0. Exit 1, 2 or 3: the verdict is
   INCONCLUSIVE and names the failed check.
4. Tool results come from `_table.tsv` and the `.out` files, never from memory.
   An absent tool is named and is not a pass.
5. A reviewer's report that is missing or whose status is not "complete" is an
   incomplete pass: brief it again, narrower and under a new name, or cover it
   yourself. The new report names the old one in `replaces` (`manifest.md`). Never
   read an incomplete pass as clean.
6. Nothing is posted without `--comment` or `--full`: answers and descriptions
   stay drafts. Nothing is merged without the user's go, `--merge` or an explicit
   instruction.
7. The repository is not edited by a review; fixes go to the plan, or to
   subagents under `--full`. Run files stay in `<Scratch>`.
8. A finding with more than one acceptable fix, or whose fix needs a new
   mechanism (store, queue, protocol step, background task), goes to the user as
   a question. The fixing agent never settles it; the report lists it as decided
   by the user or still open.
9. No mention of AI in anything posted, committed or titled. Secrets are masked
   in evidence and output.
10. `--no-poc`, a function left unread, a changed contract or a caller left out
    (`graph.md`), a missing tool that a CRITICAL-capable dimension needs and
    that nothing replaced, or a clause nobody could read
    (`../_shared/standards.md` section 3): INCONCLUSIVE. It is an honest result;
    use it rather than fill a gap.

After a compaction, read `<run.env>` again and the file of the step you are in.

## A targeted review

The other files number their steps; the numbers are given here.

### 1. Scope and intent (Phases 0-2)

- "Review not opened": give the reason and stop. Nothing to review is not a clean
  review; a base that was not found is INCONCLUSIVE, with the fetch that would
  make it reachable. Repeat the notes of the setup in the report.
- Read the issue whose number the reviewed branch carries (the head of the PR or MR,
  not the checked-out one when they differ), on the forge (body and
  comments), and the PR or MR with its linked issue when there is one
  (`forge.md`); `.claude/issues/*.md` whose `branch:` is the reviewed branch is the
  trail of a local subject. When that branch is not the checked-out one,
  `bash "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/tracker-state.sh --branch <branch>`
  prints it as `LEDGER <ref>:<path> | …`: read it with `git show <ref>:<path>`, the
  checkout may hold an earlier text. Keep every acceptance
  criterion word for word; when there is none, say so and invent none.
- Note the project's convention documents (CLAUDE.md of the root and the touched
  folders, CONTRIBUTING, REVIEW.md read at `<Base>`) and the threat model the
  repository records, or "none recorded".

### 2. Tools (Phase 3)

```bash
bash "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/review-tiers.sh --env <run.env>
```

Run it in the background: on a large project it outlasts the limit of a Bash call.
Go on with the callers, and read the table only once the command has ended; none, or an
empty one, means that it was cut short: start it again. It
runs the linters, the scanners, the build and the tests on the changed files and
prints the table. A `WARNING` it prints goes in the report; "the tree is not that of the
setup": run the setup again first. When the setup says "Third-party code", ask the user first and
add `--exec-approved` on a yes, `--no-exec` on a no, each time in this review; without a
yes, what would run that code is written `absent`. How to read a row: `deterministic.md`.

### 3. Callers (Phases 3.5, 3.7)

For each changed signature, type, key or flag, look for its callers in the whole
repository: a correct change that breaks one is HIGH or CRITICAL, with the
caller's `file:line`. Limits, coupled files and the full method: `graph.md`.

### 4. Reviewers (Phase 6)

Choose two to four: `kodflow-specialists:developer-executor-correctness` always, then
the specialist of each language, those with the most changed lines first, then security,
design, quality or shell by what the diff holds. A language left out by the limit is in
the `not run` list of the first line: "no specialist for <language>". A dimension named
in the request (`--security`, `--correctness`…) replaces this choice: only the reviewers
that own it. The router names the language specialists:

```bash
bash "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/route-agent.sh --skill /review --phase review --profile "<Scratch>/profile.json"
```

Read `dispatch.md` for the roster, the exit codes of the router, the domain
specialists, the brief and the call: the workflow `kodflow-review:review-fanout`,
or the dispatch by hand when it is not available. Each agent's definition pins its
model and effort; `general-purpose` takes them on the call, with
`[general-purpose-ok]`. A dimension belongs only to a reviewer that runs in this round.

Stay in your turn while a reviewer runs: one whose dispatcher has stopped cannot
hand its result back. Each writes `<Scratch>/reports/<name>.json`, never a file
in the repository.

### 5. Judge (Phases 7, 7.5)

Read `contract.md` for severity and confidence, `triage.md` for the outcomes.
Merge the duplicates, then open the cited code of every finding yourself. Log
each removal and each demotion with its line and its reason. "The search returned
nothing" proves neither a defect nor its absence. Check that a method "does not
exist" with `mcp__context7__query-docs` before writing it. A dimension said to be
clean without a cited line is unverified. A finding that `.claude/review-learnings.md`
lists as rejected by the user goes to the appendix with the line of that file, when it is the
same case: same code, same cause. Another case of the same category is judged as any other.

### 6. Report (Phase 9)

`output.md` for the layout: the `Level:` line, a table of the findings (severity,
`file:line`, failing case, fix), what needs verification, the tool table, the
questions of gate 8. When step 1 found criteria, one line for each: its proof
(end-to-end, double-only, none) and the test's `file:line`, by `passes.md` Phase 5.3. End
with "Targeted review: not an approval."

Last, at both levels and after the verifier, when `<Tree>` is not the repository:

```bash
bash "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/review-setup.sh --close <run.env>
```

## What the full level adds

1. **Every file and every change** (Phases 4-5): read `passes.md`. The path of
   each acceptance criterion and the conformance pass on normed code are in it. Check
   the CLAUDE.md files yourself (Phase 5.7) and write the result in
   `<Scratch>/reports/claude-md.json`: no reviewer does it. Hunks that are not functions:
   the list at the end of `manifest.md`.
2. **Callers and coupled files** by the whole of `graph.md`.
3. **All the owners** of `dimensions.md` that the diff concerns, and the domain
   specialists. Portability counts when the project targets several systems: a CI
   matrix, build tags, `#ifdef`, `cfg!`, or its CLAUDE.md (Phase 0.7). `--deep` runs
   three passes at once: the same reviewers under other names (`<name>-2`,
   `<name>-3`), the files in another order. A finding seen once goes to Needs
   Verification.
4. **The external tier**, when its tool is there: `tiers.md`.
5. **The manifest** (Phase 8), written from the facts, the tool table and the
   reports. Exit 1 lists what is missing: have that code read, and reported by
   whoever read it. Never copy a printed name into a report.

   ```bash
   bash "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/review-manifest.sh --env <run.env>
   ```

6. **The verifier.** Its exit code is the verdict's limit (gate 3):

   ```bash
   bash "${CLAUDE_PLUGIN_ROOT}"/skills/_shared/scripts/review-verify-manifest.sh --repo "<root of the repository>" --base <Base> --head <Head> --manifest "<Scratch>/manifest.json" --det "<Scratch>/det"
   ```

   `COVERAGE LISTED` means that the diff was listed, that each symbol has a line
   and a sentence, and that the tools ran. It says nothing of the quality of the
   reading: that judgment is yours. Format and checks: `manifest.md`.
7. **The verdict** (Phase 9): on a line of its own, exactly `Verdict: <value>`, APPROVE,
   CHANGES NEEDED or INCONCLUSIVE, then the score from 0 to 5 of `contract.md`. A Stop hook runs
   the verifier again on an APPROVE. Layout and plan file: `synthesis.md`.
8. **Fix patches** (Phase 9.5): for each finding to act on, a patch and a stable
   patch-ID in `.claude/plans/review-fixes-<TS>.md`, tried in a separate worktree
   when the project builds, else marked "proposed (unverified)". When that write is
   refused, keep the file in `<Scratch>` and give its path.

A diff over 30 files or 1500 lines: the budget section of `output.md`.

## The loop (Phase 10)

`--loop` runs one pass per call. A pass is a full review; its fixes go through
`/kodflow-workflow:refine review-fixes-<TS>` (the full path of the file instead when it
stayed in `<Scratch>`), whose `/goal` line the user types, and the pass ends there. The next pass is a new call by the user once the goal is met; `N`
counts those calls, and at `N` or beyond print what is open and ask. The plan file, in
`<Scratch>` when its write was refused, records the loop, the number of the pass and the
head it reviewed; the next one reads them there. The next pass keeps every reviewer and
reads the whole diff, the fixes marked as new code. The fix brief and the re-review:
`cyclic.md`.

No further pass is needed only when all hold:

1. no CRITICAL or HIGH confirmed;
2. no CRITICAL or HIGH in Needs Verification;
3. the verifier exits 0;
4. the verdict is not INCONCLUSIVE;
5. every tool that applies is green, or its result is explained; an absent one is named;
6. no CLAUDE.md of the touched folders and their parents is `needs-update`, and
   no project document is left false by the change.

## Delivery

`--comment` posts the findings and the answers on the PR or MR, as drafts
published once (`../_shared/tracker.md` section 7). `--full` commits, opens the PR
or MR, has the fixes delivered and watches it to the end: `full.md`. Without
either, everything stays local.

The same review as a generated workflow, where the host provides one:
[Claude](../../io.github.kodflow/projections/workflows/review-claude.md),
[Codex](../../io.github.kodflow/projections/workflows/review-openai.md),
[Perplexity](../../io.github.kodflow/projections/workflows/review-perplexity.md).
