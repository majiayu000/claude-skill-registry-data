---
name: plan
description: 'Runs the plan stage of a BDK Change, from its name or straight from a tracker issue - opens the Change with intake, checks its exploration and orders follow-ups, drafts the plan parts, verifies them in parallel shares rated by a judge until a pass has nothing blocking or the verifier budget is spent, then publishes the plan as the BDK plan comment of the issue. Stops on missing acceptance criteria or a gap of the design. Resumes from the run files. Use when an issue with acceptance criteria, or a designed Change, needs a plan, when asked to "plan" a Change or issue #N.'
argument-hint: "[change-name | #<issue> | <issue URL>]"
allowed-tools: Bash(${CLAUDE_PLUGIN_ROOT}/bin/bdk *) Read Write Glob Grep Agent
---

Current BDK configuration of this project:

!`"${CLAUDE_PLUGIN_ROOT}/bin/bdk" config show`

Arguments: $ARGUMENTS

# Plan

You compose the plan blocks and publish the plan; you never do a block's work. Do not explore the code, write, fix, check or judge a plan part yourself, and write no file but the explore index (step 3) and a publication record for a tracker other than GitHub (step 7): the blocks do the rest. Never commit, create a branch, ask the user to approve the plan, or start the execute stage: the user approves the plan by starting `/bdk:execute` (ADR-0041).

The blocks:

- **intake**: start an agent with the Agent tool in the foreground (`run_in_background: false`), `subagent_type: "bdk:intake"`, prompt `Run the skill bdk:intake with the arguments: <issue reference>`, `model` set to `models.intake.model` and `effort` set to `models.intake.effort`, each only when the configuration above sets it. It opens the Change: `source/issue.md` with the issue word for word, and `issue.md` with the issue's acceptance criteria verbatim as `AC-<n>` and its implementation hints and inputs under `### Binding for the plan`. When the issue holds a `BDK design` or `BDK plan` comment, its fetch rebuilds the run from them first: the tracker wins over the run files (ADR-0041). Its reply names the Change (`Change: <change>`), its AC and what was rebuilt.
- **explore**: only for a Change without an explore index (one planned straight from its issue). Start two agents in one message, so they run at the same time, each with the Agent tool in the foreground (`run_in_background: false`), `subagent_type: "bdk:explorer"`, `model` set to `models.explorer.model` and `effort` set to `models.explorer.effort`, each only when the configuration above sets it: prompt `Run the skill bdk:explore with the arguments: <change> --stage plan`, which writes the code map `explore/design-code.md`, and prompt `Run the skill bdk:explore-prior-art with the arguments: <change> --stage plan`, which writes the prior art and building blocks `explore/design-prior-art.md`. Then build the index.
- **index**: list `.bdk/runs/<change>/explore/`, read the front matter of every file in it other than `index.md`, and write `explore/index.md` again whole with Write, one line per file, as `/bdk:design` writes it, under the heading `# Explore: <change>`: a link to the file named by its file name, then `(<stage>; covers <its covers, comma-separated, or none>) <question> - <summary>`; the line of a follow-up of the plan then reads `(plan; covers callers) Who calls listEntries? - two callers, both in src/report.js` after its link.
- **plan-explore-check**: start an agent with the Agent tool in the foreground (`run_in_background: false`), `subagent_type: "bdk:explorer"`, prompt `Run the skill bdk:plan-explore-check with the arguments: <change>`, `model` set to `models.explorer.model` and `effort` set to `models.explorer.effort`, each only when the configuration above sets it. It writes `plan/explore-check.md`: per dimension of the index whether the exploration is enough to plan, and the follow-up questions. Its reply ends with them, one per line.
- **follow-ups**: number each follow-up question `NN`, two digits, from one above the highest `explore/followup-NN.md` (01 without one), and start one agent per question in one message, each as **explore** does, prompt `Run the skill bdk:explore with the arguments: <change> follow-up <NN> for the plan: <question>`. Each writes `explore/followup-<NN>.md`. Then build the index again.
- **plan-draft**: start an agent with the Agent tool in the foreground (`run_in_background: false`), `subagent_type: "bdk:planner"`, prompt `Run the skill bdk:plan-draft with the arguments: <change>`, `model` set to `models.planner.model` and `effort` set to `models.planner.effort`, each only when the configuration above sets it. Start a new planner each time this block runs. It writes the parts `.bdk/runs/<change>/plan/parts/NN.md`, or fixes them when the last report failed, and runs `bdk plan check` itself.
- **check**: run `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" plan check .bdk/runs/<change>/plan/parts --issue .bdk/runs/<change>/issue.md` as the whole Bash command: nothing before or after it, no `cd`, `;`, `&&`, `|` or `echo`. The permission rule allows `bdk` only on its own, so a compound call can be denied and a denied call stops the stage; the exit code comes back in the tool result anyway. It prints the waves, the verify groups (`verify-groups:`, each line `<n>: <part ids> (~<tokens> tokens)`: the parts one verifier reads within `plan.verify.max-context-tokens`), and the problems under `problems:` with exit 1; exit 3 is an environment problem.
- **verify-plan**: start an agent with the Agent tool in the foreground (`run_in_background: false`), `subagent_type: "bdk:verifier"`, prompt `Run the skill bdk:verify-plan with the arguments: <change> --pass <N> <share>`, `model` set to `models.verifier.model` and `effort` set to `models.verifier.effort`, each only when the configuration above sets it. `<share>` is `--parts <ids, comma-separated>` for one verify group, `--cross` for the whole plan across its parts, or `--recheck` for only the places the last fix changed. It writes its remarks to `plan/verify-<N>/` and returns its report path.
- **judge-plan**: start an agent with the Agent tool in the foreground (`run_in_background: false`), `subagent_type: "bdk:judge"`, prompt `Run the skill bdk:judge-plan with the arguments: <change> --pass <N>`, `model` set to `models.judge.model` and `effort` set to `models.judge.effort`, each only when the configuration above sets it. It rates every remark of the pass blocking, non-blocking or wrong and writes the pass report `plan/verify-<N>.md` with the verdict: `fail` only when a remark is blocking. It returns the verdict, the blocking IDs and the count of rejected remarks.

