---
name: ios-macho-re
description: >-
  End-to-end iOS IPA and Mach-O reverse engineering workflow for authorized security testing.
  Use when given an iOS bundle ID, installed app, .ipa, or Mach-O binary to check FairPlay cryptid across main and embedded frameworks,
  pull/verify an authorized decrypted IPA, auto-route tech stacks (ObjC, Swift, Flutter, UniApp, React Native Hermes, Unity IL2CPP),
  run Frida 17 iOS crypto/HTTP/pinning/anti-detect/runtime scripts, or compute LLDB/IDA ASLR slides.
  Do not use for Android APKs or .so libraries (use android-dex-unpacking or so-jni-triage).
---

# iOS IPA & Mach-O Reverse Engineering SOP

Never start static decompilation on an iOS binary without checking FairPlay encryption (`cryptid`) across **both** the main executable and every embedded `Frameworks/*.framework` binary, and always classify the app's real tech stack before writing hooks.

> **Script Path Rule**: All bundled helpers live in `./scripts/` relative to this `SKILL.md` (or `skills/ios-macho-re/scripts/` when running from the repository root). Resolve the absolute skill directory before invoking `python` or `frida -l`.

---

## Step 0: On-Device App -> Authorized Decrypted IPA Acquisition (When Starting From a Phone)

If the target app is currently installed on an authorized test iPhone rather than a local `.ipa` file:

1. **Preflight & Bundle ID Resolution (Read-Only)**:
   - Run `python install.py --device-info --json` (checks `frida-ls-devices` / `idevice_id` and iOS tooling readiness) and `frida-ps -Uai` (or `frida` MCP `list_applications`) to confirm the exact `bundle_id` and PID.
   - Confirm written authorization / device ownership before touching the target.
2. **Acquire Unencrypted / Decrypted IPA to Mac (`./work/<bundle_id>/Target.ipa`)**:
   - **Default Automatic Fallback Rule**: If the user did **NOT** provide a decrypted `.ipa` path, **immediately dump it from the authorized device via Frida over USB** instead of stopping to ask for manual export:
     - **Option A (Built-in Zero-SSH Frida 16/17 Dumper — recommended for Roothide / Rootless / Rootful)**:
       ```bash
       python3 <skill_dir>/scripts/frida_dump_ipa.py --bundle-id <bundle_id> -o ./work/<bundle_id>/Target.ipa --raw-main ./work/<bundle_id>/<Executable> --json
       ```
       (Matches the true executable via `NSBundle.mainBundle().executablePath()` so Roothide `systemhook-*.dylib` never tricks it, patches `cryptid=1` regions across main + embedded frameworks in memory, and needs zero SSH/`bagbak`/`scp`. Pass `--full` if all bundle assets are needed; match Mac Frida major version to device `frida-server`.)
     - **Option B (Authorized Dev / TrollStore / Unencrypted Build or External Dumpers)**: Use an unencrypted dev/TestFlight/TrollStore build, or `bagbak` / `frida-ios-dump` / `TrollDecrypt` when explicitly preferred.
   - **Mandatory Verification**: Immediately run Step 1 (`macho_ipa_triage.py --json`) and confirm `any_fairplay_encrypted == false` (`cryptid == 0` on main executable and required embedded frameworks) before opening IDA/Ghidra.

---

## Step 1: Mandatory Tech-Stack Router & FairPlay `cryptid` Gate (0.2s)

Run the bundled cross-platform IPA/Mach-O analyzer first (runs on **Windows, Linux, and macOS** using 100% Python stdlib — no Xcode `otool` required):

```bash
python <skill_dir>/scripts/macho_ipa_triage.py Target.ipa --json
```
- **Bundled CLI**: [macho_ipa_triage.py](./scripts/macho_ipa_triage.py)

