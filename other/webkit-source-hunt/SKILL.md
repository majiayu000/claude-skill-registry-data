---
name: webkit-source-hunt
description: Hunt memory-safety bugs, races, type confusions, and logic flaws in WebKit, JavaScriptCore, WebContent, GPU process, and related browser internals from source-level analysis through reproducible runtime artifact.
---

# webkit-source-hunt

Goal: find reproducible vulnerabilities in WebKit / JavaScriptCore / WebContent / GPU process source code and turn them into Apple Security Bounty submissions. This skill covers both race conditions (main thread vs worker, shared graphics state, IPC lifetime) and non-race bugs (type confusion, UAF, OOB, logic flaws) discovered by reading source, diffing commits/CVEs, or probing APIs.

## 0. Admission gate — do not start from a blank page

A WebKit source hunt needs a concrete seed. Pick one of:

1. **Recent WebKit/JavaScriptCore CVE or Bugzilla fix** — diff N-1 vs N and look for incomplete fixes, sibling call sites, or analogous patterns in nearby functions. Use `appleworm-mem apple-cves leads -status needs-diff` or research-intel rows naming WebKit.
2. **Observed crash in shipping Safari/WebContent** — a DiagnosticReport, ASan trace, or fuzzer crash that points to a WebCore / JSC / GPU-process leaf. Do not chase `jsc` shell-only crashes unless they are the seed for a browser repro.
3. **Source-level race hypothesis** — a shared mutable object accessed from more than one thread without a single lock (e.g., `PathCG` scratch context, `ImageBuffer`, `IOSurface`, `GraphicsContext` state).
4. **API probe result** — a structure-preserving JS/DOM harness produced an anomaly (exception, side effect, memory spike) that source analysis can explain.
5. **Privacy/proxy side-effect differential** — a Safari/WKWebView feature sends DNS or network traffic outside the configured proxy/Private Relay while ordinary page loads stay proxied. Route this to `skills/webkit-proxy-privacy-leak/SKILL.md`; the artifact is server/DNS/proxy logs, not a crash.

If none of the above exist, redirect to CVE-variant or build a structure-preserving JS probe; do not hand-audit hundreds of source files without a grounded lead.

Record: `${MEM} observe -surface browser:WebContent -strategy webkit-source-hunt -outcome rejected -note "MIS-STAGED: no CVE diff, crash seed, or race hypothesis for <target>"`.

### 0.1 APPLEWORM sanitizer / Fuzzilli lead intake

Use `${MEM} webkit-leads scan` to ingest ASan, TSan, Fuzzilli, race-probe, or stock WebContent/GPU/Safari crash artifacts into `data/learning/webkit_sanitizer_leads.jsonl`. The ledger row is a candidate only: it records artifact sha256, source type, signal class, victim class, top frame, source revision, target build, disassembly anchors, and sibling-variant hints.

Promotion rules:

- **ASan / TSan**: detection evidence. Reproduce in stock Safari/WebContent/GPU default runtime before any ready or bounty claim.
- **Fuzzilli / `jsc` shell**: engine seed. Port to WebContent/Safari and keep HOLD until a distinct Apple browser victim consumes the input.
- **Stock `.ips` WebContent/GPU/Safari crash**: good seed, still not complete. Root-cause the leaf, classify the primitive, and attempt impact/Target Flag or document a complete hard wall.

Every sanitizer lead must write a source/disassembly note before mutation:

```text
WEBKIT_SOURCE_DISASM_ANCHOR
lead: <webkit-sanitizer:...>
artifact_sha256: <sha256>
top_frame: <WebCore/JSC/WTF/WebKit symbol>
pattern_kind: refcount-lifetime-window|unlocked-shared-state|trusted-length-index|dynamic-type-assumption|faulting-frame-attribution
trusted_field: <length/count/index/type/lifetime/lock field>
disasm_signatures: <exact guard/sink signatures observed or required>
variant_axes: <owner class, message family, field offset, decoder type, thread pair, or type family>
variant_scope: <sibling call sites, class family, or N-1/N guard diff>
stock_victim_target: Safari/WebContent/GPUProcess default runtime
```

Reject any cycle that mutates before naming the trusted field, treats sanitizer output as proof, or skips the sibling variant search around the anchored function.

### 0.2 Disassembly pattern library