Before each block, tell the user in one line which block runs and which file it writes, e.g. `Opening the Change from #42: bdk:intake writes .bdk/runs/42-csv-export/issue.md`, `Checking the exploration: bdk:explorer writes .bdk/runs/add-csv-export/plan/explore-check.md`, `Drafting the plan: bdk:planner writes .bdk/runs/add-csv-export/plan/parts/`, `Verifying the plan in 3 shares: bdk:verifier agents write .bdk/runs/add-csv-export/plan/verify-1/`, `Judging the remarks: bdk:judge writes .bdk/runs/add-csv-export/plan/verify-1.md`.

## 1. Check the configuration and the Change

When the block above says `BDK not configured: run /bdk:setup` or that the configuration is invalid, stop: run no block and reply with that line. Otherwise note `policy.budgets.verifier` (3 when absent).

The argument names the Change when `.bdk/runs/<argument>/` exists. An issue reference (`#42`, `42`, `owner/repo#42`, an issue URL) is a Change to open from that issue: run **intake** with it, and take the Change its reply names; when it stops, pass its reply on and stop. Without an argument, take the only directory under `.bdk/runs/` other than `pr-<N>/` holding an `issue.md`. With none or several, name what you found, ask which Change or issue to plan, and stop.

Run `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" run status <change>`. Each file it names on a `stale:` line was written against an input that changed since (an edit of `issue.md` or of a part, by hand or by another tool) and counts as missing (ADR-0031). When it names the step `stale-after-execute`, stop: run no block, quote its reason, and say that a plan changed after a committed part needs the branch reverted or a new Change.

A Change either runs a design first or comes straight to the plan (ADR-0038). Stop, run no block, and name the stage to run first when:

