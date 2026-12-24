---
name: gamedev-craft-frame-pacing
description: "Build adaptive quality, dynamic resolution or shader warm-up, or investigate game stutter, first-use hitches, frame-time spikes and refresh-rate pacing using comparable captures."
---

# Find the frame that missed its deadline

**New renderer.** Define the supported devices, display modes and target cadence. Budget a representative traversal, first use of an expensive action and a busy encounter. Keep simulation timing independent of graphics quality.

**Existing game.** Reproduce one symptom in a representative build. Record hardware, power state, refresh mode, quality, resolution, build, route and cache conditions. Separate startup, active play and background time. Keep real in-play stalls in the sample.

## Build it

The starting points below come from released games. Treat each number as a default to tune against your own measurements, not a target.

- **Loop.** Fixed step with an accumulator, a clamped frame time and drawing interpolated between the last two states. If installed, gamedev-craft-movement covers the order of work inside a step.
- **First quality call.** Skip about the first second, then take the median frame time over the next three seconds. Above 21 ms drop one tier, and above 34 ms drop two. The 21 ms line stays clear of a 100 Hz display at half rate, which presents at 20 ms, but a 90 Hz display at half rate presents at about 22 ms, so derive the line from the detected refresh rather than fixing it. Within an area only step down. Try one tier up on entering a new area, at most twice.
- **Dynamic resolution.** Move in steps of 0.125. Lower it when more than 10% of frames in a one-second window are late or about eight are late in a row. Raise it after several clean windows, settle for about 600 ms after any change and cap below a scale that failed twice. Estimate refresh from the median frame gap, snap it to common rates and ignore gaps over about 250 ms.
- **Fast displays.** Above about 90 Hz, try half rate before cutting pixels. Retry full rate after a growing number of clean windows, so one loading hitch cannot pin the game at half rate.
- **Warm-up and caps.** Compile every pass behind the title, then draw the scene to a scratch target a few meshes per frame, and price that time. Write draw-call and triangle budgets per asset class and log them before and after each asset change. Drop ambient effects before gameplay effects. A slow-machine toggle that burns a fixed time per frame exercises the controller. Measure with no other GPU work running, such as renders, generation or another game, since it skews frame times.

When asked to implement, make the smallest change that works and add these deterministic cases as automated tests if the project has a test runner: the quality controller fed recorded frame sequences, including one isolated hitch, and a repeated first use of an expensive effect. Then run the checks in the last section and return the change with its evidence.

## Measure before changing quality

1. Convert target frequency to milliseconds per frame using 1000 divided by target Hz. Inspect presented intervals if available. CPU submission time may hide a queued GPU stall.
2. Compare median, p95, p99, worst interval, missed budget count and longest run of misses over comparable samples. State sample size and percentile convention. Inspect the trace even when p99 looks fine. One spike in 100 can escape nearest-rank p99.
3. Mark each outlier against simulation work, allocations, synchronous reads, uploads, shader compilation, GPU effects and presentation waits. For a first-use hitch, compare the same action twice and repeat on a cold launch.
4. Test one suspected cause at a time. Lower resolution as a diagnostic for pixel cost. Warm only proven expensive variants and measure the cost moved into startup, memory or another interaction.

## Pace and recover

For fixed refresh, compare supported evenly paced targets. For variable refresh, check actual presentation on device. If adaptive quality is appropriate, use sustained load to step down, a separate recovery margin and cooldown to climb back. Keep UI, gameplay cues and manual preferences stable. Avoid reacting to isolated stalls.

Return before and after distributions plus a timeline around the worst event. Repeat the dense-to-light transition to catch oscillation. Flag absent profiler data and untested hardware.
