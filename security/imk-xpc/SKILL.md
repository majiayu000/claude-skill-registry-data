---
name: imk-xpc
description: Component dossier for the IMK (InputMethodKit) XPC endpoint-registry hijack — a RUNTIME-PROVEN system-wide keylogging primitive. Load when working this lead toward submission, or when auditing inputmethodkit / imklaunchagent. The bug is proven end-to-end; the residual is packaging (real App-Sandbox .app + denied baseline). Also records the loop's fabricated-victim FP so it is never resubmitted.
---

# imk-xpc — IME endpoint hijack → system-wide keylogging (PROVEN)

**The bug (runtime-proven on M5 26.5.1):** an unprivileged process overwrites the system IME XPC endpoint for `com.apple.inputmethod.SCIM` via `com.apple.inputmethodkit.setxpcendpoint` — a mach service the **stock `application.sb` allows (L625)** with **NO caller auth in `imklaunchagent`**. Real victim apps (TextEdit / Terminal / System Settings) resolve the endpoint via `getxpcendpoint` and run their full `IMKXPCServerProxy` session through the attacker, who decodes their keystrokes.

**PROVEN (not theoretical):** 334 real cross-app characters captured (literal chars decoded, e.g. `byek`/`kuni`; scrubbed). The unlock was returning the **all-events mask** from `recognizedEventsWithReply:` (it had defaulted to `0x3` = mouse-only, which silently dropped key events). Self-driving repro via `TISSelectInputSource` + `CGEventPost`. Harness: `/tmp/imk_runtime/`; evidence: `~/imk_finding_evidence/`.

**Tier B/C+.** Residual to ship: (1) a real **App-Sandbox `.app`** as the attacker (RoE — Apple wants the Xcode App-Sandbox target), (2) the **denied-baseline / §10 differential** (show a non-IME process cannot otherwise read these keystrokes; show the endpoint overwrite is what unprivileged callers cannot legitimately do).

**⚠ Do NOT submit the loop's draft.** APPLEWORM draft `1782641479` is a fabricated-victim FP: it hardcodes the string `"password"` over an INVENTED protocol and fails Gate-0 (loopback). The REAL bug above is the submittable one — build the packaging on the runtime-proven primitive, not the draft.

Source memory: `project_imk_xpc_endpoint_registry_injection`.

<!-- @inventory XPC endpoint registry|imklaunchagent,IME host|IMK setxpcendpoint|xpc/spoof|spoofed-injection|runtime-trace|unentitled com.apple.inputmethodkit.setxpcendpoint (application.sb L625)|KEYLOGGING PROVEN; no caller auth; residual=real App-Sandbox .app + denied baseline. dossier:imk-xpc -->
