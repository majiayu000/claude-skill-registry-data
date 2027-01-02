---
name: build-foundation
description: Lay down, audit or clean up an app's engineering foundation on any stack when local setup fails on a clean checkout, checks or releases drift across devices and CI, concurrent builds collide, the product wastes disk writes, memory, CPU or wakeups, or users need privacy-safe structured logs and exportable support diagnostics across platforms.
argument-hint: "[path] [--new] [--plane dev|runtime] [--report]"
---

## Context

Repository: !`git rev-parse --show-toplevel 2>/dev/null || echo "(not a git repository)"`
Stacks: !`out=$(git ls-files 2>/dev/null | grep -E '(^|/)(Package\.swift|Cargo\.toml|build\.gradle(\.kts)?|package\.json|pyproject\.toml|wrangler\.(toml|jsonc?)|Dockerfile)$|\.xcodeproj/' | sed -E 's|.*\.xcodeproj/.*|xcodeproj|; s|.*/||' | sort | uniq -c | sort -rn | head -8 | tr '\n' ' '); echo "${out:-(none)}"`
Electron: !`out=$(git ls-files 2>/dev/null | grep -E '(^|/)package\.json$' | xargs grep -l '"electron"' 2>/dev/null | head -3 | tr '\n' ' '); echo "${out:-(none)}"`
Instruction files: !`out=$(git ls-files 2>/dev/null | grep -E '(^|/)(AGENTS|CLAUDE|CONTRIBUTING)\.md$' | head -8 | tr '\n' ' '); echo "${out:-(none)}"`
Gate entries: !`out=$( { test -f package.json && jq -r '.scripts // {} | to_entries[] | select(.key | test("check|verify|test|e2e|release|deploy|typecheck|lint")) | .key + ": " + .value' package.json 2>/dev/null; grep -E '^(check|verify|test|full|e2e|release|deploy)[A-Za-z_-]*:' Makefile 2>/dev/null; } | head -12); echo "${out:-(none)}"`
CI workflows: !`out=$(ls .github/workflows 2>/dev/null | head -10 | tr '\n' ' '); echo "${out:-(none)}"`

## Instructions

**The one rule: every pillar of the foundation is held by a mechanism (a script, a lock, a cache, a check, a budget someone measures), never by a sentence an agent has to remember.** A great pass extends the mechanisms the repository already has, and proves each one by planting the failure it prevents. Open [examples/report.md](examples/report.md), or [examples/report-only.md](examples/report-only.md) for a pass that changes nothing, before reporting, and check the draft against [examples/rejected.md](examples/rejected.md).

### Process

1. **Set the scope.** Parse `$ARGUMENTS`: a path (default the repository root), `--new` to lay the foundation for an app that has little or none, `--plane dev` or `--plane runtime` to limit the pass, and `--report` to stop after step 7 and report as step 10 says. Tell the user the scope and a time estimate, run `date` at the start of each step, and report a step that runs past twice its share. A pass that only reads needs neither.
   - Treat a review or an evidence-only request as read only. When running commands is unavailable or unauthorized, skip steps 4 and 5, search the source where step 6 says to run something, and give the acceptance checks as a plan.
   - Pass over several repositories one after another, because parallel passes distort each other's timings. A gap they share goes to the user's global instructions as one rule.

2. **Read the repository before judging it**: its targets, its instruction files, and every existing mechanism (a check entry, a result cache, a lock, device scripts, CI workflows, a release command). Name the ones that already hold a pillar, because a fix extends them and never builds a second one beside them.

3. **Scan it for leads:**

   ```bash
   d="${CLAUDE_SKILL_DIR}"; python3 -I "${d:-$HOME/.agents/skills/build-foundation}/scripts/audit.py" <path>
   ```

   It prints that path's context and the gaps a match can find, and for B1 the raw calls outside tests, starting with those that show no deadline or no atomic write nearby. Add `--sites` to list every one of them. When the path is not the folder this session runs in, use this context instead of the section above. A finding is a lead, never a verdict: read the code before acting on it.

4. **Measure the development plane**, when it is in scope.
   - Install missing dependencies first, and wait up to five minutes for the one minute load average to drop under the core count.
   - Time the per-change command and the full gate through the wrapper. Record the second run, because a first run after a pull often includes an install:

     ```bash
     d="${CLAUDE_SKILL_DIR}"; "${d:-$HOME/.agents/skills/build-foundation}/scripts/measure.sh" <label> <command>
     ```

     It prints the time, disk writes, entries left in `$TMPDIR`, load, and other busy processes, and flags a run as contaminated when the load passed the core count. Keep that label on the number wherever you report it.
   - Record whether agents run gates concurrently (`ps -axo pid,etime,command`), and which tests are skipped locally, because a skip behind an environment variable or a missing service hides a gate.
   - Record CI step timings (`gh run view <id> --json jobs`) and recent conclusions (`gh run list --limit 30 --json conclusion,workflowName`). A workflow whose every run fails in seconds is a finding of its own.
   - Record where session time goes when transcripts exist (`speed-up-workflow` when installed).