Use the queue row's `conversion_contract.pattern_kind`, `trusted_field`, `variant_scope`, and the WebKit lead's `disasm_signatures` / `variant_axes` as the working contract. Do not replace them with prose-only intuition.

- **refcount-lifetime-window**: look for release/deref/teardown or async callback cleanup before a later `ldr`/`blr`/`objc_msgSend` from the same receiver or backing store. A strong N-1/N confession is a new `WeakPtr`, `CheckedPtr`, `RefPtr`/`protectedThis`, `ensureProtected`, or retain-before-dispatch guard. Variant axes: owner class, IPC message family, GC/finalizer, detach/teardown ordering, WebContent-to-GPU handoff.
- **unlocked-shared-state**: look for a newly added `WTF::Lock`, `Locker`, `LockHolder`, `os_unfair_lock`, `pthread_mutex`, `dispatch_assert_queue`, or `isMainThread` guard. The sibling must share the same field offset, graphics/canvas resource, queue/thread pair, or GPU resource owner and must lack the covering guard.
- **trusted-length-index**: look for newly added compare/bounds branches, checked arithmetic helpers, overflow-high-half checks, or size-exact validations before allocation, copy, vector access, or decoder downcast. The trigger mutates only the named count/length/index/type relation while keeping the resource grammar accepted.
- **dynamic-type-assumption**: look for newly added `StructureID`, `classInfo`, `typeInfo`, `jsDynamicCast`, `jsCast`, checked downcast, or decoder enum/class validation before a butterfly, vtable, field, or Objective-C/C++ call sink.
- **faulting-frame-attribution**: first decode the faulting instruction and classify it into one of the families above. Generic `EXC_BAD_ACCESS` is not enough to mutate.

Variant hunting rule: promote a sibling only when the patched side's added guard signature and the candidate sibling's unguarded sink share a typed data shape (lifetime, concurrency, type, arithmetic, allocation/copy, or indirect-call sink). Do not promote siblings just because symbols share a basename, namespace, or component.

## 1. What to hunt for in source

### 1.1 Race conditions (same-process, multi-thread)

WebContent runs attacker JS on the main thread and in Workers; the GPU process and painting threads add more concurrency. Race candidates share this shape:

- **Shared mutable graphics state** used without one lock for the whole operation:
  - `PathCG` scratch `CGContext` (`PathCG::strokeContains`, `PathCG::strokeBoundingRect`).
  - `GraphicsContextCG` state cached in `CGGState`.
  - `ImageBuffer`, `IOSurface`, `ShareableBitmap` refs passed across threads.
- **Main-thread layout vs worker canvas**:
  - SVG layout / `getBoundingClientRect` / `offsetWidth` forcing `strokeBoundingRect`.
  - `OffscreenCanvas` worker calling `isPointInStroke`, `fill`, `stroke`, `drawImage`.
- **JSC concurrent compiler / GC / Wasm**:
  - JIT code patching while concurrent GC walks the heap.
  - Wasm GC type checks vs optimized code assumptions.
- **IPC lifetime**:
  - `WebKit::WebPage` / `WebProcessPool` message handlers using objects after async dispatch.
  - GPU-process shared textures released while WebContent still renders.

Derive by finding two attacker-reachable functions that touch the same object/field from different threads. The fix (added lock, copy, thread-affine check) is often the confession; diff N-1 vs N.

### 1.2 Non-race memory-safety / logic bugs

- **Type confusion in decode/init**: `initWithCoder`, `decodeObjectForKey`, keyed archives, bare `CFPropertyList` or `NSKeyedUnarchiver` without class pins. WebKit and Safari spawn many decode paths.
- **UAF / use-after-move**: object lifetime in IPC callbacks, `RefPtr`/`WeakPtr` misuse, GC finalizers.
- **OOB in parsers**: HTML/CSS tokenizer, font/ICU/regex engines, media formats inside WebKit (not the same as standalone codec parsers).
- **Logic gaps**: missing permission checks on `postMessage`, `BroadcastChannel`, `ServiceWorker`, `WebLock`, `FileSystem` APIs; confused deputy via `WKURLSchemeHandler` / custom protocols.
- **IPC message-validation completeness**: a `MESSAGE_CHECK` that validates only a decoded root object but not recursive children, depth/count bounds, object ownership/context, validator annotations, or state-conditional bypasses. For UIProcess and every sibling boundary, derive the receiver census from current `*.messages.in` files and compare every WebContent-dispatched message against its handler checks.
- **Privacy/proxy policy gaps**: page-triggered features that construct network operations outside the normal page-loading path and fail to inherit `WKWebsiteDataStore.proxyConfigurations` or Safari Private Relay policy. Examples to use as anchors, not final targets: DNS prefetching, WebAuthn Related Origin Requests, and WebTransport.

