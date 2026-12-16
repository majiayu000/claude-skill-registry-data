---
name: apple-intelligence-agentic
description: >
  Map and attack Apple Intelligence, Siri, App Intents, Shortcuts, and Core ML / Neural Engine
  surfaces on macOS/iOS. Use when a lead touches model-driven tool use, intent parsing, model
  file parsing, or any boundary where an LLM/agent influences an Apple daemon or app.
---

# Apple Intelligence / Agentic Attack Surface

Generic LLM red-teaming tools target cloud chat APIs. APPLEWORM cares about Apple code: where an attacker can influence a model or where a model can influence a privileged consumer across a real boundary.

## High-value boundaries

| Boundary | Attacker input | Privileged consumer | Typical primitive |
|---|---|---|---|
| **Siri intent parsing** | Voice/text command | `siriactionsd`, `assistantd`, target app's App Intents extension | Intent injection, parameter smuggling, auth bypass |
| **App Intents** | App-exposed action invoked by Siri/Shortcuts/Spotlight | Host app or its XPC helper | Missing caller authz, over-broad parameters, confused deputy |
| **Shortcuts / Automations** | Shortcut file, automation trigger, shared shortcut | `shortcutsd`, helper daemons | Arbitrary file write, sandbox escape, privileged XPC |
| **Apple Intelligence model output** | Prompt / image / text request | Writing Tools, Genmoji, Image Playground, semantic index | Parser bugs in output consumers, cross-app data leaks |
| **Private Cloud Compute** | Network request/response | Apple cloud endpoint + local enclave | Less reachable locally; focus on local deserialization of PCC responses |
| **Core ML / ANECompiler** | Malformed `.mlmodel`, `.mlpackage`, model cache | Neural Engine driver, `anecompiler`, `mlcompiler` | Model deserialization OOB, integer overflow, type confusion |
| **Vision / NaturalLanguage / Translation** | Image/text for on-device inference | Sandbox apps via framework API | Framework parser bugs reachable from sandbox |
| **Live Activities / widgets / notifications** | App-provided content | System UI / SpringBoard | Spoofing, persistence, cross-app leaks |

## Lead-quality rule

A jailbreak, prompt injection, or model-safety failure is **out of scope** unless it causes a real Apple victim across a boundary to:
- write a file the attacker cannot otherwise write,
- invoke an intent/XPC call with attacker-chosen parameters,
- leak protected data from another app or daemon,
- execute code in a higher-privileged process.

## Practical hunt shapes

1. **Intent parameter smuggling**  
   Find an App Intent that accepts a path/URL/identifier and passes it to a privileged helper without re-validating the caller. Example: a Shortcuts action that copies a file to an attacker-chosen path as root.

2. **Shortcut file deserialization**  
   A shared/shortcut file is parsed by `shortcutsd` or a helper. Look for `NSKeyedUnarchiver`, plist, or custom deserialization paths that trust file contents for paths, entitlements, or XPC endpoints.

3. **Model output → parser consumer**  
   Apple Intelligence generates content that flows into ImageIO, CoreMedia, PDF, or other parsers. A malformed generated image/frame could trigger a parser bug with higher privileges than the originating sandbox.

4. **ANECompiler / model cache poisoning**  
   A malformed model file compiled to a cache entry; a later privileged process loads the cache. Requires understanding the model IR and cache format.

## Required evidence

For any agentic lead, capture:
- The exact attacker-controlled input field.
- The real Apple consumer process that receives it.
- The boundary crossed (sandbox, privilege, IPC, model-output-to-parser).
- A denied baseline: the same action fails without the attacker influence.

## Fuzzing note

Model/parser fuzzing in this space must still satisfy `skills/appleworm-fuzzing-anchor-gate/SKILL.md`: identify the exact model/parser leaf, the trusted field, the coverage gap, and a structure-preserving mutator for the model/container format.