5. **Measure the runtime plane**, when it is in scope, by the kind of product.
   - **App.** Confirm in `ps` that the running binary is an installed app, not a build folder. Then sample each state (idle in the background, idle in front, its main task) for at least ten minutes:

     ```bash
     d="${CLAUDE_SKILL_DIR}"; python3 -I "${d:-$HOME/.agents/skills/build-foundation}/scripts/usage.py" <name, regex, or pid> [...] --minutes 10
     ```

     - Pass every process of the product in one call: a system-owned XPC service, VM, or GPU process by its pid, and anything that may relaunch by a name pattern.
     - Repeat a sample that exits with status 2, and never report it: a process exited midway, so its figures undercount.
     - When the counters read zero while the product's files grow, report the file growth too, because writes through memory-mapped files and buffered logs can miss the per-process counter.
     - When saved preferences turn off a background app's work, sample its default configuration through launch arguments, which leave those preferences alone.
     - Measure a product that hosts this session, or that another session drives, only in the states reachable without disturbing it, and mark the rest `partial`.
   - **Android app.** `usage.py` sees only this machine's processes, so use `adb shell dumpsys meminfo <package>`, `batterystats`, and `/proc/<pid>/io`.
   - **Expo app.** Measure a device build, not the dev client.
   - **Web app.** Measure network bytes per page view, storage size, and memory in the browser, and CPU per request on the server.
   - **Library.** Measure bytes per entry point, render and commit counts from its perf tests, and heap retained after idle in a consumer that runs an installed release build. Without such a consumer, use a bare page that imports the entry, or leave R1 `partial` with the bytes recorded.
   - **Hosted service.** Read CPU and memory per request and cold starts from the telemetry the product already sends. Mark R1 `partial` when that needs a sign-in you cannot make.
   - **Command line tool or git hook.** Measure latency per call and, for a global install, the time it adds to unrelated repositories.

