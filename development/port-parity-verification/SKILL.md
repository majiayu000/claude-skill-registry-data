---
name: port-parity-verification
description: Verify that a native software or game port matches the original platform build one-to-one using an emulator as a ground-truth oracle. Use when the user asks to validate a port (such as Xbox 360, PlayStation, or other console ports to Windows/Linux), check ported functions against the original machine code, audit converted game content, detect graphical glitches or gameplay drift, set up automated lockstep testing between an emulator and a native binary, compare framebuffers, audio or RenderDoc captures, or verify deterministic parity.
---
# Port Parity Verification

Verify a native port against the original binary running in an emulator, from single functions up to a full
playthrough, so that gameplay drift and graphical regressions are caught where they start.

**Write the harness and its tools in C.** Avoid Python. The emulator's own scripting (such as Lua) is fine where it is
the only way to hook the emulator.

References, read when you reach that step:
- [references/function-check.md](references/function-check.md): run a ported function and the original machine code on
  the same inputs.
- [references/frame-and-audio.md](references/frame-and-audio.md): reference emulator settings, image and audio metrics,
  frame replay, and hardware rendering quirks.

## When to Use

- Validating that a native PC port (such as an Xbox 360, PlayStation, or legacy console port) behaves identically to the original binary running in a reference emulator (such as Xenia, RPCS3, PCSX2, or Dolphin).
- Proving that matched source still behaves the same after the switch to a modern 64-bit compiler.
- Hunting down subtle graphical glitches (missing effects, broken shaders, UV offsets, gamma mismatches, depth fighting) between the original hardware pipeline and the native rendering backend.
- Detecting gameplay, physics, AI, or collision malfunctions caused by floating-point drift, endianness bugs, struct layout discrepancies, or badly converted content.
- Building an automated regression harness that replays inputs across both the emulator and the native executable without manual playtesting.

## The order of checks

Work down this list. A failure low in the list is often caused by something higher up, and is cheaper to find there.

| check | where | catches | cannot see |
|---|---|---|---|
| **Build settings** match retail | `native-platform-porting`, step 1 | debug branches, wrong platform defines | everything else |
| **Converted content** matches what the original loads | step 2 | empty references, zeroed matrices, lost fields | code faults |
| **Each function** matches the original machine code | step 3 | compiler changes, width and byte-order faults | faults between functions |
| **Each replaced subsystem** matches the version it replaced | step 4 | rewrite errors | faults both versions share |
| **The whole game** stays in lockstep with the emulator | steps 5 to 7 | ordering, timing, state, picture and sound faults | routes nobody recorded |
| **An uninterrupted playthrough** | step 9 | story state, softlocks, long-run faults | small differences |

No level replaces another. Reading code and running it also find different bugs, so do both.

## Steps

### 1. Decide What Counts as a Verdict

- **The shipped build is the authority,** quirks included. Before reporting a difference as a bug in the port, or
  "fixing" something odd, look at what retail does in the same place.
- Record the reference with every result: game hash, emulator and version, its settings, the input route, the port's
  commit. Run the emulator at the original resolution with every enhancement off.
- **The port's own earlier output is never the reference.** It can show that something changed, not that it is right.
- **Keep a list of accepted differences.** Each entry names the field or region, the reason, the evidence, and who
  accepted it. Anything not on the list fails.
- **Prove that each check can fail.** Before trusting a pass, plant a known fault (one wrong byte, a swapped texture, a
  muted sound) and confirm that the check reports it, in the right place. Then compare a build with itself and expect
  agreement.
- **A check that tested nothing fails.** Zero files, zero frames or zero functions is an error. So is a skipped input.
- Give every tool the same exit codes: `0` everything matched, `1` a difference was found, `2` the check could not run
  or covered nothing. Never report `2` as a pass.
- **Test with the tools switched off as well.** Screenshots make the CPU wait for the GPU, traces change timing, and
  both can hide the fault you are looking for. Repeat important runs with no capture attached.
- Verification: a list of the planted faults and the check that caught each one.

### 2. Audit the Converted Content

Converted files that load without errors can still be wrong. Check them before debugging code.

- **Compare loaded objects, not just files.** Load a level in both, walk its objects, and compare each field with the
  original's memory. A matched source gives the layouts for both sides.
- **Flag suspicious values** in every converted file: references that became empty, matrices that are all zero or
  identity, objects at the origin, counts of zero, text that is missing.
- **List what the original reads and the port does not.** Collect every struct field the matched source reads (libclang
  has a C API for this), and do the same for the port. A field that only the original reads is a feature that vanished
  silently.
- **List values the port meets and ignores:** unknown enum values, flags, modes and chunk types. Report them at load
  time. One unsupported mode can disable a feature in every level without any error.
