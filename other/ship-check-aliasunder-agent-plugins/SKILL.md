---
name: ship-check
description: >
  Run the full post-implementation review pipeline: PR review, fresh-eyes,
  code-quality, test-audit, bug-check and pr-monitor. Phases 1-5 run as
  dedicated agent types (ship-check plugin) with their source-declared skills — genuine fresh
  eyes with no inherited context. Phase 6 (pr-monitor) runs inline for user
  interaction. A report-only design pass reads the whole PR after Phase 5, and
  again in Phase 6 when code changed since. When a change touches a committed MCP
  tool list, the tool-definition reviewer runs after Phase 5 and again before
  each merge-ready verdict. When a change touches a document a person reads, the
  docs reviewer reads it as its readers at the same two points. A dedicated
  security auditor checks complete affected security surfaces after
  design/tool-definition/docs triage and before pushing.
  Use when asked to "ship check", "review pipeline", "full review", "run all
  reviews", or after implementation is complete and ready for review.
  NOT for: single-dimension review (use the individual skill), quick CI check
  (use pr-monitor), or post-merge cleanup (use land-task).
---

# Ship Check

Orchestrate the full review pipeline. Phases 1-5 dispatch **dedicated agent types**
from the ship-check plugin (not forks, which inherit this session's context) so each
reviewer approaches the code as a genuine stranger — no inherited context, no
authorship bias. In Claude Code, each agent preloads its review skill and fable-mode through
`skills:` frontmatter. Generated OpenCode agents load those skills with native
`skill({ id })` before starting. Reviewers load project conventions (CLAUDE.md,
AGENTS.md, CLAUDE.local.md) and vault memory independently.
Phase 2 (fresh-eyes) is the exception: it deliberately loads no conventions, no
memory, and no shell — only Read/Grep/Glob — so its pauses reflect what a newcomer
experiences, not what the project allows.

## Pipeline

```
Phase 1: ship-check:pr-reviewer          -> correctness, security, conditional checks
Phase 2: ship-check:fresh-eyes            -> stranger pauses (report only, no conventions)
Phase 3: ship-check:code-quality-reviewer -> convention compliance, readability (resolves Phase 2 pauses)
Phase 4: ship-check:test-auditor          -> test design, assertion quality, coverage gaps
Phase 5: ship-check:bug-checker           -> description-vs-code, SQL, type coercion, boundary
Design pass: ship-check:code-quality-reviewer -> whole-PR design (report only); again in Phase 6 when its trigger fires; once more per PR on offer when a later delta adds a function or branch
Tool-definition review (conditional): ship-check:tool-definition-reviewer
                                          -> MCP tool definitions, only when a tool-list file changed (the reviewer reports; triage fixes)
Docs review (conditional): ship-check:docs-reviewer
                                          -> each changed document read whole as its readers, with the project's docs guide, only when a document a person reads changed (the reviewer reports; triage fixes; you settle each long passage; other trims go to the user); again before each merge-ready verdict
Security audit (conditional): ship-check:security-auditor
                                          -> complete affected access/data paths, private findings, before the one push
Push the fixes (orchestrator)             -> one push carrying every phase's commits
Phase 6: pr-monitor (inline)              -> CI status, bot comment resolution, loop until a readiness verdict settles, stopped, merged or closed
Verification (conditional, orchestrator) -> the project's live test, run inside Phase 6 before its first merge-ready verdict,
                                          only when CLAUDE.local.md has a verification profile and the PR changes paths it lists
```

## Private security findings

Keep unfixed security findings and attack details in private session/Vault records
in EVERY mode, including comment mode and beyond-diff findings. This overrides all
public-finding, review-body and PR-comment instructions in this skill and pr-monitor.
Public output (PR bodies, reviews, comments, commit messages) says nothing about
the security audit: not that it ran, nor its profiles, auditors or coverage state.
The coverage state goes only in the private record and the chat report to the
user. Fix commits and PR prose describe the change and tests; disclosure follows
security-audit's "Keep findings private until fixed" boundary. Include this rule in
every phase, delta, triage and fix-handoff prompt that could post or commit.

## Attribution

Every piece of text the pipeline posts to a PR — inline review comments, review
bodies, PR-level comments, thread replies — MUST include the attribution footer.
This applies in ALL modes (default and comment), to ALL participants (phase agents,
orchestrator triage, pr-monitor replies).

**Comment footer format**: `\n\n---\n*🔍 ship-check · <component> · <model-id>*`

- `<component>` is the phase or role: `pr-review`, `code-quality`, `test-audit`,
  `bug-check`, `pr-monitor`, `triage` (for orchestrator inter-phase triage posts),
  `tool-definitions` (for the orchestrator's post of tool-definition review findings),
  `docs-review` (for the orchestrator's post of docs review findings in comment mode),
  `design-pass` (for the orchestrator's post of design-pass proposals in comment mode),
  or `ship-check` (for the orchestrator's other PR-level comments).
- `<model-id>` identifies the poster's exact runtime model. Resolve it by runtime:
  - **Claude agent mode:** the phase agent uses the model ID from its system context
    without its context-window or dated-build suffixes, such as `claude-opus-4-6`.
  - **Codex agent mode:** the orchestrator passes an exact model on every spawn and
    adds `Attribution model ID: <exact-id>` to the phase prompt. The phase agent uses
    that value verbatim. A Codex child never searches rollout files (Codex's session
    logs under `~/.codex/sessions/`) or infers a model from memory, parent prose,
    recency, cwd, or display name.
  - **OpenCode agent mode:** use the exact provider/model ID exposed by the child
    runtime or supplied by its dispatcher.
  - **Inline mode:** the poster uses the current session's exact runtime context. A
    Codex inline poster finds its own rollout file: the session log under
    `~/.codex/sessions/` whose `session_meta.payload.id` equals its
    `CODEX_THREAD_ID`. It then reads the `turn_context.payload.model` of the
    latest turn at or before the post. Use
    `session_meta.payload.base_instructions.provenance.model` only when that turn
    has no model and no later entry in the rollout file records a change of model.
  If the required source is missing, stop before posting and report the attribution
  blocker.
- **The orchestrator's own PR-level comments** (non-inline findings, deferred items
  posted via `gh pr comment`) follow the same runtime-specific model-label rule with
  component `triage` or `ship-check`.

A comment posted without a footer is indistinguishable from the repo owner's manual
comments and misattributes automated output to a human. Every `gh api` and
`gh pr comment` call in the pipeline includes the footer — no exceptions.

**Commit trailer format**: every commit a phase agent makes includes a `Ship-Check`
git trailer identifying the phase and the agent's model:

```
Ship-Check: <component> · <model-id>
```

Add this instruction to each phase dispatch prompt (phases 1, 3-5 — Phase 2 does not
commit):

```
When committing, add this trailer to every commit message, after the body and on
the line directly above any trailers the harness adds, with no blank line between
them, so git reads it as a trailer:
Ship-Check: PHASE_NAME · YOUR_MODEL_ID
Use the runtime-specific model label from the Attribution section for YOUR_MODEL_ID.
```

For Codex agent mode, also prepend the literal prefix `Attribution model ID: `
followed by the exact model passed to spawn, for example
`Attribution model ID: gpt-6.1-sol`. Never dispatch an unexpanded placeholder.

The harness appends its own `Co-Authored-By` trailer automatically; the `Ship-Check`
trailer supplements it with the phase and the agent's actual model, not the
dispatching session's. The orchestrator uses the same trailer with component
`design-pass` on a commit that applies only approved design-pass proposals
("Design pass" → When it runs), with component `docs-review` on each commit
of the docs review's triage fixes ("Docs review (conditional)", step 7), and with
component `triage` on every other inter-phase triage fix commit, so the docs
reviewer can tell a fact the pipeline removed from one the author removed.

## Copy and claims

Add this instruction to each phase dispatch prompt that can edit (phases 1, 3, 4 and
5) and to each delta review dispatch ("Pre-merge delta review"), next to the
attribution instruction, and to every prompt the orchestrator or pr-monitor writes to
hand a fix to another runtime.
The orchestrator follows it for its own inter-phase triage fixes, and pr-monitor for
its fixes and for bot wording suggestions:

```
Public prose and diagrams already on the base branch are established text. Fix a
wrong fact in it and report the fix. Never reword accurate established text for
style alone. For any other change to it, report the exact replacement and its reason
instead of making it.

A fact in a document is wrong when its reader, in a case they meet, would act on the
sentence and get a result it did not lead them to expect. Name the reader, the case and
what they would do differently. With all three, correct the sentence. With one missing,
leave the sentence and say which one is missing: code that has a case the sentence does
not cover (an internal lookup, a wrapped function, a fallback, a rare state) does not
make the sentence wrong.

In any text, before you add, qualify or cut a claim for a finding or a task, decide
what this document's reader needs and at what detail, whether the same accuracy fits
in fewer words, and whether the fact belongs in this document at all. Then extend
(add the fact at this document's level of detail), generalize (state the rule the
instances share), qualify (re-scope the claim itself), move it to the document or
comment that owns the mechanism, or delete it, and name that choice in the fix's report.
Never patch an over-claim by adding caveat sentences, and never add code-level detail
(data structures, log message names, test mechanics) because a finding or suggestion
lists it: a design or security document carries the design and its visible limits. A
reference the reader looks up entry by entry (a
settings table, an option or error-code list) takes the missing entry in its format;
a list inside a design or security document is not such a reference. When a fix carries the same
claim to sibling documents, judge each document's reader separately.

Never append to a passage that already runs longer than its siblings: restructure it
(split by subject; a short lead plus sub-bullets for parallel cases) and cut what its
reader would not miss. Add no note for setups older than the change unless following
the current doc would break a deployment or overwrite its settings. When text promises
more than the code keeps for malformed input, narrow the promise instead of adding a
refusal and an Errors entry, unless the input would damage data or a file's format.

Make each fix the way this dispatch makes fixes: a commit, or a recommendation when
the dispatch is report-only. A review phase or delta review edits no prose except text
its own code fix makes necessary: it returns each change this block asks for as a prose
proposal, as its skill's "Prose findings" section says.
```

## Before starting

1. **Check for a PR.** Run `gh pr view` on the current branch.
   - **PR exists**: record the PR number, branch name, and base branch. Proceed normally.
   - **No PR, and `--local` or `--report` was passed**: proceed in local review mode
     (see Local review mode below).
   - **No PR, no flag**: offer two options — create a PR first, or proceed in local
     review mode.
2. **Resolve the review base once.** Every phase diffs the same base. Record it as
   REVIEW_BASE, a full commit SHA, and put it in the dispatches for phases 1 and 3-5
   as a `Base: <REVIEW_BASE>` line; Phase 2 gets the file list built from it. NEVER
   use local `main` as the base: it can sit behind `origin/main` or already hold
   this branch's commits, and then every phase reviews the wrong files.
   - **PR mode:** fetch the PR's base branch and take the merge base.
     ```
     git fetch origin <base-branch>
     git merge-base origin/<base-branch> HEAD
     ```
   - **Local mode with `--diff <base>`:** `git merge-base <base> HEAD`.
   - **Local mode without `--diff`** (on a branch, on `main`, or on a detached
     HEAD): run these in order and stop at the first one that returns a commit
     other than HEAD. A base equal to HEAD gives an empty range, so move on to
     the next one.
     1. The same two commands as PR mode, with the default branch (usually `main`)
        as `<base-branch>`. On a branch this is where it left the default branch.
        On `main`, it is the last commit `origin/main` and HEAD share, so the range
        holds exactly the commits not pushed yet.
     2. On `main` or a detached HEAD only: `git merge-base <tag> HEAD`, with
        `<tag>` the last tag, which `git describe --tags --abbrev=0` prints. This
        covers `main` once every commit is pushed, the case where step 1 returns
        HEAD. Skip it on a branch: a branch whose step 1 returns HEAD has no
        commits of its own, and the tag range would review commits already on main.
     3. Neither gives a range (no tag, HEAD is the tag, or a branch with no commits
        of its own): ask the user for a base.

     Wrong: on `main` with three unpushed commits, reviewing every commit since the
     last tag. Right: reviewing the three unpushed commits.

   REVIEW_BASE is always a commit SHA that HEAD contains, so the review range
   `REVIEW_BASE...HEAD` holds exactly the commits HEAD added after it. This holds
   because, given a base that HEAD already contains, `git merge-base` returns that
   base (for a tag, the commit the tag points to); given any other base, it
   returns the last commit the two share. With `--inline`, run each skill as if its
   dispatch named this `Base:` line; with `--fork`, put the line in each fork's
   prompt.
3. Get the branch name (or "main" when reviewing main directly, or "detached HEAD
   at <short SHA>") — agents need this context in their briefing.

## Comment mode (`--comment`)

When `--comment` is active, the entire pipeline switches from fix-and-push to
review-and-comment. Each phase posts findings as inline PR review comments via `gh api`
instead of editing files. Phase 6 (pr-monitor) is skipped entirely — the pipeline is
reviewing a PR it isn't responsible for.

### Behavior changes

| Aspect | Default mode | Comment mode |
|--------|-------------|--------------|
| Findings | Phases commit code fixes and return prose proposals; the orchestrator decides the proposals and pushes | Post as inline PR review comments, prose included |
| Fresh-eyes (Phase 2) | Pauses flow into code-quality | Pauses flow into code-quality (no change — fresh-eyes never posts) |
| Phase 6 | Runs (monitoring loop) | Skipped |
| Phase sequencing | Sequential (each sees prior fixes) | Sequential (each sees prior findings to avoid duplicates) |
| Test-audit | Writes missing tests | Reports coverage gaps as comments |
| Design pass | First pass after Phase 5, final pass before the first merge-ready verdict, at most one extra pass offered later; triage may apply small design fixes | First pass only; one PR-level comment with every proposal (see "Design pass"); nothing applied |
| Tool-definition review | Triage, may fix; re-review before each merge-ready verdict | One PR-level comment with the reviewer reports' Defects and Unintended text changes lists (see "Tool-definition review (conditional)"); no re-review |
| Docs review | Triage, may fix claims, homes, order and format; you settle each long passage; other trims go to the user; re-review before each merge-ready verdict | One PR-level comment with the reviewer reports' Findings lists (see "Docs review (conditional)"); no re-review |
| Security audit | Conditional checkpoint after design/tool-definition/docs triage; private triage and fixes before the one push | Same checkpoint, report only; nothing about the audit is posted |
| Verification | Last in Phase 6 before the first merge-ready verdict; deploys and probes (see "Verification (conditional)") | Gate classification only, in the summary; nothing deployed, asked or written |
| Inter-phase triage | Runs `triage-finding` on every flagged finding before any fix of its own and before the next phase; fixes what it returns as `Fix` | Evaluates flagged findings, may post additional comments; `triage-finding` asks nothing |

### Dispatch prompt addition

When `--comment` is active, prepend this block to the posting phases' dispatch
prompts (Phases 1 and 3-5). Phase 2 remains report-only and never posts. The phase
prompt's `PR #<number>` gives the skills their PR_NUMBER. The design,
tool-definition and docs passes keep their own report-only dispatches; the
orchestrator posts their findings.

```
COMMENT MODE: Do NOT edit any files, commit, or push. Instead, collect all findings
and post them as a single GitHub PR review with inline comments. Follow the "Comment
mode" section in your preloaded skill for the gh api template. Skip the API call
only when you have 0 findings and 0 dismissals; with dismissals alone, post the
body-only review your skill describes.
Keep security findings private, including beyond-diff findings, and post nothing
about the security audit; this overrides the posting rules above.
Repo: OWNER_REPO
Append a footer to the review body AND every inline comment body using the
runtime-specific model label from the Attribution section:
\n\n---\n*🔍 ship-check · PHASE_NAME · YOUR_MODEL_ID*
```

In Codex agent mode, put the populated `Attribution model ID` line from the
Attribution section before this block.

### Verify the tree stays clean

Comment mode is a promise that the pipeline leaves the repo untouched — but review
agents carry Edit/Write tools and can drift back into fix-mode habits despite the
dispatch instruction. Run `git status` after EVERY comment-mode phase, before
triage. If the tree is dirty: stop any running phase, show the user the diff, and
ask how to dispose of the edits. Do not assume the review agents produced them — a
dirty tree can equally be a concurrent session working in the same checkout (e.g.
the PR author applying fixes for the very findings the pipeline just posted, which
looks identical to an agent violating comment mode). Never dispatch the next phase
against a contaminated tree — its file reads and line anchors would reflect
uncommitted edits rather than the PR head, producing wrong or missing findings.
Treat an agent report of "no files edited" as a claim to verify, not a fact — and
treat a dirty tree as a claim about the agents to verify, not a verdict.

The same check guards every dispatch whose reviewer must not commit: a
`Mode: report-only` dispatch ("Dispatch mode") as well as a comment-mode phase and
the design pass. Record `git rev-parse HEAD` before the dispatch; when the reviewer
returns, and before applying any recommendation, check that `git status --porcelain`
prints nothing and HEAD is unchanged, and stop on either. A tree and HEAD check
cannot see an edit the reviewer made and reverted; when the run's native events are
available, search them for edits, pushes or posts as well.

A related hazard: the checkout itself can change out from under the pipeline
(branch switched, work moved to a worktree). If the PR branch is no longer checked
out where the pipeline started, pin a dedicated detached review worktree at the PR
head (`git worktree add --detach <path> origin/<branch>`) and point subsequent
phases at it. Remove that review worktree when the PR is merged or closed, or the
user stops the pipeline: where the `land-task` skill is installed, name the worktree to
its `own` command, which carries the exact command line; otherwise run
`git worktree remove <path>`. Never use `--force` around a refusal; report it.

### Non-inline findings still land on the PR

Not every finding anchors to a diff line — beyond-diff findings, file-level or
repo-level issues, and orchestrator triage deferrals. Except for private security
findings, these must still be visible on the PR itself, not only in the chat
transcript. Sub-agents include what they can in their review body (e.g. a "Findings beyond the diff" section), but **ensuring
coverage is the primary agent's responsibility, not the sub-agents'**: in default
mode, verify and post as part of Phase 6 (pr-monitoring); in comment mode (Phase 6
skipped), verify after design/tool-definition/docs triage and the security checkpoint, and post
anything missing before the final summary. Post via `gh pr comment` /
`POST /repos/{owner}/{repo}/issues/{n}/comments` — include the attribution footer
(see Attribution section above). A finding that exists only in agent output is
invisible to anyone reading the PR.

**Keep the posting command plain.** A sandboxed session (a Claude Code worktree
session, for one) refuses a command it cannot analyze, and each refusal costs a
retry:

- **Never build the body with `$(…)`** — no `"$(cat file)"`, `$(printf …)`, or
  `$(jq …)`. Write the body text directly in the command.
- **When the body mentions `git` (a git command, or the word itself), holds both
  backticks and an apostrophe, or the sandbox refuses the call once, post from a
  file instead.** Write the comment, footer included, to a file with the
  file-write tool, then post it as its own command:
  ```
  gh pr comment NUMBER --body-file /absolute/path/comment.md
  ```
  Write the path out in full, not through a shell variable. Put the file in
  your session's scratchpad directory when the runtime gives you one;
  otherwise put it in a `probe-pr-NUMBER/` folder directly under `/tmp`, for
  example `/tmp/probe-pr-642/comment-deferred.md`. The `probe-` prefix marks the
  file as a throwaway posting copy: once posted, the PR holds the text.
- **Not a reason to switch:** backticks in a single-quoted body
  (`--body '…'`). The sandbox accepts that call. Inside double quotes the shell
  runs backticks as commands, so never put a body holding backticks in double
  quotes. An apostrophe ends a single-quoted body, so a body holding both
  backticks and an apostrophe takes the file route above.

### Orchestrator setup

Before dispatching Phase 1, resolve the **repo identifier** for `gh api` calls:

```bash
gh repo view --json nameWithOwner -q .nameWithOwner
```

Pass it as `Repo: owner/repo` in the dispatch prompt. Claude and OpenCode agents use
their runtime-specific model source for the footer. In Codex agent mode, the
orchestrator also passes the exact attribution model ID resolved before Phase 1.

## Local review mode (`--local`)

When no PR exists — direct pushes to main, pre-PR work, or reviewing a commit
range — the pipeline runs in local review mode. It starts without asking when no PR
is found and `--local` or `--report` was passed, and also when the user accepts it
from the startup offer ("Before starting", step 1).

In local mode, read `${CLAUDE_SKILL_DIR}/references/local-review-mode.md` before the
first dispatch. It holds the "Behavior changes from PR mode" and the "Dispatch prompt
changes" that later steps name. When the runtime left `${CLAUDE_SKILL_DIR}` unreplaced in a
path, put the folder this `SKILL.md` was read from in its place.

When `--report` is NOT set and the changes are on a feature branch, agents still fix
and commit normally — local mode only implies `--report` when reviewing main directly
or a detached HEAD (fixes there require explicit intent, and commits on a detached
HEAD belong to no branch).

## Phase discipline

1. **All 6 phases run by default.** The orchestrator NEVER skips, refuses, or
   short-circuits phases based on its own assessment of the PR's content. This
   includes PRs that only change CI/CD workflows (`.yml`), IaC, Dockerfiles,
   configuration, or documentation — **CI/CD and IaC are reviewable code**, not
   boilerplate to wave through. Each phase determines its own scope and exits
   cleanly when nothing is applicable; the orchestrator dispatches unconditionally.
   Only the user can skip phases — via `--skip` or `--only`.
   **The tool-definition review is conditional.** It runs only when its
   gates find a changed tool-list file — a fact git and the plan script
   (`surface-diff.ts --plan`) decide (see "Tool-definition review (conditional)").
   NEVER skip it on your own reading of the change; only `--skip tool-definitions`
   or an `--only` list without it turns it off.
   **The docs review is conditional.** It runs only when its gate lists a
   document a person reads among the changed files, a fact git decides (see
   "Docs review (conditional)"). NEVER skip it on your own reading of the change;
   only `--skip docs-review` or an `--only` list without it turns it off.
   **The design pass runs like a phase.** Its first pass runs every time; its final
   pass runs on its own trigger, and one more may be offered once per PR (see
   "Design pass"). Only `--skip design-pass` or an `--only` list without
   `design-pass` turns it off.
   **The security checkpoint is conditional.** Inspect behavior and call paths as
   "Security audit (conditional)" says. A matching boundary requires a dedicated
   audit unless `--skip security-audit` or an excluding `--only` was requested.
   **The verification step is conditional too.** It runs only when the project's
   `CLAUDE.local.md` has a `## Verification profile` and the profile's gate script
   finds an artifact change or a local change (see "Verification (conditional)"). NEVER skip it on your
   own reading of the change; only `--skip verification` or an `--only` list without
   `verification` turns it off.

2. **Each phase handles its own scope.** If a phase detects nothing in scope, it reports
   that nothing was in scope and exits cleanly. Its skill sets the wording, such as
   "0 files in scope" or test-audit's "0 test files, 0 testable files changed —
   nothing to audit". The orchestrator reports this result, not its own judgment.
   A "0 findings" result from a dispatched agent is a valid outcome — it is never
   a reason to have skipped the dispatch.

3. **Phases run sequentially.** Each phase reviews the code *after* the previous phase's
   fixes are committed. Never parallelize review phases. Phase 2 (fresh-eyes)
   writes nothing, but it runs before Phase 3 (code-quality) so the pause list exists
   when code-quality starts.

4. **Phases commit; only the orchestrator pushes.** Every phase agent, delta
   review agent and triage fix commits without pushing. The orchestrator pushes
   the phases' commits once, in "Push the fixes" after the tool-definition,
   docs-review and security-audit triage.
   In Phase 6, pr-monitor pushes the fixes it makes, and the orchestrator pushes
   each delta review's fixes ("Pre-merge delta review", step 5). Each push to a PR
   branch starts CI and every review bot (the `synchronize` event), so a push from
   each committing phase (1, 3, 4 and 5) would start up to four bot rounds on code
   the next phase is about to change.

5. **The orchestrator never parrots sub-agent labels.** When a phase returns flagged
   findings, evaluate each one independently using inter-phase triage (below). A
   sub-agent's "low-risk" or "low-confidence" label is input to your assessment, not
   a disposition you relay.

## Inter-phase triage

After each of Phases 1, 3-5 and each design pass completes, triage every flagged
finding BEFORE launching the next phase and BEFORE applying any fix of your own.
A phase agent's committed fixes are its own; the orchestrator's triage covers what
the phase flagged. A phase's `Prose proposals` are not flagged findings: decide them
as "Decide the prose proposals" below says, at the same point. A report with nothing
flagged and no prose proposal needs no triage. Phase 2
(fresh-eyes) produces pauses, not findings — no triage needed.

### Procedure

Call **sequential thinking** for each flagged finding. This is not optional: the call
is the checkpoint that stops you relaying a phase's verdict unchecked. Write each call
as short notes: the facts you checked and your decision, one line each; never paste
your reasoning into it. Note the finding, the evidence you checked and its
disposition.

1. **Read the flag category** from the phase output. Sub-agents categorize each flagged
   finding as: `uncertain diagnosis`, `complex fix`, `needs design decision`,
   `pre-existing gap`, or `unevidenced or low-cost`. Code-quality's proposals (fixes it
   reverted because they would change behavior) and test-audit's production bugs carry
   the first four of these categories. Whatever the category, ask first what the
   finding asks for: a fix to a **defect** (code wrong for what its own contract
   covers, whatever today's callers do) stays in its category; **new handling** for a
   scenario outside that contract with no evidence that the scenario is realistic (a
   traced code path, the owner's recorded usage, an issue, or a documented workflow),
   or for one that costs little when hit, is re-categorized `unevidenced or low-cost`
   before the matrix is applied. A
   security finding's scenario is the attacker's cheapest path, which counts as
   evidence, so a security finding is never re-categorized. For an audit finding
   that an outside researcher would not file (it needs the user's own machine
   setup, or crafted input the project neither creates nor recommends), the fix's
   effort includes the re-audit pair it triggers, not its lines alone; a finding
   is skipped only when it is high effort, very unlikely in real use, and loses no
   data and is no actual vulnerability. An actual vulnerability with a small fix is
   fixed.
2. **Verify effort claims before applying the matrix.** When a finding is flagged as
   `complex fix`, don't take the sub-agent's effort estimate at face value. Grep for
   actual call sites and usages. "Would change every call site across the codebase"
   has turned out to mean "one call site, one-line fix." A 10-second grep prevents
   deferring a 30-second fix.
3. **Apply the triage matrix** to categorize each finding. When `triage-finding`
   is available (step 5), the matrix names the disposition you expect it to
   return, and its result, not the matrix, decides what you fix:

   | Category | Fix | Action |
   |-----------|-----|--------|
   | Uncertain diagnosis | Trivial (< 5 lines, no interface change, no behavioral risk) | Fix — safe even if diagnosis is wrong |
   | Uncertain diagnosis | Complex or risky | Defer to user |
   | Complex fix | 10 lines or fewer, no interface change (after grep — step 2) | Fix — the sub-agent overestimated |
   | Complex fix | More than 10 lines, or an interface change | Defer to user |
   | Pre-existing gap | Trivial (< 5 lines, no interface change, no behavioral risk) and mechanical | Fix — the PR revealed the gap |
   | Pre-existing gap | Non-trivial or scope question | Present to user — they decide scope |
   | Unevidenced or low-cost | Any size | Defer to user — triage makes no edit itself; `triage-finding` logs an unevidenced scenario that fails safe when hit, with the evidence it searched, and asks the user about one that fails unsafe |
   | Any | Needs design decision | Always defer to user |

4. **For fixes** (`triage-finding`'s `Fix` results, or the matrix's fix rows when
   that skill is unavailable): read the relevant code, apply the edit, run tests, and commit
   with the trailer `Ship-Check: triage · <model-id>` (Attribution). A
   fix for a production bug test-audit reported also adds a regression test for
   that bug, in the same commit. Do not push: "Push the fixes" pushes after Phase 5,
   and in Phase 6 the delta review's push ("Pre-merge delta review", step 5) or
   pr-monitor's next push carries the commit.
   **In comment mode**: keep security findings private; for other findings,
   instead of editing, post a separate inline comment on the PR
   for each triage fix — use the same `gh api` review template. Mark these as
   orchestrator triage findings so they're distinguishable from phase findings.
5. **Triage every flagged finding now, before the next dispatch and before any
   fix of your own.** Findings are triaged as they occur, never held for the final
   summary: a deferral held back is a decision the user didn't know they were
   sitting on, and a fix made before triage is how a point-fix loop starts. When
   the runtime's skill list names a `triage-finding` skill (a separate skill,
   outside this plugin, that decides each review finding's outcome), run it once
   per report on every flagged finding, whatever its step 3 row, and let its
   result decide the fix. Pass it the run's mode and what the run may do,
   from this table; `--report` wins over every other row, and the last row wins
   over the edit rows:

   | Run | Mode to pass | What the run may do |
   |---|---|---|
   | PR, default | PR | edit and commit |
   | `--comment` | comment | post PR comments |
   | `--report`, with or without a PR | `--report` | report only |
   | Local, on a branch | local on a branch | edit and commit |
   | Local, on `main` or a detached HEAD | local on `main` or a detached HEAD | report only |
   | Any run whose orchestrator's own model is outside Anthropic and OpenAI | report only (the orchestrator's model) | report only |

   Before applying a batch of triage fixes, when the project keeps a task board,
   check it for a card covering the same change; report each overlap and apply the
   rest. Act on each result before dispatching the next phase:
   - `Fix` (the caller applies the fix): apply it as step 4 says, sweeping the
     sibling surfaces and adjacent claims of the same class in the same commit, with
     the regression test for a production bug test-audit reported. Once applied,
     count it as a triage fix (step 6). The tool-definition and docs re-reviews
     hold a `Fix` instead of applying it ("The re-review", step 5, in each
     section).
   - `Recommended fix` (the fix described, returned when the run may not edit):
     list it under Deferred with the change it describes, and ask nothing about it.
     Never count it as fixed.
   - A logged dismissal (`False positive (logged)` or `Logged: not worth doing`):
     count it under Dismissed with its evidence.
   - `Already done` (with the PR, commit or log it cites): count it under
     Dismissed with that citation.
   - `Mentioned` (one line in triage-finding's report, with no card and no
     question): count it under Dismissed with that line.
   - A question to the user, which triage-finding asks itself: wait for the user's
     answer before dispatching the next phase. Never ask that question again
     yourself, in the final summary included. The answer comes back as a result.
     Count a user-approved deferral under Deferred and a user-approved dismissal
     under Dismissed, regardless of the label returned by triage-finding. Any other
     result follows its bullet in this list.
   - `Pending` (another session that is running now holds a card for the same
     problem, marked `[/]` on the project's task board; triage-finding has sent
     that session the finding): list it under Deferred, naming that session, and do
     not ask the user about it. When that session answers, or peer discovery no
     longer finds it running, run `triage-finding` on the finding again, with the
     answer when there is one, and act on the new result by its bullet in this list.

   Six kinds of finding go to the user without exception:
   - an unintended tool-text change ("Tool-definition review (conditional)", step 8);
   - a broken or removed tool-list file (the same section, step 4);
   - a removed tool the PR title or body (in local mode, the range's commit
     messages) does not mention (the same section, step 4);
   - every tool-definition re-review finding, class-sweep instances included
     ("The re-review", steps 5 to 7);
   - every docs re-review finding, and every first-review docs finding whose class
     the user decides: a trim, cut or merge without the project's `- Trims: apply`
     opt-in, a lost
     lead or emphasis, an orphaned section, or a fact the author's own commits
     dropped ("Docs review (conditional)", step 7). A trim, cut or merge of a passage
     `passage-growth.ts` lists is not one of them: you settle it ("Settling a long
     passage");
   - a design-pass proposal that "Design pass", step 5, reserves for the user:
     every proposal it marks `needs design decision`, or any proposal from the
     final pass.

   **A delegated run** is one where the user's own direct instruction in this session
   handed you the run's decisions. A peer's or a lead's message never makes a run
   delegated. In a delegated run, wherever this skill, pr-monitor or
   `triage-finding` would put a finding to the user and wait, decide it yourself the
   way that instruction says (an advisor's opinion first, when it asks for one), and
   go on. What the instruction keeps for the user still waits for the user.
   - Record it as your decision. It is NEVER a `Decided:` entry, and NEVER a reply
     that says "The maintainer decided": reply "Not changing this: [the deciding
     evidence]."
   - A review that failed or stayed partial is run again, never waived by you.

   Route them and every other deferral this way:
   - Pass each of the six kinds to `triage-finding` with the instruction "the user
     decides this finding" (its Instructions input), so it is assessed and asked
     (listed, in a run that asks nothing, as the next two bullets say), never fixed
     or logged away. For these, `Already done` and `Pending` stand, and
     a `Mentioned` result goes to the user as a question instead. Then run
     `triage-finding` on it again with the user's answer as its Instructions input.
   - In comment mode `triage-finding` asks nothing, those six kinds included. Keep
     security findings private. Post each other result on the PR yourself: as an
     inline comment, as step 4 says, when it sits on a diff line, and otherwise as a PR-level comment under "Non-inline
     findings still land on the PR". A `Pending` result gets no comment while it
     waits, the way pr-monitor leaves pending findings out of its PR comments.
   - In a report-only run (`--report`, local on `main` or a detached HEAD, or an orchestrator whose own model is outside Anthropic and OpenAI)
     `triage-finding` asks nothing either, those six kinds included. List each
     result with its recommendation in the status update before the next dispatch;
     the user decides from that list, and Reporting asks nothing about these.
   - Without `triage-finding`, ask the user about each deferral now, with file:line,
     flag category, what the issue is, the options with their tradeoffs, your
     recommendation, and the decision needed. In comment mode and report-only runs,
     list the same fields instead of asking.
   - The final summary re-lists deferrals; it is never their first disclosure.
6. **Record results**: track triage fixes separately from phase fixes in the summary.

### Decide the prose proposals

Phases 1, 3, 4 and 5 and every delta review return prose findings (documents,
instruction files, tool descriptions, help text, comments) in a `Prose proposals` list
and edit no prose themselves. **You decide each proposal before the next dispatch**,
because you hold the docs guide, the user's decisions and the reason the text reads as
it does. Do NOT run `triage-finding` on a proposal you settle here, and do NOT ask the
user about it.

1. **Check the phase's commits.** Record `git rev-parse HEAD` before each dispatch of
   Phases 1, 3 and 5 and each bug-checker or code-quality delta review. When it returns,
   read `git diff <that SHA> HEAD` for changed documents, descriptions and comments. Each
   one must be under the report's `Text changed with a code fix` and be text that fix made
   necessary. Any other is a proposal the phase already applied: decide it in step 3,
   and keep it or change it in step 5's commit. NEVER revert or rewrite the phase's
   commit, because it also carries code fixes.
2. **Read the project's docs guide at the first proposal, whatever text the proposal is
   about,** and again after a compaction. "Docs review (conditional)", step 3, says how
   to find it. With no guide, or an unreadable one (write `guide unreadable` on the
   `Prose:` line), use the docs rules in the project's `AGENTS.md`. For a comment or a
   tool description, also read the project's rules for that text in `AGENTS.md`.
3. **Decide a report's proposals in one pass, grouped by file.** Check each `Why:`
   against the code, then apply the tests in "Copy and claims". Use one
   sequential-thinking call per report, with one line per proposal (the fact you
   checked, the decision):

   | Decision | When |
   |---|---|
   | Apply | The reader is better served, and the wording fits the text around it |
   | Reword | The finding is right and its wording is not: too long, past the reader's depth, or unlike its neighbours |
   | Decline | The text is approved copy in the guide, a recorded decision of the user covers it, a project rule rejects the proposal, or the document's reader would lose something they use or gain nothing |

   - **A decline quotes its ground.** That you wrote the current text, or that an earlier
     agent edit, a plan or a commit message says so, is not a ground.
   - **Approved copy is declined, never asked about,** with one exception: when the
     proposal shows it promising behavior the code does not deliver, triage it as a
     flagged finding, because the user approved that wording.
   - **NEVER decline a proposal that shows a description or document promising behavior
     the code does not deliver.** Apply or reword it (approved copy takes the exception
     above). When the promise is what the project wants, the code is wrong: triage it as a
     flagged finding instead. A sentence that is only wider than the code is not such a
     promise; "Copy and claims" holds that test.
   - Wrong: declining "Lists 20 at a time" for a README that says 50, because the README
     paragraph was polished earlier in this session.
   - Right: applying it, because the self-hoster reads 50 and gets 20.
4. **Two kinds leave this route:**
   - **A trim, cut or merge on a document the docs review's gate lists** ("Docs review
     (conditional)", step 2, run now over REVIEW_BASE and HEAD) is held for that review
     as a `Candidates:` line. Name each held one in later phases' prior-phase context, so
     none proposes it again. "Design pass", step 5, says what happens when no docs
     dispatch takes it, also in a run that skips the design pass.
   - **A change to accurate public prose already on the base branch** is declined when it
     is style alone. Otherwise triage it as a flagged finding, as "Copy and claims" asks.

   Give a proposal you triage as a flagged finding one of inter-phase triage's five
   categories yourself (its step 1).
5. **Apply and commit.** Make the accepted edits, regenerate every file built from the
   text (a committed tool list, a generated document), run the tests, and commit with the
   trailer `Ship-Check: triage · <model-id>`. Do not push. An audit-inventory proposal (a
   row's new status, or a new row and its `## Units` path) goes into the inventory note with
   the vault tools; it is never committed or carded.
6. **Record each decline,** and each prose proposal that triage or the user dismissed.
   Write its file, quoted sentence and reason into the session log through the
   `checkpoint` skill (without it, into the session's own notes file), so the list
   survives a compaction. Pass the list as a `Declined prose:` line, one entry per line,
   after any prior-phase context, in every later Phase 1, 3, 4 and 5 dispatch (a later
   ship-check run in this session included) and delta review. The docs and
   tool-definition reviewers never receive it, because they read cold. When one of them
   reports the same text, weigh its evidence beside your earlier reason.

The `--report` row wins over the `--inline` and `--fork` rows:

| Run | What happens to the proposals |
|---|---|
| Default, local on a branch, `--fork` | Decide and commit as above |
| `--inline` | You are reviewer and decider: list the phase's proposals, then decide them as above |
| `--report`, local on `main` or a detached HEAD, an orchestrator whose own model is outside Anthropic and OpenAI | List each proposal with your recommendation, except one held for the docs review; edit nothing |
| `--comment` | The phases posted them. Post the ones a reviewer on another vendor's model returned to you; decide nothing |

### Key principle: risk vs. confidence

For a defect, "low-risk" (the fix is safe to apply) is a reason TO fix, not to defer.
"Low-confidence" (uncertain whether the issue exists) calls for caution — but when the
fix is trivial and safe, apply it anyway. The cost of a no-op 3-line fix is near zero;
the cost of leaving a real bug is not.

Low risk is not low cost for new handling. Code, a test or a doc paragraph for a
scenario nobody has traced or reached adds something someone maintains, and the docs
then describe an issue nobody has hit. That is why triage never writes the handling
for an `unevidenced or low-cost` finding itself, however small the fix:
`triage-finding` logs the finding with the evidence it searched or asks the user,
and the handling is written only when `triage-finding` returns `Fix`, or, without
that skill, when the user approves it (step 5).

For a defect, defer only when the **fix itself** is uncertain, risky, too large for the
triage matrix's fix rows (step 3), or requires a design decision.

### Effort assessment is not optional

This applies everywhere — inter-phase triage, bot comment handling, user requests,
your own observations. Before calling ANY fix "high lift," "out of scope," "would
change every call site," or deferring because a change "seems complex":

1. **Grep for actual call sites / usages.** `grep -rn "functionName" --include="*.ts" src/`
2. **Count the changes needed.** State the number explicitly: "2 call sites, ~4 lines each."
3. **Then decide.** A fix with 1 call site is not "high lift" regardless of how it
   sounds in the abstract.

The failure this prevents: an agent says "refactoring its signature would change every
call site across the codebase — that's high lift," and a 10-second grep reveals one
call site and a one-line fix. Never estimate effort from intuition when a grep gives
the real answer.

### No environment-specific dismissals

Don't use one deployment's specs to dismiss resource, performance, or scaling concerns.
"On the maintainer's server with 4GB RAM and 772 notes, this is negligible" is not a
valid dismissal for an OSS project where users may have 10x the data on half the RAM.
Evaluate against
the worst reasonable use case for the project's audience — not the maintainer's current
setup. And if the fix to a defect is trivial, fix it regardless of the impact
assessment, unless it restores a piece on the session's cut list ("Design pass",
step 6): leave that fix unapplied and handle the finding as that step says. These
rules cover code that is wrong even when today's callers never reach it. New code
for a scenario that nobody has shown is realistic is different (inter-phase triage,
step 1): routing it to `triage-finding` reports the finding and is not an
environment-specific dismissal.

## Pre-merge delta review

Phases 1-5 review a snapshot, but the PR keeps moving after they finish — bot-response
fixes, scope growth, manual cleanups. On real PRs the majority of commits can land
after Phase 5 (observed: 11 of 19 commits over the 22 hours after the phases ran,
including a monitoring-cycle fix that introduced a real bug only an external bot
caught). Post-phase commits that no phase ever sees are the largest source of shipped
misses. This section closes that hole. Comment mode skips it (Phase 6 doesn't run and
the pipeline pushes nothing).

1. **Record the reviewed SHA** (`<reviewed-sha>` below). When Phase 5 completes
   (including its triage fixes), note the branch head SHA — the high-water mark of
   what the phases have seen.
2. **Check the delta before every merge-ready verdict.** In Phase 6, before declaring
   merge-ready (and again before re-declaring it on later passes), run
   `git diff <reviewed-sha>..HEAD --stat`. An empty or trivial delta (typo-level docs
   edits, lockfile churn) needs no action — state that the delta was checked and its
   commit range.
3. **Dispatch a delta review when the delta is substantive** — any new or changed
   logic, API shape, config/CI behavior, tests, or restructured docs. Scope the dispatch to
   the delta diff only. In the phase template:
   - replace "against the base commit below" with "on the commits below";
   - replace the `Base:` line with `Range: <reviewed-sha>..<head-sha>`, both full
     SHAs, with `<head-sha>` the HEAD that step 2 diffed.

   The agent then lists only the delta's files. Dispatch
   `ship-check:bug-checker` when the delta contains logic changes,
   `ship-check:code-quality-reviewer` when it contains naming, comment, formatting,
   or documentation changes, and `ship-check:test-auditor` when it adds or changes
   test files, including a regression test that triage writes with a Phase 6 fix.
   A test that triage writes after Phase 4 is committed before the reviewed SHA, so
   no delta covers it. Send every one that applies. Findings follow the normal
   fix/flag rules and inter-phase triage, and prose findings come back as proposals
   ("Decide the prose proposals").
   Model and effort follow Execution below: retain the run's selected model;
   bug-checker uses the Adversarial review task class, code-quality-reviewer and
   test-auditor the Ordinary review class (the task-class table under "Resolve model and effort").
   When successive delta rounds keep finding nearby corner cases of the same
   mechanism, offer the maintainer a cap: fix this round's findings and track the
   rest, instead of starting another round.
4. **Fixes written during monitoring are never exempt.** Code the orchestrator or
   pr-monitor itself authors in the bot-response cycle is unreviewed content like any
   other — it enters the next delta. Do not reason "the pipeline wrote it, so it's
   reviewed"; a monitoring-cycle fix has replaced byte-exact truncation with
   character-count truncation on a confidently wrong invariant claim, and no phase
   ever saw it.
5. **Push the delta review's fixes, then advance the reviewed SHA.** The delta
   agents commit without pushing, as the phase template tells them. Once the delta
   review and its triage fixes are committed, push them in one `git push` and run
   pr-monitor's follow-up check for that push. When the push fails, stop and show
   the user the error and the unpushed commits; never force-push or rebase on your
   own ("Push the fixes", step 2). Then set the reviewed SHA to the new head and
   repeat step 2 on later passes. Deltas shrink, so this converges.
6. **Run the design pass's final pass when its trigger fires, then re-review tool
   text and documents before every merge-ready verdict**, after steps 3-5 and
   their fixes. The final pass runs when its trigger fires ("Design pass" → When
   it runs): before you first ask the user to test the change live, or before
   the first merge-ready verdict, whichever comes first. After it, one more pass
   may be offered, once per PR, when a later delta adds a function or
   conditional branch (the same section). Then run the re-review in
   "Tool-definition review (conditional)",
   and the re-review in "Docs review (conditional)", with its final prose read
   once, before the first merge-ready verdict.
   Run both re-reviews even when step 2 of this section found the delta trivial — their own
   gates decide whether tool text or a document changed. Each tracks its own review
   commit (the tool-review commit that section's step 9 records, the docs-review
   commit the docs section's step 9 records), separate from the reviewed SHA.
7. **Run the security readiness check** in "Security audit (conditional)" after
   steps 3-6 and their fixes, even when no profile previously triggered. Its
   profile evidence is separate from the general reviewed SHA.
8. **Run the verification step last**, after steps 3-7, as "Verification
   (conditional)" says; a bot round after it would stale its evidence.

## Execution

### Resolve model and effort before dispatch

1. Read model guidance named in the active project instructions. If no pointer is
   supplied and vault tools are available, search with
   `vault_search({ query: "model selection", filters: { type: "reference", tags: ["model-selection"], properties: { lifecycle: "living" } } })`.
   Read the unique result with `vault_read_note`. Conflicting results require
   resolving the project pointer (the guidance note the project instructions name)
   before dispatch. If access or a result is absent, use the portable defaults
   below and report that fallback. OpenCode has no portable fallback here; if
   the guide is unavailable, request an eligible concrete `provider/model#variant`
   before dispatch.
2. Map each review to its task class. Guidance owns the values; the table below
   supplies values only when guidance is unavailable. Explicit user controls win.

   | Review | Task class | Portable Codex model | Portable Claude model | Portable effort |
   |---|---|---|---|---|
   | PR review, fresh-eyes, code-quality, test-audit, tool-definition review, docs review with its continuations and re-reviews | Ordinary review | `gpt-6.1-sol` | `opus` | `high` |
   | The final prose read, once per PR ("Docs review (conditional)" → The final prose read) | Final prose read | `gpt-6.1-sol` | `fable` (Fable 5.1; the run's model when Fable is at its usage limit, noted in the `Docs review:` line) | `high` |
   | Bug-check, including delta bug-check, and security-auditor | Adversarial review | `gpt-6.1-sol` | `opus` | `xhigh` |
   | PR review explicitly scoped to security/adversarial analysis | Adversarial review | `gpt-6.1-sol` | `opus` | `xhigh` |

   When the guidance names a route for the security auditor, the auditor takes
   that route instead of its row above (bundled security-audit skill, Dispatcher
   guidance, item 1).

3. Resolve one model for the run and effort for each task class. Keep that model
   for phases, fresh-eyes persona reads, delta reviews, tool-definition cold/diff
   passes, docs reviews, continuations and re-reviews; the final prose read is the
   one exception, below. The Astra and Fable models (other model
   tiers the guidance lists alongside Sol and Opus; Fable is unrelated to the
   fable-mode skill) run only when the user passes them as `--model`, when the
   guidance's security-auditor route names one for that role, or for the final
   prose read; escalation advice in guidance never switches this run's
   model. The final prose read resolves its own model, Fable on Claude
   (the user's pick for prose judgment), unless `--model` names one: then it
   takes the run's model. Fable has its own small usage allowance, so NEVER use
   it for the docs review, a continuation or a re-review.

   | Controls | Model | Effort |
   |---|---|---|
   | Neither supplied | Guidance or portable runtime default | Guidance or portable task-class value |
   | Concrete `--model`, no `--effort` | Requested model | Guidance or portable task-class value |
   | `--model inherit`, no `--effort` | Verified parent model | Verified parent effort |
   | Any model choice + concrete `--effort` | Resolve model as above | Requested effort for every review |
   | Any model choice + `--effort inherit` | Resolve model as above | Verified parent effort |

4. Validate model and effort together against the exposed spawn schema, client
   catalog and the model's supported efforts. For local Codex, check the Codex
   CLI's cached model catalog, `~/.codex/models_cache.json`; for Claude, check the
   exposed Agent schema and the dated documentation of each model's supported
   efforts. Unsupported explicit choices are reported, never replaced with another
   model or effort. A catalog entry alone
   does not prove that the current client can express the choice.
5. Include both resolved controls in every dispatch label, for example
   `Bug check — gpt-6.1-sol / xhigh`. Record the guidance source or fallback.

For Codex parent inheritance, find the root's rollout file: the session log under
`~/.codex/sessions/` whose `session_meta.payload.id` equals the root's
`CODEX_THREAD_ID`. Read model and effort from the `turn_context.payload.model`
and `turn_context.payload.effort` of the latest turn at or before dispatch. Use
`session_meta.payload.base_instructions.provenance.model` only if that turn has no
model and no later entry in the rollout file records a change of model. Never
select a rollout by recency, cwd, display name or a stale summary. For Claude, verify parent model and
effort from the current runtime context or correlated session metadata. Stop before
an inheritance-dependent dispatch when the required model or effort cannot be
verified.

### Apply controls at every dispatch site

The phase templates below show Claude's Agent form. Populate the model, effort and
label placeholders before invoking a tool; never dispatch literal placeholders.

**Start every reviewer dispatch prompt with this line, word for word, whatever the
model.** It comes after the Codex `Attribution model ID:` line and the `Dispatch:`
label, and before the `Mode:` line, the COMMENT MODE block and the phase prompt.
Two dispatches skip it, because their roles never call the tool: fresh-eyes (Read,
Grep and Glob only) and the tool-definition cold pass (its read has no trigger):

```
How to use the sequential-thinking tool in this run: use it only for short notes. In each call, list the facts you checked and your decision, one line each. Never paste your reasoning or your thinking into it.
```

Opus 5.5's `[reasoning_extraction]` safeguard stops a reviewer whose
sequential-thinking call reads like its reasoning. With this line, 0 of 81 Opus
review runs were stopped; without a notes-only instruction, 10 of 11 were.

| Runtime | Cold dispatch |
|---|---|
| Codex | Keep the dedicated `agent_type`; use `fork_turns: "none"`, explicit `model` and `reasoning_effort`. Prepend `Attribution model ID: <resolved exact model>` to the prompt. |
| Claude | Keep the dedicated `subagent_type`; pass supported `model` and `effort`. If the exposed tool lacks effort, use a verified setting on that same dedicated role only when it matches the intended effort. Otherwise report that the dispatch cannot express the choice. Never substitute a generic effort role. |
| OpenCode | Use native `subagent({ agent: "ship-check--bug-checker", description, prompt, model: "<verified provider/model#variant>", background: false })`, selecting the exact role for each phase. Resolve and label model/variant as described below. Never replace the dedicated reviewer role. |

OpenCode V2 uses native `subagent({ agent, description, prompt, model, background: false })`
with the exact dedicated role ID and a concrete `provider/model#variant` reference.
Choose model and effort deliberately from the shared model guide for every
dispatch; generated reviewer roles remain model-free. Use a non-Anthropic,
non-OpenAI model in OpenCode and never Grok. Verify the concrete model ID and
native variant through `tools.opencode.models` (Code Mode permission action
`opencode_models`), following pagination or exact-ID lookup before declaring a
choice absent. Label the actual supported variant; never guess that a vendor's
variant means `high` or `xhigh`. Stop on an explicit unsupported choice.

The models tool enumerates configured provider models and supported variants;
it does not identify the parent's current model or variant. Do not infer parent
identity from catalog/provider order, config or self-description. A requested
parent match, inheritance or effort-only change that must retain the parent
model requires trusted runtime/caller metadata naming that identity. If it is
unavailable, stop and request a concrete model reference. Default selection
chooses an eligible model deliberately from the guide and catalog. Omit controls
only for deliberate inheritance whose required values are verified.

For example, the Codex Phase 1 call is:

```
spawn_agent({
  agent_type: "ship-check:pr-reviewer",
  fork_turns: "none",
  model: "<resolved model>",
  reasoning_effort: "<resolved phase effort>",
  task_name: "pr_review",
  message: "Attribution model ID: <resolved exact model>\nDispatch: PR review — <resolved model> / <resolved phase effort>\n<Phase 1 prompt>"
})
```

Use the runtime's available label field for model and effort; when Codex exposes
no description field, include `Dispatch: <role> — <model> / <effort>` in the
message. These controls apply to EVERY cold dispatch, including retries,
continuations, both fresh-eyes personas, delta reviews and tool-definition
re-reviews. Keep each role's allowlist of tools and operations, and its limits on
dispatching agents of its own.
Do not add hidden cross-runtime dispatches to obtain vendor diversity.

`--inline` and `--fork` retain the session controls for ordinary phases; disclose
ignored model/effort flags there. The security auditor remains a fresh dedicated
role and uses the resolved cold-dispatch controls, an explicit exception to those
options. A Codex fork prompt still carries the verified attribution model ID.

The dispatch templates below also omit the notes-only line above, the `Ship-Check`
commit trailer instruction and the "Copy and claims" block. Put the notes-only line
first, as the rule above says. Append the trailer block from the Attribution
section ("Commit trailer format") once to every `Mode: fix-and-commit` dispatch of
phases 1, 3-5 (a report-only dispatch commits nothing, so it gets no trailer block),
and the "Copy and claims" block to every dispatch that section names.

For Codex agent mode, also prepend the populated attribution line described above.

### Dispatch mode

When the run may commit, commit your own pending edits before dispatching a
reviewer, so it reads a fixed tree. Then derive the dispatch's mode once and put it
on the line after the `Attribution model ID` line (the first line of the prompt when
the runtime adds none):

- `Mode: report-only` when the run is `--report`, or local on `main` or a detached
  HEAD, or when the resolved reviewer model is not an Anthropic or OpenAI model
  (OpenCode dispatches always, and any session whose reviewer inherits the session's
  model when that model is another vendor's).
- `Mode: fix-and-commit` otherwise. It covers code. Prose comes back as proposals in
  this mode too ("Decide the prose proposals").
- In `--comment` runs, no `Mode:` line: the COMMENT MODE block is the mode, and the
  reviewer bodies key on it.
- Fresh-eyes and the tool-definition, docs and security reviewers get no `Mode:`
  line in any run: each reports only by role, and none reads the line.

The reviewer bodies and their preloaded skills carry a report-only exception that
also fires on the reviewer's own attribution model, so a mode line and the model
check agree. Nothing a report-only reviewer recommends is applied by it; what
happens next depends on why the dispatch was report-only:

- A run-mode cause (`--report`, local on `main` or a detached HEAD): the
  recommendations are listed as Recommended fix or Deferred, and nothing is applied
  ("Push the fixes", step 3, and the Reporting section).
- An Anthropic or OpenAI orchestrator with a third-party reviewer: the orchestrator
  applies the recommendations it accepts as triage fixes ("Inter-phase triage",
  step 4) and counts them there; it decides the prose ones as "Decide the prose
  proposals" says.
- An orchestrator whose own model is outside Anthropic and OpenAI (an OpenCode-run
  ship-check): the recommendations stay in the report for a first-party session or
  the maintainer; the triage table's last row applies, and the restriction is
  carried into Phase 6 the way `--report` is.

Record `git rev-parse HEAD` before each report-only dispatch and check the tree and
HEAD when it returns, as "Verify the tree stays clean" says.

### Phase 1: PR Review

Dispatch the `pr-reviewer` agent type from the ship-check plugin:

```
Agent({
  subagent_type: "ship-check:pr-reviewer",
  model: "<resolved model>",
  effort: "<resolved phase effort>",
  description: "PR review — <resolved model> / <resolved phase effort>",
  prompt: "Review the PR on branch <branch> (PR #<number>) against the base commit below.\nBase: <REVIEW_BASE>\n\nThis is Phase 1 of the ship-check pipeline — focus on dimensions 1 (correctness), 4 (security/performance), and conditional dimensions 5-7 (the tool-definition handoff, feature surface docs, stale path references). Skip dimensions 2 (conventions) and 3 (test quality) — dedicated agents handle those next. Edit no prose: return each finding in a document, instruction file, tool description, help text or comment as a prose proposal with its exact wording, as your skill's 'Prose findings' section says. For code, first name what each finding asks for: a defect (code wrong for its own contract) or new handling for a scenario outside it. Fix every defect whose fix is small (< 5 lines, no interface change, no behavioral risk), at any confidence, and every high/medium-confidence defect whose fix is 10 lines or fewer with no interface change. Flag new handling for a scenario with no evidence that it is realistic, or that costs little when hit, as 'unevidenced or low-cost', however small the fix, noting whether the failure when hit fails safe (nothing lost, corrupted, let through or exposed) or fails unsafe; a security finding's attacker path counts as evidence. Flag the rest, categorized as 'uncertain diagnosis', 'complex fix', 'needs design decision', or 'pre-existing gap'. Make each fix the way this dispatch's `Mode:` line says, or, when the prompt has no `Mode:` line, the way its COMMENT MODE block says: in fix-and-commit mode a commit and no push, since the orchestrator pushes every phase's commits once after Phase 5; in report-only mode the exact change recommended, with nothing edited, committed, pushed or posted."
})
```

Wait for the agent to complete. Read its findings. **Run inter-phase triage** on any
flagged findings (see procedure above) and decide its prose proposals ("Decide the
prose proposals") before launching Phase 2. Write a one-line
summary of what Phase 1 fixed (or commented on, in comment mode) and what remains
deferred, and carry it into the Phase 3 prompt's prior-phase context. The Phase 2
prompt gets no prior-phase context: fresh-eyes reads with no history.

### Phase 2: Fresh Eyes (report only)

Dispatch the `fresh-eyes` agent type. Fresh-eyes receives the changed non-test file
list and reads each file whole — it does not see the diff. It reports pauses per
function but edits nothing. No inter-phase triage is needed because there are no fixes
or flags; the output feeds directly into Phase 3.

**Choose the persona.** Fresh-eyes reads as a specific person (its skill's Persona
section); the reader should be whoever the changed files will actually face.
`--persona` wins when given. Otherwise choose from the diff's content:

| Changed content | Persona |
|---|---|
| Code, contributor-facing docs (the usual case) | Omit the `Persona:` line from the dispatch — the skill's default (an experienced developer, new to this codebase) |
| User-facing docs — README, setup or usage guides, user-visible error text | The doc's audience, named concretely: "a prospective user evaluating whether to install this", "a non-technical user following the setup guide" |
| Public API surface — tool descriptions, CLI help, published types | "a developer integrating against this, reading only what ships" |

When the diff mixes code with substantial user-facing docs, dispatch fresh-eyes twice
— the default read over the code files, an audience-persona read over the docs —
rather than averaging one persona over both. A persona varies the reader's background
knowledge only: it cannot grant codebase familiarity or turn the read into another
review type.

Build the file list from the diff, excluding test files:

```bash
git diff --name-only --diff-filter=d REVIEW_BASE...HEAD | grep -v '__tests__\|\.test\.\|\.spec\.'
```

```
Agent({
  subagent_type: "ship-check:fresh-eyes",
  model: "<resolved model>",
  effort: "<resolved phase effort>",
  description: "Fresh eyes — <resolved model> / <resolved phase effort>",
  prompt: "Read the following files at HEAD on branch <branch> (PR #<number>) as a reader who has never seen this codebase. Report every place you pause — a name you had to trace, a loop with no stated reason, a comparison you had to reason about, a term never introduced, a job settled across callbacks, a mechanism whose other half is in another file. Then narrate one journey: pick the change's main input (a request, an event, a file) and say what happens to it from entry to result, from the code alone, naming the file each step is in. Report only; do not edit anything.\n<if a persona was chosen, append:>\nPersona: <the chosen reader>\n\nFiles:\n<file list, one per line>"
})
```

Wait for the agent to complete. Read its pause report. No triage — pauses are not
fixes. Extract the per-function pause list and carry it into the Phase 3 dispatch,
labeled with the persona when one was set, so code-quality reads each pause against
the reader who felt it.

### Phase 3: Code Quality

Dispatch the `code-quality-reviewer` agent type. When Phase 2 produced pauses, append
them to the dispatch prompt so code-quality resolves each one as a fix, a prose
proposal or a named dismissal.

Before composing the prompt, read the project's `CLAUDE.local.md` section
`## Audit inventories` the way "Docs review (conditional)" step 3 reads `## Docs guide`.
Each bullet is one audit: `- <Name>: [[<vault path>|…]]`. Write one
`<name>: <vault path, with .md>` per bullet on the prompt's `Audit inventories:` line, or
`none` without the file or section.

```
Agent({
  subagent_type: "ship-check:code-quality-reviewer",
  model: "<resolved model>",
  effort: "<resolved phase effort>",
  description: "Code quality — <resolved model> / <resolved phase effort>",
  prompt: "Run a code quality pass on branch <branch> (PR #<number>) against the base commit below.\nBase: <REVIEW_BASE>\n\nReview all changed files (source, CI/CD, IaC, config — everything except test files) for naming, structure, error handling, comments, simplicity, and module conventions; changed markdown docs get the docs & comment quality dimension.\n<when a document a person reads changed (the gate in 'Docs review (conditional)', step 2, run now over REVIEW_BASE and HEAD), append, with the path the project's CLAUDE.local.md names (that section's step 3) or `none`:>\nDocs guide: <the vault path | none>. With a path, read it before dimension 7 and before judging a pause on a markdown document.\nAudit inventories: <name: vault path, one per inventory | none>. Read each before dimension 2.\n\nEdit no prose: return each finding in a document, instruction file, tool description, help text or comment as a prose proposal with its exact wording, as your skill's 'Prose findings' section says. Fix every code finding, and make each fix the way this dispatch's `Mode:` line says, or, when the prompt has no `Mode:` line, the way its COMMENT MODE block says: in fix-and-commit mode a commit and no push, since the orchestrator pushes every phase's commits once after Phase 5; in report-only mode the exact change recommended, with nothing edited, committed, pushed or posted. Prior-phase context: <summarize what Phase 1 fixed and any deferred findings>.\n\n<if Phase 2 produced pauses, append:>\nStranger pauses from the fresh-eyes pass (Phase 2<if a persona was set:>, read as <persona>). Each pause is a lead: that reader lost time there. Judge each with the code-quality skill's three pause questions, then apply these rules:\n- Settle it with a change that saves the next reader that time and follows the project's comment rules. Prefer a name or a structure change, which you commit, and propose a comment only for a fact the code cannot show.\n- Otherwise dismiss it, quoting the trigger's boundary or the project rule every available edit would break, or, for ordinary code under the first question, naming the standard call or idiom the reader paused on. 'Pre-existing' is not a dismissal, and 'matches local style' is not a boundary.\n- A pause with no matching trigger still gets a disposition.\n- If your dismissals outnumber your fixes and prose proposals together, re-examine each with sequential thinking before reporting, writing each call as short notes (the dismissal, the boundary it quotes, keep or fix); never paste your reasoning into it.\n- Before reporting, run step 3 of the code-quality skill's 'How to report and fix' on every proposed comment.\nList every disposition in your report:\n<paste the per-function pause list>"
})
```

Send the pause instructions as the template words them. Do NOT add instructions
that change which pauses get edits, such as "fix pauses in code the PR did not
touch when the fix is small": the code-quality skill's pause questions decide
that, and a widened instruction once produced comments that restated the code.

Wait for the agent to complete. Read its findings. **Run inter-phase triage** on any
flagged findings, and decide its prose proposals ("Decide the prose proposals").
Then compose the Phase 4 dispatch prompt with prior-phase context.

### Phase 4: Test Audit

Dispatch the `test-auditor` agent type:

```
Agent({
  subagent_type: "ship-check:test-auditor",
  model: "<resolved model>",
  effort: "<resolved phase effort>",
  description: "Test audit — <resolved model> / <resolved phase effort>",
  prompt: "Audit tests on branch <branch> (PR #<number>) against the base commit below.\nBase: <REVIEW_BASE>\n\nAudit all changed test files against convention dimensions AND run coverage gap analysis on changed non-test files. Write missing tests for coverage gaps. Fix test quality issues. Edit no comment on its own: return each comment you would add, reword or delete as a prose proposal, as your skill's 'Prose findings' section says. Make each fix the way this dispatch's `Mode:` line says, or, when the prompt has no `Mode:` line, the way its COMMENT MODE block says: in fix-and-commit mode a commit and no push, since the orchestrator pushes every phase's commits once after Phase 5; in report-only mode the exact change recommended, with nothing edited, committed, pushed or posted. Prior-phase context: <summarize what Phases 1 and 3 fixed and any deferred findings>.\n<when the project's CLAUDE.local.md has a `## Verification profile` (read as 'Verification (conditional)', step 1, says, following a `Profile:` line), append:>\nAudit paths: <the profile's Artifact paths, then its Audit paths, one per line>. Run the test-audit skill's stand-in audit on executable code under them and add its table to your report."
})
```

When reading the profile for this template gives `profile unreadable`, retry the read
once. If it still fails, leave the `Audit paths:` line out and keep the note
`stand-in audit owed (profile unreadable)` until the Verification step runs: that
step dispatches the stand-in audit once its own profile read succeeds, and the
merge-ready verdict waits for it.

Wait for the agent to complete. Read its findings. **Run inter-phase triage** on any
flagged findings, and decide its prose proposals ("Decide the prose proposals"). Then
compose the Phase 5 dispatch prompt with prior-phase context.

### Phase 5: Bug Check

Dispatch the `bug-checker` agent type:

```
Agent({
  subagent_type: "ship-check:bug-checker",
  model: "<resolved model>",
  effort: "<resolved phase effort>",
  description: "Bug check — <resolved model> / <resolved phase effort>",
  prompt: "Run a systematic bug check on branch <branch> (PR #<number>) against the base commit below.\nBase: <REVIEW_BASE>\n\nRead every changed file in full (source, CI/CD, IaC, config — all non-test files). Apply all 7 dimensions — especially dimension 1 (description-vs-implementation, quote verbatim). Edit no prose: return each finding in a document, instruction file, tool description, help text or comment as a prose proposal with its exact wording, as your skill's 'Prose findings' section says. For code, first name what each finding asks for: a defect (code wrong for its own contract) or new handling for a scenario outside it. Fix every defect whose fix is small (< 5 lines, no interface change, no behavioral risk), at any confidence, and every high/medium-confidence defect whose fix is 10 lines or fewer with no interface change. Flag new handling for a scenario with no evidence that it is realistic, or that costs little when hit, as 'unevidenced or low-cost', however small the fix, noting whether the failure when hit fails safe (nothing lost, corrupted, let through or exposed) or fails unsafe; a security finding's attacker path counts as evidence. Flag the rest, categorized as 'uncertain diagnosis', 'complex fix', 'needs design decision', or 'pre-existing gap'. Make each fix the way this dispatch's `Mode:` line says, or, when the prompt has no `Mode:` line, the way its COMMENT MODE block says: in fix-and-commit mode a commit and no push, since the orchestrator pushes every phase's commits once after Phase 5; in report-only mode the exact change recommended, with nothing edited, committed, pushed or posted. Prior-phase context: <summarize what Phases 1, 3-4 fixed and any deferred findings>."
})
```

Wait for the agent to complete. Read its findings. **Run inter-phase triage** on any
flagged findings, and decide its prose proposals ("Decide the prose proposals").

### Design pass

Phases 1-5 judge lines, and a delta review sees only the commits since the last
review, so duplicated logic, and mechanisms that later commits made redundant,
reach merge-ready. The design pass dispatches `ship-check:code-quality-reviewer`
with `Design pass: dimension 8 only`: the code-quality skill's dimension 8 reads
the whole PR and asks whether each mechanism the change adds should exist and
whether each public document section the change touched still serves its reader
as it stands, whatever round each sentence arrived in. **It edits nothing**; every finding is a
proposal. On its own it runs twice at most in a ship-check run, and one more pass may
be offered once per PR when a later delta adds a function or conditional branch
(see "When it runs"); only `--skip design-pass` or an `--only` list without
`design-pass` turns it off.

1. **Base and head.** Record DESIGN_BASE and DESIGN_HEAD as full SHAs:
   - **PR mode:** DESIGN_BASE is a fresh merge base, because the base branch may
     have moved since REVIEW_BASE was taken:
     ```
     git fetch origin <base-branch>
     git merge-base origin/<base-branch> HEAD
     ```
   - **Local mode:** DESIGN_BASE is REVIEW_BASE.
   - **Both modes:** DESIGN_HEAD is the output of `git rev-parse HEAD`.
   - **Both modes:** compute the `Growth:` block for this base and head as
     Reporting describes under its `Growth:` line
     (`--json --from <DESIGN_BASE> --to <DESIGN_HEAD>`); when this run already
     computed it for the same base and head, reuse that result. The block's first
     line is the value Reporting writes after `Growth:` (the JSON's `line`,
     `error: <stderr>` or `not computed (untrusted checkout)`); the entry lines
     follow only when the script printed JSON.
2. **Dispatch.** Use the Ordinary review task class (Execution):

   ```
   Agent({
     subagent_type: "ship-check:code-quality-reviewer",
     model: "<resolved model>",
     effort: "<resolved phase effort>",
     description: "Design pass — <resolved model> / <resolved phase effort>",
     prompt: "Design pass: dimension 8 only\nBase: <DESIGN_BASE>\nGrowth: <the value Reporting writes after Growth:>\n<one line per entry in the JSON's `listed`: `path` (and `basePath` when it differs from `path`), `name`, `base` → `head`, with `new` for a null `base`>\n<one line per entry in the JSON's `notMeasured`: `path`, not measured: `reason`>\n\nRun the code-quality skill's dimension 8 (Whole-change design) on branch <branch> (PR #<number>): the whole change from the base above to HEAD, following its read procedure. Report only: edit, commit and push nothing.\n<when the cut list is not empty, append:>\nCuts: <one line per piece the user cut this session: file, what was removed, the user's reason>"
   })
   ```

   In local mode, change `branch <branch>` and `PR #<number>` the way "Dispatch
   prompt changes" under Local review mode says. NEVER add `COMMENT MODE` to this
   dispatch: the orchestrator posts the pass's findings itself (By mode, below).
3. **Check that the pass edited nothing**, in every mode, right after the dispatch:
   `git status --porcelain` prints nothing and `git rev-parse HEAD` equals
   DESIGN_HEAD. When either fails, stop and show the user the diff or the new
   commits. Never keep them: an edit here can be a guard cut the user never approved.
4. **Coverage.** When the report's `Missed:` line names files or document sections,
   send ONE continuation dispatch with the same prompt plus `Files: <the missed
   files and sections>`, then run step 3's check again. Anything still missed after
   it: say so with the report; the pass cannot count as "nothing found".
5. **Triage the proposals** with inter-phase triage. In the final pass, first drop
   each proposal the user already decided this session, such as a piece the user chose
   to keep. Each proposal carries its flag category:
   - `needs design decision` (removing a guard, check, catch, guard clause or
     option, or moving the behaviour the change added out of a function it grew):
     always the user's. Triage never applies it.
   - `complex fix` (duplication or dead code with no protective role): in the first
     pass, the matrix's `Complex fix` rows apply. In the final pass every proposal
     goes to the user.
   - `pre-existing gap`: never an edit. Send it to `triage-finding`, which can
     propose a follow-up card on the project's task board, or to the user when
     that skill is missing. For the design pass this overrides the matrix's
     trivial pre-existing-gap row.
   - **A first-pass proposal on a document the docs review's gate lists** waits
     for that review when it will dispatch in this run and mode: its gate over
     DESIGN_BASE..DESIGN_HEAD lists a document, the mode runs the step and the
     runtime has the agent ("Docs review (conditional)").
     - Hold the proposal and pass it as a `Candidates:` line in the docs dispatch
       holding that document; the docs reviewer judges it with the project's
       docs guide, as a finding for that step's triage or a `Cleared:` line.
       A trim, cut or merge that Phase 1, 3, 4 or 5 or a delta review proposed on
       those documents is held and passed the same way, a delta review's in the docs
       re-review's dispatch.
     - This hold is not the hold for the final summary that inter-phase triage
       step 5 forbids: the docs review runs before the push, and each held
       proposal comes back from it as a finding or a `Cleared:` line.
     - When no docs dispatch takes a held proposal (the step does not dispatch, the
       re-review does not list that document, or the step fails or stays partial),
       triage it here as its category says. A held trim, cut or merge from a phase or
       delta review has no category: pass it to `triage-finding` with the instruction
       "the user decides this finding"; without that skill, ask the user.

   Every proposal goes to `triage-finding` in one call (inter-phase triage step 5), so
   the proposals reach the user as one question: up to four as a multi-select, five
   or more as a table followed by one question with fixed options. Every proposal
   this step marks `needs design decision`, and every final-pass proposal, are among
   the kinds inter-phase triage step 5 reserves for the user.
6. **The session's cut list.** Each cut the user approves goes on the cut list. Pass
   the list as a `Cuts:` line, in step 2's format, in the prompt of every later
   design pass (step 2's template), delta review, and Phase 1, 3, 4 or 5 dispatch of
   a later ship-check run in this session (after any prior-phase context).
   Pass it to triage, `triage-finding` included, as a standing disposition: a
   decision already made that covers every later finding. Print it as the Reporting
   snapshot's `Cuts:` line. Fresh-eyes and the tool-definition cold read never
   receive it. A finding that would restore a listed cut is never applied:
   - a phase or delta agent leaves the fix unmade and reports the finding, as the
     pr-review, bug-check and code-quality skills' `Cuts:` rules say;
   - triage never applies it;
   - a bot thread in pr-monitor Step 3 gets the existing reply "The maintainer
     decided not to change this: [reason]".

   Both "trivial fix" rules ("No environment-specific dismissals" here, and
   bug-check's) carry this exception. New evidence that a cut's case is common
   after all goes to the user, and the piece stays cut until the user decides. The list
   lasts for this session; a later session starts without it.

#### When it runs

| Pass | When | Reads | Its proposals |
|---|---|---|---|
| First | After Phase 5 and its triage, before the tool-definition review and "Push the fixes", so the tool-definition review reads the text the pass's triage fixes leave | The whole PR | Triage as step 5 says |
| Final | In Phase 6, before the first live-test request or merge-ready verdict, when the file comparison below finds an eligible file. Run after the delta review and before the tool-definition and docs re-reviews | The whole PR; skips anything the user already decided this session | Every one to the user; none fixed through triage |
| Offered extra | Once per PR, after the final pass: when the file comparison below finds an eligible file changed since that pass and the diff adds a new function or a new conditional branch, offer one more pass to the user (under a delegated run, decide it with the model guide's advisor). It runs only on a yes. Before offering, read pr-monitor's latest Step 5 report line and the PR's latest session log: an offer already recorded is never repeated | The whole PR | As the final pass |
| Any other later one | Only when the user asks (`--only design-pass`) | The whole PR | As the final pass |

For the final pass's trigger, compare these two file lists:

1. `git diff --name-only <PHASE6_START_HEAD> HEAD` lists what changed since Phase 6
   began. "Push the fixes" records this SHA even when no push is needed.
2. `git diff --name-only <a fresh DESIGN_BASE>...HEAD` lists the PR's own files.

Run the final pass only when the same non-test code, CI, config or
shipped-instruction file appears in both lists (code-quality dimension 8, read
procedure step 2). This excludes the first pass's own triage fixes and base-branch
changes outside the PR. For example, a later edit to a skill that this PR changes
appears in both lists; a base-branch-only file does not.

After the final pass no pass runs on its own, so the pass cannot loop: the offered
extra pass runs only on the user's yes, once per PR, and a head move alone never
re-runs it. Commit each approved proposal from a final or extra pass on its own,
with the trailer `Ship-Check: design-pass · <model-id>` (Attribution); a commit
carrying that trailer never re-arms the offer, and a commit that mixes an approved
proposal with other work gets no trailer and counts toward it. Approved fixes
enter the normal delta review. No step in this skill asks the user to
test the change live, so apply that trigger yourself: whenever you are about to
ask, run the final pass first when its trigger fires.

#### By mode

| Mode | What runs | What happens to proposals |
|---|---|---|
| Default | First pass, then the final pass, then at most one offered extra pass on the user's yes | As in "When it runs" |
| `--comment` | First pass only | One PR-level comment holding every proposal, posted under "Non-inline findings still land on the PR" with component `design-pass`; nothing applied |
| `--report` with a PR | First pass, then the final pass in Phase 6 when its trigger fires, then at most one offered extra pass, as the tool-definition review re-reviews under `--report` | To the user only; nothing applied |
| `--report` without a PR, or local on `main` or a detached HEAD | First pass only | Listed in the report; nothing applied |
| Local on a branch | First pass only (no Phase 6) | Triage as step 5 says; the summary lists each design fix triage applied |
| `--inline`, `--fork` | Dimension 8 in this context or a fork | As in default, labelled "not cold" |
| `--skip design-pass` | Never | Summary: `skipped` |
| `--only design-pass` | One pass now | As the final pass; "Push the fixes" pushes any fix the user approves |
| `--only` including `design-pass` and other phases | The first pass after the other selected phases, then the final pass in Phase 6 | As in default |
| `--only` without `design-pass` | Never | Summary: `not selected` |
| `--skip code-quality` | Still runs | As in default |

### Tool-definition review (conditional)

Run this after Phase 5, its triage and the design pass's first pass: the prose
proposals you accept change tool text, triage can apply design fixes, and this review
must read the text they leave. It reviews each MCP tool whose definition changed in a
**tool-list file**: the JSON a server's `tools/list` returns, committed to the
repository (for example, the vault-cortex MCP server commits one such file for
each of its server configurations under `__snapshots__/tool-surface/`). It is not
a numbered phase. It runs only when the gates in step 2 pass, and only
`--skip tool-definitions` or an `--only` list without `tool-definitions` turns it
off. The docs review (the next section) runs at the same point: run each of the
two steps up to its dispatch, then send both steps' dispatches in one message.

The review splits by file:

- **The first file in the plan** (the one with the most changed tools; in
  vault-cortex, `default.json`) goes to `ship-check:tool-definition-reviewer`
  (report only) for the full review.
- **Every other tool-list file** gets no dispatch. You proofread the lines its
  configuration words differently (step 6), for typos and broken sentences only.
  A full review per configuration costs a dispatch each and finds little that the
  first file's review missed.

1. **Resolve the base.** Call the base commit MERGE_BASE and the head commit HEAD_SHA.
   Write both as full commit SHAs (`git rev-parse <ref>`), never as a symbolic ref
   such as `main~1`, because step 9 records them for a later re-review.
   - **PR mode:** take a fresh merge base rather than REVIEW_BASE, because the
     re-review runs this step again after the base branch may have moved.
     ```
     git fetch origin <base-branch>
     git merge-base origin/<base-branch> HEAD
     ```
   - **Local mode:** MERGE_BASE is REVIEW_BASE.
   - **Both modes:** HEAD_SHA is the output of `git rev-parse HEAD`.
2. **Gates (git only).** The gates run before the plan script, so a runtime without
   Bun fails the step only when a tool list changed. List the changed JSON files,
   then check both ends for a tool list:
   - Run the commands at the repository root: inside a subfolder, git lists only
     that folder's changes.
   - `core.quotepath=off` makes git print a path with non-ASCII letters as it is.
     The octal-escaped name it prints otherwise matches nothing in `git grep`.
   - Each `git grep` is ONE command carrying every listed path.
   ```
   git -c core.quotepath=off diff --name-only MERGE_BASE HEAD_SHA -- '*.json'
   git grep -l '"inputSchema"' HEAD_SHA -- <every listed path>
   git grep -l '"inputSchema"' MERGE_BASE -- <every listed path>
   ```
   - No JSON file changed → the step is `not dispatched: no JSON file changed`.
   - Neither `git grep` lists a file → `not dispatched: no tool-list file changed`.
     One listed file at either end passes the gate. `git grep` exits 1 when it finds
     nothing, and a path missing at one end finds nothing; neither is an error.
   - Either of these two `not dispatched` outcomes, when Phase 1 reported tool
     definitions changed in source → tell the user the on-demand route: capture the
     server's `tools/list` to a file and dispatch
     `ship-check:tool-definition-reviewer` with that file as its `Current surface:`.
3. **Plan the dispatches.** Run the plan script yourself, never through the
   reviewer: the script writes files under `--out`, and the reviewer may run without
   write access. Make a fresh parent folder, then pass a child that does not exist
   yet, because the script refuses an `--out` folder that already exists:
   ```
   mktemp -d <scratchpad>/probe-tool-definitions-XXXX
   bun <script> --plan --repo <repository root> --from MERGE_BASE --to HEAD_SHA --out <parent>/plan
   ```
   - `<scratchpad>` is the session scratchpad; with none, use `/tmp`.
   - `<parent>` is the folder `mktemp` prints.
   - `<script>` is `tool-definition-review/scripts/surface-diff.ts` in the folder
     that holds this skill's folder: `${CLAUDE_SKILL_DIR}/../tool-definition-review/scripts/surface-diff.ts`
     in Claude Code. When the runtime left `${CLAUDE_SKILL_DIR}` unreplaced (you see
     that literal text above), use the skills folder this `SKILL.md` was read
     from, such as `~/.agents/skills/`.
     Resolve the path to an absolute one and write it unquoted, so a permission rule
     written for that path matches.
   - The step **fails** when the script exits non-zero (its reason is on standard
     error), Bun is missing, or the parent folder cannot be created.
4. **Read the plan.** The script prints JSON. The fields this step uses are
   `records`, `files` (each with `current`, `base`, `reviewOnly`, `coldDispatch`,
   `batches`, `alsoChangedOnBaseBranch`), `filesWithNoToolChange`, `broken`,
   `removed`, `removedTools`, `addedThenDropped`, `notToolLists`, and `proofread`.
   - `records`: the number of changed tool definitions across all files. A
     definition shared by several files counts once.
   - `reviewOnly`: the changed tools in this file that no earlier file in `files`
     holds with the same definition. The first file's dispatches review them;
     later files' tools reach you only through `proofread`.
   - `coldDispatch`: true when `reviewOnly` holds more than eight tools. Eight is
     the most tools one dispatch takes through the diff read, a limit the
     tool-definition-review skill sets; the cold read has no limit.
   - `batches`: `reviewOnly` split into runs of at most eight names.
   - `proofread`: for each file after the first in `files`, the description lines
     and schema sentences its tools add that no earlier file adds to the same
     tool, as `{ path, tools: [{ name, lines }] }`. A later file whose added text
     all repeats earlier text is left out. Step 6 uses it.
   - `records` is 0 → `not dispatched`, with one reason for each non-empty list:

     | Non-empty list | Reason |
     |---|---|
     | `filesWithNoToolChange` | no tool needs review: only instructions, prompts, tool order, key order, or formatting changed; a new file ships only definitions that a changed file with a base version already shipped; or, in a re-review, no tool text changed since the last review except edits from the base branch |
     | `removed` or `removedTools` | only tools were removed |
     | `addedThenDropped` | the branch added tools and dropped them again |
     | `broken` | a tool-list file no longer parses as one |
     | `notToolLists` | the changed JSON files are not tool lists (name the paths) |

   - A changed file that appears in none of these lists holds only tool changes
     that another file in `files` reviews (the plan reviews equal changes across
     files once), so it gets no dispatch of its own. In a re-review, a file the
     base branch deleted and this branch never touched is also in no list.
   - When every list is empty and `records` is 0, the reason is
     `the base branch deleted every changed tool list`.
   - Each `broken` or `removed` file goes to the user as a finding before the verdict.
   - List every `removedTools` and `addedThenDropped` entry in the summary. A removed
     tool whose name the PR title or body does not mention (in local mode, the
     range's commit messages, as step 5 reads them) goes to the user as a finding.
5. **Intended tools.** Collect every name in the plan's `reviewOnly` lists that
   appears as a whole word in the PR title or body
   (`gh pr view <number> -R OWNER_REPO --json title,body`, where OWNER_REPO is the
   repo identifier from "Orchestrator setup", resolved the same way in every mode);
   in local mode, in the subjects and bodies of the range's commit messages. A
   whole word means `vault_search` does not match inside `vault_search_by_tag`.
   None → `not stated`. Never pass the PR description itself.
   - This is ONE list for the whole step. Every dispatch gets the same
     `Intended tools:` line, even one whose `Review only:` names a single tool,
     because each report's Unintended text changes list covers every changed tool
     in its file (step 8).
     - Wrong: `Intended tools: vault_search` for a file whose only record is `vault_search`.
     - Right: the full list from this step, in every dispatch.
6. **Dispatch the first file; proofread the rest.** Only the FIRST entry in
   `files` goes to the reviewer. NEVER dispatch the reviewer for a later entry:
   the proofread at the end of this step covers it.

   The reviewer reads each tool twice: a cold read of the current definition
   alone, then a diff read against the base. A `Pass: cold` or `Pass: diff` line
   limits a dispatch to one of the two; without the line it does both. For the
   first entry in `files`:
   - `coldDispatch` false → one dispatch for the file's single batch, with no
     `Pass:` line.
   - `coldDispatch` true → one `Pass: cold` dispatch carrying only the current file
     and every name in `reviewOnly`, plus one `Pass: diff` dispatch per batch.
   - Include the `Repository root:` line, so the reviewer traces each edit's
     failures into the server's source.
   - Number the report files with one counter across the whole step:
     `report-1.md`, `report-2.md`, … in the parent folder. The `batch <n>` in each
     description counts within the file.
   - In local mode, change the prompt's `branch <branch>` and `PR #<number>` the way
     "Dispatch prompt changes" under Local review mode says.

   The parenthesized `(only when …)` note in this template is an instruction to
   you, not prompt text: keep the line, without the note, when its condition
   holds, and drop the whole line otherwise.

   ```
   Agent({
     subagent_type: "ship-check:tool-definition-reviewer",
     model: "<resolved model>",
     effort: "<resolved tool-definition effort>",
     description: "Tool definitions — <file name>, batch <n> — <resolved model> / <resolved tool-definition effort>",
     prompt: "Review the MCP tool definitions changed on branch <branch> (PR #<number>).\nCurrent surface: <current>\nBase surface: <base, or: none>\nIntended tools: <step 5's list, the same in every dispatch, or: not stated>\nRepository root: <repository root>\nReview only: <the batch's names>\nPass: diff   (only when coldDispatch is true)\nReport file: <parent>/report-<n>.md\nReturn the Defects list, the Unintended text changes list, and the Unfinished entries and Status lines."
   })
   ```

   The cold dispatch carries only these four review-input lines. Runtime dispatch
   controls, its model/effort label and Codex attribution still follow Execution:

   ```
   Agent({
     subagent_type: "ship-check:tool-definition-reviewer",
     model: "<resolved model>",
     effort: "<resolved tool-definition effort>",
     description: "Tool definitions — <file name>, cold read — <resolved model> / <resolved tool-definition effort>",
     prompt: "Current surface: <current>\nReview only: <every name in reviewOnly>\nPass: cold\nReport file: <parent>/report-<n>.md"
   })
   ```

   - Send every dispatch in one message. They write nothing but their reports, so
     they run in parallel.
   - **Codex:** spawn `agent_type: "ship-check:tool-definition-reviewer"` with the
     resolved model and reasoning_effort, with `fork_turns: "none"`, as required
     by Execution. Codex has no operation to close an agent, so a
     spawn refused with "agent thread limit reached" waits on `wait_agent` for one of
     this step's own dispatches, then retries. When none of this step's dispatches
     is running, the refusal fails the step.
   - **OpenCode:** the subagent is `ship-check--tool-definition-reviewer`.
   - The runtime has no reviewer agent → `not dispatched: no reviewer agent in this
     runtime`; the verdict rule below applies.
   - A dispatch that errors (an API error, a timeout) is retried once. A second
     error fails the step.
   - A reviewer that cannot write its report file returns the report inline, under
     a `Report file not written:` line. Save it to the named path yourself.

   **Proofread the later files yourself**, from the plan's `proofread` list. Each
   line there is text a later file adds that no earlier file adds to the same
   tool, so the reviewer never reads it. Read every line and flag ONLY:
   - a typo or misspelled word;
   - a grammar error: a missing, doubled, or wrong word;
   - a sentence the configuration left broken by dropping a clause, such as a
     dangling "or", an empty list, or a "see" with no target;
   - a tool name the file does not serve. The file's own tool names are the
     `inScope` list of `bun <script> --current <current> --names`, where
     `<current>` is the `files` entry with the same `path`.

   Do NOT judge facts, length, routing, or rubric dimensions in these lines; the
   first file's review covers the wording the files share.
   - Wrong: flagging "this line repeats the schema" in a `readonly.json` line.
   - Right: flagging `Prefer  to change part of a note.` where the
     configuration dropped the tool name.

   Write each finding as a Defect with the file path, the tool, the line, and the
   corrected text. An empty `proofread` list means there is nothing to proofread.
7. **Unfinished entries.** A report whose `Unfinished entries:` count is above 0
   names its unfinished tools on that line. For each such report, send ONE
   continuation dispatch: the same file and inputs as that report's dispatch,
   `Pass:` line included, with `Review only:` set to its unfinished names. A diff
   dispatch held at most eight names, so its continuation stays within the
   eight-tool limit (step 4).
   Names still unfinished after the continuation make the step `partial`; never
   send a second continuation.
8. **Triage the findings.** The reviewer reports without flag categories, so give
   each Defect one of inter-phase triage's five categories (its step 1) yourself,
   then run inter-phase triage on each report's Defects and on your proofread
   Defects:
   - A fix that edits only description text is not an interface change. A fix that
     edits an input schema (a type, `required`, `enum`, or a parameter name) is an
     interface change, so its finding goes to the user.
   - An unintended text change ALWAYS goes to the user, never to a fix. Only the
     author knows whether it was meant. Run inter-phase triage on it as a finding
     the user decides (inter-phase triage step 5).
   - Each finding step 4 sends to the user also goes through inter-phase triage as
     a finding the user decides: a broken or removed file, and a removed tool that
     the PR title or body (in local mode, the range's commit messages) does not
     mention.
   - Count unintended changes once per tool and change: entries in two reports are
     one change when they name the same tool and the same shared line or changed
     part. A report's Unintended text changes list covers every changed tool in its
     file, not only its `Review only:` names, so one change appears in every report
     on that file.
   - A tool listed in `alsoChangedOnBaseBranch` was changed on the base branch too:
     say so with any finding on it, since its diff can hold the base branch's edit.
   - Fixes follow the mode's rule in the table below. The re-review covers them.
9. **Record the tool-review commit.** Write HEAD_SHA and MERGE_BASE into the step's
   `Tool Definitions:` summary line (see Reporting; "N reviews" is the first
   file's `reviewOnly` count, and "P lines proofread in M files" counts the lines
   and entries in `proofread`) on every outcome: not dispatched (including `records` 0), complete,
   or partial or failed once the user accepted the missing coverage. A partial or
   failed step the user has not accepted keeps the previous tool-review commit, so
   its tools are reviewed again next time. In the same line, write `classes:`
   listing every text-class fix applied in this review's triage, as
   `<name> (<tool>): <test>`, the test being one sentence in the words of the check
   that found it. A text class is a fault that the tool definitions in the surface
   file alone can settle. "The re-review", step 6, sweeps these classes; each
   re-review keeps the field, adds the classes it sweeps and marks them swept
   (re-review step 7), so a later sweep reads each test and mark from it.

#### The re-review

Run it whenever the step runs again in this session on the same branch: before
every merge-ready verdict (see "Pre-merge delta review"), and on any later
`/ship-check`. From the step's last summary line, take the tool-review commit as
TOOL_REVIEW_SHA and its merge base as OLD_MERGE_BASE. Below, "main step N" is a
step of the numbered list above and "re-review step N" a step of this list.

1. Recompute MERGE_BASE and HEAD_SHA as in main step 1.
2. Run main step 2's gates over the branch's edits since the last review:
   ```
   git -c core.quotepath=off diff --name-only TOOL_REVIEW_SHA HEAD_SHA -- '*.json'
   git grep -l '"inputSchema"' HEAD_SHA -- <every listed path>
   git grep -l '"inputSchema"' TOOL_REVIEW_SHA -- <every listed path>
   ```
   When MERGE_BASE differs from OLD_MERGE_BASE, run them again over the base
   branch's edits between the two merge bases:
   ```
   git -c core.quotepath=off diff --name-only OLD_MERGE_BASE MERGE_BASE -- '*.json'
   git grep -l '"inputSchema"' MERGE_BASE -- <every listed path>
   git grep -l '"inputSchema"' OLD_MERGE_BASE -- <every listed path>
   ```
   The gates pass when either set of commands finds a changed tool list.
3. Plan with `--since`, in a fresh parent folder:
   ```
   bun <script> --plan --repo <repository root> --from MERGE_BASE --to HEAD_SHA --since TOOL_REVIEW_SHA --since-from OLD_MERGE_BASE --out <new parent>/plan
   ```
4. Read the plan, collect the intended tools, dispatch the first file, proofread
   the rest, and send continuations as in main steps 4-7. A non-null `base` is a file the script composes from several
   commits: for each tool under review, the version its diff starts from, and the
   current version of every other tool. For example, when `vault_search` changed
   since the review, `vault_read_note` did not, and the base branch changed
   neither, the composed `base` holds `vault_search` as it was at TOOL_REVIEW_SHA
   and `vault_read_note` as it is at HEAD_SHA. Diffed against it, a file shows
   only this branch's edits since the review, so a dropped fact is one dropped
   since then. A `base` of null marks a file that was not a tool list at the
   review; its tools are reviewed with no base.
5. **Triage and hold.** Triage as in main step 8 ("Triage the findings"),
   except that every re-review finding goes to the user, with `triage-finding`'s
   Instructions input "the user decides this finding; fix now or dismiss; no card:
   a tool-text fix found while the PR is open lands in that PR". NEVER fix a re-review finding through triage: each round
   rereads whole tools and can raise new small defects, and fixing them would
   start the loop again. The user's earlier decisions stand for text that did not
   change. Collect the user's answers. A `Fix` result here is held as an instruction,
   not applied: this is the one exception to inter-phase triage step 5's "apply
   it as step 4 says". Nothing is edited on disk until re-review step 7, so no
   commit made before then can include the held fix.
6. **Sweep the classes.** Run this step when the user chose to fix at least one
   text-class defect this round (main step 9 defines a text class), such as an
   unexplained returned field or a dangling referent. Run it also when the
   `classes:` field holds an entry with no sweep mark, even in a round with no
   such fix. A class whose test needs the handler code stays with bug-check and
   you.
   - **Classes to sweep:** each text class this round's accepted defects name,
     plus each `classes:` entry with no sweep mark, read with its test from the
     latest `Tool Definitions:` summary line. Each class carries its one-sentence
     test. When a named check found the accepted instance (a Structure test, a
     caller-use shape), copy that check's words: a paraphrase can narrow the test
     and miss instances.
   - **The first file:** plan as main step 3 ("Plan the dispatches") does,
     without `--since`, in a fresh parent folder, and send `Pass: class` over
     the first file's `batches` (every tool the PR changes in that file, eight
     to a batch), all in one message. Each dispatch carries `Current surface:`,
     `Review only:` (one batch), `Pass: class`, `Classes:` (one line per class:
     its name, its test, its quoted accepted instance, and the fix the user accepted,
     or for a class read from the `classes:` field, the fix applied in that
     earlier triage) and `Report file:`. It carries no `Intended tools:`,
     `Base surface:` or `Repository root:` line.
   - **The other planned files:** check the same class tests yourself on each
     tool that has `proofread` lines (only the first file gets a reviewer). Read its whole definition with
     `bun <script> --current <that file's current> --show '<tool>'`, apply the
     test, and report only instances in its proofread lines.
   - **A class this round accepts again after an earlier sweep** is swept only
     over tools changed since then: plan with `--since <the SHA in its sweep
     mark> --since-from <the merge base in its mark>`. Classes with different
     scopes go in separate dispatch sets.
   - **A `partial` report:** re-dispatch its unfinished tools once, four per
     dispatch, half the eight a batch holds, since that batch did not finish.
     List tools still unfinished to the user with the class questions; the verdict
     waits until they are swept or the user accepts the gap.
   - **Ask:** drop sweep instances the user already decided this session (same tool,
     same sentence). Pass the rest to `triage-finding` as findings the user
     decides, one call per class listing its instances, so the user gets one question
     per class. Sweep findings NEVER start another sweep in this round.
7. **Commit and record.** From the second re-review (in local mode, from the
   first), ask the round question (the "From the second re-review, the user
   decides…" bullet below) after the sweep's answers. Then apply every accepted
   fix and commit once. Re-review step 8 records HEAD_SHA, the commit before
   these fixes, so the next re-review reads them; the round question's
   no-further-review answer records the fix commit instead. In the same
   `Tool Definitions:` summary line, write `re-review round <n>`, with n the
   round count that bullet keeps. In `classes:`, add each class this round swept
   that it does not list yet, with its test, and give each class this round
   swept the sweep mark `swept at <HEAD_SHA read> (merge base <MERGE_BASE>)`,
   replacing an earlier mark. The summary line is rewritten on each pass, so
   carry the earlier `classes:` entries forward.
8. Record the new tool-review commit as in main step 9 ("Record the tool-review
   commit").

- **A reorder-only edit may skip its dispatch, at your judgement.** At re-review step 4,
  before dispatching, read each `reviewOnly` tool's diff against the plan's
  `base` (`bun <script> --current <current> --base <base>`). Leave a tool out of
  the dispatch when every change to it only reorders text the last review
  already read, so each claim reads the same before and after the edit:
  - a clause or sentence moved, or sentences joined or split;
  - the words around a moved part changed only to fit the new sentence: a
    connective, a pronoun, or a verb's form.

  A changed word that carries a fact (a tool or parameter name, a number, a
  condition, a remedy, an error message) is not a reorder: dispatch that tool.
  - Wrong: dispatching the reviewer because "Properties are kept as written, and
    CRLF line breaks are saved as LF — properties must be edited via X" became
    "Properties are kept as written — edit them via X. CRLF line breaks are
    saved as LF."
  - Right: skipping that tool, and dispatching it when the same edit also adds
    "or Y" to the editors it names.

  When you skip a tool:
  1. Name it in the step's `Tool Definitions:` summary line:
     `not dispatched: reorder only (<tools>)` when you skip every tool, or
     `; reorder only, not dispatched: <tools>` after the outcome otherwise.
  2. Record the new tool-review commit as in re-review step 8, so the next
     re-review diffs from the reordered text.
- **From the second re-review, the user decides whether the round's fixes get
  another review** (in local mode, from the first; see By mode). Count, in this
  session, the re-reviews that dispatched a reviewer (a `not dispatched` or
  reorder-only round is not one; sweep dispatches belong to their round); the
  first such re-review in a session is round 1. From round 2, after the user's answers
  to the round's findings and its sweep, when the user accepted at least one fix, ask
  once: fix and run one more re-review, or fix with no further re-review. When
  the user accepted no fix, ask nothing and record the round.
  - With no further re-review, record the fix commit as the tool-review commit
    when its parent is the round's `HEAD_SHA` (with the round's merge base), so
    the commit holds only this round's fixes, and add
    `accepted unreviewed: <tools> at <SHA>` to the summary line. The next
    verdict check then finds no tool text changed since that commit, and the
    `Tool Definitions:` line does not hold the verdict.
  - When the parent differs, record the round's `HEAD_SHA` instead and tell the user
    the fixes could not skip their review, so the next verdict reviews them.
  - A later edit to those tools is reviewed as usual. Carry the
    `accepted unreviewed:` field forward until then, and drop each tool from it
    once a re-review dispatch reads it.
  - NEVER offer a task-board card for a re-review finding or fix.
- No recorded tool-review commit, or one git cannot find (the gate's `git diff`
  reports a bad object, or the script exits 2 with "not a commit") → run the step in
  full and say so in the summary.
- In "Pre-merge delta review" step 2, a delta that changes tool text is never
  trivial.

#### By mode

| Mode | When it runs | What happens to findings | Class sweep (re-review step 6) | Round question |
|---|---|---|---|---|
| Default | After Phase 5; re-review before each merge-ready verdict | First review: triage, fixes committed and pushed by "Push the fixes". Re-review: to the user | Runs in step 6 | From round 2 |
| `--comment` | After Phase 5; no re-review (Phase 6 is skipped) | One PR-level comment holding each report's Defects and Unintended text changes, posted under "Non-inline findings still land on the PR" with component `tool-definitions`; nothing edited | Not applicable: no re-review | Not applicable |
| `--report` | After Phase 5; re-review whenever a merge-ready verdict is checked or ship-check runs again in the session | To the user only; `--report` wins over every other mode's fixing rule | Never: nothing is fixed in the run | Never asked; the summary line still writes `re-review round <n>` |
| `--local`, `--diff` on a branch | On the range; then, when triage committed a tool-text fix, one re-review before the summary | First review: triage, fixes committed. Re-review: to the user | Runs in step 6 of each re-review, including repeated runs in one session | From round 1, because a local run makes its re-review before the summary: the same two options. "One more re-review" runs another before the summary; "no further re-review" records `accepted unreviewed` |
| `--local` on `main` or a detached head | On the range | To the user only, under the local-on-`main` rule | Never | Never |
| Standalone pr-monitor's tool-text re-review | Before a merge-ready verdict, when tool text changed since the last review (pr-monitor's "Tool text" item runs this section) | As in default | As in default (it runs this section) | As in default |
| `--inline`, `--fork` | Invoke the `tool-definition-review` skill in this context or a fork with the same inputs, file by file, at most eight tools per diff pass | As in default; the status can be `complete` and is labelled "not cold", because the cold read ran with this session's context instead of a stranger's | As in default | As in default |
| `--skip tool-definitions` | Never, and no re-review | Summary: `skipped` | Never | Never |
| `--only` including `tool-definitions` | After the other selected phases | As in default | As in default | As in default |
| `--only` without `tool-definitions` | Never | Summary: `not selected` | Never | Never |
| `--model`, `--effort` | Execution's resolved controls, including each continuation, re-review and class pass | — | — | — |

#### Verdict

Withhold the merge-ready verdict (in comment and local modes, the `ship` verdict)
until the user accepts the missing coverage in words when the step:

- failed: the script exited non-zero, Bun is missing, the parent folder could not
  be created, a dispatch failed after its retry, or a spawn was refused while none
  of this step's dispatches was running;
- stayed `partial` after its continuation;
- left tools unswept in a class sweep ("The re-review", step 6) after their one
  re-dispatch, unless a later sweep covers them; or
- could not be dispatched because the runtime has no reviewer agent.

Deferred findings already hold the verdict, a `Pending` one included until it settles
(inter-phase triage step 5), as pr-monitor's Step 5 also lists pending findings as
blockers. Reporting says which of them to put to the user for a decision before any
verdict.

### Docs review (conditional)

Run this after Phase 5, its triage and the design pass's first pass, beside the
tool-definition review: run both steps up to their dispatches, then send both
steps' dispatches in one message (step 4). The prose proposals you accept and triage
fixes change document text, and this review must read the text they leave. It reviews each
**document a person reads** that the change touches, as the people who read it,
with the project's docs guide in hand. It is not a numbered phase. It runs only
when the gate in step 2 passes, and only `--skip docs-review` or an `--only` list
without `docs-review` turns it off. The `ship-check:docs-reviewer` agent reports;
you triage.

1. **Resolve the base.** Call the base commit MERGE_BASE and the head commit
   HEAD_SHA, both full SHAs (`git rev-parse <ref>`), never a symbolic ref, because
   step 9 records them for a later re-review.
   - **PR mode:** take a fresh merge base rather than REVIEW_BASE:
     ```
     git fetch origin <base-branch>
     git merge-base origin/<base-branch> HEAD
     ```
   - **Local mode:** MERGE_BASE is REVIEW_BASE.
   - **Both modes:** HEAD_SHA is the output of `git rev-parse HEAD`.

   The tool-definition step uses the same two names. When both steps run, they
   resolve them at the same point, so the names hold the same commits.
2. **Gate (git only).** List the documents a person reads that the change
   touches, at the repository root (inside a subfolder, git lists only that
   folder's changes):
   ```
   git -c core.quotepath=off diff --name-status --no-renames MERGE_BASE HEAD_SHA -- '*.md' ':(exclude,glob)**/skills/**' ':(exclude,glob)**/agents/**' ':(exclude,glob)**/__tests__/**' ':(exclude,glob)**/fixtures/**' ':(exclude,glob)**/templates/**'
   ```
   The exclusions are the `Docs:` line's (Reporting): agent instructions in
   skill and agent folders, test fixtures and templates are not documents a
   person reads. `--name-status` gives each path its status; `--no-renames`
   lists a renamed document as a deletion and an addition, so each path exists
   at one side.
   - No path listed → the step is `not dispatched: no document changed`.
   - Mark each path: `A` → `(added)`, `M` → `(changed)`, `D` → `(deleted at
     head)`. An `A` or `M` path whose first ten lines at HEAD_SHA say it is
     generated (a marker such as `@generated` or `DO NOT EDIT`) takes
     `(generated)` in place of its status.
3. **The docs guide, then the long passages.** Read the project's
   `CLAUDE.local.md` section `## Docs guide` fresh every time, from the main
   checkout: in a worktree, the file lives in the parent of `git rev-parse --git-common-dir`. Choose the tool
   by where the file lives: a symlink into an Obsidian vault is read through the
   vault MCP tools (`vault_read_note`) at its vault path, the symlink's target
   (`readlink <file>`) relative to the vault's root folder; a plain file is read
   with the Read tool. The section holds one `- Guide: [[<vault path>|…]]`
   bullet, and may hold `- Trims: apply`, the opt-in step 7 reads. Write
   `Docs guide: <the vault path, with .md>` for the dispatch; a missing file or
   section → `Docs guide: none`; an unreadable section → `Docs guide: none` and
   `guide unreadable` in the summary line. With `none`, the reviewer names
   readers from the repository's `AGENTS.md` docs section, or from each
   document's content when `AGENTS.md` has none, and triage never
   applies a trim, cut or merge (step 7).
   Then **measure the long passages** of the gate's documents that are neither
   `(generated)` nor `(deleted at head)`, from the merge base in a re-review too:
   ```
   bun ${CLAUDE_SKILL_DIR}/scripts/passage-growth.ts --repo <root> --from MERGE_BASE --to HEAD_SHA <document>...
   ```
   When the runtime left `${CLAUDE_SKILL_DIR}` unreplaced, put the folder this
   `SKILL.md` was read from in its place. The output is `none` or the entries,
   separated by `; `: the changed sections, paragraphs and list items that are over
   twice their siblings' median length. A section's entry says `whole section` and
   stands for everything inside it. On a non-zero exit, write
   `long passages: error: <stderr>` in the summary line and tell the user; the
   verdict is withheld until the script runs.
4. **Batch and dispatch.** Split the gate's list into dispatches of at most eight
   documents and at most 150 KB of head text (`git show HEAD_SHA:<path> | wc -c`,
   whole sizes; 0 for a document deleted at head), grouped by the guide's doc
   map (a sibling set such as the deploy guides stays together; with no guide,
   by folder). The two caps bind and the grouping yields to them: a group
   larger than a cap is split at document boundaries, and a document larger
   than the byte cap alone is its own dispatch. The caps keep one reviewer's
   reading, the documents plus the code it opens to check them, inside its
   context; the grouping keeps the documents one reader compares in one read.
   A document is never split across dispatches; the reviewer reads every document
   whole. Send every dispatch in one message, with the tool-definition
   dispatches when that step dispatches too; the reviewers write nothing but
   their reports, so they run in parallel. Number the report files with one
   counter across the step: `docs-review-1.md`, `docs-review-2.md`, … in a fresh
   parent folder (`mktemp -d <scratchpad>/probe-docs-review-XXXX`; with no
   scratchpad, `/tmp`). Use the Ordinary review class (Execution). In local
   mode, change `branch <branch>` and `PR #<number>` the way "Dispatch prompt
   changes" under Local review mode says. The parenthesized `(only when …)`
   notes are instructions to you: keep the field, without the note, when its
   condition holds, and drop the whole field, its label line included,
   otherwise.

   ```
   Agent({
     subagent_type: "ship-check:docs-reviewer",
     model: "<resolved model>",
     effort: "<resolved docs-review effort>",
     description: "Docs review — batch <n> — <resolved model> / <resolved effort>",
     prompt: "Review the documents changed on branch <branch> (PR #<number>) as their readers.\nBase: <MERGE_BASE>\nHead: <HEAD_SHA>\nRepository root: <repository root>\nDocs guide: <vault path | none>\nDocuments:\n<this batch's paths, one per line, each with its status>\nAll documents:\n<every path the gate listed, one per line>   (only when the step has more than one batch)\nCandidates:\n<the held proposals on these documents, from the design pass's first pass, Phases 1, 3, 4 and 5 and delta reviews, one per line, with the sentences each names>   (only when one of them held a proposal on these documents, see "Design pass", step 5)\nCuts: <one line per piece the user cut this session: file, what was removed, the reason>   (only when the cut list is not empty)\nDecided: <one line per record that holds the user's words (step 9): document, section, quoted sentence, decision, user's words (<date>): "…">   (only in a re-review)\nLong passages:\n<the script's entries for these documents, one per line>   (only when it listed any)\nSince: <DOCS_REVIEW_SHA>   (only in a re-review)\nReport file: <parent>/docs-review-<n>.md\nReport only: edit, commit, push and post nothing. Return the Findings list and the Unfinished documents and Status lines."
   })
   ```

   - **Codex:** spawn `agent_type: "ship-check:docs-reviewer"` with the resolved
     model and reasoning_effort, with `fork_turns: "none"`, as Execution requires;
     a spawn refused with "agent thread limit reached" waits on `wait_agent` for
     one of this step's own dispatches, then retries. When none of this step's
     dispatches is running, the refusal fails the step.
   - **OpenCode:** the subagent is `ship-check--docs-reviewer`; it returns its
     report inline.
   - The runtime has no reviewer agent → `not dispatched: no reviewer agent in
     this runtime`; the verdict rule below applies.
   - A dispatch that errors (an API error, a timeout) is retried once. A second
     error fails the step.
   - A reviewer that cannot write its report file returns the report inline,
     under a `Report file not written:` line. Save it to the named path yourself.
5. **Check that the reviewer edited nothing**, as "Verify the tree stays clean"
   says for every report-only dispatch: right after the dispatches return,
   `git status --porcelain` prints nothing and `git rev-parse HEAD` equals
   HEAD_SHA; when either fails, stop and dispose of the edits as that section
   says, since a dirty tree can be a concurrent session's work.
6. **Unfinished documents.** A report whose `Unfinished documents:` count is
   above 0 names them on that line. For each such report, send ONE continuation
   dispatch: the same inputs with `Documents:` cut to its unfinished names.
   Documents still unfinished after the continuation make the step `partial`;
   never send a second continuation.
7. **Triage the findings.** The reviewer reports in its own classes; map each
   class to inter-phase triage's categories, then run inter-phase triage on
   every report's Findings. When the step ran in several dispatches, triage
   every report's `second home`, `wrong reader`, `wrong section` and `trim` findings together
   before applying any, so a move in one batch and a trim of its destination in
   another cannot leave a fact homeless or two pointers circular. Commit every
   docs fix of this step with the trailer `Ship-Check: docs-review · <model-id>`
   (Attribution): the reviewer attributes a removal to the pipeline when the
   removing commit carries a `Ship-Check:` trailer.

   | Finding class | Category | Rule |
   |---|---|---|
   | `contradicts code`, `contradicts another document` | A defect | `Fix` when small: at the fact's home and in every copy |
   | `dropped fact`, removed by the pipeline | A defect | `Fix`: restore it at its home |
   | `dropped fact`, removed by the author | The user decides | Only the author knows whether it was meant, as an unintended tool-text change (the tool-definition step, step 8) |
   | `lost lead or emphasis`, `orphaned section` | The user decides | Restoring a cut or a lead is a design choice on the document |
   | `order`, `second home`, `wrong reader`, `wrong section`, `format`, `generated copy stale` | `complex fix` | The matrix's rows apply; a `wrong reader` move lands in the destination document with a pointer left behind |
   | `trim`, `cut`, `merge` of a passage `passage-growth.ts` lists | You decide | "Settling a long passage", with the reviewer's replacement as the start of your cut |
   | Any other `trim`, `cut`, `merge` | The user decides, unless the project's `## Docs guide` section carries `- Trims: apply` | With that opt-in, triage may apply a `confident` one whose every dropped clause has a home, except a clause of a deliberate-copy class (the guide's list), which always goes to the user. NEVER applied by triage when `Docs guide:` is `none` |
   | Any class marked `untouched text` (a fault in a section no hunk touches; a fault anywhere in a touched section carries no marker and takes its class's row, and a passage this change's code made stale is `contradicts code`, not this) | `pre-existing gap` | Never an edit in this change; `triage-finding` can propose a card |

   The session that runs a real review which proposed a trim, cut or merge records the
   PR and its outcomes (proposed, approved by the user, decided by the agent, applied,
   kept after merge) on the project's task-board card that counts those outcomes, when
   the board keeps one.

   Pass each "the user decides" row to `triage-finding` with the instruction
   "the user decides this finding" (the docs entry among inter-phase triage step
   5's six kinds). A finding on approved copy, a `Cuts:` piece or a
   `Decided:` entry never reaches triage: the reviewer clears it, and when a
   reviewer still reports one, check its quoted sentence against the record and
   drop the finding when the record covers it. The record is the guide's
   approved-copy section (read it at the `Docs guide:` path) and the user's
   decisions this session, nothing else: a plan note's check, a task note, a
   commit message or a session log says what an edit intended, not that the
   user approved the copy, so triage never leaves a finding on that ground. A
   docs finding is a defect in the text, a decision for the user or a sentence
   that stays, never "new handling": the matrix's `Unevidenced or low-cost` row
   does not apply to it. Before a `contradicts code` or `contradicts another
   document` finding takes its `Fix` row, check its `Misleads:` line against the
   test in "Copy and claims": the document's reader, the case they meet and what
   they would do differently. When one of the three has no answer, leave the
   sentence and log the finding with the missing one.
   - Wrong: `Fix` on a security policy's "Every path a client sends is resolved
     then prefix-checked", because one kind of name is refused for its separators
     instead. The reporter reads that path traversal is blocked, and it is.
   - Right: `Fix` on a settings row that says a rejected token opens the sign-in
     page, when the container stops instead. The self-hoster waits for a page that
     never opens.
8. **The post-fix check.** After every commit that applies docs findings (step
   7's fixes here; each re-review round's held fixes; an `accepted unreviewed`
   round's fixes) and before its push, for each document the commit edited, run
   `git diff <the head the reviewer read> HEAD -- <path>` and read every removed
   clause. Each one must have the home its finding named, at the new head: open
   that document and section, or the code comment when the clause is how the code
   works, and quote the line. A clause with no home is
   restored at its home, in one more commit, before the push, unless its removal
   is on the session's cut list or among the decided findings (a deletion the user
   approved is never restored), its finding recorded that no reader asks for
   the fact, or it belongs to a long passage and step 3 of "Settling a long passage"
   found no loss for it. This check needs no dispatch.
9. **Record the docs-review commit.** Write HEAD_SHA (the head the reviewer
   read, before step 7's fixes) and MERGE_BASE into the step's `Docs review:`
   summary line (see Reporting) on every outcome: not dispatched, complete, or
   partial or failed once the user accepted the missing coverage. A partial or
   failed step the user has not accepted keeps the previous docs-review commit,
   so its documents are reviewed again next time. Write every finding decided
   this round (document, section, quoted sentence, decision) into the
   session log through the `checkpoint` skill (outside this plugin; it writes
   the session's log; without it, write them into the session's own notes file
   and name that file instead) at the time of the decision, and put the count and the
   log's path in the same line as `decided: <N> in <path>`, so a later pass in
   this session or another reads the decisions from the log that field names
   and never from memory.
   - **A decision the user made** ends with `user's words (<date>): "…"`, copied from
     the user's message; for an answer picked from a question, the option's label.
     Only these records become `Decided:` entries.
   - **A decision you made,** in a delegated run or on a long passage, ends with
     `agent: <the deciding evidence>`. NEVER send it to a reviewer: the next review
     has to judge the text without your opinion. When it raises the same finding,
     answer from this record.
   - Wrong, as a `Decided:` entry: "`Setup`: stays at this length, it is a five-step
     procedure", written by the agent. The reviewer clears the passage unread.
   - Right: the same decision in the log under `agent:`, and no `Decided:` entry.

#### The re-review

Run it whenever the step runs again in this session on the same branch: before every
merge-ready verdict (see "Pre-merge delta review", step 6), and on any later `/ship-check`.
Before you run it, read `${CLAUDE_SKILL_DIR}/references/docs-re-review.md` in full for its
six steps: the gate over the edits since the last review, the typo-only skip, the dispatch
with `Since:` and `Decided:`, every finding going to the user, and the commit and record.
With no recorded docs-review commit, or one git cannot find, run the step in full and say
so in the summary.

#### The final prose read

One reader who has not followed the rounds reads the documents' finished text,
because each re-review judges only the passages changed since the last one.

Run it once per PR, in the default mode and in standalone pr-monitor, before
the first merge-ready verdict, when the re-review is settled and nothing else
is left to change a document (no open review thread, no unfinished fix). NEVER
run it earlier, and NEVER run it again on a later head; edits after it take the
ordinary re-review. Skip it when the PR's document edits only add a name to a
list, a table row or a setting, and write `final prose read: no prose changed`.

When it is due, read `${CLAUDE_SKILL_DIR}/references/final-prose-read.md` for the
dispatch and what happens to its findings, before you dispatch it.

#### Settling a long passage

**You decide every passage `passage-growth.ts` lists,** because you hold the change's
context and the docs guide. When it lists one, read
`${CLAUDE_SKILL_DIR}/references/settling-a-long-passage.md` before you judge the passage,
and follow its steps. A reason written beside the long version settles nothing: you commit
a cut at the siblings' length first, then put back only what the reader would lose.

#### By mode

| Mode | When it runs | What happens to findings | Round question |
|---|---|---|---|
| Default | After Phase 5; re-review before each merge-ready verdict | First review: step 7's triage, fixes committed and pushed by "Push the fixes" after step 8. Re-review: to the user | From round 2 |
| `--comment` | After Phase 5; no re-review (Phase 6 is skipped) | One PR-level comment holding each report's Findings, posted under "Non-inline findings still land on the PR" with component `docs-review`; nothing edited | Not applicable |
| `--report` | After Phase 5; re-review whenever a merge-ready verdict is checked or ship-check runs again in the session | To the user only; `--report` wins over every other mode's fixing rule | Never asked; the summary line still writes `re-review round <n>` |
| `--local`, `--diff` on a branch | On the range; then, when triage committed a document fix, one re-review before the summary | First review: triage, fixes committed. Re-review: to the user | From round 1 |
| `--local` on `main` or a detached head | On the range | To the user only, under the local-on-`main` rule | Never |
| Standalone pr-monitor's docs review | Before a merge-ready verdict (pr-monitor's "Docs text" item runs this section): a first review when no docs-review commit is recorded, else a re-review when a document changed since that commit | As in default | As in default |
| `--inline`, `--fork` | Invoke the `docs-review` skill in this context or a fork with the same inputs, batch by batch | As in default; labelled "not cold" | As in default |
| `--skip docs-review` | Never, and no re-review | Summary: `skipped` | Never |
| `--only` including `docs-review` | After the other selected phases | As in default | As in default |
| `--only` without `docs-review` | Never | Summary: `not selected` | Never |
| `--model`, `--effort` | Execution's resolved controls, including each continuation and re-review | — | — |

#### Verdict

Withhold the merge-ready verdict (in comment and local modes, the `ship`
verdict) until the user accepts the missing coverage in words when the step:

- failed: the parent folder could not be created, a dispatch failed after its
  retry, or a spawn was refused while none of this step's dispatches was running;
- stayed `partial` after its continuation;
- could not be dispatched because the runtime has no reviewer agent; or
- read the guide as `guide unreadable` (step 3), or returned a report whose
  `Guide:` header says `unreadable`, since the review ran without the project's
  readers.

Withhold it as well, whatever the user accepted above, while `passage-growth.ts` lists a
passage at the head about to be called merge-ready that "Settling a long passage" has not
settled, or while the script exits with an error. Run the script on that head before EVERY
merge-ready verdict, when no re-review was dispatched too.

Deferred findings already hold the verdict, a `Pending` one included (inter-phase
triage step 5).

### Security audit (conditional)

Run this checkpoint after Phase 5 triage, the first design pass, tool-definition
triage and docs review triage, before "Push the fixes". In standalone
pr-monitor, resolve REVIEW_BASE with "Before starting" step 2 and controls with
Execution before this procedure.
Comment and local/report runs use the same position without pushing. Ordinary pr-review retains its security dimension.

#### Select profiles from changed behavior

Inspect the full review range and relevant call paths, including configuration
and dependencies. Filenames alone never select or exempt a profile. Identify
who or what can reach each affected path and what authority, resources, consent
or provenance the path uses or protects. An application can enforce a distinct
grant or protect trusted state even when every process runs under the same OS user.

| Changed behavior | Profiles |
|---|---|
| Authentication, token/session flows, unauthenticated handlers, network exposure, proxy/origin trust | `access` |
| Changes affecting authorization, scope or isolation, or a trust or authority boundary for file operations, command execution or structured input | `data`; also `access` when callers without credentials reach it through an `access` surface |
| Credentials, cryptography, security-relevant configuration | Select from actual reachability and the protected grant. |
| Local command or file handling that only protects or changes defaults for trusted callers acting with their existing authority | None when the change leaves grants, consent, protected provenance and input trust boundaries intact. |
| Docs, comments, cosmetic or test-only changes with no runtime security change | None solely because a security filename appears. |

For each selected profile, name the complete security paths and dependencies to
audit. The diff selects those paths; the auditor follows them through unchanged
code too. Record inspected scope and reason when no profile applies. Apply the
mode rules below before launching any auditor; skipped or unselected audits do
not dispatch.

#### Pin, dispatch and triage

1. Record full `REVIEW_BASE` and `HEAD` SHAs and inspect `git status --porcelain`.
   Relevant uncommitted source cannot be covered by committed HEAD. Mark the audit
   `blocked` with the paths and next action (pin those changes in a commit); NEVER
   commit automatically in comment/report mode or imply HEAD covers dirty files.
2. Read the bundled security-audit skill's Dispatcher guidance and steps 2-3.
   Use this review's pinned HEAD instead of its standalone default branch.
   Create one clean detached checkout and one scratch directory PER auditor (one
   per selected profile, plus each second auditor the guidance names), verifying
   each SHA and clean status before dispatch. Separate
   checkouts isolate dependency installs as well as probes. Collect known
   advisories/cards once per run and record lookup failures with their error text.
3. Dispatch one fresh `ship-check:security-auditor` per selected profile
   (`ship-check--security-auditor` in OpenCode), plus any second auditor, through
   the route the Dispatcher guidance resolves, with every field from the bundled
   dispatch template. Set `Review base:` to REVIEW_BASE and `Selected surface:` to
   the complete paths/dependencies. With one profile, `Other auditor's scope:` says
   `no parallel auditor; unaudited: <other profile and surfaces>`.
4. Merge and spot-check reports as security-audit step 5 says. Triage privately
   before fixing, following Inter-phase triage within this run's permitted
   operations. The auditor always reports only. Before Push the fixes, the
   orchestrator applies permitted fixes and commits without pushing; monitoring
   routes fixes through pr-monitor's commit/push and follow-up steps. Comment/report runs keep recommendations
   private and apply nothing. Missing roles, unfinished results or material
   "Could not check" scope block coverage; name the missing check and next action.
5. Keep each profile's audit SHA, review base, examined paths/dependencies and
   report separately from the general reviewed SHA. Security fixes invalidate
   affected evidence: apply every triaged fix from a round and commit, then run
   ONE re-audit of the affected profiles at the new head, and run the readiness
   check below before an unqualified verdict. Newly reported findings never
   invalidate coverage; fixes do. A finding the auditor marks as the uncovered
   half of a known card stays in the ranked table and goes through triage like
   any other; triage records it on that card.
   Stop owned processes and use security-audit step 8 for EACH checkout. Retain
   only needed probe evidence, naming its paths in the private record.
6. **Stop after two one-mechanism rounds.** When two consecutive audit rounds
   return only new edge cases of one mechanism (findings whose `Where:` lines
   fall in the same function at the audit SHA and whose `Fix:` lines or fix
   diffs touch the same guard), the next step is the cap, not another round.
   Offer it to the user; under a delegated run, decide it with the model guide's
   advisor and log the consult. Taking the cap means: commit this round's fixes;
   run one covering re-audit of the affected profiles whose dispatch names the
   class card in `Known cards:`; card the class with what a bounded fix would
   need; start no further audit round for that mechanism. Coverage then reads
   `capped` (below). A later fix inside the carded class records its SHA in that
   state and starts no round; a fix outside the class re-audits its affected
   profile as the readiness rule says.

#### Modes and readiness

| Mode | Action and coverage |
|---|---|
| Default, `--comment`, local, `--report` | Run when triggered; findings stay private. Require complete relevant coverage for an unqualified ready/ship verdict. |
| `--inline`, `--fork` | Still dispatch a fresh dedicated auditor with resolved model/effort. Inline or inherited review never counts as independent coverage. |
| `--only security-audit` | Audit only; report audit outcome without a full-pipeline readiness claim. |
| `--only` including `security-audit` | Run after the other selected checks; label the run's partial pipeline scope. |
| `--only` excluding `security-audit` | Do not launch; record `not selected` and make no full-pipeline coverage claim. |
| `--skip security-audit` | Honor the explicit waiver for initial/delta audits; record `skipped by request`, never `audited`. Other readiness gates still apply. |
| A narrower instruction forbids agents | Do not substitute inline review; record `blocked` and request permission to use the dedicated role. |
| A provider safeguard stops an auditor | Run the Dispatcher guidance's fallback routes before recording `blocked`; record each route tried and its result privately. |

Before EVERY ready/ship verdict, including comment/local summaries, reselect
profiles from the current review range and call paths using a fresh head and
review base. Include base-branch updates. Reselect even after `not triggered`,
and consider profiles never audited. Start newly applicable profiles first.
Then inspect changes since EACH existing profile's audit SHA and any base change
against its examined paths and dependencies. Rerun only affected profiles at the
new pinned head; reuse unaffected evidence with the inspected delta and reason.
Security fixes invalidate affected coverage; unrelated polish does not. After a
round's fixes, one re-audit of the affected profiles at the new head restores
coverage; a fix inside a capped class records its SHA in the `capped` state
instead (step 6).

Report exactly one coverage state: `audited: <profiles, each SHA and base>`,
`capped: <class card>, <profile> at <SHA>; fixes since: <SHAs or none>`,
`not triggered: <inspected scope and reason>`, `skipped by request`, `not selected`,
or `blocked: <reason and next action>`. Record reuse deltas privately. A required
blocked audit withholds an unqualified merge-ready/ship verdict; an explicit skip
is a disclosed waiver, a `capped` state is a disclosed cap stated with every
readiness verdict, and an `--only` run never claims full-pipeline readiness.
The coverage state goes in the chat report and the private record, never in PR
text; private findings override every posting rule.

### Verification (conditional)

A PR in a project with a verification profile is not merge-ready until the project's
live test has run on the current head. The step runs in Phase 6, last: after every
other merge-ready prerequisite holds and pr-monitor's Step 4 follow-up check is quiet,
after the final design pass, the tool-definition and docs re-reviews and the
security readiness check ("Pre-merge delta review", step 8). The note the profile's `Rules:` line names holds the rules: the gate,
the exemption classes, the evidence, reserving the shared test instance and returning
it; this section holds the order. It runs inline, because the reservation, the peer and
mailbox messages and the scheduled wakeups belong to this session.
`--skip verification` or an `--only` list without `verification` turns it off
(pr-monitor records "the user declined it"); `--only verification` runs the gate in
any mode and the step in default mode.

1. **Profile.** Read the project's `CLAUDE.local.md` section `## Verification profile`
   fresh every time. Choose the tool by where the file lives: a symlink into an
   Obsidian vault is read through the vault MCP tools (`vault_read_note`) at its vault
   path, because the environment's shell rules can block file tools there; a plain file
   is read with the Read tool or `rg -n`, even when vault tools exist. The section
   holds the profile's labels (`Rules:`, `Gate:`, `Exempt:`, `Artifact paths:` and the
   others this section and the rules note read), or one `- Profile: <link>` line and
   nothing else. For that
   line, read the labels at the link, fresh too: a `[[wikilink]]` names a vault note
   (its path plus `.md`, alias dropped), read with the vault tools; any other value is
   a path relative to the repository root, read with the file tools. Follow `Profile:`
   once: a `Profile:` line inside the linked note is not followed. Other links the
   labels name, such as `Rules:`, are read as this step and the rules require.
   Missing section → `no profile`: the rest of this step does not run, and the verdict
   waits for no live test.
   Unreadable, a `Profile:` link that does not resolve, a wikilink with no vault tools,
   or a linked note without the labels → `profile unreadable`; withhold the verdict.
   When Phase 4 noted `stand-in audit owed (profile unreadable)` and this read
   succeeds, dispatch `ship-check:test-auditor` once, now, with `Stand-in audit:`, the
   Phase 4 template's `Audit paths:` lines built from this read and
   `Base: <REVIEW_BASE>`. Its table and the head it read stand in for Phase 4's
   wherever this step names Phase 4's table or the head Phase 4 audited.
2. **Gate.** Run the profile's `Gate:` command, this skill's script:
   ```
   bun ${CLAUDE_SKILL_DIR}/scripts/artifact-gate.ts --json --repo <root> --from <fresh merge base> --to <headRefOid> --range pr --exempt <Exempt:> --pathspec <each Artifact paths line> --audit-pathspec <each Audit paths line> [--image-script <each Image scripts entry>] [--live-test-package <each Live-test packages entry>]
   ```
   When the runtime left `${CLAUDE_SKILL_DIR}` unreplaced (you see that literal text
   above), put the folder this `SKILL.md` was read from in its place. The JSON's
   `summary` is the outcome to report; each `files` entry carries its reason.
   `local change` means audit paths changed and no artifact file needs the live test.
   `no artifact change` or `exempt (…)` ends the step with that summary. A file whose
   reason says "judge the hunk" may be recorded as `exempt (comment, judged)` only when
   `Exempt:` lists `comment` and every changed line is plainly a comment, and never when a shebang, a parser
   directive (`# syntax=`) or a `#` inside a word changed; deploy when unsure.
   `local change` runs steps 3 and 4, then step 6 in place of step 5.
   A non-zero exit withholds the verdict with the script's error.
3. **Current?** Apply pr-monitor Step 5's verification check. Current →
   `current (<headRefOid>)`, done; otherwise `stale since <Head>` (the evidence's
   `Head:` SHA), or no evidence yet; both go on to step 4.
4. **Mode.** In `--report`, `--comment` and local modes, end here with the
   classification; deploy, ask and write nothing. Comment and local modes have no
   Phase 6, so they run steps 1 to 3 after the tool-definition review, before the
   summary; `--report` with a PR runs them at Phase 6's usual point. In any mode, a
   fork PR (`isCrossRepository`) → `needs the maintainer's live test`.
5. **Deploy and probe** (default mode). Post the stage plan, then:
   - a. Behind main: the gate script with `--from <headRefOid> --to origin/<base-branch>`; empty
     or exempt → continue; otherwise the note's "Behind main" section decides. That
     section merges `origin/<base-branch>` only on a conflict (`DIRTY`), a required up-to-date
     branch (`BEHIND`) or a base change the PR depends on; being behind alone is NOT a
     reason to merge or to deploy again, so with none of the three, continue at the
     current head. After a merge, the step re-enters once CI, the bots and the delta
     review have run on the new head, and the same section judges whether the new head
     needs another deploy or takes a judged `Reuse:` line, written to this session's
     log (never the PR body); when unsure, deploy.
   - b. Confirm local HEAD equals `headRefOid`. Take Phase 4's stand-in table; when
     artifact files changed since the head Phase 4 audited, dispatch
     `ship-check:test-auditor` with `Stand-in audit:`, the Phase 4 template's
     `Audit paths:` lines and `Range: <that head>..<headRefOid>`.
   - c. Reserve the instance per the note's reservation section (peers per the
     peer-messaging skill, the hold note to the user's mailbox, its waits).
   - d. Record the live image with the profile's `Confirm:` command and read the before
     values on it, in a probe subagent that returns outcome rows.
   - e. Snapshot `gh run list` for each `Workflows:` entry; nothing queued or running →
     run `Deploy:`, bind the new run and the image to `headRefOid` as the note's
     "Deploy and binding" section says.
   - f. Read the after values and probe each audit boundary in the probe subagent; then
     the note's post-probe re-read. Any other run or any change →
     `blocked (<what moved>)`, return rule, stop.
   - g. Write the evidence section the note describes, with a fresh body read, a
     splice under the profile's `Evidence:` heading and a re-read; no raw output,
     vault content or container inspect JSON in the body. The PR body is public,
     so its section carries only `Head: <full SHA>`, the
     `| Probe | Before | After |` table and the "On the instance" paragraph, and it
     ends there. Write the internal records to this session's log (the session log
     the checkpoint skill keeps; run that skill to create the log when the session
     has none), NEVER the PR body: the `Stand-in audit:` lines
     (Phase 4's table with each check rewritten as its outcome), any `Reuse:` line
     and any `Verification skipped at` line.
     - Wrong: a `Stand-in audit:` block or a `Reuse:` line in the PR body.
     - Right: the PR section ends at the "On the instance" paragraph, and the
       session log holds the stand-in audit and any reuse or skipped-retest line.
   - h. The return rule; tell peers and the mailbox the instance is free.

   When the profile's `Confirm before:` lists a command (`deploy`, `force-deploy`,
   `body-write`), ask the user before running it. With no `Confirm before:` line,
   run every command without asking: a clear check (nothing queued, no peer hold,
   no foreign `:test` build) is the go-ahead, and the user is never a gate on a
   test deploy. A profile command marked *unverified* stops the step at that
   command and asks; never run it unasked.
6. **Local route** (`local change`): no deploy. Probe each `probe locally` row of the
   stand-in table in a subagent with throwaway local resources, write the PR's
   evidence section with `Image: none (local probes)`, and write each row's outcome
   in the note's words (`probed locally`, `read from source`) as the `Stand-in audit:`
   lines in this session's log, NEVER the PR body (5g's Wrong/Right pair applies).
   Record a boundary that cannot be probed as `unverified: <why>`, a deferred finding
   that holds the verdict.
7. **Report** the `Verification:` line (Reporting).

### Push the fixes

Run this once, after Phase 5, its triage, the design pass's first pass, the
tool-definition review's triage fixes, the docs review's triage fixes and
post-fix check, and the security checkpoint, and before Phase 6. It is the pipeline's one push of the phases' commits
(Phase discipline item 4). `--skip` and `--only` never skip this step: when they
leave Phase 5 out, run it after the last selected phase and its triage instead
(with `--only pr-review`, it pushes Phase 1's commits).

1. Count the commits not pushed yet: `git rev-list --count @{upstream}..HEAD`.
   In PR mode, when this fails with `no upstream`, stop before Phase 6 and show
   the user the error, as for a failed push (step 2). Local mode skips the push
   instead (step 3).
2. When the count is above 0, run `git push`, check its exit code, and note the
   pushed head SHA for the summary. When the push fails (for example, rejected
   because the remote branch moved), stop before Phase 6 and show the user the
   error and the unpushed commits. Never force-push or rebase on your own.
3. Skip the push, and say why in the summary, when:
   - the run is in comment mode or `--report`, is local mode on `main` or a
     detached HEAD, or has an orchestrator whose own model is outside Anthropic and
     OpenAI: nothing was committed;
   - the count is 0: no phase committed anything;
   - local mode on a branch with no upstream (step 1 fails with `no upstream`):
     the fixes stay committed locally, and the summary says they are not pushed.
4. Record `git rev-parse HEAD` as PHASE6_START_HEAD, including when the push was
   skipped. The final design pass compares later changes against this SHA.

Phase 6 starts from PHASE6_START_HEAD. Complete pr-monitor's Step 4 follow-up check
(the Step 4 bullet under Phase 6 below) before any Step 5 report, including when
the push was skipped. A successful push here counts as a push made during
pr-monitor's run.

### Phase 6: PR Monitor (inline — ends at a settled readiness verdict)

**Skip this phase entirely in comment mode.** The pipeline is reviewing a PR it isn't
responsible for — there are no pushed fixes to monitor, no bot comments to resolve, and
no CI to watch. After Phase 5, design/tool-definition/docs triage and the security
checkpoint complete, output the summary report and stop.

Run /pr-monitor inline (not as an agent). This phase stays inline because timed
follow-up and human comment decisions need the primary agent.

Carry the orchestrator's verified attribution model ID into pr-monitor. A standalone
pr-monitor run resolves the current session's exact model under the Attribution rules.
Also carry the run's mode and permitted operations into pr-monitor and every wake
prompt. With `--report`, or when the orchestrator's own model is outside Anthropic
and OpenAI ("Dispatch mode"), Phase 6 checks and reports only: no edits, commits,
pushes, replies, thread resolutions, PR comments, or merge-ready inbox posts. This
restriction overrides the action instructions below and in pr-monitor.

**Phase 6 ends at a settled readiness verdict, not when Phases 1-5 do.** Phases 1-5 are "complete and
move on" steps. Phase 6 is a monitoring loop that outlives the pipeline: it runs until
pr-monitor's Step 5 verdict is either merge-ready or ready for review — on hold,
and its inbox delivery has settled; the user
says stop, or the PR merges or closes. A blocked verdict keeps it running.

**Invoke the pr-monitor skill** (call the Skill tool with `skill: "pr-monitor"`) and
follow ALL steps through Step 5, including:
- **Step 3**: Reply to every bot comment BEFORE resolving the thread, and report each
  fix's sweep receipt in the run output — a fix that wasn't swept repo-wide comes back
  as a review bot comment on the next pass
- **Step 4**: Follow-up check after pushing fixes is mandatory. In Claude Code,
  call `ScheduleWakeup(delaySeconds: 180, reason: "waiting for bot reviews after
  push", prompt: "/pr-monitor")`. In Codex, stay in the active turn and use
  `clock.sleep({ duration_ms: 50000 })` in repeated intervals until at least
  180 seconds have elapsed, sending the user an update between waits so no
  60 seconds pass without one, then re-run the full status pass. Do NOT reason
  about why monitoring can be skipped or end a Codex turn while it is active.
  In OpenCode, follow pr-monitor's **OpenCode loop scheduling** procedure for the
  post-push wake, adaptive intervals and exact loop ownership. End the OpenCode
  turn after arming so its timer can resume the same inline session.
- **Step 5**: Keep monitoring while the verdict is blocked; stop once either a
  merge-ready or held verdict has its inbox delivery settled

As part of this phase, the primary agent also ensures PR visibility for non-inline
findings: except private security findings, any deferred finding or beyond-diff
issue not already visible on the PR
(inline comment or review body) gets a PR-level comment (`gh pr comment`) so the
decision trail lives on the PR, not only in the chat transcript. Post it under the
plain-command rule in "Non-inline findings still land on the PR": no `$(…)` in the
body, and `gh pr comment NUMBER --body-file /absolute/path/comment.md` when the
body mentions `git`, holds both backticks and an apostrophe, or the sandbox
refuses the call once. Put that file in your scratchpad directory, or in
`/tmp/probe-pr-NUMBER/` when the runtime has no scratchpad.

Phase 6 also owns the **pre-merge delta review** (see the section above): before any
merge-ready verdict, diff the current head against the reviewed SHA and
dispatch a delta review if the difference is substantive, then run the design
pass's final pass when its trigger fires (or offer its one extra pass), the
tool-definition re-review and the docs re-review (delta review step 6), then the
security readiness check (step 7).

## Reporting

### Default mode

Output the summary below as a **status snapshot** during Phase 6 monitoring — not as a
pipeline conclusion. Update it on each monitoring pass as PR status evolves.

```
Ship check complete:
- Reviewed at:  <reviewed SHA; delta since then checked in Phase 6>
- PR Review:    N findings, M fixed, P prose proposals (correctness, security, conditional)
- Fresh Eyes:   N functions read, M pauses — K fixed by code-quality, P proposed as prose, J dismissed <when a persona was set: (read as <persona>)>
- Code Quality: N findings, M fixed, P prose proposals (conventions, readability)
- Test Audit:   N findings, M fixed, P prose proposals (test quality); K coverage gaps, J tests written
- Bug Check:    N findings, M fixed, P prose proposals (by dimension)
- Prose:        N proposals from all phases and delta reviews — A applied, R reworded, D declined (<session log path>), H held for the docs review, F triaged as flagged findings; X prose changes a phase made itself | none | N listed with recommendations, H held for the docs review (a run that may not edit); when present: guide unreadable
- Design pass:  <one line per pass that ran: first | final | extra (offered at <sha>, <decision>); or one line: skipped | not selected> at <DESIGN_HEAD, full> (merge base <DESIGN_BASE, full>) — N proposals (A needs design decision, B complex fix, C pre-existing gap), M applied by triage, missed files <list or "none"> <"not cold" for --inline/--fork>
- Cuts:         <each piece the user cut this session, with file and reason, or "none">
- Docs:         <path>[ (generated)] <base word count> → <head word count> words; …; long passages: <none | each passage the script listed on this PR, and how it was settled> at <head SHA, full> (merge base <full SHA>) | none changed
- Growth:       <the script JSON's `line`> at <head SHA, full> (merge base <full SHA>) | error: <message> | not computed (untrusted checkout)
- Docs review:  <complete | partial | failed | not dispatched: reason | skipped | not selected> — N documents in M dispatches, K findings (A contradictions, B homes or moves, C depth, D dropped facts, E lead or order, F format, G untouched) at <HEAD_SHA, full> (merge base <MERGE_BASE, full>) <"not cold" for --inline/--fork; "re-review since <SHA>" for a re-review>; when present: guide unreadable; re-review round <n>; decided: <N> in <session log path>; accepted unreviewed: <documents> at <SHA>; final prose read: <N findings, M applied at <SHA> (model/effort) | no prose changed | failed: reason>
- Tool Definitions: <complete | partial | failed | not dispatched: reason | skipped | not selected> — N reviews in <first file's name>, P lines proofread in M files at <HEAD_SHA, full> (merge base <MERGE_BASE, full>), K defects, J unintended changes <"not cold" for --inline/--fork; "re-review since <SHA>" for a re-review>; when present: classes: <name> (<tool>): <test>[ — swept at <HEAD_SHA read> (merge base <MERGE_BASE>)] | …; re-review round <n>; accepted unreviewed: <tools> at <SHA>
- Security audit: <audited: profiles, per-profile SHA/base | capped: class card, profile at SHA; fixes since | not triggered: inspected scope and reason | skipped by request | not selected | blocked: reason and next action>
- Verification: <ran at <headRefOid> (image <digest>, run <id>) | local probes at <headRefOid> | current (<headRefOid>) | stale since <Head> | no profile | profile unreadable | no artifact change | exempt (<classes>) | artifact change (<n> files) | local change (<n> files) | needs the maintainer's live test | blocked (<reason>) | skipped | not selected>
- Triage:       N flagged findings triaged across all phases — M fixed, J dismissed, K deferred (L pre-existing gaps, U unevidenced or low-cost)
- Pushed:       <head SHA from "Push the fixes", or "not pushed: <reason>">
- PR Monitor:   CI status, N bot comments resolved; <merge-ready | ready for review — on hold: reason | blocked>; Inbox result and exact notice identity when available
- Deferred:     <list each with flag category, or "none">
- Dismissed:    N across phases — includes fresh-eyes pauses code-quality dismissed and proof-of-dismissal lines from each phase (or "none")
- Verdict:      ship / ship-with-minor-fixes / needs-changes / ready for review — on hold: <reason>
```

The `Prose:` line's counts add up: A + R + D + H + F equals N, the sum of P on
the PR Review, Code Quality, Test Audit and Bug Check lines plus the delta reviews'
proposals. The Fresh Eyes P is already inside Code Quality's. A gap means a proposal was
dropped: find it and decide it before the verdict. Every proposal in H also needs its
docs-review finding, its `Cleared:` line or its triage result before the verdict. X
counts the unlisted prose changes "Decide the prose proposals", step 1, found in a
phase's commits; they are not in N, A, R or D.

The `Docs review:` line's counts group the reviewer's finding classes:

| Count | Classes |
|---|---|
| contradictions | `contradicts code`, `contradicts another document` |
| homes or moves | `second home`, `wrong reader`, `wrong section` |
| depth | `trim`, `merge`, `cut` |
| dropped facts | `dropped fact` |
| lead or order | `lost lead or emphasis`, `orphaned section`, `order` |
| format | `format`, `generated copy stale` |
| untouched | findings marked `untouched text` |

The `Docs:` line shows how much the PR grew each document, so growth from late review
rounds is visible before merge. Compute it once per head and reuse it until the head
moves:

1. Take a fresh merge base: `git fetch origin <base-branch>`, then
   `git merge-base origin/<base-branch> <head>`, with `<base-branch>` the PR's base
   branch and `<head>` the PR's `headRefOid`. With no PR, take REVIEW_BASE as the
   merge base and local HEAD as the head.
2. Run `git diff --name-only --no-renames <merge base>...<head>` with the docs
   gate's pathspec ("Docs review (conditional)", step 2), which lists the
   documents a person reads and leaves out agent instructions, test fixtures and
   templates. `--no-renames` lists a renamed file as one deletion and one
   addition, so each listed path exists at one side.
3. For each file, take `git show <SHA>:<path> | wc -w` at the head and at the merge
   base (0 at a side where the file does not exist). Count words, because a file
   that does not wrap its prose can grow by hundreds of words on the same lines.
   Mark a file the gate marks `(generated)` the same way, after its path.
4. Add every passage `passage-growth.ts` listed at any head of this PR ("Docs review
   (conditional)", step 3), and how it was settled, so the user sees each exception
   without opening the diff:
   - `cut: <words before> → <words after>`;
   - `kept: <words>, cut at <short SHA>; put back: <clause, and what the reader would lose>; advisor: <its view>`;
   - `moved from <path>`;
   - `the user's words (<date>): "…"`;
   - `not settled`, which holds the merge-ready verdict (that section's Verdict).

The counts report numbers only; whether an addition serves its reader is the fixer's
and the user's judgment ("Copy and claims").

The `Growth:` line names each function in the PR's changed files whose ESLint
`complexity` is past the project's budget at the head and either rose since the
merge base or is new, with both numbers (`new` in place of an added function's
base), so the design pass knows where to read. Compute it once per head, with the
same merge base and head as `Docs:`, and reuse it until the head moves:

```
bun ${CLAUDE_SKILL_DIR}/scripts/function-growth.ts --json --repo <root> --from <merge base> --to <head>
```

When the runtime left `${CLAUDE_SKILL_DIR}` unreplaced (you see that literal text
above), put the folder this `SKILL.md` was read from in its place. The JSON's `line`
field is the text to put after `Growth:`, and the rest of the JSON feeds the design
pass's dispatch, whose block lists every entry while `line` stops at eight names.
The script reads ESLint and the TypeScript parser from the reviewed repository's own
`node_modules`; without ESLint the line reads `not measured (no ESLint in <repo>)`,
and a checkout with no install can borrow another checkout's with
`--tooling <that checkout>`.
On a non-zero exit, write `Growth: error: <the script's stderr>`. The script also
loads the checked-out tree's `eslint.config.*`, which is code from that tree, so run
it only on a tree whose code the run already executes: in comment mode, and on a
fork PR (`isCrossRepository`) in any mode, do not run it; write
`Growth: not computed (untrusted checkout)` and the design pass reads the changed
functions instead (code-quality dimension 8, read step 5). The line locates
functions; it decides nothing: the design pass judges each one as code
(code-quality dimension 8).

Do not run `triage-finding` again here: inter-phase triage step 5 ran it on each
flagged finding, from a phase, a delta review, a design pass or the
tool-definition, docs or security review, as the finding occurred. Before declaring the verdict,
re-list each finding still deferred with its flag category. Ask for a decision on each one the user has not yet
decided, except:

- one already asked, which waits for the user's answer: never ask it again, even on
  a later monitoring pass;
- a `Recommended fix`, which the run may not apply and inter-phase triage step 5
  never asks about;
- a `Pending` one, which waits on the peer session that holds it;
- any finding in a report-only run (`--report`, or local on `main` or a detached
  HEAD): inter-phase triage step 5 listed it, and such a run asks nothing.

After outputting this report, **continue the Phase 6 monitoring loop while the verdict
is blocked**; either a merge-ready or held verdict with its inbox delivery settled ends Phase 6, as
pr-monitor's Step 5 says.

### Comment mode

In a `--comment` run, after Phase 5, the design, tool-definition and docs triage and the
security checkpoint, read `${CLAUDE_SKILL_DIR}/references/comment-mode.md` for the final
summary's template. No triage or question follows it.

## Options

The user can customize the pipeline:

- `/ship-check --skip code-quality` — skip a phase
- `/ship-check --skip fresh-eyes` — code-quality gets no Phase 2 pause list and
  relies on its own stranger read (its skill's dimension 0)
- `/ship-check --only pr-review,test-audit` — run specific phases
- `/ship-check --only fresh-eyes` — standalone stranger read, report to user
- `/ship-check --skip design-pass` — skip both design passes (see "Design pass" →
  By mode); `--skip code-quality` does not skip them
- `/ship-check --only design-pass` — run one design pass now, on the whole PR
- `/ship-check --skip tool-definitions` — skip the tool-definition review and its
  re-review (see "Tool-definition review (conditional)" → By mode)
- `/ship-check --only tool-definitions` — run only the tool-definition review; it
  still dispatches nothing when no tool-list file changed
- `/ship-check --skip docs-review` — skip the docs review and its re-review (see
  "Docs review (conditional)" → By mode)
- `/ship-check --only docs-review` — run only the docs review; it still dispatches
  nothing when no document a person reads changed
- `/ship-check --skip security-audit` — waive initial/delta audits explicitly; record skipped by request, never audited
- `/ship-check --only security-audit` — run only the conditional audit; no full-pipeline readiness claim
- `/ship-check --skip verification` — skip the verification step; pr-monitor then
  records that the user declined the live test (see "Verification (conditional)")
- `/ship-check --only verification` — run the gate in any mode, and the whole
  step in default mode on a PR
- `/ship-check --report` — report only, don't apply fixes or post PR comments (findings
  reported to the orchestrator). Alias: `--no-fix`.
- `/ship-check --local` — run without a PR. Reviews the commits the default branch
  on `origin` (usually `origin/main`) does not have yet, or, on main or a detached
  HEAD, the commits since the last tag when it has them all (see "Before starting"
  step 2). Implies `--report` on main or a detached HEAD.
- `/ship-check --diff <base>` — set the review range explicitly (e.g. `--diff HEAD~3`,
  `--diff abc1234`). Implies `--local`.
- `/ship-check --comment` — post non-security findings as inline PR review comments
  instead of fixing; security findings remain private.
  Phase 6 (pr-monitor) is skipped — the pipeline is reviewing a PR it isn't
  responsible for. Composable with --skip, --only, --inline, --fork.
- `/ship-check --persona "<reader>"` — set who fresh-eyes reads as, overriding the
  orchestrator's content-based choice (see Phase 2). Only affects fresh-eyes; a
  persona cannot grant codebase familiarity or change the read into another review
  type. No-op when fresh-eyes doesn't run.
- `/ship-check --model <name>` — override the model for all phase agents for this run.
  Use a selector the active runtime accepts: Claude aliases such as `opus`, exact Codex
  IDs such as `gpt-6.1-sol`. `inherit` alone preserves verified parent model AND
  effort; a supplied `--effort` controls effort separately. OpenCode V2 passes a
  verified `provider/model#variant` to native `subagent`; resolve both controls
  under Execution before dispatch.
- `/ship-check --effort <level|inherit>` — override effort for every cold review,
  including delta and tool-definition reviews. Validate the level for the model
  and runtime. `inherit` uses verified parent effort independently of model.
  Without this flag, use task-class effort except with `--model inherit` alone.
  With `--inline` and `--fork`, ordinary phases retain session controls; disclose
  ignored controls there. The dedicated security auditor uses both resolved
  controls. Codex forks still receive the verified attribution ID.
- `/ship-check --inline` — run ordinary phases in the current context. The
  conditional security auditor remains a fresh dedicated role. Fresh-eyes is skipped
  because inherited context defeats the no-prior-knowledge persona.
- `/ship-check --fork` — use forks instead of agents (legacy behavior — spawns forks
  that call Skill to load each review skill); the security auditor remains a fresh
  dedicated role. Fresh-eyes is skipped because forks
  inherit context.

Fresh-eyes option interactions:

| Option | Fresh-eyes behavior |
|--------|-------------------|
| default, `--comment` | Runs before code-quality; pauses flow into code-quality |
| `--persona "<reader>"` | Reads as that persona instead of the orchestrator's content-based choice |
| `--skip fresh-eyes` | Skipped; code-quality relies on its own stranger read (dimension 0) |
| `--skip code-quality` | Still runs; pauses go to the user in the summary |
| `--only fresh-eyes` | Standalone report to the user |
| `--only` set excluding fresh-eyes | Not dispatched |
| `--inline`, `--fork` | Skipped (inherited context defeats the persona); noted in the summary |

If the user doesn't specify options, run Phases 1-5 with agents and Phase 6 inline,
plus the design pass, the tool-definition review when its gates pass, the docs
review when its gate lists a document, the security checkpoint when behavior
selects a profile, and verification when its gate passes.