6. **Exercise the pillars a timing cannot show**, when they are in scope.
   - **Shape (A1), in every scope.** Draw the processes, the owner of each kind of data, and the direction of dependencies from the code, and compare them with the record. List data with two writers and imports against the direction. Leave moving code between modules to `refactor-repo` when installed, or to the owner.
   - **Boundaries (B1), in every scope.** Run the lint of B1 with the app's own allowances off, or start from the audit's list of raw calls where there is no lint or nothing may run. Each hit is a place that decides alone. List them by kind (calls, processes, background work, stored files, deliveries), and trace the two of each kind with the most privilege or the most users to what happens when the other side hangs, restarts, or fails halfway.
   - **Failures no match finds, in every scope.** Answer each question from the code, because these lose or leak data and look correct line by line:

     | Question | Pillar |
     |---|---|
     | What does a second copy of each process touch before it notices the first? | A1 |
     | Which transaction or lock is open while something outside is called, or while a slow caller is read? | B1 |
     | What is marked as done before it succeeded, and so lost when it fails? | B1 |
     | What can change between the release's tree check and its stamp, and which deploy starts without the check? | D7 |
     | Which copies survive when a person deletes an item, and which can be written after the deletion? | R2 |
     | What does the next schema change do to the data of someone who updates, and what does the build before it do with that data after a rollback? | R4 |
     | Which files does the support export copy whole, what can they hold, and does the text beside it say so? | R5 |
   - **Local setup (D5).** Start from a clean checkout and an isolated profile, without a maintainer's credentials or production state.
     - With a required setting removed, setup stops before any live connection, with an error that names the setting and the setup entry but not its value.
     - Seed twice around a local edit, through the repository's own seed command: the edit survives and the record counts stay the same.
     - Reproduce one reported failure from synthetic inputs with the smallest existing test, and name the deployed behavior the local substitute cannot prove.
   - **CI (D6).** Trace one trusted and one untrusted event from the trigger to the runner and the required result.
     - Check the tools actually in the image and the pool's restrictions before adding setup or choosing a route. Keep routine checks off machines with release privileges, and require evidence before duplicating work on another architecture.
     - On a clean runner, exercise both an offline hit and a missing pinned version. Keep the project's pin fixed when the image's default is wrong.
     - On a new project, test the routing decisions locally and mark remote timings unknown until they are measured.
   - **Diagnostics (R5).** On every shipping platform, before judging and again after changes, run these checks against the [R5 contract](references/contract.md#r5-runtime-diagnostics-and-support-exports).
     - Trigger a harmless fault through the UI, such as opening a deliberately absent fixture, save the report through the support action, and reopen the saved file independently. The build, error code, and operation ID must match from the UI through the core to the saved event; a stale report fails.
     - Plant distinct fake private markers in a nested field and in error text. Either one at the first write, in a rotated file, or in the saved file fails, because only allowlisted fields may be stored, filtered before storage rather than at display or export.
     - Repeat offline, where saving succeeds; cancelled, which leaves no partial file; and with an unwritable destination, which shows an error and allows a retry. Users review and save locally before choosing whether to share, and nothing attempts a transmission before that choice. Do not offer automatic sharing, even as an option.
     - Flood the reporter past its byte and age limits. A burst leaves a bounded count and representative events instead of one write per retry. State what is evicted and how to observe it, and measure CPU, writes, and memory against the same workload without the burst.
     - Report the evidence per platform. Incomplete coverage stays `partial` even when the source matches or a reporter test passes.
   - **Translation catalogs (D1 and D6).** Only when the product has catalogs, follow [references/catalogs.md](references/catalogs.md). The local check entry and CI run the same offline check, also for a change that touches only a catalog, and a release cannot skip it. A gap in a shipped locale fails, and one in a locale still in progress is only reported. Plant each reported fault alone, and require its own diagnostic and then a pass once it is repaired.

7. **Judge every pillar** in [references/contract.md](references/contract.md), each with its evidence (a file and line, or a command and its number) and the mechanism that holds it or should.

   | Verdict | When |
   |---|---|
   | `holds` | The mechanism exists, and the pillar's check passed in this pass or in a run you can name, such as a green CI run of the current commit. |
   | `unverified` | The mechanism exists and its source shows no fault, but the check did not run. Name the command that settles it. |
   | `partial` | The mechanism exists, and an obligation failed or has nothing that holds it. Name that obligation. A reporter that leaks fields or exports stale events is `partial` for R5, and blocks safe sharing until it is fixed. |
   | `missing` | No mechanism exists. |
   | `n/a` | The pillar does not apply. Give the reason. |

   Rank the gaps by what they cost per week (time per run times runs, gigabytes written, users affected), because a modest step paid on every edit outweighs a rare slow one. A gap that can lose or leak a person's data comes before all of them. Without measurements, take the runs from `git log` and `gh run list`, and say that the order is an estimate.

8. **Fix the ranked gaps at their source**, with the recipes in [references/fixes.md](references/fixes.md).
   - Point at the mechanism from the instruction file by replacing the line it supersedes, within that file's own size cap. In a file already over its cap, add no net bytes, and report the overage.
   - Leave work that another session holds alone (dirty files, a running gate, a booted device) and report it. When that session holds the entry point, add a standalone script only if the repository has no entry for that pillar at all; otherwise report the change to make after that work lands.
   - In an app that exists, move the boundary that failed last first, and leave the rest listed with a reason.
   - With `--new`, settle A1 first: write down the processes, the owner of each kind of data, and the direction of dependencies, and ask only when a product requirement leaves two shapes open. It decides which boundaries and which examples the app needs.
   - Then lay B1. For each boundary that shape shows, the loops, watchers, and queues in the background included, name the shared type it goes through and what that type decides. For each language of the app, name the source of those types: the library as a dependency at its latest tag where it covers the language, and modules of the app's own elsewhere. Add those types and their lint, and the library's example as the first code of the app when the library can be fetched, so that no feature is written before the types it needs.
   - Then lay down the development pillars in this order: the instruction file's commands, the check entry, the result cache, the lock, local setup and fixtures, device scripts, CI, the release command. Write the contract's default runtime budgets into the instruction file until a measurement replaces them, and make the R2 to R5 choices the first time the product stores, logs, or reports anything.

9. **Prove every mechanism you changed** with its check in the contract, such as starting one gate twice at once and watching the second wait and end cached. Then repeat the measurements of steps 4 and 5: only a new measurement in the same state for the same length of time shows that a runtime budget is met.

10. **Stop at an uncommitted tree and report** in the user's language, in the shape of the example. After `--report` or a read only pass, use the shape of [examples/report-only.md](examples/report-only.md), which has one verdict column and no fixes. Name the planted failure that proved each fix, the decisions only the owner can make (a budget, a removed capability, remote hardware), and the commands that re-measure. Committing composes `commit-changes` when installed.

### Rules

- Never weaken, skip, or delete a gate or a test to meet a budget. Move a gate to where it belongs, and hand a slow test to `prune-tests` or the owner.
- Never erase, kill, or reset a device, a build, or a gate that another session is using. Check the running processes first.
- Leave every build output the pass found (a `dist`, a framework, a `.build`) in place, and rebuild any that a measurement replaced, because other repositories may link to it. To prove a cache, prefer `turbo run <task> --dry=json` over `turbo --force`, which rewrites the outputs of dependencies.
- Exercise diagnostics in an isolated synthetic profile with outbound delivery blocked before any fault is triggered. Never send a report, read real user records, or paste raw logs into findings.
- Migrate stored user data, whatever the fix; never drop it.
