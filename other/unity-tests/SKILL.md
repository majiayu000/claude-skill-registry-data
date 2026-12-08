---
name: unity-tests
description: Load before you run, wait for or judge Unity tests in this project. That covers EditMode and PlayMode runs through `unity cmd test run`, picking the right test tier for a PR, reading TestResults.xml and Editor.log, known noise such as "Found N leak(s)" and Burst-off failures, and coverage runs in batch mode. Also load it when a test run hangs the pipeline, reports 0 tests or reports the previous run.
---

# Running the tests

You need an open Editor on your worktree and an Editor slot (`editor-queue-timing`). Read `unity-cli` first for
the forbidden commands and the restart recipe. Timing runs (benchmarks, the `Performance` assembly, frame-time
recordings) are not tests in this sense: they follow `editor-queue-timing` and need the owner's go every time.

## Order of work

edit → recompile → plain EditMode → PlayMode → the full tier's Slow and Gate runs → play-test and screenshots.

Hangs and crashes then hit as late as possible. Run PlayMode tests in an Editor that has not just held a manual
Play session. A Play-mode capture session right before a PlayMode test run was the crash trigger on 2026-11-14,
before the `Allocator.Persistent` fix.

## Which tests for which PR

| The PR changes | Run before "ready for owner review" |
|---|---|
| Only the spec, docs or skills (`Docs/GameSpec.html`, other `Docs/` files, `.claude/skills/`) | **no Unity run** and no Editor slot. Owner rule, 2026-11-29 |
| Only assets: new or redrawn voxels, tile textures, `make_tiles.py`, review tools | the **Smoke tier** (`[Category("Smoke")]`, 9 voxel fixtures, about 1 min). Owner rule, 2026-11-29 |
| C# code, shaders, materials, settings assets (`WorldGenSettings`, biomes, renderer), or a voxel wired into generation or flora | the **PR tier** (plain EditMode + PlayMode); the **Full tier** before a release, overnight or a big merge, or when the owner asks |
| Generation or meshing cost | the normal tiers, plus a timing run after the owner's go (`editor-queue-timing`) |

When in doubt, run the normal tiers, and say in the PR which set you ran.

## Tiers

`unity cmd …` and `unity command …` are the same: `cmd` is the CLI's alias (`unity --help` lists
`command|cmd`). The tiers since the test-tiers PR (2026-11-29) are in `Assets/Engine/Tests/EditMode/TestTiers.cs`
and `Assets/Engine/Tests/PlayMode/PlayModeTestTiers.cs`; the commands are also in
`Assets/Engine/Docs/SystemOverview.md`.

| Tier | When | Command(s) (run from your worktree) | Size, time |
|---|---|---|---|
| No run | spec, docs or skills only | – | – |
| Smoke | assets only (voxels, tiles, textures, `make_tiles.py`) | `unity cmd test run --mode editor --filter Smoke --filter-type category --timeout 600` | 139 tests, 20 s |
| PR | every code or shader PR | 1. `unity cmd test run --mode editor --filter Engine.Tests.EditMode --async-tests true --timeout 1800`, poll<br>2. `unity cmd test run --mode playmode --async-tests true --timeout 3000`, poll | 794 + 70 tests, 3.5 + 1.5 min; about 9 min with the Editor start (3 min) |
| Full | before a release, overnight, a big merge, or on the owner's ask | the PR tier, then<br>3. `unity cmd test run --mode editor --filter Slow --filter-type category --include-explicit true --async-tests true --timeout 1800`, poll<br>4. `unity cmd test run --mode playmode --filter Gate --filter-type category --include-explicit true --async-tests true --timeout 3000`, poll<br>5. Performance smoke: `unity cmd test run --mode editor --filter Engine.Tests.Performance --async-tests true --timeout 1800`, poll (timing numbers only in a timing window) | PR tier + 27 Slow (1.5 min) + 10 Gate (5 min) + 143 Performance (4 min); about 19 min with the Editor start |
| Report | on request | `… --filter-type category --filter Report --include-explicit true` (EditMode and PlayMode both have the category), or a fixture name | – |

Sizes and times measured on 2026-11-29 with a second Editor running; one Editor alone is a bit faster.

