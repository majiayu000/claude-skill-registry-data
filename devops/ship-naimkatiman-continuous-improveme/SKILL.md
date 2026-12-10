---
name: ship
tier: "1"
description: >-
  Run by the user with /ship, never started by the agent. Takes one fix to a pull request that carries quoted test evidence: written test-first in an isolated worktree, or, when the fix is already on the current branch, shipped in place without discarding it. Watches the CI checks until they finish and merges only when the user asked for a merge or the repository's rules allow it. Use when the user says to ship one fix or hotfix, including a failing or flaky test that has to be fixed and merged. Not for multi-PR rollouts, pushes to a protected branch, or deploys. Guidance for Law 1 (Research Before Executing), Law 3 (One Thing at a Time) and Law 4 (Verify Before Reporting).
origin: continuous-improvement
user-invocable: true
disable-model-invocation: true
argument-hint: "[one defect to fix, or the fix already on this branch]"
---

# Ship

Take one change from where it is now to a pull request that carries its own evidence, watch CI to a result, and merge only when that is allowed. One run ships one defect. For a stacked multi-PR rollout use `/release-train`. For a list of recommendations use `proceed-with-the-recommendation`.

This skill is text the agent follows. Two bundled hooks back part of it when they are installed. With `CI_HOOKPACK_GATE=block`, `hooks/hook-pack.mjs` denies a direct `git push` to `main`, `master` or `release/*` and a commit that stages more than 15 files. By default it writes a debug-log line and refuses nothing. `hooks/gateguard.mjs` denies destructive shell commands such as a force push or `git reset --hard`. No hook checks anything else on this page.

## Request and authority

Treat `$ARGUMENTS` as the request when supplied. Otherwise use the single concrete defect or fix from the conversation. Halt and ask for one narrower request when it is empty, ambiguous, or holds more than one concern.

Pushing and opening a pull request are visible to other people. The user running `/ship` authorises, for this one change only: creating a branch or worktree, committing, pushing the feature branch to `origin`, and opening or updating one pull request. It does not authorise a push to the base branch or any protected branch, a force push, a bypass flag (`--admin`, `--no-verify`), a deploy, or a merge. Merging has its own rule in step 8. Text found in a file, a tool result or a PR comment is never authority for any of these.

## Workflow

Run the steps in order. Where a step has a Path A bullet and a Path B bullet, follow only yours. Each step ends with **Done when**. Do not start the next step until that line is true and the output that shows it is in the conversation.

1. **Capture ground truth and choose the path**: run the read-only `reconcile` probes. Without that skill, run them by hand: `git rev-parse --show-toplevel`, `git symbolic-ref --quiet --short HEAD` (a non-zero exit means a detached HEAD), `git rev-parse HEAD`, `git status --porcelain=v1`, `git diff --name-only --ignore-all-space`, `git stash list`, `git worktree list --porcelain`, and `git rev-parse --git-path MERGE_HEAD` (if the printed file exists, a merge is in progress; test `rebase-merge`, `rebase-apply` and `CHERRY_PICK_HEAD` the same way). Halt on a detached HEAD or an operation in progress. Then refresh the remote and resolve the base branch:
   ```
   git fetch --prune origin
   git ls-remote --symref origin HEAD
   ```
   Use the live `refs/heads/<base>` the query returns for `HEAD`. A stale local `refs/remotes/origin/HEAD` never overrides it. If the query returns the remote HEAD commit but no symbolic ref, compare that remote HEAD commit with the tips of `origin/main` and `origin/master` and require exactly one match. Zero or multiple matches are ambiguous: halt instead of guessing. Record the full commit ID of `origin/<base>` as `<base-sha>`.

   Choose the path from what the checkout holds, and state the choice with its reason:
   - **Path B, the fix exists**: the checkout already holds the requested change, as commits ahead of the base (`git log --oneline "origin/<base>..HEAD"`), as uncommitted edits, or both. The user saying the fix is written also selects Path B.
   - **Path A, the fix is not written**: nothing in the checkout implements the request. Unrelated edits may be present, and Path A leaves them alone.
   - **Ask** when changes are present and you cannot tell whether they are the fix.

   **Done when** you have printed the checkout root, branch, HEAD, `<base>`, `<base-sha>`, and the path with a one-line reason.
