---
name: mobile-auto-re-orchestrator
description: >-
  Orchestrates an authorized, evidence-driven Android or iOS reverse-engineering loop across APK/IPA intake,
  real-device screen reading and controlled taps, mitmproxy traffic capture, logcat/device logs, JADX/IDA static pivots,
  FairPlay and ARM64/LLDB pivots, Frida ground-truth vectors, and a mandatory 1:1 expected-versus-actual verification gate.
  Use when an agent must operate a test device end to end instead of only running isolated reverse-engineering tools.
---

# Mobile Auto-RE Orchestrator SOP

This skill turns separate mobile tools into one auditable loop. It does not claim that arbitrary apps can be
fully automated without human authorization. Login, OTP, CAPTCHA, payment confirmation, destructive actions,
and unknown high-risk business decisions require an explicit human checkpoint.

The unit of work is a **correlation** identified by `correlation_id`. A correlation is complete only when the
same user journey has linked target-artifact identity, screen evidence, network evidence, static location,
dynamic ground truth, and a passing 1:1 verification record.

For an iOS target, read [the complete iOS full-flow reference](./references/ios-full-flow.md) before Phase 1.
It covers the IPA/FairPlay gate, embedded-framework rechecks, iOS Certificate Trust Settings, NSURLSession pinning,
Objective-C/Swift and LLDB ground truth, and the platform boundary. The summary below is shared orchestration logic;
the iOS reference is the authoritative iOS procedure.

## Non-Negotiable Rules

1. Confirm written authorization, target package/bundle ID, test account, and allowed data scope before touching the device.
2. Start read-only: inventory the target, device, package, process, and visible screen before tapping anything.
3. Prefer accessibility selectors over coordinates. Coordinates are allowed only after the screen tree fails, and the screenshot must be recorded.
4. One meaningful UI action produces one evidence event. Capture before and after screenshots when the transition matters.
5. Never send whole APKs, whole logcats, whole captures, or multi-GB traces to the model. Freeze a small window around the correlation.
6. Do not declare a signature, token, encryption routine, or protocol field reconstructed unless `expected == actual` in the recorded verification event.
7. If the user has **not** specified an analysis strategy for obfuscated native code (OLLVM CFF/MBA, runtime string encryption, or custom VMP bytecode), **prioritize `Unicorn` emulation and `Frida` dynamic tracing (`Interceptor` / `Stalker`) first** to capture live inputs, outputs, RNG/time sources, and hot sub-functions before doing heavy static de-obfuscation.
8. If the evidence bus reports incomplete, stop and report the missing stage. Do not fill gaps with plausible guesses.
9. Re-authentication and consent gates stay with the human. An agent may prepare the action, but must not silently impersonate the user.

> **Script Path Rule**: Resolve `./scripts/evidence_bus.py` relative to this `SKILL.md` (or `skills/mobile-auto-re-orchestrator/scripts/evidence_bus.py` from the repository root).

## Platform Boundary

- Android full dynamic flow requires an authorized Android target visible to ADB/Frida plus the host-side tools in
  the `android-auto-re` profile.
- iOS full dynamic flow requires macOS/Xcode, an authorized test device, and either an approved jailbroken
  `frida-server`, an authorized Gadget-injected test build, or equivalent instrumentation. Ordinary non-jailbroken
  App Store installs do not automatically meet this condition.
- Windows and Linux may perform IPA/Mach-O static triage, but must not claim iOS dynamic evidence.

## Evidence Bus

Use the bundled standard-library script:

```bash
python skills/mobile-auto-re-orchestrator/scripts/evidence_bus.py init \
  --root evidence/case-001 \
  --case-id case-001 \
  --target target.apk \
  --scope "authorized enterprise security audit"
```

Record each stage with the same `correlation_id`:

```bash
python skills/mobile-auto-re-orchestrator/scripts/evidence_bus.py append \
  --root evidence/case-001 \
  --stage artifact \
  --kind apk-baseline \
  --correlation-id journey-login \
  --file target.apk \
  --data package=com.example.app \
  --data sha256=<target-sha256>
```