Without `--filter Engine.Tests.EditMode`, an editor run also runs the Performance benchmarks, which takes longer
and gives no usable timing. Do not use `--include-explicit true` with the assembly name filter: it re-runs every
plain test along with the explicit ones (881 s on 2026-11-29); run the Slow category instead.

Categories: `Smoke` (voxel and asset fixtures, plain, so they also run in the PR tier), `Slow` (EditMode, 5 s or
more per method, explicit), `Gate` (PlayMode timing gates: PipelineThroughput, SchedulerBatchSize, GpuCulling
on/off, the shipped-draw-distance flight; explicit) and `Report` (prints values for tuning, explicit, on request).
The Editor's runner cannot exclude a category, so the slower tiers are both `[Explicit]` and categorised. The v1
generator's tests were deleted with the test-tiers PR, except `V1BurstEntryPointTests` (a Burst error in a v1
entry point turns Burst off for every job); delete it with the v1 code at V7.

Filter rules: `--filter` is a case-insensitive partial match on the test name. It does not take `a|b`, so run two
commands. The name filter `Engine.Tests.EditMode` leaves out the benchmarks. The assembly filter type has looked
ignored. Flora tests run with caves off (DEC-72).

## Running and waiting

- **Start the watchdog with every run** (`unity-cli`, "Fail fast"): `watch-editor.ps1` in the background, so a
  dead, stalled or crashed Editor shows up within 2–3 minutes, and its DONE line tells you an async run ended.
- **Never run a long suite as a blocking foreground call.** Start the command in a background shell
  (`run_in_background`) and wait for its notification. Do not poll by sending other commands to the Editor
  meanwhile: any unknown command logs an error, and that fails the running test.
- **EditMode** (`--mode editor`) is synchronous. The command returns when the run ends and prints
  `N/M passed, … in Ns`. Editor.log shows `[TestResultCollector] Run finished: N total` too, but only the
  Editor opened last writes `Editor.log`, so with two Editors a wait loop on the log can miss your run's end.
  "Run started: 966" is the whole tree, not the filtered count. A wait loop on "Run finished" must count only
  lines after your run's "Run started" line, or it exits at once on an old run's line.
- A synchronous explicit run with `--timeout 900` hung again on #103 (the CLI printed nothing at 900 s while the
  Editor kept running). Run explicit and other long runs async.