- Compare totals per level: objects, triggers, scripts, textures, sounds.
- Verification: a report per level with every field either matching or on the accepted list, and an empty list of fields
  only the original reads.

### 3. Check Functions Against the Original Code

A byte match is proof under the original compiler only. Follow
[references/function-check.md](references/function-check.md): run the original machine code in a CPU emulator and the
ported C on the same inputs, then compare the result, the memory written, and the calls made.

- Start with functions that compute without touching hardware: maths, collision, random numbers, animation, parsing.
- Check the C as the port builds it, with the port's compiler flags.
- Verification: each checked function has a pass, its coverage, and the planted faults it caught. Functions that can't be checked this way are listed, with the reason.

### 4. Compare Replaced Subsystems

- Where the old code can run on the host, use `check` mode (`native-platform-porting`, step 6): both versions run on a
  copy of the same inputs, and the harness compares their outputs during real play.
- Compare at each stage of a long chain, not only at the end. The first wrong stage is the one to fix.
- Record inputs from play as test fixtures, so that a subsystem can be tested again without the game.
- Agreement with the old version is weaker than agreement with the original. Confirm the old version in step 3 first.
- State the tolerance and explain it by its cause, such as a rounding step or an estimate instruction. A difference with
  no known cause stays open, even inside the tolerance.
- Verification: differences per output over a stated number of frames and scenes, including the worst one and where it was.

### 5. Establish Deterministic Lockstep Execution

To compare an emulator run against a native build automatically, force both environments to execute deterministically from an identical initial state.

- Lock every source of variation in the native port. A fixed time step is not enough:

  | source | in a test run |
  |---|---|
  | random numbers | fixed seed, read from the original's state |
  | clocks and dates, including save-file times | derived from the tick count |
  | simulation step | the original's exact length |
  | asynchronous loading | finishes on a fixed tick, or blocks |
  | audio and movie completion | comes from game time, not from the mixer |
  | GPU results read by the CPU | waits for the same frame every time, or a fixed value on both sides |
  | thread order | fixed, or proven not to matter |
  | graphics settings | proven not to change game state |

- Build a frame-indexed input replay harness. Record or synthesize controller input traces as a sequence of per-tick button bitmasks and analog stick values, and feed the exact same input stream into both the emulator (via input replay, TAS hooks, or debugger scripts) and the native port's input abstraction layer.
- **Line the two runs up on game events, not on frame numbers.** Frame 500 rarely means the same moment on both sides,
  because loading takes different times. Use the game's own tick counter, a vertical blank count, or a call to a known
  function, and line up again after every load.
- Start with an attract demo if the game has one. It plays a long stretch without input.
- **Use saved states for speed, and don't rely on them.** Jumping into a scene skips the story state that a real player
  arrives with, and can hide faults such as softlocks. Take saves from real play, and see step 9.
- Verification: Run the same 1,000-tick input trace twice on the native build and confirm that the state hash of every tick is identical across both runs before comparing against the emulator. Then repeat it with the machine under load, with loading artificially delayed, at another graphics setting, and with the host clock moved. The hashes must not change.

### 6. Compare Gameplay and Memory State

Visual diffs cannot easily explain why a character moved differently or why a trigger failed. Instrument both builds to emit structured telemetry so gameplay malfunctions are caught at the tick they originate.

- Define a State Digest for each tick: the tick index, random number state, camera transform, player/entity positions and velocities, animation IDs, and active state-machine flags.
- **Generate the digest from the matched source.** Its symbol map gives each variable's address in the original, and its
  struct layouts give the fields. One description then drives both the emulator's reader and the port's logger.
- Extract the State Digest from the native binary via a diagnostic logger, and from the emulator via its debugger interface (such as GDB stub, memory watchpoints, or emulator scripting hooks).
- Normalize endianness and data representation before comparing. For example, Xbox 360 (PowerPC) stores multi-byte integers and floats in big-endian format, whereas x86_64 Windows uses little-endian format. Byte-swap emulator memory reads before deserializing them into comparison structs. Compare pointers by what they point to, or as empty or not empty.
- Write a diff tool in C that compares the two State Digest streams tick by tick. Integers, IDs and flags must match exactly. Report floats that are close (for example within `1e-4` relative) in a list of their own: a run that has any is not a zero-difference run, because small drift grows.
- **Name the writer.** After finding the first wrong variable, run again to that tick with a write watch on it, in the
  port and in the emulator. The two functions that wrote it are where to look.
- Record a ring buffer of recent events (state changes, script calls, loads) all the time, in every test build. After a
  failure, ask what came before it, instead of running again with tracing turned on and hoping it repeats.
- Verification: Execute the state diff runner across a recorded input trace that has a planted fault, and confirm that it outputs the exact first tick of divergence, the diverging struct field, the size of the difference, and the function that wrote it.