- `.bdk/runs/<change>/issue.md` is missing, or has no `## Proposal`: `/bdk:plan #<issue>` or `/bdk:design #<issue>` opens it from its issue, `/bdk:design "<intent>"` from an intent;
- no design was started (no `## Acceptance scenarios`, no `## Key decisions` and no design report) and `### Acceptance` under `## Proposal` holds no `AC-<n>` that is not struck: the issue states no acceptance criteria, and a plan needs them. Name `/bdk:design <change>`, which grills them with the user (ADR-0040);
- a design was started and is not finished (`/bdk:design <change>`): `issue.md` holds `## Acceptance scenarios` but no `## Key decisions`; `issue.md` holds `## Key decisions` and there is neither a design report nor `design/published.md`; the last design report `.bdk/runs/<change>/design/verify-N.md` (highest N) exists, its frontmatter does not say `verdict: pass` and no current `design/published.md` stands for it; or a designed Change has no `design/published.md` (the design was verified and never published);
- the status names a file under `design/` as stale: the design changed after it was verified or published.

A Change without a design (no `## Acceptance scenarios`, no `## Key decisions` and no design report) is planned from its acceptance criteria, as the issue states them, with no question asked: its parts own its `AC-<n>` and follow its `### Binding for the plan`, and `verify-plan` checks them against the source, since no design verifier did; its `issue.md` is published with the plan as the `BDK design` comment. A published design without a design report is a sub-issue's (its `design/published.md` names a `parent`), a bug fix's or one rebuilt from the tracker: plan it. When `design/split.json` exists, the Change was split into sub-issues: run no block, and name for each key of that file `/bdk:plan <change>-<key>` (`design: none`) or `/bdk:design <change>-<key>` (`design: full`, a sub-issue with a design of its own).

Done when you hold the Change name and the budget, and the Change has a finished design or none.

## 2. Find where to start

Glob `.bdk/runs/<change>/plan/parts/*.md` and `.bdk/runs/<change>/plan/verify-*.md`. The last report is `verify-N.md` with the highest N; read its frontmatter. Take the first row that matches:

| # | Files | Start at |
|---|---|---|
| 1 | `plan/published.md` exists and the status names it on no `stale:` line | nothing to run: go to step 8 and report the published plan |
| 2 | no part | step 3 |
| 3 | parts, no report, or the last report is stale | step 5: the edited parts are checked and verified in a full pass before any draft runs |
| 4 | the last report says `verdict: fail` | step 6, starting with the fix |
| 5 | the last report says `verdict: pass` | step 7 |

A step whose current file exists never runs again; a stale one runs again. Done when you know the row.

## 3. Explore enough to plan

Exploration is reused within a Change: the design's explore files serve the plan, and the plan orders only what they lack, at the level of a part. Nothing is shared between Changes.

1. Without any file under `explore/` but `index.md` (a Change planned straight from its issue): run **explore**, wait for both explorers, and build the **index**. With explore files and no `explore/index.md`, or an index that does not list each of them: build the **index** only.
2. Without `plan/explore-check.md`: run **plan-explore-check**. With `No index` in its reply, pass it on and stop.
3. When `plan/explore-check.md` says `enough: no`, run **follow-ups** with each question under its `## Follow-ups` that no `explore/followup-NN.md` of the index asks already (a resumed run asks only the rest), and build the **index** again. The check runs once per Change: a follow-up answered with `Unsure` is the planner's to read, not a reason to check again.

Done when the index exists, `plan/explore-check.md` exists and each of its follow-ups has an answer file.

## 4. Draft

Run **plan-draft** with `<change>`. Read its reply:

