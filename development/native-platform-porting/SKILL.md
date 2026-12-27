---
name: native-platform-porting
description: Guide native source-level porting of software and games across hardware architectures and operating systems without emulation or interpretation. Use when the user asks to port console or legacy source code (such as PlayStation, N64, embedded, or DOS) to modern platforms (such as Windows, Linux, or macOS), replace hardware-specific SDKs or coprocessors with native APIs, build a Hardware Abstraction Layer (HAL), avoid stealth emulation during codebase migration, or add high frame rates, widescreen or mouse input to a port.
---
# Native Platform Porting

Port software natively from a source architecture to a target platform by translating hardware-coupled logic into
idiomatic host abstractions rather than emulating registers, memory maps, or coprocessor instructions.

**Having the source is not having the game.** A byte-matched decompilation proves the code under the *original*
compiler. It proves nothing about converted content, a new compiler, or anything rewritten for the host. Port in small
steps, and check each one with `port-parity-verification`.

References, read when you reach that step:
- [references/timing-and-frame-rate.md](references/timing-and-frame-rate.md): the timing model, and the catalogue of
  bugs that appear above the original frame rate.
- [references/widescreen.md](references/widescreen.md): aspect ratio, field of view, HUD and culling.

## When to Use

- Porting legacy or console source code (e.g., Sony PlayStation PsyQ/MIPS, Nintendo, DOS, or embedded C/C++) to modern desktop OSes like Windows, Linux, or macOS.
- Replacing hardware-level interfaces (DMA channels, custom coprocessors, memory-mapped I/O, or fixed-function pipelines) with native OS, audio, and graphics APIs (Win32, SDL, DirectX, Vulkan, OpenGL).
- Refactoring 32-bit, fixed-memory-layout C/C++ codebases to compile cleanly on 64-bit native toolchains.
- Preventing "stealth emulation" where an agent wraps old hardware packets or register states in an interpreter loop instead of rewriting the subsystem natively.
- Adding high frame rates, widescreen, or mouse and keyboard to a port that already behaves like the original.

## Steps

### 1. Fix the Authority and the Build Settings

The shipped build decides what is correct, including its bugs. Settle what that build was before changing anything.

- Record the exact game: title, region, revision and file hashes. The port refuses files that don't match. A near-match
  produces real-looking bugs with the wrong cause.
- Record the settings retail was built with: final or debug, assert behaviour, platform defines, and compiler flags that
  change behaviour (character signedness, floating-point mode). Set the port's build to the same meaning.
- List every `#if` branch the port compiles that retail did not. That code is running for the first time: review it as
  new code. A matched source has few of these. Borrowed engine or SDK source can have many.
- List the code the byte match doesn't cover: unmatched functions, and engine or SDK source taken from elsewhere. Treat
  it as unproven, and look there first when behaviour differs.
- Before fixing something that looks like a bug, check whether retail does the same. If it does, it stays, labelled
  (`decomp-code-rules` R36). A fix the user wants is an option, off by default (step 7).
- Verification: the port prints its game hash, build settings and commit at startup, and the list of branches new to the
  port has been reviewed.

### 2. Audit Hardware Coupling and Identify Semantic Intent

Before modifying source files, catalog every direct hardware dependency and classify whether it lives in game/application logic or low-level driver code.

- Locate inline assembly, coprocessor macros (such as PS1 GTE `gte_*` macros), memory-mapped register reads/writes, and proprietary SDK headers (such as `libgpu.h`, `libgte.h`, `libspu.h`).
- Determine the high-level mathematical or structural intent behind low-level calls. Understanding the semantic goal prevents translating hardware workarounds literally onto the target platform.
- Verification: Produce a dependency map listing each source hardware subsystem alongside its target native API equivalent before writing replacement code.

### 3. Enforce the Anti-Emulation Boundary

Define a Hardware Abstraction Layer (HAL) driven by application concepts (meshes, transforms, audio streams, input actions) rather than source hardware primitives (DMA linked lists, ordering tables, register bitfields, or Scratchpad RAM offsets).

- **Cut at the SDK's API, not at the hardware.** The original already had a line between the game and the console: its
  graphics, sound, pad and file library calls. Where the game went around the SDK, use the intent found in step 2.