Inspect four critical outputs:
1. **FairPlay `cryptid` Gate (Main + Every Embedded Framework)**:
   - `any_fairplay_encrypted == false` (`cryptid == 0`) -> Safe to load into `ida-pro-mcp`, `GhidraMCP`, `radare2-mcp`, or `ipsw`.
   - `any_fairplay_encrypted == true` (`cryptid == 1` on main executable or `encrypted_frameworks`) -> **STOP static decompilation.** Encrypted `__TEXT,__text` produces garbage pseudocode; obtain an authorized unencrypted test build or complete authorized decryption on BOTH the main binary and every flagged framework in `encrypted_frameworks`, then re-run `macho_ipa_triage.py --json`.
2. **Automatic App Tech-Stack Classification & Routing (`primary_stack` + `recommended_skills`)**:
   - **Flutter (`Flutter.framework` / `App.framework`)** -> Route to `flutter-https-capture` + `frida17_flutter_boringssl_bypass.js` (Dart AOT business logic lives in `App.framework`).
   - **UniApp / DCloud (`DCUniBase` / `Pandora` / `apps/__UNI__*`)** -> Route to `il2cpp-hermes-miniapp` (inspect `www/app-service.js` and DCloud bridges first).
   - **Unity IL2CPP (`UnityFramework` + `global-metadata.dat`)** -> Route to `il2cpp-hermes-miniapp` (checks `AF 1B B1 FA` magic to detect encrypted metadata).
   - **React Native Hermes (`.jsbundle` `C6 1F BC 03` HBC magic)** -> Route to `il2cpp-hermes-miniapp` (`engine_artifact_triage.py`, `hermes-dec`, and `RCT_EXPORT_METHOD` native bridges).
   - **Native Objective-C / Swift** -> Continue with Steps 2–5 below.
3. **Capture & Surface Hints (`capture_hints`)**:
   - Inspect `ats_exception_domains`, `url_schemes`, `app_extensions` (`PlugIns/*.appex`), and `recommended_transport` so you can propose an exact domain/path filter before starting packet capture.

---

## Step 2: Bundled Frida 16 & 17 iOS Practical Script Suite (`scripts/`)

All bundled iOS scripts strictly use Frida 17 `NativePointer` instance methods (zero removed `Memory.read*` APIs) and expose `rpc.exports` for live control during authorized testing:

| Script | Purpose | Typical Command |
| :--- | :--- | :--- |
| [frida_dump_ipa.py](./scripts/frida_dump_ipa.py) | **Zero-SSH Frida 16/17 FairPlay Memory Dumper (Roothide/Rootless/Rootful)**: automatically invoked when no decrypted `.ipa` path is provided; dumps main binary + encrypted frameworks from live memory (`cryptid -> 0`), handles Fat Mach-O slice offsets, outputs verified `.ipa` + optional `--raw-main` | `python3 <skill_dir>/scripts/frida_dump_ipa.py --bundle-id <bundle_id> -o Target.ipa --json` |
| [frida17_ios_runtime_inspector.js](./scripts/frida17_ios_runtime_inspector.js) | **Read-Only Runtime Audit & ASLR Mapper**: prints main binary + all embedded framework bases, `__TEXT` `vmaddr`-aware ASLR slides, live in-memory `cryptid`, plus `idaToRuntime` / `runtimeToIda` / `findClasses` / `listMethods` RPC helpers | `frida -U -F -l <skill_dir>/scripts/frida17_ios_runtime_inspector.js` |
| [frida17_ios_network_and_pinning.js](./scripts/frida17_ios_network_and_pinning.js) | **Plaintext HTTP Hook Capture & Native TLS Pinning Helper**: traces `NSURLSession` (`dataTask`/`uploadTask`/`downloadTask`) requests/bodies and `NSMutableURLRequest` headers (`setValue:`/`addValue:`/`setAllHTTPHeaderFields:`), with toggleable `SecTrustEvaluateWithError` / `SecTrustEvaluate` / `nw_tls_create_peer_trust` / `AFSecurityPolicy` pinning helper | `frida -U -f <bundle_id> -l <skill_dir>/scripts/frida17_ios_network_and_pinning.js` |
| [frida17_ios_crypto_tracer.js](./scripts/frida17_ios_crypto_tracer.js) | **CommonCrypto & Security Auto-Tracer ("算法自吐")**: captures `CCCrypt`, streaming `CCCryptorCreate`/`CreateWithMode`/`Update`/`Final`/`Release`, one-shot & streaming `CC_MD5`/`CC_SHA*`, `CCHmac*`, `CCKeyDerivationPBKDF`, and `SecKeyEncrypt`/`Decrypt`/`SecKeyCreate*` with algorithm-accurate IV previews & caller offsets | `frida -U -f <bundle_id> -l <skill_dir>/scripts/frida17_ios_crypto_tracer.js` |
| [frida17_ios_anti_detect.js](./scripts/frida17_ios_anti_detect.js) | **iOS Jailbreak & Anti-Debug Probe / Helper**: defaults to non-destructive `MODE = "probe"` (switchable to `"bypass"` via RPC on authorized jailbroken test devices); covers `ptrace(PT_DENY_ATTACH)`, `sysctl(P_TRACED)`, `stat`/`lstat`/`access`/`faccessat`/`fopen`, `NSFileManager` (`fileExistsAtPath:` / `:isDirectory:`), `canOpenURL`, `_dyld_get_image_name`, and ARM64 inline `svc #0x80` scanning | `frida -U -f <bundle_id> -l <skill_dir>/scripts/frida17_ios_anti_detect.js` |