### 7. Compare Frames and Audio

Follow [references/frame-and-audio.md](references/frame-and-audio.md). Only compare pictures from ticks where the State Digest already matches.

- Compare a layered set of image metrics, so that harmless rounding is kept apart from real faults.
- Compare the audio as well: length, level, balance, spectrum, and gaps.
- Record and replay the renderer's calls for a frame, and search for the first draw that changes a wrong pixel.
- Verification: Run the comparison on a set of captured frames that includes planted faults, and verify that it exits with `1` and names the location for every one of them.

### 8. Classify, Bisect and Sweep

Turn verification into a repeatable regression suite that isolates the root cause of failures automatically.

- Group deterministic test traces by subsystem: boot and UI navigation, physics and collision stress tests, lighting and shader transitions, audio/cutscene synchronization, saves, and full-level playthroughs.
- When a visual check fails at tick $N$, cross-reference the State Digest:
  - If the **State Digest already diverged** at tick $K \le N$, classify the bug as a **gameplay, content or maths regression** (the camera or entity moved to a different position) and inspect the code path active at tick $K$.
  - If the **State Digest matches 100%** at tick $N$ while the framebuffer diverges, classify the bug as a **pure rendering regression** and start the draw-call bisection from step 7.
- **Trace before theorising.** Log the decisions the game actually made (which branch, which script, which lookup) before
  changing code for a theory.
- **Turn each bug into a sweep.** Once one is understood, search the code and the content for every other case of the same
  cause, and add a check for the whole class.
- **Prove a fix for an intermittent bug by its rate:** N of M runs failed before, 0 of M after, in the same build with
  the fix switched off and on. Choose M so that a clean result by luck is unlikely.
- **"Ruled out" and "same" are provisional.** Record the evidence and the commit for each. Reopen them when that evidence
  turns out to cover less than it seemed, or when the code around them changes.
- Test saves: none, empty, truncated, random bytes, one bit flipped, and valid. No crash, no hang, and a valid save still loads.
- Verification: Execute the full batch harness headlessly from a single command and confirm it produces a unified summary classifying any failures into state/content/maths divergence or rendering divergence, with the number of items checked by each part.

### 9. Play It Through

- Play from a new game to the end at least once without loading a debug state, skipping a scene, or teleporting. Do it with no capture tool attached.
- Note the routes nobody has tested. Report parity for the routes that were, not for "the game".
- Verification: a dated record of the route, the build, and every fault found, each with its sweep from step 8.

## Reporting

Match the proof to the claim. A build proves that the compiler accepted the code. A screenshot proves one moment, and says nothing about timing.

| claim | proof |
|---|---|
| the function is equivalent | function check passes, with its coverage |
| the content is right | content report for that level |
| the state matches | lockstep run: route, number of ticks, first difference or none |
| the picture matches | frame comparison at matched ticks |
| the intermittent bug is fixed | failure rate before and after |
| it is faster | alternating runs on the same route, larger than the noise |

An old log or capture is evidence about an old build. State what was not checked.

## Gotchas

- **Blaming the Renderer for Physics Drift:** A 0.1-degree difference in camera rotation or character position makes the entire screen fail pixel comparison. Always verify that camera matrices and entity coordinates in the State Digest match before debugging shaders or draw calls.
- **Blaming Code for Content:** A character that walks slowly or a light in the wrong place is often one reference or matrix lost in conversion. Run step 2 first.
- **PowerPC vs. x86 Floating-Point Fused Multiply-Add (FMA):** Xbox 360 and PS3 PowerPC CPUs execute hardware `fmadd` instructions with a single rounding step, whereas standard x86 SSE instructions may round intermediate multiplication and addition separately unless FMA3 intrinsics or matching compiler flags are controlled. Turn automatic contraction off (`-ffp-contract=off`), and write `fma()` where the original used a fused instruction. Verify sensitive physics integrators by comparing their intermediate hex float outputs against the emulator.
- **Endianness in Mixed Asset Buffers:** Even when top-level structs are byte-swapped during asset loading, vertex buffers, compressed normal maps, or shader constant tables loaded as raw byte blobs may still contain big-endian 16-bit floats, `D3DCOLOR` packed integers, or `10_10_10_2` packed vectors that render as scrambled geometry or inverted colors on PC.
- **Uncapped Frame Rates During Verification:** A native port whose *simulation* runs with an unlocked or variable time step will never stay in lockstep with a 30 Hz or 60 Hz console emulator. Always step the simulation at the original rate during verification runs. The display rate may differ, and testing that it makes no difference is part of the work.
- **Two Versions Sharing One Bug:** Old and new code, or a port and an emulator that share source, can agree and both be wrong. When a result matters, check it against a second emulator or a capture from real hardware.
