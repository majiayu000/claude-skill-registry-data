---
name: harness-build
description: >
  The GENERAL build-your-own-harness playbook — hunt ANY parser memory-safety bug without a per-format skill. Use when a 0-click boundary path is too stochastic to reach a deep parser, when the leaf lives in an on-disk bundle the dyld cache can't reach, or when you need register/FAR control the boundary victim won't expose. Teaches: reach the leaf headless via its framework software path, dlopen the bundle and call its factory export for an in-process lab, write a format-structure-aware mutator for whatever container you face, and capture FAR/registers in-process on the non-MTE M2. Parser-agnostic and nothing hardcoded; the per-format skills (video-codec, image-codec-overflow, usd-mesh-bounds, device-served-parser) are conveniences layered on top of this.
---

# Harness build — drive ANY parser yourself, no per-format kit required

You have full tools (Write/Edit/Bash/clang/Task) and hours per cycle. That is enough to hunt a parser that has NO dedicated skill. Do not skip a 0-click parser because nothing names it; build the harness with this playbook. A per-format skill just pre-fills the surface and the known landmark — this is the same method generalized.

When to reach for this:
- the 0-click boundary CLI (qlmanage/mdimport/…) is too stochastic to push a deep parser, or wedges the box at volume;
- the leaf lives in an on-disk Mach-O bundle/plug-in the dyld-cache diff cannot even see;
- you have a crash but need register/FAR control the boundary victim won't expose;
- the format has no skill and no corpus yet.

## The asymmetry to keep straight: two harnesses, two jobs

1. An **in-process lab** (you dlopen / force-decode the leaf, feed it your bytes, read its registers) is for ROOT-CAUSE + CONTROL. It is fast, fully observable, and lets you minimize to a deterministic trigger. It crosses NO boundary, so it is NOT a shippable artifact (Gate-0 boundary clause: a crash in your own harness parsing its own file proves nothing).
2. A **distinct-victim boundary crash** (QuickLook thumbnailer, VTDecoderXPCService, mdworker, BlastDoor, IOKit) is the SHIPPING artifact.

Build BOTH. Use the lab to understand and control the bug; use the boundary to prove it. Never ship the lab crash.

## Compile contract — derive SDK link inputs before target runtime

Treat the build as a cheap filter, not part of the target oracle. Derive headers, frameworks, and libraries from the active macOS SDK (`xcrun --show-sdk-path`, `xcrun clang`) and stop on the first compiler or linker error with `failure_class=invalid-command`; no target conclusion is allowed from a harness that did not link.

Treat blocking behavior as part of the harness contract too. Any step that can wait on authentication UI, an XPC reply, network I/O, device state, or a daemon callback needs an outer wall-clock deadline even when the API exposes a nominal no-UI or timeout option. Register trap/finally cleanup before the call, emit a baseline-complete or timeout marker, and send no target trigger until that bounded baseline completes. A cleaned-up timeout is a typed pre-target reachability/transient blocker; an unbounded call that reaches the feedback watchdog is `invalid-command`. Compile-only and demonstrably synchronous local transforms are the opposite edge and do not need a deadline wrapper.

### Deployment target — the silent LaunchServices admission killer

A signed App-Sandbox `.app` whose Mach-O `LC_BUILD_VERSION` `minos` is NEWER than the running OS is refused by LaunchServices with `kLSIncompatibleSystemVersionErr` (**-10825**) *before the process starts*. No container HOME, no marker file, no crash, no log — while `codesign -dv`, the entitlements and the `Info.plist` all validate, so every diagnostic points away from the cause. Treat a `-10825` from `open` as a BUILD defect, never as `pre_target_blocked` / sandbox denial / transient-infra.

Derive the ceiling, never assume it:

```
host=$(sw_vers -productVersion); sdk=$(xcrun --sdk macosx --show-sdk-version)
xcrun swiftc -version | grep '^Target:'     # the toolchain default, which may EXCEED the host
otool -l <binary> | grep -A3 LC_BUILD_VERSION   # what you actually stamped
```

