---
name: browser-sandbox-chain
description: Use for Safari, WebKit, WebContent, JavaScriptCore, GPU process, browser broker, or browser sandbox escape leads.
---

# Browser WebContent Chain

Goal: turn a Safari/WebContent primitive into sandbox escape, Target Flag, kernel path, or protected side effect. JSC-shell-only bugs are lab evidence, not final impact.

## 0. Admission gate — do not waste cycles without a seed primitive

If the lead is "convert a JSC addrof/fakeobj/RW primitive into WebContent impact" but NO seed JSC memory-corruption primitive exists on the current build, this is a **discovery** problem, not a conversion problem. Stop re-running the conversion preflight and redirect to one of:

- `appleworm-mem apple-cves leads -status needs-diff` for recent WebKit/JavaScriptCore CVEs, N-1 vs N diff.
- `appleworm-mem bounty-rank leads` for a WebKit/WebContent row with a concrete CVE or diff precondition.
- Structure-preserving fuzzing of `jsc` / `JavaScriptCore` with a bounded grammar, NOT blind mutation.

Record: `${MEM} observe -surface browser:WebContent -strategy jsc-primitive-conversion -outcome rejected -note "MIS-STAGED: no seed JSC primitive on <build>; redirect to JSC discovery/CVE-variant"`.

## 1. Victim Proof

Before exploit polishing, prove the trigger in shipping Safari/WebContent default runtime:

- victim process name and OS/Safari build
- URL/file/attachment delivery path
- crash, log, or side effect from WebContent/Safari, not only `jsc`
- minimized input and negative control

Use shell `jsc` only to understand the primitive; final evidence needs real browser reach. For local browser delivery, use `runner/harnesses/webkit-real-victim/` and the `webkit-source-hunt` §2.4 contract: dedicated Safari document, page-executed marker, payload hash/provenance, observer-before-trigger, and HOLD/self-boundary if the crashing `procName` is the harness/server/`jsc` instead of Safari/WebKit.

Concrete reach paths to test in order:

1. **File/HTML payload opened in Safari** — `file:///tmp/poc.html`, `<iframe>`, `<object>`, `<embed>`, `<img>` with malformed source, downloaded attachment.
2. **Preview/QuickLook WebContent** — `qlmanage -p poc.html` on a headless host only if explicitly allowed; otherwise use Safari save-as/WebArchive.
3. **Messages/Mail BlastDoor WebContent** — MIME part or `.webarchive` delivered to `com.apple.messages.NotificationExtension` / `Mail` (requires automation harness; document the exact delivery route).
4. **WebKit IPC fuzzing** — enumerate `WebKit::WebPage` / `WebProcessPool` IPC messages from `WebKit.framework` symbols and mutate a valid trace from MiniBrowser/Safari.

Derive IPC routes at runtime:
- `ipsw dyld symaddr WebKit.framework WebKit::WebPage::` and `WebKit::WebProcessPool::` message handlers.
- `xcrun dyldinfo -bind /System/Library/Frameworks/WebKit.framework/Versions/A/WebKit | grep -i ipc` for imported IPC dispatch tables.
- `strings /System/Library/Frameworks/WebKit.framework/Versions/A/WebKit | grep -E '^[A-Z][a-zA-Z0-9_]+::'` for message-name candidates.

## 2. Sandbox boundary check

A WebContent crash alone is NOT a sandbox escape. Prove the boundary crossed:

- Read `/System/Library/Sandbox/Profiles/com.apple.WebKit.WebContent.sb` for the relevant service/entitlement allowlist.
- Check `Sandbox::Profile` of the crashing WebContent process in the IPS (`seatbelt-profile` / `container`).
- Identify the broker/GPU/UIProcess service the primitive reaches: `com.apple.WebKit.WebContent`, `com.apple.WebKit.GPU`, `com.apple.WebKit.Networking`, extension points, LaunchServices, pasteboard, file broker.
- A pivot is only proven if the target process executes attacker-controlled bytes or returns protected data the renderer cannot directly access.

## 3. Primitive Ladder

Advance in this order:

- crash -> controlled read/write or logic side effect
- addrof/fakeobj/RW -> broker/GPU/UIProcess IPC pivot
- sandbox escape/protected side effect -> browser Target Flag
- browser escape -> kernel or device-class delivery when plausible

Do not package "WebContent code execution only" until sandbox escape or Target Flag conversion has been tried and recorded.

## 4. Reachable Pivot Map

Enumerate what the compromised context can actually talk to on the tested build:

- WebKit IPC routes and entitlements (derive, don't hardcode)
- GPU/media/process broker services
- LaunchServices, pasteboard, file broker, network, font/image/video decoders
- extension points reachable from Safari with default settings

Record blocked routes too; they become hard-wall evidence only after alternate shaping.

## 5. Known walls / false positives

- **JSC-shell-only crash** — no WebContent/Safari victim: HOLD/NEG.
- **Same-process WebContent crash without sandbox-profile crossing** — not a sandbox escape.
- **GPU-process-only primitive** — GPU sandbox may block further pivot; verify with a real GPU-process artifact.
- **Extension-process isolation** — Safari extension processes are separate; a content-script primitive must bridge to the app process.
- **Lockdown Mode / site isolation** — re-test with default Safari settings; hardened modes are not the default target.
- **No seed primitive on current build** — redirect to discovery, not conversion.

## 6. Evidence

Package evidence must contain:

- Safari/WebContent runtime artifact
- primitive classification and register/state proof where memory-safety
- sandbox profile or entitlement boundary crossed
- command sequence and build/run notes
- Target Flag result or explicit hard-wall note

## 7. The loop

Record each result:

```bash
${MEM} observe -surface browser:<proc> -strategy <primitive|pivot> -outcome <crashed|leaked|flagged|hold|rejected> -note "<victim proc + build + primitive/pivot reached + boundary crossed>"
```

On a blocked pivot:

```bash
${MEM} learn -surface browser:<proc> -claim "<which route is blocked + shaping tried + sandbox profile line>"
```

A blocked route is hard-wall evidence only after alternate shaping (load `push-harder`).

## 8. Evidence anchor

Validated prior win: `WKWebViewConfiguration initWithCoder` type-confusion (Pass-through decode of `userContentController` via bare `decodeObjectForKey`, no class pin) → WebKit LDR X0,[X19,#0x10] read of attacker-controlled NSNumber tagged pointer → commpage-user Target Flag capture on 25F80. Use it as a template for decoding/class-pin bugs but do not re-submit it.
