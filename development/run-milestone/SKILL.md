---
name: run-milestone
description: Work through a shaped GitHub milestone issue by issue, without the owner starting each one, then open one pull request for the owner to review. Use only when the owner asks to run, build or work through a milestone, or says yes to an offer to start one. A builder, a lander or a verifier never invokes it.
argument-hint: "[milestone-number]"
---

# Run milestone

The owner designs and reviews deliverables. You do the coordination in between, so they never start an issue or approve one. Milestone: $ARGUMENTS.

Each run handles one batch of issues, so it can resume after a crash and is suited to `/loop /run-milestone <M>`. Under `/loop`, run again straight away until a stop below says to end the loop.

When a script of this skill exits 2, act as item 1 of step 7 of [`work-issue`](../work-issue/SKILL.md#workflow) says for a tool's error.

Invoke the `ste` skill on the body of each PR that this skill opens, before you open the PR or change its body, because the owner decides from it.

## Starting a run

A skill that offers the owner a run starts it this way once the owner says yes:

1. When the session has a tool that creates a new Claude Code session, create one with this repository, the current permission mode and the prompt `/loop /run-milestone <M>`, and tell the owner its name or link. A new session holds none of the context of this one, so no request of the run resends that context.
2. When the session has no such tool, or the tool returns an error, invoke the `loop` skill in this session with `/run-milestone <M>`, and tell the owner that the run is in this session.

## Each run

1. **Read the state.** First note the time that the run starts, `<start>`: `date -u +%Y-%m-%dT%H:%M:%SZ`. Step 4 needs it.

   ```bash
   gh api "repos/{owner}/{repo}/milestones/<M>" --jq '{title, description, state}'
   gh api --paginate "repos/{owner}/{repo}/issues?milestone=<M>&state=all&per_page=100" --jq '.[] | select(.pull_request | not) | {number, title, state, labels: [.labels[].name], body}'
   git fetch origin && git branch -r --list 'origin/milestone-*'
   bash ${CLAUDE_SKILL_DIR}/../work-issue/tools/trunk.sh
   ```

   The last command prints the trunk, `<trunk>` below.

   - If the milestone is missing or has no issues, end the loop, and ask the owner whether to run `/shape`. On a yes, invoke the `shape` skill.
   - If `milestone-<M>` doesn't exist yet, cut it from the trunk now, so it starts current: `git push origin origin/<trunk>:refs/heads/milestone-<M>`.
   - **A lessons PR of an earlier milestone.** [Milestone order](#milestone-order) says how to tell whether the milestone PR of `<K>` merged. This prints each lessons PR, a PR of [the retro](#the-retro):

     ```bash
     gh api --paginate "repos/{owner}/{repo}/pulls?state=all&per_page=100" --jq '.[] | select(.head.ref | test("^retro-[0-9]+$")) | "\(.number) \(.head.ref) \(.base.ref) \(.state) \(.merged_at) \(.merge_commit_sha)"'
     ```

     Take each lessons PR from a branch `retro-<K>`, for another milestone `<K>` whose milestone PR merged:
     - **It is open:** set its base to this milestone's branch: `gh api -X PATCH "repos/{owner}/{repo}/pulls/<PR>" -f base=milestone-<M>`.
     - **It merged,** and `git merge-base --is-ancestor <merge commit> origin/<branch>` fails for both `<trunk>` and `milestone-<M>`: merge that commit into `milestone-<M>`: `git fetch origin <merge commit> && git switch milestone-<M> && git pull && git merge <merge commit> && git push`. When the merge conflicts, abort it, notify the owner with the link of the lessons PR, and go on with the run.
   - When the branch of another milestone waits for its merge, as [Milestone order](#milestone-order) says, tell the owner which, and end the loop.
   - **A refactor of an earlier round.** Look for an open issue of [a fix round](#the-fix-round) that is in an earlier milestone `<K>`, whose milestone PR merged. This prints each open refactor of a round with its milestone:

     ```bash
     gh api --paginate "repos/{owner}/{repo}/issues?labels=factory:refactor&state=open&per_page=100" --jq '.[] | select((.body // "") | test("(^|\n)factory-design-review:")) | "\(.number) \(.milestone.number)"'
     ```

     Move each such issue `<N>` to this milestone with `bash ${CLAUDE_SKILL_DIR}/../shape/tools/issue.sh move <N> <M>`. Its PR is the newest PR from a branch `issue-<N>-...`. Set the base of an open PR to this milestone's branch: `gh api -X PATCH "repos/{owner}/{repo}/pulls/<PR>" -f base=milestone-<M>`. Then `git fetch origin`, and `git merge-tree --write-tree origin/milestone-<M> origin/<head branch>` exits 1 when the PR conflicts with its new base. When the PR is closed or conflicts, close the PR and the issue with no merge, with the commands of [A refactor issue that waits](#a-refactor-issue-that-waits). Each of its findings keeps its state in [the design record](#the-design-record).
   - **The owner's answers.** Before this run uses [the design record](#the-design-record), read each new comment that starts with `factory-design:` on a milestone PR, open or merged, and apply it, as [The owner's answers](#the-owners-answers) says. Then close each waiting issue whose findings are all left on purpose, as [A refactor issue that waits](#a-refactor-issue-that-waits) says. Then take each finding that is left on purpose out of the issues that no builder started, as [An issue that no builder started](#an-issue-that-no-builder-started) says.
   - **Rules that the owner removes.** Read the `factory-rules:` comments of each merged milestone PR, and of the open milestone PR of `milestone-<M>`, and act on them as [Removing a rule](#removing-a-rule) says.
   - **A round that isn't complete.** When the line `last-review:` of [the design record](#the-design-record) on `origin/milestone-<M>` ends with `round not complete`, an earlier run stopped before it created every issue of the round. Create the others as [The fix round](#the-fix-round) says, and start no review. When this creates an issue, post the usage as step 4 says, and end the run.

2. **Pick the batch.** Run `bash ${CLAUDE_SKILL_DIR}/tools/pick-batch.sh <M>` in the clone. It prints one line for each open issue of the milestone, and the line says what this run does with the issue. When it exits 0 and writes a line on standard error, tell the owner what the line says.
   - `wait <N>`, or `wait <N> depends on #<K>`: issue `<N>` waits for the owner. Give it to no builder. When `<N>` is an issue of [a fix round](#the-fix-round), act as [A refactor issue that waits](#a-refactor-issue-that-waits) says. When that section closes an issue, run `pick-batch.sh` again, and act on the lines that it prints then.
   - `decided <N> <E>`, or `approval <N> <PR> <state>`: the owner decided on the newest escalation of issue `<N>`. Act on these lines before the other lines, one line at a time, in the order that `pick-batch.sh` prints them. For each line, `bash ${CLAUDE_SKILL_DIR}/../work-issue/tools/decision.sh <N>` prints the decision. Read the issue's newest escalation, the last item that this prints:

     ```bash
     gh api --paginate "repos/{owner}/{repo}/issues/<N>/comments?per_page=100" --jq '.[] | select((.body // "") | startswith("factory-escalation:")) | {id, created_at, body}'
     ```

     When the decision chooses an option of that escalation that has **Needs**, act as [A decision with Needs](#a-decision-with-needs) says, which also says when issue `<N>` gets a builder. When that section creates an issue, run `pick-batch.sh` again, and act on the lines that it prints then. Each other decision chooses an option with no **Needs**, or chooses no option. At the first such decision, stop acting on the lines: remove the label of issue `<N>` (`gh api -X DELETE "repos/{owner}/{repo}/issues/<N>/labels/factory:needs-human"`), and the batch of this run is issue `<N>` alone. Act on no later line in this run, and remove the label of no other issue: each other issue with a `decided` or an `approval` line keeps `factory:needs-human`, and a later run acts on it.
   - `batch <N> resume`, or `batch <N> ready`: issue `<N>` is in the batch. A `resume` line means that an earlier run stopped part way through the issue.
   - `skip <N> <reason>`: give issue `<N>` to no builder in this run.

   Give a builder only an issue that a `batch` line names, or the issue of a decision that this step makes the batch, as above.

3. **Build it.** Build the batch as [Building a batch](#building-a-batch) says. Don't invoke `work-issue` or `verify-pr` in this session, and don't run `ci-wait.sh` or `land.sh` here: this session only coordinates, so its context stays small.
4. **Post the usage.** Do this at the end of the run, also when an issue is escalated or fails. A run that reaches item 4 of [Finish the milestone](#finish-the-milestone) does it there, before the counts. A run posts its usage once. Each builder and each lander is a subagent with an agent id, which the agent tool gives when the subagent starts or reports. During step 3, write down the agent id of each builder and each lander, with its issue. Name each one's role `builder-<N>` or `lander-<N>`, for issue `<N>`. Several builders of one issue have the same role. Each subagent of [The design review](#the-design-review) has the role `review-<N>`, for the first issue `<N>` of the round. When the round has no issue, give `usage.sh` no role for it, so its usage counts as coordination. Give no role to a subagent of [the retro](#the-retro), so its usage counts as coordination too. Then run `bash ${CLAUDE_SKILL_DIR}/tools/usage.sh --since <start> <role>=<agent id>...`, once, with each role and agent id of the run. Its lines for the roles that end with `-<N>` are the usage of issue `<N>`. It always prints the `coordination` line, the run's own usage. Post one comment on each issue of the batch: `gh api "repos/{owner}/{repo}/issues/<N>/comments" -F body=@<file>`. The comment starts with `factory-usage:`, then holds those lines, as the script printed them. The comment on the first issue of the batch also holds the `coordination` line. Post no comment on an issue of the milestone that is not in the batch, unless the run ran the design review or the retro. A run that ran the design review also posts a comment on the first issue `<N>` of the round, with the lines of `review-<N>`. When the batch of a run that ran the design review or the retro is empty, the comment with the `coordination` line goes on the first issue of the round that this run created. When this run created no issue of a round, it goes on the issue of the milestone with the lowest number. When `usage.sh` exits 1, an argument is wrong: fix it, and run the script again.
5. **Report** one line per issue: the issue, the gate result, and each flag of the gate with its reason. Then the run ends.

## Milestone order

Milestones are built one at a time, those of the roadmap in roadmap order. A milestone of bugs, whose issues are all `type:bug`, has no entry in the roadmap. It builds when the owner starts it and no branch of another milestone waits for its merge.

The branch `milestone-<K>` of another milestone waits for its merge when both of these hold:

- The branch isn't merged into the trunk: after `git fetch origin`, `git merge-base --is-ancestor origin/milestone-<K> origin/<trunk>` fails.
- The milestone PR of `<K>` didn't merge. It merged when `gh api "repos/{owner}/{repo}/pulls?head={owner}:milestone-<K>&base=<trunk>&state=closed" --jq '.[] | select(.merged_at) | .number'` prints a number.

`git branch -r --list 'origin/milestone-*'` prints the branches.

## Building a batch

Builders work in parallel, each in its own checkout. Landers take the PRs to the gate one at a time, because each merge moves the branch that the next PR has to sit on. Each builder and each lander is a fresh subagent: it starts with none of this session's context, and this session keeps only its report.

1. **Spawn one builder for each issue of the batch**, all at once, each in its own git worktree of `origin/milestone-<M>`: use the agent tool's worktree isolation if it has one, otherwise `git worktree add --detach ../<repo>-issue-<N> origin/milestone-<M>` and give the builder that path. Each brief says: invoke `work-issue <N>`, build only, and report the PR number and its branch, or the escalation. It names the docs of the issue's `## Docs` section, and each file that the issue's criteria name, so that the builder starts from them. The brief for the issue of a decision also holds the issue's newest escalation and the decision. A builder resuming a `factory:in-progress` issue gets the same brief, because `work-issue` carries on from its branch. An issue already in `factory:review` has its PR: take it straight to item 2.

   Before you start each builder, run `bash ${CLAUDE_SKILL_DIR}/tools/builder-model.sh <N>`. It prints the model of the builder of issue `<N>`. When it prints `session`, give the builder no model of its own, so it runs on the session's model. When it prints any other line, start the builder with the model that the line names.
2. **For each PR, start a lander**, a fresh subagent, with the brief that [The lander](#the-lander) gives. Give it no model of its own, so it runs on the session's model. Give it its own git worktree, as item 1 says for a builder. Start the landers in the order that the builders report their PRs, and start a lander only when no other lander runs: when a builder reports a PR while a lander runs, start the lander of that PR after the running lander reports. Then act on the lander's report:
   - **Merged**, with the flags: the issue is done. Step 5 reports each of its flags with its reason, as the lander's report gives them.
   - **Fail**, with the findings and the round count: give the findings, the PR's branch and the round count to a fresh builder for that issue, as item 1 says. Its brief also names each file that the findings name, and tells the builder to start from the findings, the PR's diff and those files. For each finding of the cause `copy`, the brief names both of its places, each with its file and its lines. Step 6 of `work-issue` says when the rounds stop.
   - **Work for a builder**, with what the script printed: start a fresh builder for that issue, as item 1 says, and give it the PR's branch and each line of the lander's report below its first line. When the owner has given you a decision on the issue, or told you that they merged a PR, [A decision outside an issue](#a-decision-outside-an-issue) comes first.
   - **Escalation:** the issue waits for the owner. Start no builder for it. The rest of the batch carries on. When the issue is an issue of a fix round, act as [A refactor issue that waits](#a-refactor-issue-that-waits) says.
   - **Waits for the owner's merge:** the issue and its PR stay open. Start no builder for it. The rest of the batch carries on. Notify the owner: link the PR, and name each locked test that it changes.

   When a fresh builder reports the PR again, start a lander for it again, as this item says.

   When a builder or a lander reports, remove its worktree with `git worktree remove --force <path>`, before you start the next subagent of that issue. A worktree that holds the PR's branch, or that is at the path of the next worktree, makes the next subagent's `git worktree add` or check-out of the branch fail.
3. When every issue in the batch is merged, is escalated or waits for the owner's merge, remove each worktree that is left, and the run ends.

This session writes to no builder's branch and fixes no builder's work: the builder, the verifier and the lander stay separate.

## The lander

The lander takes one PR through CI, the verifier and the gate. Its brief names the PR, its issue, its branch and the milestone, and tells it to do these things, in this order:

1. Run `bash ${CLAUDE_SKILL_DIR}/../work-issue/tools/ci-wait.sh <PR>`. The builder already waited, but a rebase starts CI again. Act on its exit:
   - **Exit 0:** go to item 2.
   - **Exit 1:** report work for a builder, with what `ci-wait.sh` printed.
   - **Exit 2:** run `ci-wait.sh <PR>` again, and act on its new exit as this list says.
2. Invoke the `verify-pr` skill with the PR. On a fail verdict, report the fail, with the verdict's findings and the round count: the number of `fail` verdicts on the PR. On a pass or a `human` verdict, go to item 3.
3. Run `bash ${CLAUDE_SKILL_DIR}/../work-issue/tools/land.sh <PR>`, and act on its last line:
   - `LAND: MERGED`: report the merge, with the flags of the PR's `factory-flags:` comment, when the PR has one.
   - `LAND: CI STILL RUNNING`: run `land.sh <PR>` again.
   - `LAND: NEEDS VERDICT`: go to item 2.
   - `LAND: BEHIND`: in its worktree, on the PR's branch, rebase and push as step 6 of `work-issue` says for `LAND: BEHIND`. When the rebase conflicts, abort it, push nothing, and report the conflict as work for a builder.
   - `LAND: CI FAILED` or `LAND: REFUSED`: report work for a builder, with what `land.sh` printed.
   - `LAND: NEEDS OWNER` on an issue of a fix round whose body has a `## Locked tests` section: post no escalation, and report that the PR waits for the owner's merge.
   - `LAND: NEEDS OWNER` on each other issue: post an escalation on the issue, with the parts that step 7 of `work-issue` gives it, and report it. The rest of its first line asks the owner to merge the PR, and the comment names each locked test that the PR changes: each file that `git diff --name-only origin/milestone-<M>...<head> -- <ACCEPTANCE_DIR>` prints, where `<head>` is the PR's head commit.

The lander never fixes the work. It changes no file, and pushes nothing, except a rebase with no conflict on `LAND: BEHIND` and its push. Work for a builder goes to a builder, also when what the script printed names something that only the owner can change: the builder escalates it, as step 7 of `work-issue` says. When `verify-pr` stops with no verdict, or `land.sh` stops with no `LAND:` line, the lander runs it again once. When the second run also stops with no verdict or no `LAND:` line, the lander escalates on the issue as step 7 of `work-issue` says, and reports the escalation. Its report starts with one line that names one of these: the merge, the fail, work for a builder, the escalation, or the wait for the owner's merge. Below that line, the report of a merge gives each flag, the report of a fail gives each finding of the verdict, with its cause, and the round count, and the report of work for a builder gives each line that the script printed, or the conflict of the rebase, unchanged.

## A decision with Needs

An option of an escalation that needs work outside its issue names that work under **Needs**, as step 7 of `work-issue` says. When the owner's decision on issue `<N>` chooses such an option, the owner approves that work with one merge of one PR into `milestone-<M>`, the approval PR. Its head branch is `decision-<N>-<E>`. `<E>` is the `id` of the escalation that the decision answers, the last item that the command of step 2 prints. The line of `pick-batch.sh` for issue `<N>` gives the approval PR: `approval <N> <PR> <state>` names it and its state, and `decided <N> <E>` means that issue `<N>` has no approval PR. Then act on the one case below that holds. Until the last item of the merged case, issue `<N>` keeps the label `factory:needs-human`, and no builder gets it or its decision.

- **No approval PR, `decided <N> <E>`:** prepare it, and give no builder anything for this decision in this run.
  1. When **Needs** names a new behaviour, draft the follow-up issue in `/shape`'s [issue format](../shape/SKILL.md#issue-format). Its criteria give each new behaviour that **Needs** names, as [/shape's Acceptance criteria](../shape/SKILL.md#acceptance-criteria) says. Give it a risk label, and its `## Risk` section, as [/shape's Risk labels](../shape/SKILL.md#risk-labels) says. Give it the label `factory:no-lock` when step 7 of [`/shape`](../shape/SKILL.md) says to.
  2. Make a new scratch folder outside the clone with `mktemp -d`, which prints its path, `<scratch>` below. Make a worktree in it with no branch checked out: `git worktree add --detach <scratch>/decision origin/milestone-<M>`. In it, record the decision in the specs and the ADRs, as the bullets of step 6 of [`/shape`](../shape/SKILL.md) say for a decision. Search the specs and the ADRs for each thing that the chosen option changes, such as a script, a value, a label or a line prefix, and change each line that names it so that the line gives the decision. Change each locked assertion that **Needs** names, so that it stops pinning its value. Change no other test. Commit, and push with `git push --force origin HEAD:refs/heads/decision-<N>-<E>`.
  3. When **Needs** names a new behaviour, write the drafted issue to a file in `<scratch>`, and invoke the `check-criteria` skill with the file's path and the branch `decision-<N>-<E>`, so that it reads the drafted docs and the changed assertions. For each finding that it reports, change the criterion, the drafted doc or the changed assertion that it names, or add a criterion, so that the fault that the finding names is gone: a contradiction, a second job or a second place that the **Structure** probe reports, a line that the **Knock-ons** probe of `check-criteria` reports, or a word that its **Terms** probe reports. Fix a finding of the kind **Structure** by a change to the `## Structure` section of the drafted issue. Fix a finding of the kind **Knock-ons** by a change to the drafted doc or by a new criterion. Fix a finding of the kind **Terms** by a change to the words of a criterion, or by a line in `## Terms` of the docs index on the branch `decision-<N>-<E>`. Commit each change to the drafted docs and the assertions, and push it as item 2 says.
  4. Open the PR with `gh api "repos/{owner}/{repo}/pulls" -f base=milestone-<M> -f head=decision-<N>-<E> -f title="Decision on #<N>: <title>" -F body=@<body file>`. Write the body to `<body file>` first, a new file in `<scratch>`. `<title>` is the follow-up issue's title, or, with no drafted issue, the first line of the escalation without its mark. The body links the decision. With a drafted issue, the body also holds it with its title, its labels and its body, and each finding of `check-criteria` with its fix. Remove the worktree with `git worktree remove --force <scratch>/decision`.
  5. Notify the owner: their merge of the PR approves the change to the docs and the assertions, and the drafted issue, if there is one. Leave the merge to the owner, and run no verifier and no gate on the PR.
- **The approval PR is open, `approval <N> <PR> open`:** the owner hasn't decided on it yet. Create no issue from the draft, build neither issue `<N>` nor the drafted issue, and open no second PR.
- **The approval PR is closed with no merge, `approval <N> <PR> closed`:** post on issue `<N>` an escalation with the parts that step 7 of `work-issue` gives it. The rest of its first line asks the owner what to do now that the PR is closed without a merge. Create no issue from the draft, and build neither issue `<N>` nor the drafted issue. Issue `<N>` keeps the label `factory:needs-human`, and then has no decision, so step 2 skips it until the owner answers this escalation.
- **The approval PR is merged, `approval <N> <PR> merged`:**
  1. When the PR's body holds a drafted issue, issue `<K>` is the issue that a comment on the PR names as created from its draft: "Created #<K> from the drafted issue". When the PR's body holds a drafted issue and the PR has no such comment, create the drafted issue in milestone `<M>` with `bash ${CLAUDE_SKILL_DIR}/../shape/tools/issue.sh new --milestone <M> --risk <level> "<title>" < <file>`, which gives it `factory:ready`. `<level>` is the draft's risk label without `risk:`. Add `--no-lock` when the draft has the label `factory:no-lock`. The file holds the draft's body from the PR body, with its `## Risk` section. Then comment on the PR: "Created #<K> from the drafted issue", with the number that `issue.sh` printed.
  2. When item 1 gives an issue `<K>`, issue `<N>` waits until the PR of issue `<K>` has merged. This section doesn't decide when issue `<K>` is built: the rest of step 2 decides it, as for each other issue of the milestone.
  3. When the PR's body holds no drafted issue and no comment on the PR names an issue created from its draft, or when the PR of issue `<K>` has merged, the work that **Needs** names is done. Create no issue. Act on the decision of issue `<N>` as step 2 says for a decision that chooses an option with no **Needs**, though the option has **Needs**, because that work is done.

## A decision outside an issue

The owner can decide on an issue of the milestone outside the issue: in a conversation with you, the owner gives you a decision on the issue, or tells you that they merged a PR while the issue waits for the owner or after `land.sh` refused its PR. Each of these is a decision on the issue, except the merge of the PR of an issue that [waits for the owner's merge](#a-refactor-issue-that-waits), because the `factory-cleanup` workflow closes that issue. For a decision, before any other step for that issue, do these things on it, in this order:

1. Do items 1 and 2 of [work-issue's A decision outside the issue](../work-issue/SKILL.md#a-decision-outside-the-issue), in order: post an escalation when its item 1 says to, then post the decision as its item 2 says.
2. After the decision, add the label `factory:needs-human`: `gh api "repos/{owner}/{repo}/issues/<N>/labels" -f 'labels[]=factory:needs-human'`. Step 2 of [Each run](#each-run) finds a decision only on an issue with this label.

Don't act on the decision in this run: don't give the issue to a builder, and start no lander for the issue's PR. In the next run, step 2 of [Each run](#each-run) finds the decision, and acts on it as for each other decision.

## Problems you notice

Write a problem that you notice as one line in the `## Notes` section of the milestone PR's body. Use the form that [work-issue's Problems you notice](../work-issue/SKILL.md#problems-you-notice) gives. File no issue for it.

## When nothing is left to pick

- **Each issue is closed, or [waits for the owner's merge](#a-refactor-issue-that-waits):** when [The design review](#the-design-review) is due, run it first, and do what it says. When it creates an issue of the round, the run ends there. Otherwise [finish the milestone](#finish-the-milestone), which runs [the retro](#the-retro) before it opens the milestone PR, then notify the owner and end the loop.
- **Open issues remain, all blocked:** an issue of a fix round that doesn't wait for the owner's merge is no such issue: act on it first, as [A refactor issue that waits](#a-refactor-issue-that-waits) says. For the other issues, notify the owner which issues need them and why, and end the loop. They decide each one with a comment on the issue that starts with `factory-decision:`, or merge or close its open approval PR. When the owner says in this session that they have done so, invoke the `loop` skill with `/run-milestone <M>` again.

## The design record

The design record is the file `design-findings.md` in `DOCS_DIR` (see `.factory/config`, `docs` by default). It holds each design finding that isn't fixed. Read it from `origin/milestone-<M>`, after `git fetch origin`. Its form:

```markdown
# Design findings

next-number: 4
last-review: milestone 7
last-answer: 2026-01-31T09:00:00Z

## 3
- Place: `<path>:<line>`
- Standard: "<quoted words>" (<path of the standard>:<line>)
- Fix: <the named change>
- Changes ACCEPTANCE_DIR: <no | yes: the files>
- State: <open | left on purpose>
- Not fixed: <why the last round didn't fix it>
```

- `next-number:` gives the number of the next new finding. A new finding takes it, and the line then goes up by one. The line never goes down, so no later finding gets the number of a finding that left the record.
- `last-review:` gives the last milestone that had a design review. It ends with `, round not complete` while the issues of its round aren't all created, and with `, no report` when the review gave none.
- `last-answer:` gives the time of the newest of [the owner's answers](#the-owners-answers) that a skill applied. A record with no such line has had no answer applied.
- Each finding has a heading with its number. A finding with several places gives each one. A finding that no round left unfixed has `- Not fixed:` with nothing after it.

**Change the record** on `milestone-<M>`: `git switch milestone-<M> && git pull && git merge origin/<trunk>`, then edit the file, commit it and push. When the merge conflicts, abort it, notify the owner and end the loop. Create the file when there is none, with `next-number: 1`. Commit and push each change of the record. The changes after a design review, items 1 to 3 of [The design review](#the-design-review), are one change, with one commit and one push.

**Add a finding** as open. Two entries for one fault are one finding: when the record holds the fault, add no second entry. A fault that the code of `milestone-<M>` no longer holds is fixed, so add none for it. These are the sources of a finding, besides the report of the design review:

- Each finding below the heading `Copies for the fix round` in a verdict comment of a PR. Its places are both places of the copy, its standard is "Give each concept of the domain one place in the code" (`model-the-domain`), and its fix leaves one place that works it out.
- Each `factory-note: code standard:` line of a PR. Its place and its standard are those of the line, and its fix is a named change that makes the place keep the standard.

For each such finding, say whether its fix changes a file in `ACCEPTANCE_DIR`, as the bullet of that name in [`review-design`'s Findings](../review-design/SKILL.md#findings) says.

### The owner's answers

The owner answers about findings with a comment on a milestone PR that starts with `factory-design:`. A milestone PR is a PR from a branch `milestone-<K>` into the trunk. Apply the answers before each use of the record, also when an earlier step of the same run applied some. With no record, there is nothing to apply.

1. **Read the comments.** `<last>` is the time of the record's `last-answer:` line, or `1970-01-01T00:00:00Z` when the record has no such line. The first command prints the number of each milestone PR that is open or merged. The second prints each new `factory-design:` comment of the repo, oldest first, with its time, the number of its issue or PR, its author and its body. A comment is new when its time is later than `<last>`. Take each comment of the second command whose number the first one prints.

   ```bash
   gh api --paginate "repos/{owner}/{repo}/pulls?base=<trunk>&state=all&per_page=100" --jq '.[] | select((.head.ref | test("^milestone-[0-9]+$")) and (.state == "open" or .merged_at != null)) | .number'
   gh api --paginate "repos/{owner}/{repo}/issues/comments?sort=created&direction=asc&since=<last>&per_page=100" --jq '.[] | select(((.body // "") | startswith("factory-design:")) and .created_at > "<last>") | "\(.created_at) \(.issue_url | split("/") | last) \(.user.login) \(.body | tojson)"'
   ```

2. **Check each author.** Apply only an answer whose author has write access to the repo, as [`decision.sh`](../work-issue/tools/decision.sh) judges it for a `factory-decision:`: `gh api "repos/{owner}/{repo}/collaborators/<login>/permission" --jq .permission` prints `write`, `maintain` or `admin`. An answer with any other permission, or whose author gets `HTTP 404`, changes nothing. Any other error is a tool's error.
3. **Apply each answer,** one at a time, in the order of their times, so the newest one counts. The numbers are those on the comment's first line.
   - `factory-design: leave <numbers>`: give each of these findings `- State: left on purpose`. The record keeps its places and its words as they are now.
   - `factory-design: fix <numbers>`: give each of these findings `- State: open`.
   - A number that the record doesn't hold changes nothing, and so does a comment of any other form.
4. **Write the time** of the newest answer that you applied in the line `last-answer:`. In `run-milestone`, commit and push the record as **Change the record** says. `/shape` commits it as [its step 6](../shape/SKILL.md#workflow) says.

Only such an answer of the owner makes a finding left on purpose. No agent posts a comment that starts with `factory-design:`, and no agent gives a finding that state for any other reason. A merge of a PR with no answer gives it to no finding. A finding that is left on purpose changes only by a later `fix` answer, or as [The design review](#the-design-review) says for a finding that grew or is gone, or as item 2 of [Finish the milestone](#finish-the-milestone) says for a finding that is fixed.

## The design review

The design review is due when all of these hold:

- Each issue of the milestone is closed, except an issue of a fix round that only [waits for the owner's merge](#a-refactor-issue-that-waits).
- The milestone changed source. Read the names of the files that it changed, `git diff --name-only origin/<trunk>...origin/milestone-<M>`, and judge each by the section "Source" of [`review-design`](../review-design/SKILL.md#source).
- No milestone PR is open, as item 5 of [Finish the milestone](#finish-the-milestone) finds one.
- The line `last-review:` of [the design record](#the-design-record) doesn't name milestone `<M>`.

Merge the trunk into the branch and push, as **Change the record** says, so that the review reads the newest record. Then start a fresh subagent, with no model of its own, so it runs on the session's model. Its brief tells it to invoke `review-design <M>` and to report the output of the skill unchanged. A report starts with a line `design-review: <number of findings>`. When the subagent gives no report, do this once more with a new subagent.

Then change the record, before you create any issue. Items 1 to 3 are one commit and one push, so the record never holds the findings of a review without the `last-review:` line of that review:

1. **With a report:**
   - Add each finding of the report that has no `Record:` line. Give the new findings their numbers in the order of the report.
   - A finding that is left on purpose, and that the report calls `grew`, compared with the words that the record keeps, gets `- State: open`. The next item then applies to it.
   - An open finding that the report's `Record:` line names takes the place, the fix and the `Changes ACCEPTANCE_DIR` answer of the report's finding. An open finding that the report calls `still there` or `grew` takes the place that its line gives.
   - Remove each finding that the report calls `gone`.
2. Add, as **Add a finding** says, from each PR of the milestone's issues: each finding below `Copies for the fix round` in its verdicts, and each `factory-note: code standard:` line.
3. Write the line `last-review: milestone <M>, round not complete`. When neither subagent gave a report, write `last-review: milestone <M>, no report`, so no later run reviews the milestone again.

With no report, no round starts: go on to [Finish the milestone](#finish-the-milestone) at once, in this run. With a report, go on to [The fix round](#the-fix-round).

## The fix round

The round fixes the open findings of the record with no word from the owner. An issue of a fix round is an issue whose body has a line that starts with `factory-design-review:`. It is an issue of the round of milestone `<M>` when that line is `factory-design-review: milestone <M>`.

**Pick the findings.** Apply [the owner's answers](#the-owners-answers). Then take each open finding of the record, and none that is left on purpose, except these:

- one that an open issue labelled `factory:refactor` already names, which its body does by the finding's number in the record, and
- one that an issue of this milestone's round names, open or closed.

`gh api --paginate "repos/{owner}/{repo}/issues?labels=factory:refactor&state=open&per_page=100"` lists the open refactors, and the command of step 1 of [Each run](#each-run) that reads the state lists each issue of the milestone.

Order them: first those in files that the milestone changed, then the others, and in each group by number. Then:

- **The findings whose fix changes no file in `ACCEPTANCE_DIR`** go in refactor issues, at most 10 in each, as many issues as they need.
- **The findings whose fix changes a file in `ACCEPTANCE_DIR`** get one issue of their own, with the first 10 of them. The others stay open. This issue comes last. Create no such issue when the milestone's round has one already, or when such an issue of an earlier round is still open, because it waits for the owner's merge: these findings stay open.

**Create the issues** one after the other, in that order. Each gets no `check-criteria` and no approval, because it changes no behaviour:

```bash
bash ${CLAUDE_SKILL_DIR}/../shape/tools/issue.sh new --milestone <M> --refactor --risk high "Fix design findings <numbers> of milestone <M>" < <file>
```

The file holds this body. Each finding in it has its number in the record, in the form that the review's report gives a finding. `## Depends on` names the issue of the round before this one, and the first issue has no such section. The issue for locked tests also has `## Locked tests`, which names in backticks each file in `ACCEPTANCE_DIR` that its fixes change. `## Docs` names each spec and ADR that a finding in the issue quotes.

```markdown
## Goal
The source keeps to the written standards that the design review found it to break.

factory-design-review: milestone <M>

## Acceptance criteria
- [ ] <the fix of finding <number>, as a named change>

## Findings
<each finding of the issue>

## Locked tests
`<path>`

## Depends on
#<the issue before it>

## Docs
`<path>`, `<path>`

## Risk
The design review chose these changes. The owner approved none of them.
```

When each issue is created, or there is none to create, take `, round not complete` off the line `last-review:`.

After a review, when the round has no issue, go on to [Finish the milestone](#finish-the-milestone) at once, in this run. When it has an issue, post the usage as step 4 of [Each run](#each-run) says, and end the run without finishing the milestone. The next run builds the issues as any other issue.

### An issue that no builder started

[Changing existing issues](../shape/SKILL.md#changing-existing-issues) of `shape` says when an issue has started. A builder started each such issue. After you apply [the owner's answers](#the-owners-answers), and before you give an issue of a fix round to a builder, read each open issue of a fix round in this milestone that no builder started. When its `## Findings` section numbers a finding that is left on purpose in the record, ask the owner nothing, and act on the one case that holds:

- **Other findings stay.** Remove the finding and its criterion from the issue's body. `## Locked tests` and `## Docs` then name what the findings that stay need, as [The fix round](#the-fix-round) says. Write the whole body to a file, and replace the issue's body with it: `bash ${CLAUDE_SKILL_DIR}/../shape/tools/issue.sh edit <N> --risk high < <file>`.
- **No finding stays.** Close the issue with no merge: `gh api -X PATCH "repos/{owner}/{repo}/issues/<N>" -f state=closed -f state_reason=not_planned`.

### A refactor issue that waits

An issue of a fix round **waits for the owner's merge** when all of these hold: its body has a `## Locked tests` section, it has the label `factory:needs-human`, which the gate gives it when its PR needs the owner, its PR is open, and no comment on it starts with `factory-escalation:`. The issue and its PR stay open, except as the next paragraph says, the run asks the owner for no decision, and the run finishes the milestone without it. The owner's merge of the PR closes the issue.

When each finding that the `## Findings` section of such an issue numbers is left on purpose in the record, close its PR and the issue with no merge, with the commands below. Check each waiting issue for this after you apply [the owner's answers](#the-owners-answers), and when `pick-batch.sh` prints `wait <N>` for it.

Each issue of a fix round that doesn't wait for the owner's merge is closed with no merge in each of these cases: a builder or a lander reports an escalation on it, `pick-batch.sh` prints `wait <N>` for it, or it has a `## Locked tests` section and the owner closed its PR with no merge. A line `wait <N> depends on #<K>` closes nothing for issue `<N>`: when `<K>` is an issue of a fix round, act on issue `<K>` as this section says. Ask the owner for no decision. Close its PR, when it has an open one, and then the issue. Each of its findings keeps its state in the record.

```bash
gh api -X PATCH "repos/{owner}/{repo}/pulls/<PR>" -f state=closed
gh api -X PATCH "repos/{owner}/{repo}/issues/<N>" -f state=closed -f state_reason=not_planned
gh api -X DELETE "repos/{owner}/{repo}/issues/<N>/labels/factory:needs-human"
```

Then, when each issue of the milestone is closed or waits for the owner's merge, go on as [When nothing is left to pick](#when-nothing-is-left-to-pick) says, in this run.

## The retro

The retro looks back at the milestone, and proposes lessons to the owner in a PR of their own, the lessons PR, from the branch `retro-<M>`. It is due when both of these hold, whether or not the milestone changed source:

- No milestone PR is open, as item 5 of [Finish the milestone](#finish-the-milestone) finds one.
- The branch `retro-<M>` has no PR, open or closed: `gh api "repos/{owner}/{repo}/pulls?head={owner}:retro-<M>&state=all" --jq '.[].number'` prints nothing.

When it is due, start a fresh subagent, with no model of its own, so it runs on the session's model. Its brief tells it to invoke `retro <M>` and to report the output of the skill unchanged. A report starts with a line `retro:`. When the subagent gives no report, and the retro is still due, do this once more with a new subagent. When neither subagent gives a report, go on without a retro.

## Finish the milestone

1. Merge the trunk into the branch so the PR is current: `git switch milestone-<M> && git pull && git merge origin/<trunk>`, then push. If it conflicts, abort the merge, notify the owner and end the loop.
2. Change [the design record](#the-design-record), when it exists or these PRs report a copy or a code standard. First apply [the owner's answers](#the-owners-answers) to a record that exists. These PRs are the PRs of the milestone's refactors and of each issue that the owner sent back to an open milestone PR.
   - Add each copy and each code standard that these PRs report, as **Add a finding** says.
   - Then remove each finding that a refactor of the milestone names, when the refactor's PR merged and the last verdict of that PR shows the fix: it gives the finding's criterion evidence that holds, and doesn't list the finding as left out.
   - Write after `- Not fixed:`, for each open finding that stays, the reason: that of the PR's `factory-left-out:` line, the question of the issue's escalation, the wait for the owner's merge of the PR, the verdict that doesn't show the fix, an earlier issue for locked tests that still waits, the limit of 10 of the issue for locked tests, or that it was reported after the round was made.
3. Run the trunk's `.factory/check.sh` on the branch (`check="$(mktemp -d)/check.sh" && git show origin/<trunk>:.factory/check.sh > "$check" && bash "$check" .`). If it fails, notify the owner with the output and end the loop. Don't fix it here: a fix is a new issue.
4. Run [the retro](#the-retro) when it is due. Then post the usage of the run as step 4 of [Each run](#each-run) says, so that the counts of item 5 hold it.
5. Open the PR, or update its body if one is already open. Find an open one with `gh api "repos/{owner}/{repo}/pulls?head={owner}:milestone-<M>&base=<trunk>&state=open" --jq '.[].number'`. Open it with `gh api "repos/{owner}/{repo}/pulls" -f base=<trunk> -f head=milestone-<M> -f title="Milestone: <title>" -F body=@<file>`, or update its body with `gh api -X PATCH "repos/{owner}/{repo}/pulls/<PR>" -F body=@<file>`. The body:

   ```markdown
   ## Done when
   The milestone description: what the owner can now see or do, and how to try it.

   ## Issues
   - #12 <title>: merged, verdict pass
   - #13 <title>: merged, flagged

   ## Unrequested rules
   Each rule that no criterion asked for, as [The unrequested rules section](#the-unrequested-rules-section) writes it.

   ## Flags
   The flags of each `factory:flagged` issue's `factory-flags:` PR comment, except those that `## Unrequested rules` lists.

   ## Notes
   The notes of the milestone, as [The notes pass](#the-notes-pass) writes them.

   ## Design
   What the fix round did and the design findings that stay open, as [The design section](#the-design-section) writes them.

   ## Lessons
   The lessons PR, or why there is none, as [The lessons section](#the-lessons-section) writes it.

   ## Counts
   The output of counts.sh.

   check: pass
   ```

   In the `## Flags` section, each line is one flag of one issue: the issue's number, and the flag's words as the comment gives them. A flag that starts with `unrequested rule: ` goes in `## Unrequested rules`, and not in `## Flags`. Write no other line in the section. The words of each flag tell the owner what to review.

   Write the `## Unrequested rules` section as [The unrequested rules section](#the-unrequested-rules-section) says, the `## Notes` section as [The notes pass](#the-notes-pass) says, the `## Design` section as [The design section](#the-design-section) says, and the `## Lessons` section as [The lessons section](#the-lessons-section) says.

   In the `## Issues` section, the line of a refactor issue that was closed with no merge says so, and so does the line of an issue that waits for the owner's merge.

   For the `## Counts` section, run `bash ${CLAUDE_SKILL_DIR}/tools/counts.sh <M>` each time you write the body, and put its output in the body as it is.

The owner merges the milestone PR, with a merge commit, or sends changes back as new issues in the same milestone: through `/bug` for something that breaks what was approved, `/shape` for anything else, and a `factory-rules: remove` comment on the PR for an unrequested rule, as [Removing a rule](#removing-a-rule) says. Never merge it yourself.

## The unrequested rules section

Write the `## Unrequested rules` section each time you write the body of the milestone PR. An unrequested rule is a change of text that agents load that no criterion asked for, as [`verify-pr`'s Unrequested rules](../verify-pr/SKILL.md#unrequested-rules) says. The section holds these, in this order:

1. These sentences: "An unrequested rule changes what an agent does, and no criterion asked for it. A model made this list, and it can have missed a rule. Your merge of this PR accepts each rule in the list. To remove rules, comment `factory-rules: remove` and their numbers on this PR, such as `factory-rules: remove 2, 5`, before or after your merge."
2. **The rules.** The `factory-flags:` comment of a merged PR joins its flags with `; `. Take each flag that starts with `unrequested rule: `, from each such comment of the milestone's issues. The list has no cap: it holds each of these rules. Write each rule as one line, with the place, the words and what a reader now does differently as the flag gives them:

   ```
   <number>. <file>:<line>: "<the words>": <what a reader now does differently> (#<issue>)
   ```

   With no rule, the line "No unrequested rule was reported." takes the place of the list.

   When a `factory-rules: filed` comment of [Removing a rule](#removing-a-rule) gives a rule an issue `<K>` of this milestone, and [the merged PR of issue `<K>`](#the-merged-pr-of-an-issue) exists, end the rule's line with `Removed by #<K>.` The line keeps its number and its words. No other line says that its rule is removed.
3. **The PRs with no report.** Name each merged PR of the milestone's issues whose last verdict comment has no `factory-unrequested-rule:` line, with its issue, because the list says nothing about such a PR. This command prints the number of each such PR:

   ```bash
   (
     set -o pipefail
     gh api --paginate "repos/{owner}/{repo}/pulls?base=milestone-<M>&state=closed&per_page=100" --jq '.[] | select(.merged_at and (.head.ref | test("^issue-[0-9]+-"))) | .number' |
       while read -r pr; do
         reported="$(gh api --paginate "repos/{owner}/{repo}/issues/$pr/comments?per_page=100" --jq '.[] | (.body // "") | split("\n") | map(sub("\r$"; "")) | select(any(startswith("factory-verdict: "))) | any(startswith("factory-unrequested-rule:"))' | tail -n 1)" || exit 2
         [ "$reported" = true ] || echo "$pr"
       done
   )
   ```

   When the command exits with a status other than 0, act as item 1 of step 7 of [`work-issue`](../work-issue/SKILL.md#workflow) says for a tool's error. When it prints a number, write one line: "The verifier gave no report on unrequested rules for: PR #<PR> (#<issue>)", with each such PR.

Number the rules from 1, in order of issue number. Before you write the body of an open milestone PR again, read the body that it has. Each rule that it holds keeps its number. Give each new rule the next number after the highest one there.

## Removing a rule

The owner names the rules of [the unrequested rules section](#the-unrequested-rules-section) to remove in a comment on the milestone PR that starts with `factory-rules: remove`. The first line of the comment holds their numbers, such as `factory-rules: remove 2, 5`.

The owner can also name a rule in a conversation, by its number or its words. When the rule has no number, first write the body of the milestone PR again, as item 5 of [Finish the milestone](#finish-the-milestone) says, which gives it one. Then post the comment on the PR, with `gh api "repos/{owner}/{repo}/issues/<PR>/comments" -F body=@<file>`. The file's first line is `factory-rules: remove <numbers>`, and the owner's words follow it.

### The comments

The first command prints each milestone PR that is open or merged, with its branch and its state. The second prints each `factory-rules:` comment of the repo, oldest first, with the number of its issue or PR, its author and its body. Take each comment of the second command whose number the first one prints.

```bash
gh api --paginate "repos/{owner}/{repo}/pulls?base=<trunk>&state=all&per_page=100" --jq '.[] | select((.head.ref | test("^milestone-[0-9]+$")) and (.state == "open" or .merged_at != null)) | "\(.number) \(.head.ref) \(if .merged_at then "merged" else "open" end)"'
gh api --paginate "repos/{owner}/{repo}/issues/comments?sort=created&direction=asc&per_page=100" --jq '.[] | select((.body // "") | startswith("factory-rules: ")) | "\(.issue_url | split("/") | last) \(.user.login) \(.body | tojson)"'
```

Check the author of each comment, as item 2 of [The owner's answers](#the-owners-answers) checks the author of an answer: a comment of an author with no write access changes nothing. Read each comment, not only the newest one:

- `factory-rules: remove <numbers>` names the rules with these numbers in that PR's body. A number that the body doesn't hold changes nothing.
- `factory-rules: filed` lists, on each line below it, a rule that has its issue: `<number>: #<K>` for an issue `<K>` of the milestone, and `<number>: queue #<K>` for a queue issue.

`gh api "repos/{owner}/{repo}/pulls/<PR>" --jq .body` prints the body of a milestone PR. It holds each rule's line, which ends with the rule's issue, `(#<issue>)`.

### The merged PR of an issue

This command prints the number of the merged PR of issue `<I>` of milestone `<K>`, and nothing when no PR of the issue merged:

```bash
gh api --paginate "repos/{owner}/{repo}/pulls?base=milestone-<K>&state=closed&per_page=100" --jq '.[] | select(.merged_at and (.head.ref | startswith("issue-<I>-"))) | .number'
```

The diff of that PR shows the words that it added and removed: `gh api "repos/{owner}/{repo}/pulls/<number>" -H "Accept: application/vnd.github.diff"`.

### While the milestone PR is open

On the open milestone PR of `milestone-<M>`, take the named rules that no `factory-rules: filed` comment on the PR lists. When there is one or more, do these:

1. Create one issue in the milestone for all of them: `bash ${CLAUDE_SKILL_DIR}/../shape/tools/issue.sh new --milestone <M> --no-lock --risk <level> "<title>" < <file>`. The file holds the body, in `/shape`'s [issue format](../shape/SKILL.md#issue-format). Each criterion names a file and the change that undoes one rule: the words that the PR added are gone, or the words that the PR removed are back. Take the words from the diff of [the merged PR](#the-merged-pr-of-an-issue) of the rule's issue. Give the issue a risk label, and its `## Risk` section, as [/shape's Risk labels](../shape/SKILL.md#risk-labels) says. The issue gets no `check-criteria` and no other approval, because the owner's comment approves it.
2. Comment `factory-rules: filed` on the milestone PR, then a line `<number>: #<K>` for each of these rules, with the number that `issue.sh` printed.

### After the owner merged

On each merged milestone PR, of any milestone, take the named rules that the PR's body doesn't show as removed, and that no `factory-rules: filed` comment on the PR lists with a queue issue. Compare each one with the text on the trunk, not on a milestone branch: `git fetch origin`, then `git show origin/<trunk>:<file>`, with the file of the rule's line. A change of the rule is still there when words that [the merged PR](#the-merged-pr-of-an-issue) of the rule's issue added are on the trunk, or words that it removed are not back. When a change is still there:

1. Create one queue issue for that milestone PR: `bash ${CLAUDE_SKILL_DIR}/../shape/tools/queue.sh new --source owner "<title>" < <file>`. The file holds a link to the milestone PR, and each rule whose change is still there, with its line and the change that undoes it.
2. Comment `factory-rules: filed` on that milestone PR, then a line `<number>: queue #<K>` for each rule of the queue issue.

## The design section

Write the `## Design` section each time you write the body of the milestone PR, from [the design record](#the-design-record) as item 2 of [Finish the milestone](#finish-the-milestone) left it. A later write of the body starts no design review. The section asks the owner nothing. It holds these, in this order:

1. **The review.** When the milestone changed no source, as [The design review](#the-design-review) judges it, the section says so. When the line `last-review:` says `milestone <M>, no report`, it says that the design review didn't run.
2. **The number of findings that the round fixed:** each finding that item 2 of [Finish the milestone](#finish-the-milestone) removes as fixed by the PR of a fix round's issue in milestone `<M>`. Count them from those PRs each time.
3. **The open findings of the record,** in the order of their numbers, each with its number, its file and line, its fix and the reason it isn't fixed. List at most 10, and then write how many the list leaves out. When the record holds no open finding, say so.
4. **A link to each PR that waits for the owner's merge,** when there is one.

Below the list, write this line: "A comment on this PR that starts with `factory-design: leave` and the numbers of findings, such as `factory-design: leave 7, 9`, keeps those findings as they are."

## The lessons section

Write the `## Lessons` section each time you write the body of the milestone PR. The section asks the owner nothing, and the milestone PR doesn't wait for the lessons PR. It holds the first of these that applies:

1. **The branch `retro-<M>` has a PR:** a link to it.
2. **This run has a report of `retro: no theme`:** that the retro found no theme.
3. **This run has a report of `retro: no proposal`:** that the retro proposes no lesson, with each theme of the report and why.
4. **This run started the retro, and neither subagent gave a report:** that the retro didn't run.
5. **Each other case:** the `## Lessons` section that the open milestone PR's body holds.

Below it, give each `factory:` line of the retro's report, without its mark: it says what the factory should do. With no report in this run, take each such line from the body of the lessons PR, or keep the one that the milestone PR's body holds.

## The notes pass

The `## Notes` section of the milestone PR is the one place where the problems that agents noticed in the milestone reach the owner. A finding of the design review is no note: it goes in the `## Design` section, not in `## Notes`. A finding below the heading `Copies for the fix round`, a `factory-note: copy:` line and a `factory-note: code standard:` line are no notes either. For the ones that the fix round takes, see [the design record](#the-design-record) and [`findings-are-about-the-diff`](../findings-are-about-the-diff/SKILL.md). Write it each time you write the PR's body:

1. **Collect.** Take each `factory-note:` line of the bodies of the PRs of the milestone's issues, except the lines that start with `factory-note: copy:` or `factory-note: code standard:`. Take each note below the headings `Notes for the owner` and `Old faults` of their verdict comments, and each note that this skill wrote.
2. **Merge.** Two notes that name the same fault in the same file are one note. The note names each issue that it came from.
3. **Pick for each note.** Give it one of these picks:
   - `fix now`: the note names a criterion of the milestone or a line of a spec that the milestone's work breaks.
   - `queue`: the note names a real failure that showed the fault. A fail verdict, an escalation, a failed check and a run of the product are such failures.
   - `drop`: each other note.
4. **Cap.** Keep at most 10 notes: the notes marked `fix now` first, then `queue`, then `drop`, and in order of issue number within each pick. Below the list, write how many notes the cap left out. A note that the cap leaves out is gone.
5. **Write each note** as one numbered line: `<number>. <pick>: <what it is>: <what ignoring it would cost>. (#<issue>, ...)`.
6. **Ask once.** Below the list, write: "Reply on this PR with a comment that starts with `factory-notes: keep` and the numbers of the notes to keep, such as `factory-notes: keep 1, 4`. Each note that you don't keep is gone."

The owner can pick the notes in a conversation with you. Then first post the pick on the milestone PR, as a comment that starts with `factory-notes: keep`, with the numbers and the owner's words. Then act on the newest `factory-notes: keep` comment on the PR:

1. When a comment that starts with `factory-notes: filed` comes after it, the notes are filed: file nothing.
2. Otherwise, for each number that the comment names, create one queue issue: `bash ${CLAUDE_SKILL_DIR}/../shape/tools/queue.sh new --source owner "<what it is>"`, with the note's line and each issue that it names as the body.
3. Comment on the PR: `factory-notes: filed`, then each number with its queue issue. For each kept note marked `fix now`, the comment says that `/shape` can place it in this milestone before the merge.

File nothing for a note that the owner doesn't keep, and carry no note into the next milestone. A problem that blocks the work is no note, such as a criterion that contradicts a spec. It is an escalation, as step 7 of [`work-issue`](../work-issue/SKILL.md#workflow) says.

## Notify

Use a push notification if the session has one, otherwise end with the message. Say what happened and what the owner needs to do, with links.
