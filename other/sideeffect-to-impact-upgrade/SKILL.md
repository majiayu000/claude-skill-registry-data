---
name: sideeffect-to-impact-upgrade
description: Use for sandbox/TCC side effects, denied-baseline leaks, metadata-only disclosures, icon/thumbnail/FSEvents/CoreWLAN style findings, and draft packages that need stronger impact before red-team or packaging.
---

# Side Effect To Impact Upgrade

Use when an Apple component exposes paths, metadata, pixels, history, or state to a sandboxed/no-TCC caller.

## 1. Baseline
Prove direct access is denied:
- genuine signed App Sandbox app
- no TCC grants
- `sandbox_check` or `open/list/query` denial
- codesign entitlements captured

## 1a. Managed-Host Stop Gate
If the local managed shell blocks the delivery before the Apple component runs, stop local reshaping for that lead and record `transient-infra` / `retry-later` instead of trying another wrapper shape.

This gate applies when attack and benign inputs both fail before target parse with host-infra errors such as:
- `sandbox_apply` / `sandbox-exec` Operation not permitted
- LaunchServices `kLSNoExecutableErr` or App Sandbox rc 134/255 before user code
- `launchctl submit/bootstrap` denied or no launched service
- QuickLook/QLThumbnailGenerator cannot issue `com.apple.app-sandbox.read` for the input
- `ssh m2` or the required unsandboxed GUI/M2 lane is unavailable from the current sandbox

Next action must name the external-state delta: an unsandboxed GUI session, M2 runtime, signed App Sandbox app started outside the nested Codex seatbelt, or a new oracle that reaches the parser. Without that delta, pivot to another lead. Do not call the bug dead if prior evidence already shows a denied baseline or distinct-victim side effect; keep it HOLD/retry-later.

Opposite edge: if the Apple component does parse the attacker input, returns content-dependent output, or reaches a deeper component-specific error, continue normal mutation and impact upgrade. This gate is only for pre-target host-infra failures.

## 2. Exclude Benign Explanations
Run negative controls:
- attacker-supplied loopback value
- world-readable source
- stale cache
- generic icon/placeholder pixel
- same public API capability
- user-consented path

## 3. Upgrade Targets
Prefer strongest available impact:
- protected bytes over path names
- pixels revealing document/image content over generic thumbnails
- location/contacts/photos/mail/1Password/Keychain-derived state over app-owned metadata
- cross-container data from other apps
- TCC.db mutation or protected action if the primitive can write

## 4. Evidence Shape
`denied baseline -> Apple component side effect -> content-dependent output -> negative controls -> repeated clean run`.

Do not mention Target Flag negatives in Apple-facing report. If the finding is read-only, prove the read impact cleanly and keep flag classification internal.
