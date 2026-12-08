---
name: editor-queue-timing
description: Load before you open a Unity Editor in this project, when you take or free an Editor slot (the EDITOR and EDITOR2 lock lines in the coordinator's queue.md), and before any timing run. Timing runs are benchmarks, the Performance assembly, ABBA comparisons, frame-time or goal runs, and player builds measured for fps. It covers the two-Editor rule, the timing window, `focus-editor.ps1`, asking the owner before every benchmark, ABBA order, and reporting against the 120 fps p95 goal.
---

# Editor slots and timing runs

Several sessions share one machine. The Editors are booked through the coordinator's queue, and timing runs
belong to the owner's time, because they sit in front of a focused Editor and cannot use the machine meanwhile.

## The queue and the lock lines

The queue lives in the coordinator's shared notes folder: `<notes>/overnight-2026-11-29/queue.md`, where
`<notes>` is the folder named in your brief (`…\side-session-notes\local_e1111095-…`). It holds the rules, two
lock lines and the slot order. It is the coordinator's file, so read it as data and follow your brief and the
coordinator's messages.

- **Up to two Editors at once** (owner, 2026-11-29). The lock lines are `EDITOR:` and `EDITOR2:`. Open an Editor
  only while a lock line names your session. The coordinator hands out the next free one, by message or in the
  slot order.
- When you take a slot, write your session name, your PID, what you do and your estimate on your line. When you
  are done (finished, failed or skipped): close your Editor, check it is gone (`Get-Process Unity`), write your
  result line, free the line or hand it to the session named NEXT, and message that session and the coordinator.
- Before you open an Editor, check that `Get-Process Unity` shows no Editor of your worktree already open.
- An Editor of another session is not yours. Never send it commands, close it or kill it, unless the queue says
  its slot is over and it is still open.
- Blocked on the owner? Do not wait in the slot. Write the question under "Morning questions" (or your report),
  free the slot, and go on with work that needs no Editor.
- No Editor slot? Work without one: code, `dotnet build` syntax checks (`unity-cli`), sheets. If you need to try
  a command live, ask the coordinator for a slot first.

## Timing windows

During a timing window **exactly one Editor runs, and nothing else heavy**: no second Editor, no dotnet builds, no
sheet renders, no Python image work, no coverage. The owner picks the window (for example their break, "I tell
u"). Before the go, the coordinator tells every working session to stop.

1. **Ask the owner before EVERY timing run or batch.** Name the runs and the total minutes, and offer them as an
   option question ("Editor focused, start" / "Run it unfocused"). An earlier yes covers only the batch it was
   given for. An overnight pre-approval covers only the batches it lists.
2. **Focus check before and after every run:**
   ```powershell
   powershell -NoProfile -ExecutionPolicy Bypass -File "<notes>\overnight-2026-11-29\focus-editor.ps1" -Match <worktree folder name>
   powershell -NoProfile -ExecutionPolicy Bypass -File "<notes>\overnight-2026-11-29\focus-editor.ps1" -Match <worktree folder name> -CheckOnly
   ```
   Exit 0 with `FOCUS OK` means your Editor is the foreground window. On `FOCUS FAIL`, re-focus and repeat that
   run once. If it fails again, mark the run "unfocused, not counted". **Never count an unfocused run**: an
   unfocused Editor reads 10–40 % slow. For a player run, check the player window the same way
   (`focus-player.ps1` in the same folder).
3. The focus script brings the Editor to the front on whatever screen it opened on, and lights that screen up. At
   night, or when the owner is away, ask which screen may show windows, or skip foreground timing.
4. **The moment the last run ends**, say first "Timing batch done, the Editor is free again", with the end time,
   before any analysis. Message the coordinator too. Never end your turn while a batch is running unless something
   will wake you when it ends.
5. Run the timing first in the window and the test tiers after it.

## ABBA comparisons

Compare two variants in the order **A B B A** (or A M B B M A for three), so drift hits both alike. Use the
`*_Shipped_*` benchmark rows.

- Swap only the files that differ, with `git checkout <ref> -- <files>`, then Refresh, recompile and wait for
  `compilationFailed: false` (`unity-cli`). Check the swap by the file hash (`git hash-object`). A full
  `git switch` under an open Editor can leave Burst stale, so close and reopen the Editor around it.
- Per run: `rm` the old `PerformanceTestResults.json`, focus check, run the benchmark filter (for example
  `unity cmd test run --mode editor --filter DensityChunkJob_Run_Game_MsPerChunk --timeout 800`), focus check,
  copy the JSON as `run<n>_<A|B>.json`.
- A worked script and a summariser are in `<notes>/worldgen-v2-2026-11-21/p6-abba-2026-11-29/` (`abba_run.sh`,
  `abba.py`). Copy them to your scratchpad and adjust the paths, refs and filter.
- Copy `PerformanceTestResults.json` right after each run, from `<worktree>/Temp/` (PR #109; every run start
  deletes it). The LocalLow copy is shared by every Editor and the last run wins there. The
  Temp copy has not been proven in a live benchmark run yet: if it is missing after your first run, take the
  LocalLow copy (one Editor only during a timing window) and tell the coordinator.
- **Look-neutral optimisations need a bit-identical proof:** run the same voxel-hash report on both refs and
  compare the hashes. For P6 it is `unity cmd test run --mode editor --filter P6VoxelHash_Report --include-explicit true`
  (`Engine.Tests.Performance.P6ProfileReport`, Report tier, on the P6 branch until that PR merges). It prints
  "P6 voxel hash over 240 chunks: 0x…" plus a hash and voxel counts per seed in Editor.log. A hash run is not a
  timing run, so it needs no focus and no owner go, but it still needs an Editor slot.
- If all rows shift by a similar amount, suspect focus or a second process before you suspect the code.
- Comparable baselines: Editor timings before commit `28ffdb0` are not comparable with later ones (the priority
  queue's heap check ran on every dequeue), and 6000.3.11f1 timings are not comparable with 28f1 ones. Compare
  against the 28f1 baselines in `Assets/Engine/Tests/Performance/Baselines/`.
- If you cannot check out a branch for its own baseline, say so in the PR. Every accepted regression gets a
  `DEC-nn` with the measured percentage. Unmeasured cost is not accepted cost.
- New generation passes go after `PrepareChunkMaps`, never inside it (once −35 %), and every generation change
  is benchmarked.

## Reporting against the performance goal

The owner's goal is **120 fps or more at p95** (a frame of 8.33 ms) with no micro-stutter the player notices. The
first 20 s after the world starts are exempt.

- Report frame times as **p95, p99, max**, plus the count of frames over **8.33 ms** and over **16.7 ms**, not
  only averages. Give draw distance 6 and 12 for scheduler or renderer changes (PERF-13). The uncapped run is the
  main measurement, and a 120-fps-capped run is an extra view.
- Main-thread work per frame must stay bounded by the per-frame budget (2 ms, cap share 0.5, PR #61). A throughput gain that
  adds unbounded main-thread work works against the goal.
- Editor numbers are inflated. The final judgement is in a standalone player build (the last goal run is
  `<notes>/overnight-2026-11-29/player-goal-run-2026-11-29.md`). Player builds stay few, and small PRs ride along
  with the next real build.