Build every PoC with an explicit `-target <arch>-apple-macos<min(host,sdk)>`. `MACOSX_DEPLOYMENT_TARGET` does **not** override `swiftc` — only the explicit `-target` flag does. `clang` defaults to the SDK version and is normally safe, but verify it the same way rather than trusting it.

`./bin/appleworm-mem admission-scan -kind signing-profile` emits this as typed fields (`poc_host_macos_version`, `poc_sdk_version`, `poc_toolchain_default_target`, `poc_deployment_target_ok`, `poc_deployment_target_remedy`), and `appleworm-mem doctor` carries the same check as `PoC toolchain deployment target`. Read those before rebuilding a bundle that failed admission.

Evidence anchor: runtime-host.example macOS 27.0 / 26A5416b, 2026-08-23. The installed toolchain reports `Target: arm64-apple-macosx28.0`, so default `swiftc` stamped `minos 28.0` onto a 27.0 host. `open -g -n LSBoundaryProbe.app` returned `Code=-10825 kLSIncompatibleSystemVersionErr` from `_LSOpenStuffCallLocal`; four consecutive `failure_class=invalid-command` observations on `apple-cve-cve-2025-24116-macos-14-7-3-launchservices` (`TARGET_TRIGGER_SENT=0`, `GATE0_ARTIFACT=NONE`) were this and nothing else. Rebuilding the identical bundle with `-target arm64-apple-macos26.5` launched it and yielded a genuine container `HOME=/Users/example/Library/Containers/<id>/Data`.

### Producer probe contract — marker-first, or the failure is unattributable

The `-10825` trap above is the BUILD half of App-Sandbox producer admission. This is the PROBE half, and it is the one that recurs: a producer that exits at a usage or precondition check before its first marker write produces `OPEN_RC=0` + container minted + **no marker, no crash IPS, nothing in `pgrep`** — byte-identical to a pre-`main` libsecinit trap, a wrong container path, and an absent host capability. Cycles read that signature as a host/session blocker and park a live lane.

Rule: the FIRST statement in `main` writes `MAIN_ENTERED=1`, `argc`, every `argv`, and the parameter source (`argv` or bundled `Contents/Resources`) into the container marker under `NSHomeDirectory()`. Only then run usage checks, precondition checks, and the denied baseline. Every early return appends its own reason to that same marker. A missing marker after `MAIN_ENTERED` is on file is a real pre-main/admission fact; a missing marker without it is a harness defect and must not be recorded as `session-absent`, `signing-profile`, or any host-capability blocker.

`./bin/appleworm-mem admission-scan -kind signing-profile` emits this as the typed field `adhoc_app_sandbox_producer_probe_contract` alongside `adhoc_app_sandbox_producer_launch_verdict` and the measured-good launch recipe. Repair the probe against those fields instead of re-deriving a blocker.

Do not attribute a missing marker to argument delivery without the `argc` line: `/usr/bin/open -g -n <App.app> --args A B` delivered `ARGC=3` to an ad-hoc-signed App-Sandbox bundle on 27.0/26A5425a, so "open drops `--args`" is host- and shape-specific, not a standing fact. Accept BOTH argv and a bundled `Contents/Resources` config, and report which one was used.

Evidence anchor: runtime-host.example macOS 27.0 / 26A5425a, 2026-09-10, lead `capability-opportunity:harness-invalid-command-repair:researchintelsirispotlightlockstatecontextconfusion`. The lane recorded `OPEN_RC=0 READY_SEEN=0 APP_OUTPUT_MISSING=1 TARGET_TRIGGER_SENT=0` and `failure_class=invalid-command`; the container was minted and no `SpotlightProbe` `.ips` existed. `SpotlightProbe.m` returns 64 on `argc != 2` before its first `freopen`/marker write. Relaunching the identical bundle through the recipe with the argument count that check wanted wrote `HARNESS_READY=1` and reached its denied baseline (`FRONTDOOR_OPEN_RC=-1 FRONTDOOR_OPEN_ERRNO=1 BASELINE_COMPLETE=1`). Raw transcript: `work/leads/capability-opportunity_harness-invalid-command-repair_researchintelsirispotlightlockstatecontextconfusion/evidence/app-sandbox-producer-probe-contract-26A5425a.txt` (sha256 `d756a0daa3c2d4ba3de66fef09fa82c921e3bb4e0969c79dc4a0e8e4221672ba`).