Ingest screenshots and small exported captures so the case stays self-contained:

```bash
python skills/mobile-auto-re-orchestrator/scripts/evidence_bus.py append \
  --root evidence/case-001 \
  --stage screen \
  --kind screenshot \
  --correlation-id journey-login \
  --file artifacts/login-before.png \
  --ingest \
  --summary "Login form after tapping account tab"
```

For the final gate, record exact strings or hashes:

```bash
python skills/mobile-auto-re-orchestrator/scripts/evidence_bus.py append \
  --root evidence/case-001 \
  --stage verification \
  --kind exact-match \
  --correlation-id journey-login \
  --data expected=<captured-wire-value> \
  --data actual=<standalone-python-output>

python skills/mobile-auto-re-orchestrator/scripts/evidence_bus.py validate \
  --root evidence/case-001
```

`validate` exits `0` only when one correlation contains all six correlated stages and at least one passing
verification with non-empty, exactly equal `expected` and `actual` values. It exits `1` for incomplete evidence or
hash mismatch. It exits `2` for malformed case/event JSON.
Every file-backed event is SHA-256 checked; changing an ingested screenshot, capture, or hook log invalidates the case.
These hashes are file-integrity records, not a signature over `events.jsonl`; protect or archive the evidence
directory with separate access controls when provenance against a malicious local editor is required.

## Phase 0: Intake and Scope Gate

Collect without attaching to the app:

- APK/IPA path, SHA-256, package/bundle ID, version, ABI, minimum OS, and signer or FairPlay state.
- Host OS, `python install.py --device-info --json`, device serial, transport, OS version, and root/jailbreak status.
- Written authorization, permitted accounts, allowed domains, and data classes that must not be copied.

Android intake may use package metadata and the APK signer (`apk_packer_detector.py`). iOS intake must run
`python <ios-macho-re-dir>/scripts/macho_ipa_triage.py Target.ipa --json`; `cryptid=1` blocks static
decompilation. The helper scans **both** the main executable and every embedded `Frameworks/*.framework` binary
(and extracts `capture_hints` for domain filtering). If the target is currently on an iPhone with `cryptid=1`
(or if the user did **NOT** supply a decrypted `.ipa` path), **default to dumping it automatically via Frida**
using `skills/ios-macho-re/scripts/frida_dump_ipa.py --bundle-id <bundle_id> -o Target.ipa --json` (zero-SSH,
Roothide/Rootless/Rootful safe; see `./references/ios-full-flow.md` Step 0.5) and re-verify
`any_fairplay_encrypted == false` before opening IDA/Ghidra. Append the result as `artifact`. If no authorized target
is visible, stop with the device inventory instead of inventing a device, bundle ID, or process.

## Phase 1: Screen and Process Baseline

Mount the applicable `mobile-auto-re` profile (either the unified built-in **`muscrcpy-mcp`** server `mcp_servers/MuScrcpy/mcp_bridge.py` / `http://127.0.0.1:18099/mcp`, or modular third-party MCPs):

- **Unified Built-in Stack (Recommended for Android & Jailbroken iOS)**: `muscrcpy-mcp` (`muscrcpy_list_devices`, `muscrcpy_screen_observe`, `muscrcpy_device_act`, `muscrcpy_proxy_control`, `muscrcpy_android_cert_and_proxy`, `muscrcpy_clear_cache`, `muscrcpy_traffic_list`, `muscrcpy_traffic_detail`, `muscrcpy_traffic_diff`, `muscrcpy_ws_frames`, `muscrcpy_traffic_replay`, `muscrcpy_rewrite_rules`, `muscrcpy_frida_probe`, `muscrcpy_install_package`) + `jadx-mcp-server` (Android) or `ida-pro-mcp` / `lldb-mcp` (iOS).
- **Modular Android Profile**: `mobile-mcp`, `adb`, `frida`, `mitmproxy-mcp`, `jadx-mcp-server`.
- **Modular iOS Profile**: `mobile-mcp` (or `ios-re-mcp` + `muprobe_agent:8099`), `frida`, `mitmproxy-mcp`, `ida-pro-mcp`, `lldb-mcp`.