- Replace custom coprocessor routines with native math types and functions. For example, replace PlayStation GTE fixed-point COP2 instruction sequences with native matrix/vector math functions operating on standard structs, preserving fixed-point arithmetic only where deterministic gameplay physics require it.
- Convert command-packet graphics submission (such as PS1 GPU ordering tables and packet buffers) into high-level draw calls accepted by a native rendering backend (DirectX, Vulkan, or OpenGL) rather than parsing binary GPU packets at runtime.
- Replace raw CD-ROM sector reads and DMA transfers with asynchronous or standard host filesystem streams and native asset deserializers.
- **Name every GPU-to-CPU readback** (framebuffer reads, occlusion counts, fences) as its own HAL call. Hidden readback
  causes stalls and lets the GPU's timing leak into game state.
- **Make the renderer boundary recordable.** One debug key writes a frame's HAL calls and their data to a file that a
  small C tool can replay without the game (`port-parity-verification`, step 7).
- Verification: Grep the target platform layer for register bitmasks, virtual VRAM arrays, opcode switch-statements, or raw hardware address offsets (such as `0x1F800000`). If present, refactor them into high-level interface calls.

### 4. Decouple Memory Layout and Data Representation

Legacy and console codebases frequently assume a 32-bit flat address space, specific endianness, and unaligned pointer casting that corrupts memory when compiled natively on 64-bit Windows or modern OSes.

- Replace raw `int`, `long`, and pointer-cast fields in serialized structs with fixed-width integer types (`int32_t`, `uint32_t`, `uint16_t`) from `<stdint.h>`.
- Separate in-memory runtime structs from on-disk binary formats. Write explicit deserialization routines instead of casting raw file buffers directly to C structs containing pointers.
- Eliminate Scratchpad RAM (fast local memory mapped at fixed addresses) by replacing fixed-address pointers with standard stack or heap allocations.
- **Check middleware data too.** Cooked physics, animation and audio data can hold 32-bit pointers, sizes or alignment
  that the middleware's own loader assumes.
- **Convert content offline, and keep the runtime native.** The converter reads the original format, and the game loads
  a native one. Then audit the result (`port-parity-verification`, step 2) before blaming code for a content fault.
- **Give every cache a full key:** the source file's hash, plus the converter's version and settings. A stale cached
  shader or texture looks exactly like a converter bug. Test that changing each input misses the cache.
- Verification: Compile the codebase targeting 64-bit (`x86_64`) with `-Wall -Wextra -Wconversion` (or `/W4` on MSVC) and run with AddressSanitizer (ASan) and, where the compiler has it, UndefinedBehaviorSanitizer (UBSan) enabled to confirm zero pointer-truncation or alignment faults.

### 5. Re-architect Timing, Interrupts, and Control Flow

Console and embedded software often tie execution speed and state updates directly to hardware interrupts (VBlank, HBlank, hardware timers, or CD read callbacks).

- **Simulate at the original tick rate, and interpolate what is drawn.** Run the game's own update at the console's
  rate (for example 30 or 60 Hz), and draw between the last two states at the display's rate. AI, physics, scripts and
  timers then behave as shipped at any frame rate, and parity checks keep working. Use a variable time step only for a
  system that must respond every frame, such as the camera under a mouse.
- Read [references/timing-and-frame-rate.md](references/timing-and-frame-rate.md) before raising the frame rate, and go
  through its catalogue.
- Replace busy-wait loops polling hardware status bits with native OS synchronization primitives, callbacks, or event queues.
- Convert hardware interrupt service routines (ISRs) into standard thread-safe callbacks or main-loop polling hooks.
- **Expect races the console's timing hid.** Work that always finished in time on one fixed machine now runs on many.
  Look at every place two threads, or the CPU and GPU, share memory without a lock.
- Verification: Run the same recorded input at the original rate, at 60, 144 and 240 Hz, and uncapped. Game state after each original tick must be identical in all of them. Constant speed alone is not enough: most frame-rate bugs leave the speed unchanged.

### 6. Bring Up and Replace One Subsystem at a Time

Port one subsystem at a time so the application compiles and links natively as early as possible. Every missing piece must announce itself.

- **No silent stubs.** A stub that returns success lets the game skip real logic and look healthy. Use one of these two:
  - **Fatal (the default):** stop, naming the function and its caller.
  - **Noted:** for a device the game can run without (audio, rumble, a memory card). Log its name once, and return what
    the original returned when that device was *absent*, not success. Read the callers to confirm they cope.

  ```c
  void Snd_PlayStream( const char *name ) {
      PORT_FATAL_STUB();                 /* prints __func__ and the caller, then stops */
  }

  int Card_Probe( int slot ) {
      PORT_NOTED_STUB();                 /* prints __func__ once, and counts the call */
      return CARD_NOT_PRESENT;           /* the original's own answer for an empty slot */
  }
  ```

  Print the noted stubs that were hit when the game exits. A run that hit one is not a parity pass for that subsystem.
