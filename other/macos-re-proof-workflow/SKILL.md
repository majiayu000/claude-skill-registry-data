---
name: macos-re-proof-workflow
description: Use when reversing a macOS app, helper, framework, XPC service, parser, or crash before claiming reachability or impact. Builds compact target profiles from bundle/Mach-O/signature evidence, maps ObjC/Swift/ARM64 behavior, proves hypotheses with LLDB/runtime telemetry, and turns .ips crashes into caller/leaf evidence. Inspired by MacSec Labs macOS RE workflow; it is methodology, not proof by itself.
---

# macOS RE Proof Workflow

Use before declaring a static lead reachable, before packaging a crash, or when a finding depends on app/helper behavior inferred from disassembly.

## 1. Target Profile First

Create a short target profile before deep reversing:
- bundle layout: `Contents/MacOS`, `Frameworks`, `PlugIns`, `XPCServices`, login items, app extensions
- launch routing metadata: `Info.plist`, URL schemes, document types, UTIs, services, extension points
- code identity: Team ID, entitlements, hardened runtime, sandbox, private Apple entitlements
- Mach-O shape: architecture slices, install names/rpaths, linked frameworks, imports/exports, ObjC metadata, Swift symbols
- local state: containers, preferences, Application Support, caches, SQLite, logs, keychain-like storage

Output one-paragraph map: `entrypoint -> helper/service/parser -> attacker-controlled input -> expected victim artifact`.

## 2. Static Clues Are Leads

Treat strings, symbols, selectors, Swift names, plist keys, resources, endpoint URLs, and decompiler branches as leads only. Do not claim behavior until runtime proves it.

Good static lead form:
- exact binary function/selector
- controlling argument or parsed field
- suspected guard, missing guard, or ownership mistake
- caller chain at least two frames for memory-safety claims
- expected runtime artifact

Bad lead form:
- "string exists"
- "entitlement exists"
- "URL endpoint exists"
- "function looks vulnerable" without caller provenance

### Bound the disassembly tool call (throughput rule)

Never run `ipsw dyld disass`, `ipsw dsc disass`, or a bare `ipsw dyld symaddr ... -a` against the FULL arm64e `dyld_shared_cache` in a hunt cycle. On this host that call blocks for over 90 minutes with no stdout, which trips the runner's `CYCLE_STALL_MS` stall detector, gets the whole cycle SIGKILL'd, and leaves a multi-GB `ipsw` process orphaned to launchd (host_reaper only reaps it 600s later). This is the observed cause of ~50% of recent cycles being stall-killed (see the `[digest] ... killed cycles (... stall)` line).

Instead, scope every disassembly call so it returns in seconds and emits progress:
- Resolve the leaf address first (`ipsw dyld symaddr <cache> '<symbol>'`), then use `scripts/ipsw-bounded-disass.sh <cache> <addr> <N>` (small N, e.g. 64–256 instructions), never the whole image. The wrapper validates that address and count are distinct arguments before invoking `ipsw`; do not build quoted `"<addr> <count>"` loop tuples because zsh does not split scalar words by default and `ipsw` will receive an invalid combined `--vaddr` value.
- Prefer extracting the single dylib once (`ipsw dsc extract <cache> <dylib>`) and running `otool`/`objdump`/LLDB against the extracted Mach-O, so subsequent passes are local and fast.
- If a call must be long, wrap it in `timeout` and tee output so the runner sees progress; a disasm sub-task that cannot bound itself is a signal to pick a narrower leaf, not to run the full cache.

A cycle "blocked by slow DSC/dyld disasm tooling" with no leaf produced is a self-inflicted stall, not a hard wall; re-scope the tool call.

## 3. LLDB And Runtime Telemetry

Prove each static hypothesis through runtime evidence:
- use LLDB breakpoints/watchpoints on exact selectors, Swift symbols, branches, request builders, and crash sites
- capture backtrace, registers, arguments, return values, object identity, path values, and parsed sizes
- correlate with `fs_usage`, `lsof`, process tree, unified logs, `nettop`/`tcpdump`, or a local mock server
- prefer observation over patching; if you force a branch or return value in LLDB, label it hypothesis-test only

Required note shape:
`static clue -> breakpoint/telemetry -> observed caller args/state -> side effect or rejection -> artifact path`.

## 4. Crash To Code Path

For every `.ips`:
- check `procName` first; harness procName is root-cause only, not Gate-0 proof
- map fault image and offset back to a function/selector caller
- CONFIRM the de-slide, don't trust it: de-sliding a runtime PC to a static address is subtraction, but subtract the KERNELCACHE slide (not the kernel slide — they differ by a segment), and a wrong base or stale build silently lands you on a different-but-plausible instruction. Confirm the site independently — take the faulting instruction's exact 32-bit encoding (little-endian on disk), count its occurrences in the image; unique + at your de-slid offset = beyond argument. If a single instruction recurs (ldr/str/mov appear thousands of times), widen to a 2–3-instruction contiguous window until the byte pattern is unique.
- decode the faulting instruction: load/read, store/write, branch/call, PAC/auth failure, null deref
- identify whether attacker input controls pointer, size, index, selector, path, or object lifetime
- preserve Binary Images, OS build, SIP state, and default-runtime evidence

If the boundary victim lacks register detail, build an in-process lab to recover control, then reproduce the minimized trigger in a distinct victim.

## 5. Instrumentation Limits

Hardened runtime and SIP can strip or block loader tricks. DYLD environment variables, interposition, and shims are useful lab probes only when default runtime permits them. Do not use them as final proof unless the real attack path has the same default runtime conditions.

## 6. Non-Conclusion Discipline

When evidence stays observational, write directly:
- what was observed
- what was not proven
- which runtime check would be needed
- whether the lead is deferred, dead, or needs a new method

Never turn a target profile, decompiler hypothesis, endpoint string, or lab-only branch flip into a submission claim.