Use `muscrcpy_screen_observe` (or `mobile-mcp`) to read the current screen / foreground state and screenshot. Record:

- Screenshot and accessibility summary as `screen`.
- PID, package/bundle ID, foreground activity or app state, device serial, and process start time as `data`.

Android: use ADB to collect only the target PID, foreground package/activity, package metadata, and a short log
window. iOS: collect `frida-ls-devices`, `frida-ps -Uai`, bundle ID, executable path, main module base, and
iOS/simulator/jailbreak/Gadget state. Do not treat a screenshot title or unverified OCR as the package or bundle ID.
Confirm it from structured device metadata or `Info.plist`.

## Phase 2: Controlled User Journey

Define a narrow journey such as "open account page, submit one harmless query, observe response". Before each tap:

1. Read the accessibility tree.
2. Select by stable text/resource ID when available.
3. Record the intended action and screenshot.
4. Perform one tap, swipe, or text input.
5. Wait for a stable UI state and capture the result.

Use a stable `correlation_id` such as `journey-account-query-01` for the whole journey. Coordinate taps require a
screenshot immediately before the tap and the accessibility failure reason in `data`.

Human checkpoint required for credentials, OTP, CAPTCHA, consent, payment, account deletion, or any action whose
effect cannot be reversed. Never automate around a security control by guessing codes or changing identity.

## Phase 3: Network Evidence

Start `MuProxy` (`muscrcpy_proxy_control` `action="start"`, supporting HTTPS/HTTP2 MITM, WebSocket single-frame dissection, same-port HTTP + SOCKS5, HTTP/3 `Alt-Svc` stripping, and Brotli/Protobuf decoding) or `mitmproxy-mcp` with a domain/process/time filter and a small capture window:

- **Android Root Fast-Path (`MuScrcpy` / `muscrcpy-mcp`)**: Run `muscrcpy_android_cert_and_proxy` (`action="install_system_ca"` and `action="set_proxy"`) to push the `MuProxy` CA into both `/system/etc/security/cacerts` and Android 14+ `/apex/com.android.conscrypt/cacerts` (including Zygote namespace propagation) and bind the device HTTP proxy (automatically falling back to `adb reverse tcp:8080 tcp:8080` -> `127.0.0.1:8080` if host firewall blocks LAN Wi-Fi proxy). Before cold-starting apps that cache HTTP/3 QUIC `Alt-Svc` tickets (Cronet/OkHttp), run `muscrcpy_clear_cache` (`target="android_app"`, `package_name=<pkg>`) and relaunch the app so traffic immediately negotiates TCP TLS through `MuProxy`.
- **Capture Controlled A/B/C Requests**: For the target endpoint capture at least three controlled requests:
  - A and B: same action a few seconds apart.
  - C: exactly one field changed, such as `page=1` to `page=2`.

Export a bounded request/response set, not the entire proxy history. Append `traffic` with:

- method, host, path, status, timestamp, request/response hashes;
- changing headers/body fields;
- start/end capture times and filter expression.

### Phase 3.5: Target Field Confirmation Gate

Run `http_packet_differ.py` (or `muscrcpy_traffic_diff` / AI Workbench `traffic_diff`) on the captured A/B/C requests to list all dynamic headers, static device-fingerprint headers, cookies, query keys, and JSON fields:

- **If the user already named the target field(s)** (e.g., `X-Sign`, `body.payload`): lock onto those exact fields and proceed to Phase 4.
- **If the user has NOT specified which field to reverse engineer**: present the candidate fields from `http_packet_differ.py` (with method, path, length, and encoding classification) and **ask the user to confirm which endpoint and field(s) to target** before heavy IDA/Frida analysis.

