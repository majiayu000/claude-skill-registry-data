---
name: speed-up-workflow
description: Find where development time goes and cut it, across agent sessions, local checks, builds, CI and releases, when work feels slow, every change means a long wait, agents keep rerunning the whole suite, pull request checks drag, or CI minutes and bills grow.
argument-hint: "[path] [--days N | --since YYYY-MM-DD] [--all] [--workflow file] [--event name] [--report]"
---

## Context

Repository: !`git rev-parse --show-toplevel 2>/dev/null || echo "(not a git repository)"`
Instruction lines that order a run: !`out=$(git ls-files 2>/dev/null | grep -E '(^|/)(AGENTS|CLAUDE|CONTRIBUTING)\.md$' | head -20 | xargs grep -nE '(test|check|verify|typecheck|lint|build)' 2>/dev/null | grep -iE 'every|each|after|before|always|gate' | cut -c1-200 | head -12); echo "${out:-(none)}"`
Check scripts: !`out=$( { test -f package.json && jq -r '.scripts // {} | to_entries[] | select(.key | test("test|check|verify|typecheck|lint|e2e")) | .key + ": " + .value' package.json 2>/dev/null; grep -E '^(test|check|verify|full|lint)[A-Za-z_-]*:' Makefile 2>/dev/null; } | head -10); echo "${out:-(none)}"`
CI entry points: !`out=$(git ls-files '.github/workflows/*' '.gitlab-ci.yml' '.circleci/*' 'Jenkinsfile' 'azure-pipelines*' '.buildkite/*' 2>/dev/null | head -20 | tr '\n' ' '); echo "${out:-(none)}"`
Session transcripts: !`d="$HOME/.claude/projects/$(pwd | sed 's/[^A-Za-z0-9]/-/g')"; out=$(ls "$d" 2>/dev/null | grep -c 'jsonl$'); echo "${out:-0} in $d"`

## Instructions

**The one rule: cut the share the measurement says is largest, at the source that makes it recur, and prove that every check still catches what it caught.** A slow workflow is rarely one slow command. It is a modest command multiplied by a rule, a tool, or a habit that runs it far more often than the change needs. Open [examples/report.md](examples/report.md) before reporting, and check the draft against [examples/rejected.md](examples/rejected.md); a CI ask uses [ci-report.md](examples/ci-report.md) and [ci-rejected.md](examples/ci-rejected.md).

### Process

1. **Set the scope and pick the path.** Parse `$ARGUMENTS`: a path (default the repository root), `--days N` (default 14), `--since <date>` to re-measure after an earlier pass, `--all` to read every project's transcripts (an ask about all of the user's work, "our projects", or agents in general), and `--workflow` or `--event` to narrow the CI runs. Tell the user the scope and a time estimate, run `date` at the start of each step, and report a step that runs past twice its share.
   - **A CI ask** (slow pull request checks, runner minutes, a CI bill): read [references/ci.md](references/ci.md) and follow it in place of steps 2, 3, and 5. Do not scan agent sessions.
   - **Any other ask**: take every step below.
   - Keep an analysis, a review, a "why" question, and `--report` read only: rank the changes and go to step 8.

2. **Measure the agent sessions:**

   ```bash
   d="${CLAUDE_SKILL_DIR}"; python3 -I "${d:-$HOME/.agents/skills/speed-up-workflow}/scripts/sessions.py" --project <path> --days <N>
   ```

   Add `--all` when it applies, and pass `--since <date>` in place of `--days` to re-measure. When the harness keeps no such transcripts, skip this source and say so.

3. **Measure local checks, releases, and CI** from their own records. Mark a missing measurement as unknown.
   - **Local checks.** Run the per-change command and the full gate once each under `time`, with the full output in a scratchpad file. Take slow tests from the runner's duration report.
   - **Releases.** Use the timestamps of each phase.
   - **CI.** Run `gh run list --limit 200 --json workflowName,event,headSha,attempt,createdAt,updatedAt,conclusion`, grouped by workflow and event, with failures, cancellations, and reruns apart. Count push rounds only from push events, because commits and workflow attempts can share a push.

