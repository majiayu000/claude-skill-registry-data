---
name: fast-resources
description: Measure or reduce memory, CPU, GPU and I/O use with Fast Anything. Use for resource limits, retained memory growth, local service measurements, build size comparisons or delivery costs.
---

# Measure resource use

## Choose the measurement

Start with `fast_inspect` to locate the workload, scenario or project plan. Read only the reference relevant to the request.

- **Growing memory across repeated calls or requests** — read [references/leaks.md](references/leaks.md). A peak measurement alone cannot establish retention.
- **Built files, size limits, compression or delivery cost** — read [references/size.md](references/size.md). Existing artifact inspection runs no project code.
- **Local HTTP response checks, latency and throughput** — use `fast_resources` with `{"action":"service","scenario":"fast-service.json"}`. For resource counters on a service, use the same `scenario` with the default measurement action.
- **Elapsed time or process counters** — use the baseline and comparison guidance below.

Run only trusted commands. Workloads in a copy can still reach external systems. Use disposable fixtures for writes. For a project check plan, preview `fast_check` with `{"dryRun":true}`. Review commands and referenced files and pin the reviewed plan using its `planHash` for a trusted run.

## Establish a baseline

Pass one of `argv`, `workload`, `script` or `scenario` to `fast_resources`. For example, `{"argv":["node","report.mjs"],"runs":5,"compact":true}` corresponds to `fast-anything resources --runs 5 -- node report.mjs`. Inspect `resources.outputChecked`, `resources.metrics` and `resources.scope` before comparing runs.

- On Windows, `memory` is the peak committed memory for the job and governs memory goals and caps. The separate `resident` diagnostic measures peak RAM for the direct process, excluding children. I/O counts transfers.
- On Unix, peak RSS covers the largest individual process. Linux I/O counts storage blocks.
- Launch the GPU executable directly. Short samples and child processes can leave readings incomplete. `resources.directGpu` excludes child processes and cannot satisfy missing whole-workload readings. Process counters cannot establish system-wide power savings.

Set `maxTime`, `maxCpu` and `maxGpu` in `ms` or `s`. Set `maxMemory`, `maxVram`, `maxRead` and `maxWrite` in bytes or explicit units such as `MB` or `MiB`. For example, `{"maxTime":"900ms","maxMemory":"512MiB"}` maps to `--max-time 900ms --max-memory 512MiB`. These checks occur after execution and cannot prevent overspending.

Read `resources.limits` or the candidate's `result.timing.limits`. Inspect `observedMax`, `above` and `runs` for each requested metric. Every measured run must pass. Report `exceeded` and `inconclusive` explicitly. For measurement alone, report the readings, scope and limitations and stop there.

## Compare changes

For a Git comparison, use `fast_guard`. For example, `{"goal":"cpu","growth":0.05,"slowdown":0.03}` allows 5% CPU growth and 3% more elapsed time independently. With a known good `base`, set `action:"investigate"` to follow a demonstrated regression through first-parent history.

For an improvement request, use `fast_plan` on a saved scan to preview strategies. For peak memory try `{"goal":"memory","mode":"native"}`. Run `fast_optimize` on the same workload with the reviewed caps and objective. Choose `memory` for peak memory, `cpu` for CPU time, `gpu` for sampled engine time or `vram` for sampled dedicated graphics memory. The default elapsed increase allowance is 5%. An explicit 2% allowance uses `slowdown:0.02` or CLI `--max-slowdown 2`. Keep any stricter user limit.

Check `objective`, `winner`, `result.status`, `result.reason`, `result.timing.resources` and behavior checks. Compact attempt lists expose `status`, `reason` and `timing` directly. A false `timing.recheck.agrees` warrants fresh evidence. Treat missing counters as unknown. Report before and after in the same units, elapsed time and which checks ran. Label other measured changes as descriptive. Review `fast_status` with `action:"diff"`. A verified saving alone does not authorize applying a patch.