- **PlayMode** must be async: `--mode playmode --async-tests true`. A synchronous PlayMode run is refused or
  reports 0/0 ("cannot run synchronously over HTTP"). `--detach` ran 0 PlayMode tests with 0.8.0. The log says
  "Run started: 104" but 80 finish, because the explicit ones are left out (80/80 in 316 s on #103). Then poll:
  ```bash
  sleep 15
  while unity cmd test status --detail summary 2>&1 | grep -q running; do sleep 15; done
  ```
  `test status` keeps showing the **previous** run until the new one has started. Trust it only after you have
  seen "running". The state is in your worktree's `Temp/pipeline_test_status.json`; the final results are in
  `Temp/TestResults.xml` next to it (see "Reading the results").
- **Run every long EditMode run async** (`--async-tests true`, then poll like PlayMode). A *synchronous* run over
  about 300 s makes the pipeline cancel its own wait ("Test execution timed out, cancelling…", later "Ignoring
  RunFinished from cancelled run"). The run itself finishes, but afterwards every main-thread command times out
  until a restart, and a larger `--timeout` did not reliably prevent it. On 2026-11-29 an async explicit run of
  1207 s did not hang: `test status` answered and `unity close` closed cleanly. If a sync run hung anyway, restart
  (`unity-cli`).
- `--include-explicit true` and `--async-tests true` are the 1.0.0 spellings. 0.8.0 used `--include_explicit` and
  `--async_tests` with `run_tests`, and those names are gone.

## Reading the results

Do not trust a log line alone, or "Ignoring RunFinished from cancelled run", which also appears for runs that
completed. Where the results land decides what is safe:

| Source | Where | Per worktree? |
|---|---|---|
| `test status` (async runs) | `<worktree>/Temp/pipeline_test_status.json`, read by `unity cmd test status` | **yes**: each Editor has its own |
| `test run` output (sync EditMode runs) | the command's own stdout: one record per test, then `editor: N/M passed, F failed, S skipped …` | **yes**: it is your call's output |
| `TestResults.xml` | `<worktree>/Temp/TestResults.xml`, written at every run's end by `WorktreeTestResults` (EditMode test assembly, PR #109) | **yes**: each Editor writes its own project's `Temp` |
| `PerformanceTestResults.json` | `<worktree>/Temp/PerformanceTestResults.json`, only when the run has performance samples | **yes** |
| shared copies of both | `%USERPROFILE%\AppData\LocalLow\anilas5235\Infinitile\` (`Application.persistentDataPath`, written by the Performance Testing package) | **no**: one folder for every Editor, the last run wins. Do not read it |

Both `Temp` files are deleted when a run starts, so a file that is there belongs to the last run that finished in
your worktree, and no file means no run has finished yet. The perf JSON write has not been proven in a live
benchmark run yet: check that `Temp/PerformanceTestResults.json` exists after your first one, and say so in the PR
if it does not.

- **Live counts while a run goes:** `test status` (async runs). It stays the source for "is it still running"
  and for counts before the run ends. When the run has ended, save the failures:
  ```bash
  unity cmd test status --detail failures > "<scratchpad>/playmode-failures.txt" 2>&1
  ```
  `--detail summary` gives the counts only, `failures` the failed tests with messages, and `full` every test.
  A long EditMode run can go async the same way (`--mode editor --async-tests true`).
- **Sync EditMode runs:** redirect the command's output to a file in your scratchpad
  (`unity cmd test run … > "<scratchpad>/editmode.txt" 2>&1`) and read the summary line and the failed records
  from it.
- **Final counts and failures:** `<worktree>/Temp/TestResults.xml`. Copy it before your next run deletes it, and
  check `total` against your filter:
  ```bash
  R="<worktree>/Temp/TestResults.xml"
  cp "$R" "<scratchpad>/editmode.xml"
  PYTHONIOENCODING=utf-8 python -c "
  import re; t=open(r'<scratchpad>/editmode.xml',encoding='utf-8').read()
  m=re.search(r'<test-run [^>]*',t).group(0)
  print(' '.join(re.findall(r'(?:total|passed|failed|skipped|start-time|duration)=\"[^\"]*\"',m)))
  for f in re.finditer(r'<test-case [^>]*fullname=\"([^\"]*)\"[^>]*result=\"Failed\".*?<message><!\[CDATA\[(.*?)\]\]>',t,re.S): print('FAIL',f.group(1),'|',f.group(2)[:300])"
  ```
- Report counts as total / passed / failed / skipped, with the duration and the head commit, in the PR body.
- After the run, grep Editor.log for `Burst error`, `error CS` and `Crash!!!`. Pipe every look at the log through
  `grep -viE 'token|bearer|authorization'`: even a plain `tail` prints `[Licensing::…] access token` lines.
- Undo the churn a run leaves in your worktree before you commit:
  `git checkout -- ProjectSettings/ Assets/Engine/Shaders/Urp/Mats/`. See `pr-workflow` for the full list.

## Known noise (not a failure of your change)

| What you see | Why | What to do |
|---|---|---|
| `Found N leak(s) from callstack` after PlayMode | `LeakDetectionSetup` switches tracking off before the world frees its memory, so everything still alive is reported | Ignore it. To check for a real leak, comment out the restore line in `Assets/Engine/Tests/PlayMode/LeakDetectionSetup.cs` (do not commit), run the fixture, force a reload and expect 0 reports |
| Leak reports printed at "Begin MonoManager ReloadAssembly" | They belong to the previous domain | Ignore them |
| `Move called on inactive controller` | A teleport or capture script disabled the CharacterController | Ignore it in captures. A test that logs it fails |
| `PipelineThroughputTests` frame count over its limit (887 > 860, 889 > 860) or flight mesh share under 0.5 (0.42) | A second Editor or heavy CPU work ran at the same time | Re-run alone before you call it a regression |
| One test fails with "Unhandled log message" | Another command or session logged an Editor error during it | Re-run it, and stop sending commands during runs |
| Dozens of unrelated failures, garbage indices, IndexOutOfRange in jobs | Stale Burst after a struct change | `unity-cli`, Burst traps |
| `NoiseGraphCodeTests.ShippedCode_IsUpToDate`, `TestCode_IsUpToDate`, `NoiseGraphBenchmark.GeneratedCode_IsUpToDate` fail with "… is out of date" | The Library-copy CRLF trick (`unity-cli`) added a line to the generated files | Strip the extra line from `ShippedNoiseGraphCode.cs`, `NoiseGraphTestCode.cs` and `NoiseGraphBenchmarkCode.cs` before the run |
| Every world test fails, ScriptableObjects null | A copied Library with stale MonoScripts | `unity-cli`, Library copy |

Expected failures with **Burst off** (coverage, the Burst-off check): 14 noise-graph tests (Mono float bits move
`GraphCodeHash`, so the shipped generated code no longer matches), `DataImporterTests.ShippedWorldGenSettings_*`
over their 180 s timeout (10–14 min each), and the PlayMode timing gates. A failure is Burst-only when it fails
with Burst on and passes with Burst off. That points to stale Burst or a Burst-only bug, not to the logic.

## Ad-hoc checks

Anything that loops over the world goes into an EditMode test that prints with `TestContext.WriteLine`. Run it
with a name filter. `unity cmd eval` has a 5 s main-thread limit, and file evals are forbidden (`unity-cli`). Mark
a test like that `[Explicit]` plus `[Category(TestTiers.Report)]` if it stays in the repo.

To find an allocation behind `AllocationTests.EngineStep_DoesNotAllocateDuringFlight`, use the profiler
`Recorder.Get("GC.Alloc")`: `FilterToCurrentThread()`, `enabled = true`, run the call, `enabled = false`,
`CollectFromAllThreads()`, then read `sampleBlockCount`. `GC.GetAllocatedBytesForCurrentThread()` always reads 0
under this Editor's Mono. Build log strings only after the probe ends.

For memory peaks, a background PowerShell loop over `Get-Process Unity` can write `PrivateMemorySize64` per second
to a CSV during a run. Line the peak up with the test start times in TestResults.xml. Private bytes is the number
to watch.

## Coverage (batch mode, owner pick (b) of 2026-11-29)

A coverage run needs a worktree **with no Editor open on it** and takes hours, so book it as an Editor slot. Use
command-line flags only, never Editor prefs and never eval files:

```
"C:\Program Files\Unity\Hub\Editor\6000.3.28f1\Editor\Unity.exe" -batchmode -projectPath "<wt>" -runTests
  -testPlatform EditMode|PlayMode -testResults "<out>.xml" -logFile "<out>.log"
  -debugCodeOptimization --burst-disable-compilation -enableCodeCoverage -coverageResultsPath "<wt>\CodeCoverage"
  -coverageOptions "generateHtmlReport;generateAdditionalMetrics;dontClear;assemblyFilters:+Assembly-CSharp,+Engine.Editor,+Engine.Runtime"
  -testFilter "<regex>"
```

- A `-testFilter` regex that starts with `!` leaves those tests out. Leave out the heavy generation and timing
  fixtures (24 on 2026-11-29). The list is in the coordinator notes `overnight-2026-11-29/coverage-2026-11-29.md`.
- Coverage is written only when a run ends, so a killed run loses its data. Split the work into several capped
  runs. With `dontClear` they add up, and each run rebuilds `Report/Summary.md`. The script is
  `overnight-2026-11-29/night-runner/cov-run.ps1` (`-Name -Platform -Filter -CapMinutes`).
- The last result is 68.0 % of lines (Engine.Runtime 78.8 %, Assembly-CSharp 70.5 %, Engine.Editor 12.4 %),
  1 h 44 min. A full Burst-off EditMode run is no longer practical (fixture 11 of 76 after 2 h 46 min).
- Headless `unity test --mode PlayMode` in batch mode crashed twice in `DomainUnloadAutoFree` (2026-10-25, before
  the fix). Coverage PlayMode passes ran without that on 2026-11-29.