- **Write the contract before the replacement:** inputs, outputs, memory it changes, errors, and the order things happen
  in. The replacement keeps the contract. How it works inside is free.
- **Keep the old version beside the new one.** Where the decompiled code can run on the host (skinning, particles,
  decompression, mixing, software post-processing), build test versions with a switch per subsystem:

  | mode | behaviour |
  |---|---|
  | `old` | the decompiled code runs |
  | `new` | the native replacement runs |
  | `check` | both run on a copy of the same inputs, their outputs are compared, and the old result is used |

  Copy the inputs first: values that change while the check is running cause false differences. Ship `new` only. Code
  that touched the hardware directly has no `old` to run, so compare it with the emulator.
- Verify converted functions against the original code (`port-parity-verification`, step 3), not only with
  hand-written unit tests.
- Verification: Build and execute the native binary after each subsystem replacement, confirming clean compilation, no fatal stub reached on the tested route, and passing parity checks before moving to the next module.

### 7. Add Enhancements Behind Switches

Start only when the plain port passes parity for the parts an enhancement touches.

- Each enhancement has its own switch, and **all of them are off in every parity run**. With them off, output must be
  identical to the build without them.
- Keep them out of game logic. Drawing more of the world is presentation. Spawning an enemy earlier is a gameplay change.
- For widescreen and field of view, work through [references/widescreen.md](references/widescreen.md).
- **Give the mouse its own path** to the camera or cursor. Sent through the analogue stick's code, small movements
  disappear into the dead zone and large ones hit its speed limit.
- Verification: with every enhancement off, the parity suite gives the same result as before the change.

### 8. Optimise Last, and Measure

- Wait until the port is trusted. Speed work on a wrong port moves the target.
- Use one repeatable route, and wait on game events rather than seconds. Report milliseconds per frame, not fps:
  a capped game hides every gain.
- Run the unchanged build twice first. The difference is the noise, and a smaller gain is not a result. Compare builds
  by alternating runs (A, B, A, B).
- Check the faster version with `check` mode or a frame comparison, and keep it only if it wins.
- Write down ideas that failed, with their numbers.
- Verification: before and after figures for the same route, larger than the noise, with parity unchanged.

## Gotchas

- **Stealth Emulation via Packet/Register Shims:** Agents often take the path of least resistance by allocating a fake `uint8_t vram[1024*512]` buffer or writing a `switch(opcode)` interpreter for hardware packets so they do not have to touch call sites. Avoid this by refactoring call sites to pass high-level primitives (vertices, texture handles, transform matrices) to the rendering interface.
- **Pointer-in-Struct Serialization:** Console code frequently loads a binary file into RAM and patches raw 32-bit offsets into memory pointers in-place. On 64-bit Windows, a `void*` is 8 bytes while the file offset is 4 bytes, shifting every subsequent struct field. Always define separate `DiskStruct` (using `uint32_t` offsets) and `RuntimeStruct` (using native pointers).
- **Blindly Converting Fixed-Point to Float:** While rendering transforms benefit from floating-point precision on PC, gameplay physics, collision detection, and deterministic state machines (like replays or AI thresholds) often rely on exact 16.16 or 20.12 fixed-point integer truncation. Keep fixed-point math in gameplay logic using standard integer arithmetic, and convert to `float` only at the rendering boundary.
- **Hidden SDK Macros:** Proprietary SDK macros often hide direct hardware register mutations behind innocent-looking function names. Always expand or inspect macro definitions before deciding whether to reimplement a macro or replace its caller.
- **Missing Records Are Data:** A lookup that finds nothing often had a defined result in the original, such as comparing as `0.0`. A port that treats it as an error, or skips the comparison, changes behaviour without any crash.
- **Stack-Copying Coroutines:** Some script systems copy the stack away and `longjmp` back later. Host stack frames can't be copied, so give each script a fiber or thread instead.
- **Compilers Change Results Too:** The same C can behave differently after the switch: signed overflow, shift counts, float-to-integer conversion, evaluation order, fused multiply-add. The table in `port-parity-verification`'s function check lists them.