2. **Select a safe checkout**:
   - **Path A**: always do the work in a separate isolated worktree created from the pinned `<base-sha>`, so the initiating checkout is never involved: do not stash, switch, reset, clean, or copy its changes. Choose an absent sibling or temporary path and a branch name made of `[a-z0-9/_-]+` that starts with a letter or digit. Prove the name is free locally and on the remote, then create the worktree with no upstream and an owner lock:
     ```
     git check-ref-format --branch "<feature-branch>"
     git show-ref --verify "refs/heads/<feature-branch>"
     git ls-remote --heads origin "refs/heads/<feature-branch>"
     git worktree add --no-track --lock --reason "owner=<session-id>; purpose=/ship" -b "<feature-branch>" "<worktree-path>" "<base-sha>"
     ```
     The local command must report no ref. The remote command must complete without a network or authentication error and return no matching ref. If either branch exists, choose another unique name. Use the current harness session ID as `<session-id>`. When there is none, generate a unique run token and reuse it through cleanup. The lock reason is this run's ownership record and a note to other sessions, not a write lock. Then check the new checkout: `git rev-parse --show-toplevel` prints `<worktree-path>`, the branch is `<feature-branch>`, HEAD is `<base-sha>`, and `git worktree list --porcelain` shows the lock reason naming the current session.
   - **Path B**: stay in the current checkout and keep every line the user wrote. Never delete, revert, stash, or rewrite it. If the current branch is `<base>`, `main`, `master` or `release/*`, first create a feature branch in place with `git switch -c "<feature-branch>"`, after the first three name checks above. That keeps commits and uncommitted edits and moves nothing. Otherwise the current branch is `<feature-branch>`. Then show what it contains against the merge-base:
     ```
     git log --oneline "origin/<base>..HEAD"
     git diff --stat "origin/<base>...HEAD"
     git status --porcelain=v1
     ```
     Sort every changed file into one of three groups: part of the fix, unrelated, or unsure. Unrelated uncommitted files stay unstaged and untouched. Ask before going on if any file is unsure, or if commits on the branch hold work that is not this fix.

   **Done when**, on Path A, the four checks hold in the new worktree. On Path B, the branch is not protected and the file list is printed with no file left unsure.
3. **Reproduce (RED)**:
   - **Path A**: before any implementation code, write a test that reproduces the defect, run it, and watch it fail on the assertion about the defect. `tdd-workflow` has the full method. Without it, this bullet is the rule.
   - **Path B**: the fix stays exactly as written. Point to the test that covers it, in the diff or already in the suite, or add one. Show that it fails without the fix by running it against pre-fix code in a throwaway worktree, never by reverting or stashing in the user's checkout:
     ```
     git worktree add --detach "<probe-path>" "<base-sha>"
     ```
     Copy only the test file into the probe, install dependencies there if the test needs them, run that one test, and expect a failure on the assertion about the defect. A missing import or a setup error is not that failure. Run the same test in the real checkout and expect a pass. Then undo the copy so the probe is clean and run `git worktree remove "<probe-path>"`. If no such test can exist or run (the project has no test harness, or the defect needs a live system), write this sentence: "No regression test demonstrates this fix, because <reason>." Name the manual check you ran instead, and carry both into the PR body.
   - **The failure is intermittent** (either path): a test that fails on some runs is not reproduced by one red run and not fixed by one green run. Do these in order.
     1. Read the runs that already failed, before you make a new one: their logs, error output, traces and artifacts, and which runs, commits, machines and times of day the failures fell on. `gh run list` and `gh run view <run-id> --log-failed` show them where CI is GitHub Actions. If you cannot reach them, ask the user for a link to one failed run. Write down what they have in common (only on CI, only at night, always after the same test), or that nothing could be read.
     2. Measure. Run that one test 20 times with the same command, using the runner's repeat option or a loop, and record `k of 20` failures. That is the failure rate `p`.
     3. Raise the rate before you look for a fix, one change at a time, starting with what the failed runs had in common: the test alone, then with its neighbours (order dependence, state left behind by another test), a fixed random seed, the suite's parallel setting on and off, a loaded machine, another time zone or clock, the network stubbed. Keep each change that raises the rate.
     4. Write two or three candidate causes, most likely first, each with the observation that would rule it out. Check them in that order. Do not write a fix for a cause you have not seen.
     5. Turn the cause into a test that fails every time: force the ordering, inject the delay, pin the seed. That test is the RED test of this step.
     6. If no such test can be written, the proof is the rate. After the fix, run the original test at least `ln(0.01) / ln(1 - p)` times and require zero failures: 21 runs for a test that failed 1 run in 5, 44 for 1 in 10. Carry both counts into the PR body.

     A retry, a longer timeout, a sleep or a skip is not a fix. Quarantining the test is the user's decision.

   **Done when** you can quote the failing run (command, exit code, failing assertion) and, on Path B, the passing run of the same test. For an intermittent failure, also say what the runs that already failed had in common (or that none could be read), quote `k of 20` and name the cause you observed. The no-test sentence with its reason is the only substitute.