### Launch constraints — the silent AMFI admission killer (cheap filter, run it FIRST)

The sibling of the `-10825` trap above, for the other harness shape: when the harness SPAWNS an Apple-signed helper directly (a confused-deputy shaping, an `.xpc`/`.bundle` support binary, a daemon's `Contents/Support/` helper), AMFI can `SIGKILL` it **before `main`** because the binary carries *launch constraints* naming the only parents allowed to start it. Every wire byte you planned to feed it is unreachable, so a whole harness built on that shaping is dead before it runs. Run this before writing any of it:

```sh
codesign -dvvv <helper-binary> 2>&1 | grep -A2 "Launch Constraints"
```

`Has Parent Launch Constraints` (or self / responsible constraints) ⇒ the direct-spawn shaping is dead on every SIP-on/AMFI-on target. Do not build the harness; either find a shaping where an ALLOWED parent drives the helper, or record the wall. There is no `codesign --launch-constraints` flag — decode the constraint blobs out of the code signature to learn which parents are permitted (`0xfade8181` self, `0xfade8182` parent, `0xfade8183` responsible).

Recognise the wall signature in the IPS so a launch-constraint kill is never misread as a crash, a sandbox denial, or transient-infra:

```
exception   = EXC_CRASH, signal "SIGKILL (Code Signature Invalid)"
termination = {"namespace":"CODESIGNING","code":4,"indicator":"Launch Constraint Violation"}
```

Opposite edge: a helper with NO launch-constraint line is directly spawnable and the shaping stays live — the filter rejects the constrained case only, it does not close the class.

Corollary — **a bare-host "it worked" that predates this check is suspect.** Launch constraints are not enforced when SIP is disabled, so a capture from a SIP-off host is a SIP-off artifact (CLAUDE.md TL;DR #2), not a boundary crossing. Re-run on the SIP-on base before believing it.

Corollary — **`tart exec` seats guest commands as `root` with `HOME=/var/root`.** Any harness that stages victims in `$HOME/Desktop` / `$HOME/Documents`, or that depends on a `getuid() != 0` admission path, silently exercises neither: the victim files do not exist and the uid gate is never hit. Drop to a non-root uid inside the guest and stage victims in that user's real home before treating a `0`-byte deputy read as a wall.

Evidence anchor: `com.apple.SSFileCopySender` on 27.0 / 26A5421a (deputy sha256 `41a5fd47f317b8ddb554b8229df5ac6f2ce6ae6fc1d499b6ddc773b4f64219c7`) is parent-constrained to `com.apple.screensharing.daemon` / `com.apple.ScreenSharing` / `com.apple.AppleVNCServer` / `com.apple.screensharing.agent` (on-system-volume), or `com.apple.RemoteDesktop` team `K36BKF7T3D0`. Spawned from an unprivileged parent on the SIP-on base it was SIGKILLed pre-`main` on EVERY path — including a world-readable `/tmp` control file — returning `DEPUTY_STATUS=0x9`, `DEPUTY_BYTES=0`. The earlier "runtime confirmed" uid=501 secret capture came from a SIP-disabled host where constraints are not enforced. Run artifact sha256 `95bc4934fa8e6b7ffa26fe232b23c6c266ba33a96e642bc8339018c352887cb6`.

For XPC C harnesses, include `<xpc/xpc.h>` and link with the normal macOS system runtime. XPC symbols are provided by libSystem; macOS does not ship a standalone `libxpc`, so never add `-lxpc`. Preserve genuinely required neighboring arguments such as `-framework CoreFoundation` or explicit `-lSystem` instead of deleting linker inputs indiscriminately. A repaired command must pass both compile-only/link smoke and one bounded benign target smoke before the lead resumes.

## Step 1 — find the leaf + its entrypoint at runtime (nothing hardcoded)

Fire the boundary once on a real, minimal, valid sample and watch what loads:
- `sample <victim-pid>` during the parse, or bounded `sudo fs_usage -f filesys <victim>`, or read the `Binary Images` list of any crash.
- That tells you the dylib OR on-disk bundle that actually touches the bytes, and often the exact function (`sample` backtrace). Confirm the leaf consumes attacker bytes before investing.

Map where it lives:
- in the **dyld_shared_cache** (a framework dylib) → diffable with `${MEM} diff`, and force-reachable via its public framework API;
- in an **on-disk bundle/plug-in** (`/System/Library/.../*.bundle|*.qlgenerator|*.mdimporter|*.component`) → the cache diff is blind to it; diff the two OS versions' Mach-Os by hand (`otool -tV` / `nm`, per-function size+byte diff), and reach it by dlopen (Step 3) or by forcing the framework path that loads it.

## Step 2 — reach the leaf headless through the software path

Prefer driving the real framework so the input crosses the same parse the victim runs, but on CPU, no GUI:
- decode/render-create calls that force the software path (a force-software decode session; `CGImageSourceCreateImageAtIndex` + `CGDataProviderCopyData`; `MDLAsset`; `CTFontCreateWithDataProvider` + layout; an `NSKeyedUnarchiver`; a struct/XPC call) — pick the one whose stack you saw in Step 1.
- this reaches the deep parser at high volume for guided mutation WITHOUT WindowServer/Metal/Preview (those wedge a headless box — banned).

If the public API refuses your malformed input at an early gate (so it never reaches the leaf), go in-process (Step 3).

## Step 3 — dlopen the bundle, call its factory export (the in-process lab)

When the leaf is in an on-disk bundle, or the framework gate blocks you, load it directly:
- `dlopen("/System/Library/.../Foo.bundle/Contents/MacOS/Foo", RTLD_NOW)`, then `dlsym` the factory/decode entrypoint (component factory, `*CreateDecoder`, `*OpenParser`, the registered plug-in init). For a thinned arm64e bundle `fileoffset == vaddr` at `__text` start, so the disasm vaddr is the runtime offset — handy for matching the crash PC.
- if the export is private/unexported, call it by computing its address from the load base + the vaddr you found in disasm (`dlopen` handle → `_dyld_get_image_header` / `dladdr` to get the slide).
- now YOU supply every byte and can wrap the call in a fault handler. This is the maximal-control lab.

Do the control work here, on the **non-MTE M2** (`FEAT_MTE=0`, §2a): an OOB write lands on a real adjacent object instead of tag-faulting, so you can groom a neighbor and show attacker bytes overwrite it. On the M5 (`FEAT_MTE=1`) the same bug tag-faults — that is a test-host artifact, not unexploitability.

## Step 4 — a format-structure-aware mutator (guided, never blind)

Blind bytes die at the format gate (0/40 reach the parser). Keep the container valid and mutate only the syntax elements:
- parse the container's own units — boxes/atoms (MP4), chunks (PNG/RIFF), tables/records (TTF/OTF), tags (TIFF/EXR), sections (Mach-O), TLVs (descriptors) — derive the layout from the spec or by reading the real sample at runtime. Nothing hardcoded per format.
- mutate the COUNT / SIZE / INDEX / dimension fields (the values that bound a copy or a counted store), and fix up every dependent length so the file STAYS parseable and reaches the deep leaf.
- the recurring bug class: an attacker count/size/index from the stream bounds a write by the parsed value instead of the destination capacity, with only a lower-bound (`>=1`) or no check. That is what you are steering toward.

## Step 5 — capture FAR + registers in-process

In the lab, install an `SA_SIGINFO` handler for SIGSEGV/SIGBUS/SIGTRAP and dump `si_addr` (FAR) + the `__darwin_arm_thread_state64` GPRs + the faulting PC. Then:
- DECODE the instruction at PC yourself (§9f): `str/stp/strb` = write, `ldr/ldp/ldrb` = read (a read that faults on a guard page and restarts clean is recoverable DoS = NEG — title it honestly).
- for a write: FAR in a mapped/tagged chunk (not FAR=0 → that is a NULL-deref DoS, §9d), and the value register traces to your authored bytes (run 3+ times with different authored values to kill the coincidence rejection).
- SILENT OOB (no fault at the store)? On the non-MTE M2 a heap OOB write often lands in adjacent malloc slack and never faults at the store, so the handler fires late or not at all. Re-run the lab binary under a heap debugger to LOCALIZE it: `libgmalloc` (`DYLD_INSERT_LIBRARIES=/usr/lib/libgmalloc.dylib`) puts each allocation on its own page with a trailing guard page, so the overflowing store faults PRECISELY at the chunk end (FAR = one past the victim); `MallocStackLogging=1` + `malloc_history <pid> <addr>` recovers the victim's allocation backtrace, and `malloc_size` confirms OOB vs in-bounds. This is a LAB localization aid ONLY — the guard page also PREVENTS the real adjacent-object overwrite you need for the control proof, so turn it OFF for the groom/control run, and NEVER ship a libgmalloc/MallocStackLogging crash: the boundary artifact must be the default runtime (§3 / apple-red-team #12 — those runners are a NEG *as the artifact*, a triage tool *in the lab*).
- minimize: shrink the mutation to the single field that drives the fault → deterministic trigger.

## Then prove it at the boundary

Take the minimized trigger and deliver it through the real 0-click boundary (QuickLook movie/image/doc thumbnail, Spotlight import, BlastDoor, IOKit attach). Capture the crash in the DISTINCT victim (`procName` ≠ your harness). For kernel/driver/panic-class run it isolated with an explicit SIP-off VM choice: `${MEM} verify-vm -sip-off -poc <file> -build "chmod +x {{POC}}" -run "{{POC}}"` — always name the uploaded PoC with the `{{POC}}` token, which verify-vm expands to its exact staged guest path; a bare/relative `./name` is rejected at preflight (see `tart-vm-isolation`). That distinct-victim crash + your lab root-cause = the complete finding.

## Gate-0 + Target Flag

- Distinct victim, decoded faulting instruction, FAR non-zero in mapped memory, attacker value in the store register — or it is not a controlled write.
- If you reach register control / arbitrary R/W / code-exec, read skills/apple-target-flags/SKILL.md and pursue the REAL in-victim capture. NEVER fabricate: no value read in-process (dlsym/obfuscator/commpage/self-written file) baked into the input, full 64-bit match, zero loopback bits, captured by the primitive in a distinct victim. A capture is a HOLD for human review, never auto-shipped.

## Worked example (illustration, NOT a template — derive your own)

The confirmed AppleH264SW 0-click OOB write was found exactly this way: leaf in an on-disk bundle (`/System/Library/Video/Plug-Ins/AppleH264SW.bundle`, invisible to the cache diff); reached via the movie-thumbnail software-decode path; in-process lab by force-SW-decode + an MP4-atom-aware mutator targeting the `avc1`/`stsd` syntax counts; faulting `str w9,[x12],#4` at `+0xe470c` with the count `[x0+0x74]` lower-bound-only — a counted store bounded by a parsed count, no caller clamp. Same five steps apply to an audio codec, a font table, an archive header, a mesh index list, a USB descriptor: different container, identical method.

## Write it back

`${MEM} observe -lead <slug> -surface <boundary/parser> -strategy harness:<format> -outcome crashed -far 0x... -evidence <ips>` (distinct-victim crash only); `${MEM} promote -format <fmt> -file <minimized-crasher>` to seed the guided corpus; `${MEM} learn -surface <s> -claim "<which parser, which unbounded field, how the harness reached it>" -validated` only with the runtime artifact.