### 1.3 Where to read

Focus files by class:

- `Source/WebCore/platform/graphics/cg/` — CoreGraphics wrappers (`PathCG`, `GraphicsContextCG`, `ImageBufferCG`).
- `Source/WebCore/rendering/` — layout, paint, SVG.
- `Source/WebCore/html/canvas/` — Canvas/OffscreenCanvas.
- `Source/WebCore/workers/` — Worker / Worklet threading.
- `Source/JavaScriptCore/` — JIT, GC, Wasm runtime.
- `Source/WebKit/WebProcess/` — IPC, page lifetime.
- `Source/WebKit/UIProcess/` and `Source/WebKit/UIProcess/*.messages.in` — the sandboxed WebContent-to-UIProcess receiver boundary. These receivers are `MESSAGE_CHECK`-gated and may be symbol-invisible in shipping dyld caches, so anchor by normalized source-path cstrings when symbols are absent.
- `Source/WebKit/GPUProcess/` — GPU/media IPC.

Use `git log --oneline -S <symbol>` or `git log -p -S <lock>` to find recent changes around a suspicious symbol.

### 1.4 Rotate cross-process receiver sets

When a message-validation diff pass audits one WebKit process boundary, enumerate and audit the sibling receiver sets in the same pass: `Source/WebKit/UIProcess/*.messages.in`, `Source/WebKit/WebProcess/*.messages.in`, `Source/WebKit/NetworkProcess/*.messages.in`, and `Source/WebKit/GPUProcess/*.messages.in`. Record coverage per receiver set; completing one process lane must not close the class-wide coverage cell.

## 2. Build / run tooling

### 2.1 ASan WebKit build (detection)

A local ASan build catches double-free, UAF, and heap-buffer-overflow deterministically inside WebContent:

```bash
cd /path/to/WebKit
./Tools/Scripts/set-webkit-configuration --asan
./Tools/Scripts/build-webkit --only="Everything up to MiniBrowser" \
    ENABLE_WK_LIBRARY_MODULE_VERIFIER=NO OVERRIDE_ENABLE_MODULE_VERIFIER=NO
```

Run PoC in built `MiniBrowser`:

```bash
open -n /path/to/WebKit/WebKitBuild/Release/MiniBrowser.app --args --url http://127.0.0.1:PORT/poc.html
```

Disable background throttling so the race loop keeps running when the window is not frontmost:

```bash
defaults write org.webkit.MiniBrowser PageVisibilityBasedProcessSuppressionEnabled -bool false
defaults write org.webkit.MiniBrowser HiddenPageDOMTimerThrottlingEnabled -bool false
```

ASan output lands in the WebContent DiagnosticReport `.ips` and in `log show` under the `libclang_rt.asan_osx_dynamic.dylib` sender.

### 2.2 TSan / MTE for races

- **TSan** (`--tsan`) is expensive but will flag data races directly. Use it for the final confirmation of a suspected race, not for broad exploration.
- **MTE** on M5 / M4 Pro catches use-after-free and OOB with tag faults. Treat MTE crashes as a starting point; the bounty artifact still needs non-MTE M2 reproduction (§2a) to prove controlled corruption.

### 2.3 Stock Safari verification

ASan catches bugs that stock Safari may silently tolerate. A finding is not ready until it also reproduces in **shipping Safari default runtime** (or a credible boundary process like WebContent in a real app). If ASan fires but stock Safari does not, the bug may still be real but harder to exploit, or it may be an ASan-only false shape. Keep mutating the trigger and watch `~/Library/Logs/DiagnosticReports` for `com.apple.WebKit.WebContent` crashes.

### 2.4 Real browser-victim harness pattern

Use `runner/harnesses/webkit-real-victim/` when converting a WebKit/WebContent lead from source, ASan, `jsc`, MiniBrowser, WKWebView, or a short external demo into stock browser evidence. The local HTTP server is only a producer and telemetry sink; it is never the victim.