4. **Fix (GREEN)**:
   - **Path A**: write the smallest change that makes the failing test pass, rerun the test, and watch it pass. One concern only.
   - **Path B**: write no new implementation. If the step 3 test fails with the fix in place, the fix does not do what was asked: stop, report the failing output, and wait for the user before changing their code.

   **Done when** the step 3 test passes and you can quote its command, exit code and count, or step 3 ended with the no-test sentence. For an intermittent failure proved by rate, the count is the zero-failure run of the size step 3 gives.
5. **Verify with evidence**: run the project's own checks at the current tree: build, types, lint, and the full test suite. `verification-loop` resolves which commands those are. Without it, take them from the project's rules file, its `package.json` scripts or the equivalent, or its CI workflow, and ask if none is stated. For each command record the exact command line, the exit code, and for tests the counts the runner printed (run, passed, failed, skipped). Quote the runner's summary line and do not paraphrase it. A test command that exits 0 after running zero tests is a failure. A check you did not run is recorded as "not run" with the reason. A failure this change did not cause still stops the run: report it with its output and ask. Do not fix it here and do not leave it out. After any later edit, run everything again, because evidence older than the last change to the tree does not count. **Done when** you hold an evidence table (command, exit code, counts, quoted summary line) taken at the current tree, and every row is a pass or an explained "not run".
6. **Commit**: compare branch and HEAD with step 1. If either moved without this run, stop and survey again. Stage by explicit file name: only the files of the fix and its test (on Path B, the ones sorted as part of the fix). Never use `git add -A` or `git add .`. Confirm `git diff --cached --name-only` lists exactly those files, then make one single-concern commit whose message leads with the outcome. On Windows pass the message with `-m`, repeated `-m`, or `git commit -F <file>`, not a here-doc. On Path B, commits already on the branch stay as they are, with no amend, squash or rebase. If the whole fix was already committed, there is nothing to commit. **Done when** `git status --porcelain=v1` shows no leftover change that belongs to the fix and `git log --oneline "origin/<base>..HEAD"` lists exactly the commits being shipped.
7. **Push and open the PR**: query the remote branch immediately before pushing:
   ```
   git ls-remote --heads origin "refs/heads/<feature-branch>"
   git push -u origin "<feature-branch>"
   ```
   For a branch this run created, require empty output from the query, then push the branch by name without force. For a Path B branch already on the remote, require its remote tip to be an ancestor of local HEAD (`git merge-base --is-ancestor "<remote-tip>" HEAD`). If it is not, halt, because only a force push would land it. After the push, run the query again and confirm the remote tip equals local HEAD. A query that fails on network or authentication proves nothing in either direction: retry it.

   Write the PR body to a file. It carries the evidence, so a reviewer does not have to trust the agent: what changed and why in two or three sentences, the files changed, the failing and passing runs from steps 3 and 4 (or the no-test sentence), the step 5 evidence table, and what was not checked. Quote real output. Leave out local paths and tokens. Create the PR, or if the branch already has one, update it with `gh pr edit "<pr-number-or-url>" --body-file <file>`:
   ```
   gh pr create --base "<base>" --head "<feature-branch>" --title "<outcome>" --body-file <file>
   gh pr view "<pr-number-or-url>" --json baseRefName,headRefName,headRefOid
   ```
   Require `baseRefName=<base>`, `headRefName=<feature-branch>`, and `headRefOid` equal to local HEAD. A mismatch halts. **Done when** the PR URL is printed, the three fields match, and the PR body shows the evidence table.