4. **Write the time budget**: one row per phase with minutes in the window, runs, time per run, share, and the source of the number, sorted by minutes. Multiply out recurring costs, because a 25 second suite run 400 times outweighs one 15 minute build. Keep these times apart, because a background watch can free attention without shortening CI, and a deferred job can save compute without shortening a release:

   | Time | How to count it |
   |---|---|
   | Elapsed | To the last required result. |
   | Foreground wait | Count overlapping waits once and subtract concurrent productive work. The rest is an upper bound on the time available for other work. |
   | Assigned | Job seconds on a worker, summed over jobs. |
   | Machine | Billable time from boot through idle teardown, summed over machines. |
   | Recovered | Only observed work that displaced the foreground wait. Without that observation, human time stays unknown. |

5. **Name the source behind each top share.** Read the code and the instruction files first, then the transcript lines that show it recurring.
   - **An instruction orders it.** An `AGENTS.md`, `CLAUDE.md`, or `CONTRIBUTING.md` line, a global rule, or a skill step runs the whole gate on every change, package, or push. Quote the line with its file and line number.
   - **The tool cannot do less.** A test entry ignores file arguments, a check script has no change scoping or cache, or independent steps run in sequence.
   - **A scoped check selects unrelated work.** Freeze a representative diff and trace a surprising target back to the first edge that admits it, because one type import in a shared setup can select every test.
     - Separate dependencies by what the compiler, the test runtime, and the loaders actually consume. Keep an erased import in type checking and its cache inputs. Keep real side effects, configuration, dynamic loads, and files read as data in the consumers that observe them.
     - Do not exclude a whole folder or file extension to remove one false edge. When the reach is uncertain, expand to the affected suite.
     - For each representative edit, name the stages and targets included and excluded, and the direct, transitive, or data inputs that must invalidate each cached result.
   - **CI does more than the change needs**, such as superseded runs, installs before an empty selection, or a push per fix. When this is a top share, continue with [references/ci.md](references/ci.md).
   - **Agents collide on one machine.** Two sessions run the same full gate at once, or each run erases a simulator, cold boots an emulator, or builds into a fresh scratch folder. This costs load and disk wear more than any one wait, so read the running processes (`ps -axo pid,etime,command`) and the disk's write counter (`ioreg -c IOBlockStorageDriver -r -w0 -d1`, `Bytes (Write)`, sampled per minute) beside the timings.
   - **A habit no rule covers.** Commands are rerun to see output that `tail` cut, `sleep N` stands in for a condition, or a foreground wait blocks other work that could move.

6. **Fix each top share at its source** with the patterns in [references/fixes.md](references/fixes.md). A workflow file follows [references/ci.md](references/ci.md#change-the-workflow).
   - Run every scoped command you write once (a dry run counts for a task graph tool), because an instruction naming a command that does not work sends the next agent back to the whole suite.
   - A rule added to a repository's instruction file follows that file's own editing rules and states the failure it prevents. Its measured cost goes in the report and the commit.
   - Before narrowing a selection, prove that an unrelated target drops out and that each input still counts:
     - Warm the result cache, then change each affected input class on its own in a disposable fixture: an indirect runtime dependency, a type, and a fixture or setup input. For a data dependency, corrupt a value the reader asserts and see that assertion fail, because a rerun alone can still read stale bytes.
     - For each fault, name the mutation, the consumer, and the expected failure. Verify it, then restore and warm the cache again before the next one.
     - Compare the result with an independent full run, and revert a narrowing that misses a failure.

7. **Measure again the same way.** Replay the same diff with matched cache state and comparable load, and compare the targets selected, stage timings, and total wall time. When workers, load, or cache hits differ, report the narrower selection separately and claim no time saved. For a habit or instruction fix, name the later measurement (`sessions.py --since <today>` a week out). For CI, [compare hosted runs](references/ci.md#compare-hosted-runs).

8. **Stop at an uncommitted tree and report** in the user's language, in the shape of the example, limiting result first. Label measured, modeled, local, and unknown values, say what stays slow and why, and give the re-measurement command. Committing composes `commit-changes` when installed.

### Rules

- Never remove the full gate. Move it to where it belongs (once before a commit, merge, or release, or to CI), never past the point where a consumer or a protection rule requires it, because scoping without a final whole run ships breakage the scoped run could not see.
- Never delete, skip, or weaken a test, raise a timeout, or add a retry to go faster. A slow test is a finding for `prune-tests` or for the owner.
- Never trigger a remote run, push, or publish without authorization.