- It names a gap of the design (a choice that changes what the product does, which the issue's scenarios and key decisions leave open): stop here, before any verification. Quote each gap, and name `/bdk:design <change>` to answer it and `/bdk:plan <change>` to plan again afterwards. A plan without that part would pass verification and miss the behaviour.
- It stops on a configuration or environment problem: pass it on and stop.

Done when the parts exist and no gap is named.

## 5. Check

Run **check**.

- Exit 0: keep its `waves:` and `verify-groups:` lines and go on.
- Exit 1, the first time in this step: run **plan-draft** with `<change>`; it fixes what the check lists. Then check again.
- Exit 1 after that: stop before the verifier. List the problems and say that the limits are `plan.part.*` in the configuration.
- Exit 3: pass the message on and stop.

Done when the check exits 0.

## 6. Verify within the budget

A pass is the verifiers of one round and the judge after them; count the passes you start in this run, at most `policy.budgets.verifier`. Only blocking remarks go back to the planner, and a pass after a fix checks only the places the fix changed, so the loop converges instead of finding new remarks on text nobody touched.

1. When the last report is current and says `verdict: fail` (row 4, or a failed pass of this loop): run **plan-draft** with `<change>`; it fixes the report's `Must address` items, the blocking ones, and writes `plan/fixed-<N>.md` with the places it changed. When its reply names a gap of the design, stop as in step 4. Then run step 5 and come back.
2. Verify: the pass `N` is one more than the highest `plan/verify-<N>.md` (1 when none).
   - A recheck pass, when the last report is current, says `verdict: fail` and `plan/fixed-<N-1>.md` exists: run one **verify-plan** with `--recheck`.
   - A full pass otherwise (the first pass, or the parts changed since the last report): run one **verify-plan** per line of the check's `verify-groups:` with `--parts <its ids>`, and one with `--cross`, all in one message, so they run at the same time and the pass takes as long as the slowest.
   When a verifier returns no report path (a command it needs was denied or failed, and it wrote no report), stop: run no further block, and pass its message on.
3. Run **judge-plan** with `<change> --pass <N>`. Tell the user the verdict, the report path, the blocking IDs and the count of rejected remarks in one line. When it returns no verdict, stop and pass its message on.
4. `verdict: pass`: go to step 7. `verdict: fail` with budget left: back to 1. `verdict: fail` with the budget spent: stop, and run no further **plan-draft**. Report as step 8 says, with the last report's open `Must address` IDs, and that `/bdk:plan <change>` continues with a new budget.

Done when the last report passes, or you stopped on a spent budget.

## 7. Publish

A plan whose last report passes is published, never put to an approval question: the user approves it by starting `/bdk:execute <change>` (ADR-0041).

Run `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" tracker sync --run <change> --publish plan` as the whole Bash command. It adds the `BDK plan` comment to the issue (an issue artifact instead when `tracker.publish` is `artifacts`) (`plan/overview.md`, `checklist.md` and every part, each file in a fence), or edits it in place when it exists, and publishes `issue.md` as the `BDK design` comment when that comment does not hold it yet; it never writes the issue's body. It writes `plan/published.md` and `design/published.md` and prints each comment's URL.

- `env/comment-changed`: someone edited a BDK comment on the tracker since the run read it, and the tracker wins. Run `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" tracker fetch <the issue's ref> --run <change>` (the ref from `issue.json`): it rebuilds the run from the comments and keeps the replaced files under `replaced/`. Stop: name what it rebuilt and replaced, and say that `/bdk:plan <change>` verifies the tracker's version and publishes it.
- `env/comment-too-long`: GitHub takes at most 65536 characters in a comment. Stop and pass the message on; it names `tracker.publish: artifacts`, which has no such limit.
- `env/tracker-not-github`: publish as `tracker.instructions` say: one comment headed `BDK plan` holding `plan/overview.md`, `checklist.md` and every part, and, when the issue has no `BDK design` comment holding `issue.md`, that one too, each edited in place once it exists. Then for each published comment run `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" run inputs <change> --for plan` (or `--for design`) and write `plan/published.md` (or `design/published.md`) with Write: `---`, `comment: <the comment's link or id>`, the `input:` block as printed, `---`, and nothing else.
- Any other error: stop, quote it, and say that `/bdk:plan <change>` publishes again.

Done when `plan/published.md` exists, or you stopped.

## 8. Report

Reply in at most five lines, the facts from the files (row 1: run **check** once for the waves):

1. `Plan of <change>: <parts> parts in <waves> waves; <verify-N.md path> <passed|failed> after <passes> of <budget> verifier passes.` After a spent budget, add the open `Must address` IDs.
2. `Exploration: enough.` or `Exploration: <k> follow-ups answered (explore/followup-NN.md ...).`
3. `Remarks: <b> fixed, <n> non-blocking left in Should consider, <r> rejected.` counted over the pass reports of this plan.
4. `Overview: <path of plan/overview.md> (TL;DR, risks, choices, wishes outside the AC).`
5. After a publication: `Published: <URL of the BDK plan comment>. Next: /bdk:execute <change>, which approves the plan.` Otherwise what stopped the stage and the command that continues it.

Nothing else: the overview and the reports hold the details. End your turn there; the plan stays uncommitted for review.