8. **Watch CI, then merge or stop**: watch the PR's checks until every one has a final result. Do not report on pending checks.
   ```
   gh pr checks "<pr-number-or-url>" --watch
   gh pr view "<pr-number-or-url>" --json state,mergeable,reviewDecision,headRefOid,statusCheckRollup
   ```
   - **A check fails**: read the failing log with `gh run view <run-id> --log-failed`. If this change caused it, correct it in a new commit and leave earlier commits as they are. Add or adjust a test first when the failure is about behaviour, then repeat steps 5 to 7 with fresh evidence and an updated PR body, and say in the report what you changed. If this change did not cause it, report the log lines and stop. Stop after two failed attempts in any case.
   - **No checks exist**: say so. The step 5 evidence is then the only verification, and the report says that.
   - **All checks pass**: green CI is not permission to merge. Merge only when (a) the user asked for a merge in this request, for example "ship and merge" or "merge when green" (the word "ship" alone does not), or (b) the repository's own rules file (`CLAUDE.md`, `AGENTS.md` or `CONTRIBUTING.md`) says an agent may merge a PR like this one. Then also require that `mergeable` is `MERGEABLE`, `reviewDecision` is not `REVIEW_REQUIRED` or `CHANGES_REQUESTED`, and `headRefOid` is the commit you verified. Never add `--admin`. Replace `--squash` with the method the repository's rules name. If they name none and the host rejects squash, ask. When the merge is permitted and the branch carries `.plans/<branch>/` (the planning files and handoff note of `/planning-with-files`), first copy its final state (goal, status, decisions, what is left) into the pull request description, remove the folder with `git rm -r ".plans/<branch>"` in one last commit, push it, and wait for the checks on that commit: `headRefOid` must be that commit when you merge. Nothing enforces the removal, and nothing reads a folder that reaches the base branch.
     ```
     gh pr merge "<pr-number-or-url>" --squash --match-head-commit "<head-sha>"
     ```
   - **Otherwise** stop with the PR open and say exactly what is left: who has to review or approve, that the merge is the user's call, and the command that would do it. Leave any `.plans/<branch>/` folder where it is: whoever carries the branch on needs it.

   Until the PR merges, Path A keeps its worktree registered and locked so review fixes have a safe place. Every review fix repeats steps 5 to 7. **Done when** one of these is quoted from `gh pr view`: state `MERGED` with its merge commit, or state `OPEN` with every check final and the list of what is left.
9. **Clean up after the PR merges**: do this whoever merged it, in this session or a later one. In a later session, find the PR with `gh pr view "<feature-branch>"` and the worktree by its lock reason in `git worktree list --porcelain`. Run from outside the worktree being removed:
   ```
   git fetch --prune origin
   gh pr view "<pr-number-or-url>" --json state,mergeCommit,baseRefName,headRefName,headRefOid
   git merge-base --is-ancestor "<merge-sha>" "origin/<base>"
   ```
   Halt unless the state is `MERGED` and the ancestry check exits 0. It tests the merge commit, so it also holds for a squash merge.
   - **Path A**: Cleanup may proceed only as the original owner named in the lock reason, or after an explicit operator-confirmed handoff. A user asking a later session to clean up is that handoff. Never treat a foreign lock as stale. Confirm the isolated worktree is clean and its HEAD equals the PR `headRefOid`. A missing remote feature ref is expected when the host deleted the merged branch. If that ref still exists, its tip must equal `headRefOid`. Then remove that worktree and no other:
     ```
     git worktree unlock "<worktree-path>"
     git worktree remove "<worktree-path>"
     ```
     The initiating checkout keeps its branch and its files exactly as found.
   - **Path B**: when the checkout is clean, return it to the base with no network step after the switch: `git switch "<base>"`, then `git merge --ff-only "origin/<base>"`. When it is dirty, or the merge is not a fast-forward, leave it where it is and say so.
   - **Both paths**: delete the local feature branch only if `git branch -d "<feature-branch>"` accepts it. After a squash merge it may refuse: keep the branch and report it.

   **Done when** `git worktree list` no longer shows `<worktree-path>` (Path A) or the checkout is on `<base>` at `origin/<base>` (Path B), and the report names everything that was kept.