Required shape:

1. Serve the minimized payload over `127.0.0.1` and record `run_id`, attempt index, payload sha256, macOS build, Safari version, and WebKit bundle version before navigation.
2. Start the observer before the trigger: `/mark` page telemetry, `~/Library/Logs/DiagnosticReports` crash collection, and any unified-log or side-effect watcher needed by the lead.
3. Drive Safari with a dedicated new document via AppleScript, or drive a real WKWebView host that still puts the trigger in `com.apple.WebKit.WebContent` / GPU / Networking. Do not use `open -a Safari <url>` as the oracle.
4. Carry a positive control and an in-page `positive-control-script-executed` marker in the same run. If the marker is absent, every negative result from that run is `invalid-command`, not a Safari negative.
5. Treat only `Safari`, `com.apple.WebKit.WebContent`, `com.apple.WebKit.GPU`, or `com.apple.WebKit.Networking` crash/readback/log artifacts as browser-victim candidates. If `procName` is the harness, local server, `jsc`, MiniBrowser-only lab, or custom app process, record HOLD/self-boundary until the payload fires in a distinct Apple browser victim.

Permission or prompt-state bugs need the same contract plus a denied baseline: first prove the default prompt or denial appears for the benign/control path, then prove the malicious path changes protected state, returns protected data, or suppresses a required prompt in the real browser/UI-process boundary.

Privacy/proxy bugs need a network denied-baseline: first prove a normal page request uses the configured proxy/Private Relay, then prove the suspect feature emits a run-id-tagged DNS query or connection directly from the device path. Use `webkit-proxy-privacy-leak`.

## 3. Race harness pattern

Use the reusable `runner/harnesses/webkit-race-probe/` template or build an ad-hoc HTML/JS racer:

1. **Main-thread pressure**: force layout/paint/style recalc on the race target (`getBoundingClientRect`, `offsetWidth`, mutating SVG/Canvas attributes in a tight loop).
2. **Worker pressure**: one or more Workers running `OffscreenCanvas` or heavy path operations on the same underlying graphics object (`isPointInStroke`, `stroke`, `fill`, `drawImage`).
3. **Pathological input**: long/complex paths, dash arrays, large line widths, rapid attribute mutation to maximize time inside the leaf function.
4. **No contrived scheduler** — rely on natural thread scheduling pressure from the loops. CPU load should be high but do not pin to a single core or inject artificial `sched_yield` patterns (§3b).

When the crash comes, capture:

- WebContent crash `.ips` or ASan trace.
- Faulting thread name (`WebCore: Worker`, `com.apple.main-thread`).
- Stack showing both sides (e.g., main thread in `strokeBoundingRect` and worker in `strokeContains`).
- Reproducibility rate and OS/Safari/WebKit build.

## 4. From crash to submission

### 4.1 Prove distinct victim and boundary

- Crash must be in `com.apple.WebKit.WebContent` (or GPU/Networking process), not the harness.
- Show real delivery: Safari, ` WKWebView`, Mail/BlastDoor WebContent, QuickLook WebContent, etc.
- For 0-click boundaries (Mail preview, Messages, AirDrop WebContent), document the exact route.

### 4.2 Root cause

Write a short source-level explanation:

- Which shared object is accessed concurrently.
- Which two (or more) attacker-reachable code paths touch it.
- Which lock/copy/ordering assumption is missing.
- Why the fix (if known) is incomplete or where siblings remain.

Include disassembly or source snippets with line numbers from the checked-out WebKit tree.

### 4.3 Target Flag or hard wall

A race crash alone is not a submission until impact is proven. Drive toward:

- Controlled read/write or PC (Apple Target Flag).
- Sandbox-profile crossing (read/write outside WebContent sandbox).
- A clear hard wall: repeated crash with no control path, or the primitive is bounded by a guard that cannot be bypassed with current shaping.

Read `skills/apple-target-flags/SKILL.md` and `skills/apple-verify-gates/SKILL.md` before claiming a Target Flag.

## 5. Known walls / false positives