---

## Step 3: Static Symbol & Dispatch Triage (ObjC vs Swift)

> **Default Strategy for Obfuscated / VMP Native Routines**: If the user has **NOT** specified which tool/approach to use when tackling obfuscated C/C++/Swift functions (OLLVM CFF/MBA, runtime string decryption, or custom VMP like `metasec_ml`), **prioritize `Unicorn` emulation and `Frida` (`Interceptor` / `Stalker` / memory snapshot) FIRST** to capture exact VMP/crypto entrypoints, RNG/timestamp inputs, and plaintext buffers, then pivot back to IDA/Ghidra with those anchors.
>
> **Real-Device `arm64e` Frida & Unicorn Guardrails**:
> - **Major-version parity & device pinning**: Ensure Mac `frida` major version matches device `frida-server` (e.g., `16.x` <-> `16.x`, not `17.x` <-> `16.x`) and pass explicit UDID when multiple USB devices are connected.
> - **Avoid RPC timeouts / crashes**: Never hook hot APIs (`snprintf`, `NSString stringWithUTF8String:`), never enumerate all `ObjC.classes × $ownMethods` or `ObjC.chooseSync` blindly, and never hook mid-function instruction offsets on `arm64e`; hook real function entries only and guard dereferences (`__DATA` vptrs can lie past `__TEXT` `mod.size`).
> - **Bridge table + Unicorn shortcut**: For VMP SDKs, locate the native bridge table via static Mach-O parsing, hook those small real helper entries via Frida to dump plaintext/keys, and emulate self-contained OLLVM helpers directly in **Unicorn** on Mac with stubbed `malloc`/`memset`/buffer helpers.

Even stripped iOS binaries retain rich runtime metadata:

1. **Objective-C Classes & Selectors**:
   - Inspect `__DATA,__objc_classlist`, `__RODATA,__objc_methname`, and `__DATA,__objc_selrefs`.
   - ARM64 `objc_msgSend` ABI:
     - `X0` = `self` (`id` receiver object or `Class` meta-object)
     - `X1` = `_cmd` (`SEL` C-string selector, e.g. `"signRequestWithParams:timestamp:"`)
     - `X2 .. X7` = explicit method arguments `arg1 .. arg6`
2. **Swift Targets**:
   - Check `swift*` sections (`__TEXT,__swift5_types`, `__swift5_fieldmd`, `__swift5_proto`).
   - Demangle symbols (`xcrun swift-demangle` or IDA/Ghidra Swift demangler). Pure Swift `struct` and `final` methods use **direct static dispatch** (not `objc_msgSend`), requiring native `Interceptor.attach(mod.base.add(offset))` — use `frida17_ios_runtime_inspector.js` (`idaToRuntime` / `runtimeToIda`, which automatically uses `__TEXT.vmaddr` `0x100000000` for main executables vs `0x0` for embedded frameworks!).