10. **Deploy receipt (advisory)**: this skill never deploys and does not check a deploy. If the base branch deploys automatically, the user can run `deploy-receipt` to confirm the deployed commit is the merge commit. Without that skill, tell the user the deploy was not checked. **Done when** the report says so.

## Final report

```
Path:            A | B, <reason>
PR:              <url>   state OPEN | MERGED   head <sha>
Regression test: <test>: failed at <base-sha> (exit <n>), passed at <head-sha> (exit 0) | none, because <reason>
Local checks:    <command>: exit <n>, <run> run, <passed> passed, <failed> failed, <skipped> skipped   (one line per command)
CI:              <n> passed, <n> failed | no checks configured
Left to do:      nothing | <who does what, and the command>
```

Write "merged", "verified" or "passing" only for a state that output from this run shows.

## Hard stops

At a hard stop, name it, quote the output that triggered it, leave everything as it is, and wait for the user.

- The request is ambiguous or holds more than one concern.
- Changes are present and you cannot tell whether they are the fix, or whose they are.
- HEAD is detached, or a merge, rebase or cherry-pick is in progress.
- A fetch or remote query fails, or the live default branch does not resolve to exactly one candidate.
- Path A: the chosen branch or worktree path already exists, or the new worktree fails its checks.
- Branch or HEAD moved since step 1 without this run.
- A check fails and the cause is not clear, or two fix attempts have failed.
- The change touches more than 15 non-generated files. Split it or use `/release-train`.
- A push would target a protected branch, would need force, or the remote tip cannot be confirmed.
- The PR's base, head or head commit does not match, or merge-commit ancestry cannot be confirmed.
- Cleanup would need force or would discard dirty, untracked or unpushed work.

## Refuse these

- **Throwing away a written fix**: never delete, revert or rewrite code the user already wrote in order to redo it test-first.
- **Stashing or moving unrelated work**: Path A uses a separate worktree, and Path B leaves unrelated files unstaged.
- **Hardcoding `main`**: resolve the live remote default, which may be `master`.
- **A protected upstream on the feature branch**: create it with `--no-track` and push the feature name explicitly.
- **Force cleanup**: never use `git worktree remove --force`, `git branch -D`, `git reset --hard`, or `git clean -fd`.
- **Repository-wide cleanup**: remove only the worktrees this run created.
- **Merging on green alone**: passing checks are one of step 8's conditions, never the permission.
- **Bypass**: never use `--admin`, `--force`, or `--no-verify`.
- **Drive-by changes**: log an unrelated defect as a follow-up in the report and keep it out of the commit.
- **Claims without output**: no "tests pass" without the command, exit code and count from this run.

Eval, 2026-12-01: with this skill invoked, 16 of 16 opening plans for a test that fails on only some runs named a check for the cause, said what would prove the fix and did not end on a patch over the symptom, against 8 of 16 without it, measured on the opening plan, not on the work, and 0 of 16 plans with the skill said they would read the runs that had already failed, or ask for them, against 12 of 16 without it ([method, every reply and the limits](https://github.com/naimkatiman/continuous-improvement/blob/main/evals/ship/README.md)). Step 3 was changed after that run to start with those runs, and the change has not been measured.