- **`jsc` shell-only crash** — not a WebContent finding. Reproduce in browser.
- **ASan-only, stock Safari clean** — possible detection artifact or timing that never wins in production. Mutate the trigger or downgrade to `hold`.
- **MTE tag-fault only on M5** — needs non-MTE M2 reproduction for memory-corruption control proof (§2a).
- **Same-process self-corruption** — if the harness constructs a fake object and calls the leaf directly, it is not a submission until a distinct Apple victim process receives attacker input across a real boundary.
- **Contrived scheduler** — single-core pinning, artificial sleeps, or `sched_yield` patterns that do not reflect default runtime are §3b violations.
- **No shared-state overlap** — two threads running independent code paths is not a race; show they touch the same field/object without synchronization.

## 6. Evidence package

A WebKit source-hunt submission should include:

- `apple/poc/` — minimized HTML/JS PoC plus any helper server/run script.
- `apple/evidence/` — crash `.ips` or ASan trace, source/disasm root-cause note, reproducibility matrix (builds/OSes tested).
- `apple/REPORT.md` — source-level analysis, fix/sibling analysis, impact, Target Flag result or hard-wall reasoning.
- `apple/EVIDENCE_MANIFEST.txt` — bijective list linking each claim to its artifact.
- `COMPLETENESS.txt`, `REDTEAM_CHECKLIST.txt`, `QA_STATUS.json` per `skills/apple-submission-report/SKILL.md`.

## 7. The loop

Record every attempt:

```bash
${MEM} observe -surface browser:WebContent -strategy webkit-source-hunt -class <race|uaf|type-confusion|oob|logic> -outcome <crashed|leaked|flagged|hold|rejected> -note "<build> <target function> <thread pair> <artifact>"
```

On a blocked pivot:

```bash
${MEM} learn -surface browser:WebContent -claim "<which lock/fix prevents race + alternate shaping tried>"
```

A blocked route is hard-wall evidence only after alternate shaping (load `push-harder`).

## Engine-parity rule — a Safari negative after a WKWebView positive is a harness bug until proven otherwise

Safari and WKWebView run the SAME WebKit engine. If a behaviour reproduces in WKWebView, the prior is strongly that Safari does it too. A Safari result that contradicts a WKWebView positive is therefore evidence about YOUR HARNESS first, and about WebKit only after the harness is cleared. Treat it as `invalid-command`, not as a negative result, until the page is proven to have loaded.

This cost a live finding on 2026-08-07 and nearly buried it. The ServiceWorker `application/octet-stream` -> HTMLDocument confusion fired cleanly in WKWebView (`wkprobe`), then appeared NEGATIVE in Safari across two runs, and was on the verge of being written off as WKWebView-only. It was not: the host had **58 tabs open**, and `open -a Safari <url>` handed the URL to an existing overloaded window that never navigated. Driving a dedicated new window instead reproduced it every time — including at top level, which is the strongest impact shape:

```
SCRIPT_EXECUTED case=n_html       top=false   <- positive control
SCRIPT_EXECUTED case=sw_passthru  top=false   <- iframe
SCRIPT_EXECUTED case=sw_passthru  top=true    <- TOP-LEVEL navigation
```

### Required Safari harness shape

Never use `open -a Safari <url>` as a navigation oracle. Use a dedicated new document and confirm arrival:

```zsh
/usr/bin/osascript <<'OSA'
tell application "Safari"
  make new document with properties {URL:"http://127.0.0.1:PORT/"}
  activate
end tell
OSA
```

- A dedicated new window also leaves the operator's existing tabs untouched.
- Require an in-page load marker (a `/mark` or `/hit` beat from the driver page) before trusting ANY negative. No marker means the page never ran; that is a harness failure, not a result.
- Always carry a positive control in the same run (here `n_html`). If the control did not fire, every negative in that run is void.

### Before recording a browser negative

1. Did the positive control fire in the SAME run?
2. Did an in-page marker prove the driver page executed?
3. Was the page opened in a dedicated new window, not handed to an existing one?
4. If it fires in WKWebView but not Safari, has 1-3 been re-checked in a clean window?

Only after all four may a Safari-vs-WKWebView divergence be recorded as a real engine difference — and even then it is a finding in its own right (WKWebView embedders lacking a protection Safari has), never a reason to drop the lead.

Evidence anchor: `work/leads/yield_apple-cve-cve-2026-28871-macos-26-4-webkit/evidence/` rounds 9-10 on Safari 27.0 (26A5388g), receipts in `/tmp/r10_srv.log` + `r10.json.hits`; `X-Content-Type-Options: nosniff` fully mitigates and must be stated in any report.