### Universal Targeted Objective-C Method Tracer
```javascript
if (ObjC.available) {
  const clsName = "TargetNetworkManager";
  const selName = "- signWithDictionary:secretKey:";
  const Cls = ObjC.classes[clsName];

  if (!Cls || !Cls[selName]) {
    console.log(`[!] ${clsName}[${selName}] not found`);
  } else {
    Interceptor.attach(Cls[selName].implementation, {
      onEnter(args) {
        const receiver = new ObjC.Object(args[0]);
        const sel = ObjC.selectorAsString(args[1]);
        const param1 = args[2].isNull() ? "nil" : new ObjC.Object(args[2]).toString();
        const param2 = args[3].isNull() ? "nil" : new ObjC.Object(args[3]).toString();
        console.log(`\n[+] ${receiver.$className} ${sel}\n    arg0: ${param1}\n    arg1: ${param2}`);
      },
      onLeave(retval) {
        const ret = retval.isNull() ? "nil" : new ObjC.Object(retval).toString();
        console.log(`    => return: ${ret}`);
      }
    });
  }
}
```

---

## Step 4: iOS Network Capture & SSL Pinning Triage

When capturing iOS HTTPS traffic (`mitmproxy` / `Charles` / `Reqable` with trusted root profile enabled in *Settings -> General -> About -> Certificate Trust Settings*):

1. **Specify Target Filter First**: Use `capture_hints.ats_exception_domains` or the user's target domain/path so unrelated Apple/analytics traffic is excluded.
2. **Native `NSURLSession` / `AFNetworking` / `Alamofire` Pinning**:
   - Load [frida17_ios_network_and_pinning.js](./scripts/frida17_ios_network_and_pinning.js) to capture plaintext pre-TLS requests, pinpoint `setValue:forHTTPHeaderField:` / `setAllHTTPHeaderFields:` callers, and diagnose/handle `SecTrustEvaluateWithError`, `SecTrustEvaluate`, `nw_tls_create_peer_trust`, and `AFSecurityPolicy`.
3. **Cross-Platform Engines inside `Frameworks/`**:
   - Rely on `macho_ipa_triage.py` `primary_stack` output: switch to `flutter-https-capture` (TUN/VPN + `frida17_flutter_boringssl_bypass.js`) when `Flutter.framework` is detected, or inspect custom BoringSSL (`libcronet.framework` / `TTNet`) directly in IDA/Ghidra.

---

## Step 5: LLDB (`lldb-mcp`) ASLR Slide Formula

When debugging live with `debugserver` + `lldb` (`FYTJ/lldb-mcp-server` or `stass/lldb-mcp`):
1. Run `image list -o -f` in LLDB (or inspect startup output of `frida17_ios_runtime_inspector.js`) to obtain the runtime ASLR slide:
   - `[  0] 0x0000000004a1c000 /private/var/containers/Bundle/Application/.../TargetApp` -> `slide = 0x4a1c000`
2. Convert IDA/Ghidra static address (`0x1000284ac` for main executable with `__PAGEZERO` `0x100000000`; or raw offset `0x284ac` for an embedded framework whose static `__TEXT` base is `0x0`) to runtime address:
   - `runtime_addr = static_addr + slide` -> `br s -a 0x104a444ac`
3. Inspect ObjC registers at breakpoint: `po $x0` (self), `x/s $x1` (selector), `po $x2` (first argument).

---

## Verification Gate
- `macho_ipa_triage.py Target.ipa --json` confirms `any_fairplay_encrypted == false` before citing IDA/Ghidra pseudocode.
- If reconstructing an API field or signature, hand off captured ground-truth vectors to `protocol-sign-reconstruct` and verify `assert actual == expected`.