If transport is TLS-pinned or Flutter BoringSSL, pivot to `flutter-https-capture`; if it is native, pivot to
`anti-analysis-bypass` or `so-jni-triage`. On iOS, the human must explicitly enable the mitmproxy CA under
`Settings -> General -> About -> Certificate Trust Settings`; inspect `NSURLSession:didReceiveChallenge:completionHandler:`,
`SecTrustEvaluateWithError`, AFNetworking/Alamofire, and embedded framework trust stacks. Missing traffic stays
missing; never synthesize packet fields.

## Phase 4: Static Location

Search backward from exact wire strings: header names, error codes, endpoint paths, JSON keys, or signature prefixes.

Android with JADX:

- Search the exact header/body key.
- Locate OkHttp/Retrofit interceptors, `Request.Builder`, JNI entry points, or crypto call sites.
- Record class/method/overload, file and line, caller chain, and the exact search string.

iOS with IDA/Ghidra:

- Search `setValue:forHTTPHeaderField:`, `allHTTPHeaderFields`, endpoint constants, and xrefs.
- Run `macho_ipa_triage.py` against each relevant framework executable, not only the main app binary.
- Record image/framework, static function address, ASLR slide, demangled selector/symbol, and caller chain.

Append `static` with a bounded code slice or symbol reference. Do not dump a whole decompiled package.

## Phase 5: Dynamic Ground Truth

Attach only after the static boundary is identified. For a hash/cipher boundary, collect one complete vector:

- `raw_plaintext_hex` and readable canonical text;
- `key_hex`, `iv_hex`, nonce, and relevant flags;
- exact `expected_output` observed on the wire;
- PID, module base, hook target, script hash, and timestamp.

Use the matching `android-frida-hook`, `so-jni-triage`, `ios-macho-re`, or `protocol-sign-reconstruct` workflow.
Append `dynamic` with a small JSON/JSONL vector and the hook script SHA-256. If attach crashes the app, record the
crash window and pivot to `anti-analysis-bypass`; do not hide the failed attempt.

iOS ARM64 method arguments are `x0=self`, `x1=_cmd`, and `x2..x7=args`. Identify Swift static/direct dispatch
separately and hook native functions by module base plus offset. With LLDB, run `image list -o -f` and calculate
`runtime_address = static_address + aslr_slide`. Record PID, module base, hook target, ASLR slide, script hash,
plaintext, key/IV/nonce, expected wire output, and timestamp in `dynamic`.

## Phase 6: Verification Gate

Write a standalone deterministic implementation and run:

```python
expected = "captured wire value"
actual = compute_sign(sample)
assert actual == expected, f"Mismatch!\nExpected: {expected}\nActual:   {actual}"
```

Append the exact `expected` and `actual` strings to the `verification` stage. Failed attempts may remain in the
timeline as evidence, but completion requires at least one passing verification for that correlation.

Run `evidence_bus.py validate` and require:

```json
{
  "complete": true,
  "missing_stages": [],
  "verified_correlation_ids": ["journey-account-query-01"],
  "errors": []
}
```

If any field differs, return to traffic/static/dynamic analysis. Do not "normalize" the target output to make the
assert pass.

## Final Report Contract

Report only what the validated case proves:

1. Scope and target identity, including artifact SHA-256.
2. Device and process identity.
3. Controlled journey and exact UI actions.
4. Bounded traffic evidence and changing fields.
5. Static location with symbol/caller chain.
6. Dynamic vector and hook script hash.
7. Verification command and result.
8. Limitations: human checkpoints, anti-tamper boundaries, unobserved protocols, missing coverage, and failed attempts.

For iOS, the report must also state FairPlay state for the main executable and relevant frameworks, iOS device and
instrumentation mode, Objective-C/Swift boundary, LLDB ASLR slide when used, and whether the host was Darwin.

If the bus is incomplete, the final status is **INCOMPLETE**, not "probably solved".
