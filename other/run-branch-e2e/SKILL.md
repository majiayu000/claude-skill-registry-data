---
name: run-branch-e2e
description: >-
  Use when the 🎬 E2E Tests workflow (`.github/workflows/e2e-tests.yml`) should run on GitHub for a branch before it merges, instead of only after a push to main: "run the e2e workflow on this branch", "run the e2e tests from this branch", "test this PR end to end on CI", "make sure every e2e passes before I merge", "dispatch e2e-tests.yml for <branch>". Targets any branch with an open pull request. Covers the manual trigger (on main already; a temporary one only for a branch whose base lacks it) and its removal afterwards, waiting for the pull request checks to build the apps, starting the run, reporting each job as it lands, the known flakes and the jobs that never got a runner, and the loop that is the point of it: fix each real failure locally, push, wait for the builds and run again, unattended for hours, until one run has every job green.
---

# Run the E2E workflow on a branch

`e2e-tests.yml` runs on a push to main and by hand (`workflow_dispatch`, which main carries, with `scripts/find_pr_builds.sh` reading an open pull request's builds on a manual run). Its device, desktop and Wren suites build nothing: they download the apps a pull request's checks run (`pull-request-checks.yml`) built for its head commit. To test a branch end to end before it merges, its own pull request checks build the apps and a manual run reads those builds. A branch based on a main from before the trigger gets it as a **temporary** commit (section 2), which comes out again once every job passes.

Invoking this skill is permission to add and later drop a temporary commit, to force-push the branch, to start the workflow by hand, to rerun its jobs, and to fix what fails and push the fix, as many times as it takes. It is never permission to touch main.

## The loop

This skill is a loop, and it ends only when one run has every job green. The user starts it and walks away, for hours if that is what it takes:

1. Wait for the pull request checks of the head commit (section 3).
2. Start the run and watch it to its end (sections 4 and 5).
3. Every job passed: take a temporary trigger out (section 7; nothing to do when main carries it), report, done.
4. Anything else: read each job that did not pass (section 6). Rerun what never ran or flaked; fix what is real, locally, prove the fix with the suite's local twin, push, and go back to 1.

Keep going without asking. A red job, a cancelled job, a flake, a fix that did not work and a tenth round are all the loop's own business, never a reason to stop or to ask the user what to do. Never end a turn with the run unfinished and nothing armed to wake you: a `Monitor` on the run, a background `watch-ci.sh`, or a `ScheduleWakeup` when the only thing to do is wait (runners that are not coming, a GitHub outage).

Stop and ask only for what the loop cannot give itself: a decision that belongs to the user (the fix would change what the product does, or drop a test), something the skill does not permit (main, a secret, a repository setting), or a failure that three different fixes have not moved, with what each one tried.

Keep a ledger in the scratchpad (`<scratch>/e2e-loop.md`): each round's head commit, run id and attempt, each job that did not pass, what it was and what was done. Context gets summarized over a long loop; the ledger is what the next round reads, and what the final report is written from.

## 1. Preflight

```bash
branch="$(git branch --show-current)"
git fetch origin
git status --short
gh pr view "$branch" --json number,url,headRefOid
git rev-parse HEAD "origin/$branch"
```

Stop and say why when the branch is empty or `main`, the tree is dirty, or the branch has no open pull request (the manual run finds builds only through one). Push first when the local tip is ahead of `origin/$branch`. Re-check `git branch --show-current` before every commit and push.

## 2. The temporary manual trigger

The branch can run the workflow by hand when both of these hold:

```bash
grep -n '^  workflow_dispatch:' .github/workflows/e2e-tests.yml
grep -n 'workflow_dispatch)' scripts/find_pr_builds.sh
```

When `origin/main` already carries both (`git show origin/main:.github/workflows/e2e-tests.yml | grep workflow_dispatch`), the trigger is not temporary: skip this section, and section 7 has nothing to take out.

When either is missing, add it as one commit of its own on top of the branch, `MAE: temporary: run the E2E workflow by hand on this branch`, so it drops cleanly at the end:

- `.github/workflows/e2e-tests.yml`: `workflow_dispatch:` under `on:`, beside `push`
- `scripts/find_pr_builds.sh`: replace the `[ "$EVENT" = push ] || nothing ...` guard and the merged pull request lookup with a `case "$EVENT"`:
  - `push)`: the merged pull request lookup as it was (`number`, `head` from `commits/$SHA/pulls`)
  - `workflow_dispatch)`: `number` from the open pull request that names `$SHA` (`map(select(.state == "open")) | .[0].number // empty`), `nothing` when there is none, and `head="$SHA"`
  - `*)`: `nothing "Not a push to main or a manual run"`
- `scripts/tests/test_native_ci.py`: the workflow's `on` now equals `{"push": {"branches": ["main"]}, "workflow_dispatch": ""}`

The selection (`scripts/select_native_checks.py`) already plans every group on a manual run, so every suite runs, not only the ones the branch affects. Run `bunx nx run-many -t test lint:py format:check -p scripts` before pushing; the pre-push hook runs the rest. Never skip the hooks.

## 3. Wait for the pull request checks

The manual run reads the builds of the commit it runs, so the pull request checks of that exact commit must pass first. Dispatching earlier fails every native suite on "no build".

```bash
sha="$(git rev-parse HEAD)"
bash ~/.claude/skills/fix-ci-until-green/scripts/watch-ci.sh "$sha"   # run_in_background
gh pr checks "$branch"
```

A red check is fixed first, by the `fix-ci-until-green` skill's rules, with the fix going into the branch's own commit (section 6), never into the temporary one.

## 4. Start the run and check what it found

```bash
gh workflow run e2e-tests.yml --ref "$branch"
gh run list --workflow e2e-tests.yml --branch "$branch" --event workflow_dispatch --limit 1 \
  --json databaseId,headSha,url
```

Confirm `headSha` is `$sha`. Once `🔎 Select affected E2E tests` finishes, its log must say the run is a full one and name this pull request's builds:

```bash
gh api --allow-escape-sequences "repos/codebend3r/maester/actions/jobs/<select job id>/logs" \
  | grep -aE 'Native check base|Pull request #'
# Native check base: full run (manual or no successful ancestor)
# Pull request #515 built <sha> in run <run id>:
```

A notice that nothing was found means the checks run for `$sha` has not passed or its artifacts expired; go back to step 3.

## 5. Report each job as it lands

Watch with a `Monitor` that prints each job once it starts or finishes, and exits with the run:

```bash
prev=""
while true; do
  s=$(gh run view <run id> --json status,jobs) || { sleep 30; continue; }
  cur=$(jq -r '.jobs[] | select(.status=="completed" or .status=="in_progress")
    | "\(.name): \(if .status=="completed" then .conclusion else "started" end)"' <<<"$s" | sort)
  comm -13 <(echo "$prev") <(echo "$cur"); prev=$cur
  [ "$(jq -r .status <<<"$s")" = completed ] && { echo "RUN DONE: $(gh run view <run id> --json conclusion --jq .conclusion)"; break; }
  sleep 30
done
```

Tell the user about every event as it arrives, with a table of passed, running, queued and failed jobs every few events. The longest suites (iPhone and iPad) take about 25 minutes.

A `Monitor` expires after 30 minutes: arm it again while the run is unfinished. After a rerun, `gh run view` answers with the old attempt for a few seconds, so a watch armed at once reports the old results and exits. Make the watch wait for the new attempt, `[ "$(jq -r .attempt <<<"$s")" -ge <n> ] || { sleep 30; continue; }` with `attempt` added to `--json`, and trust a job's result only when its `startedAt` is later than the rerun.

## 6. A job that did not pass

`RUN DONE` with anything but `success` is the loop's next round, not its end. Read every job that did not pass before calling it anything, a cancelled one included:

```bash
gh api --allow-escape-sequences "repos/codebend3r/maester/actions/jobs/<job id>/logs" | sed 's/\x1b\[[0-9;]*m//g' > "<scratch>/job.log"
gh api "repos/codebend3r/maester/actions/runs/<run id>/artifacts" --jq '.artifacts[].name'
gh run download <run id> -n <artifact> -D "<scratch>/<artifact>"
```

Maestro's artifacts hold a screenshot and the view hierarchy of each failed step: look at them.

| What it shows                                                                       | What it is      | Do                                                   |
| ----------------------------------------------------------------------------------- | --------------- | ---------------------------------------------------- |
| Android's "System UI isn't responding" (or any system dialog) over the app          | Emulator hang   | Rerun the job once: `gh run rerun <run id> --failed` |
| `smoke:packaged` quit timeout, or a dpad flow that pressed Down before focus landed | Known CI flakes | Rerun once                                           |
| A test or flow failing on what the branch changed                                   | Real            | Fix it                                               |
| The same job failing the same way after a rerun                                     | Real            | Fix it                                               |
| `cancelled` with no runner name and no steps, about 15 minutes after it queued      | Never ran       | Rerun; it does not count as the flake's one rerun    |
| `cancelled` at the job's `timeout-minutes`, with no flow reported failed            | Slow or hung    | Rerun once; a second timeout is real                 |

A job that never ran has no log (`BlobNotFound`); `gh api repos/codebend3r/maester/actions/jobs/<job id> --jq '{runner_name,steps:(.steps|length)}'` shows the empty runner and zero steps. GitHub hands out few `macos-26` runners at a time, so the last macOS jobs in line get cancelled in the queue. Rerun them once the run has ended, and when they are cancelled the same way again, wait 20 minutes with a `ScheduleWakeup` and rerun, for as long as it takes: nothing has been tested yet, so there is nothing to fix.

`gh run rerun <run id> --failed` reruns the cancelled jobs too, works only once the whole run has completed, and sometimes answers `HTTP 502`: check that `gh run view <run id> --json attempt` went up, and send it again when it did not.

### Fixing a real failure

1. Find the cause in the job's log and artifacts, with the `superpowers:systematic-debugging` skill. The cause, not the symptom: never lengthen a timeout, add a retry or loosen an assertion to get past a failure the branch caused.
2. Reproduce it with the suite's local twin (the `run-all-e2e` skill lists each: `run-ios-e2e`, `run-android-e2e`, `run-tvos-e2e`, `run-android-tv-e2e`, `run-desktop-e2e` and the web suites' Nx targets). A failure that will not reproduce locally is still real after its one rerun: fix it from the CI artifacts.
3. Fix it, and run the local twin until it passes. Then the affected projects' checks and `bun run affected`.
4. The fix goes into the branch's own commit, under the temporary one: commit it with `git commit --fixup=<the branch's commit>`, then `GIT_SEQUENCE_EDITOR=true git rebase -i --autosquash origin/main`, which keeps the temporary commit on top.
5. Push with `git push --force-with-lease origin "HEAD:refs/heads/$branch"`. Never skip the hooks; what they report is fixed too.
6. Write the round in the ledger, then go back to section 3: a new head needs its own pull request builds and a new run. Every suite runs again, since a fix for one can break another.

Several jobs failing in one run are all fixed before the push, so a round costs one build, not one per failure.

## 7. All green: take the trigger out

When `RUN DONE: success`, drop the temporary commit and push:

```bash
git rebase --onto "<temporary commit>^" "<temporary commit>"
git push --force-with-lease origin "HEAD:refs/heads/$branch"
```

When the trigger was put in the branch's own commit instead (no separate temporary commit), undo the three edits of section 2 by hand and amend. Either way, check `git diff origin/main -- .github/workflows/e2e-tests.yml scripts/find_pr_builds.sh scripts/tests/test_native_ci.py` shows none of the trigger's edits, update the pull request body if it mentions the manual run (the `pr-format` skill), and watch the new head's pull request checks to green.

## Never

- Dispatch before the pull request checks of that exact commit pass.
- Leave a temporary manual trigger on the branch after the run passes.
- Put a fix into the temporary commit, or skip a hook to push.
- Rerun a real failure until it passes: one rerun for a flake, and a repeat is real.
- Stop, or ask what to do, because a run failed or a job was cancelled: read it, rerun or fix it, and go round again.
- End a turn mid-loop with nothing armed to wake you.
- Call the loop done on anything less than one run with every job green on the branch's final commit.

## Report

From the ledger: each round's run URL and head commit, each job's result as it came, the flakes and the never-ran jobs rerun, each real failure with its cause and fix, the final run that passed, and the commit the branch ended on with any temporary trigger gone.
