---
name: app-bundle-sandbox-escape
description: Hunt sandbox escapes where a first-party Apple app bundle (Maps, Mail, Messages, Notes, Safari, etc.) exposes a privileged XPC/entitlement/URL/scheme surface that a malicious sandboxed app can abuse to act outside its container.
---

# app-bundle-sandbox-escape

## 1. Invariant

**A sandboxed malicious app reaches a privileged interface inside a first-party Apple app bundle or its helper; the interface performs a security-sensitive action on behalf of the caller without verifying that the caller is entitled to the result, allowing the sandboxed app to read, write, or execute outside its container.**

The bug is not a memory-corruption primitive in the bundle's parser — it is a permissions/entitlement/confused-deputy mistake in an XPC service, extension, URL handler, or file-provider surface.

## 2. Derive-don't-hardcode

Find the next instance by enumerating the privileged surfaces Apple app bundles export to the sandbox, then checking whether each surface re-validates the caller:

- List Mach services / NSXPC interfaces exported by first-party apps: `plutil -p /System/Applications/<App>.app/Contents/Info.plist | grep -i mach`, `strings` / `class-dump` on the app binary for `NSXPCListener` / `xpc_connection`.
- Look for **entitlement-checked but caller-agnostic helpers**: a method named `_entitledForOperation:` or `_checkEntitlement:forIdentifier:` that resolves every operation to the same coarse entitlement (see `known-walls` "decorative label parameter" anti-pattern).
- Look for **URL scheme / universal link handlers** that process attacker-supplied URLs or file paths in a privileged process (`Maps`, `Mail`, `Messages`, `Notes`).
- Look for **file-provider / sharing extensions** that resolve a caller-supplied identifier to a path outside the sandbox.
- Look for **XPC endpoints returned to sandboxed callers** that the caller can then use to issue further privileged requests.

Concrete anchor: CVE-2026-64738 fixed in `Maps` on macOS Tahoe 26.6 — component `Maps`, impact "A malicious app may be able to break out of its sandbox", description "A permissions issue was addressed with additional restrictions".

## 3. Gated-vs-ungated differential

The safe sibling path validates the caller's identity or entitlement for the specific resource being accessed. The vulnerable path either:
- checks only that the caller is a local app without matching the requested resource to the caller's container,
- trusts a caller-supplied bundle-ID / path / token without an audit-token check, or
- reuses a coarse entitlement across operations that should be separately gated.

## 4. Trigger surface / reach

Attacker model: an App-Store-class sandboxed app (`com.apple.security.app-sandbox = true`, no special entitlements).

Reach paths:
- Send an XPC message to a Mach service exported by the target app bundle (e.g., `com.apple.Maps.*`).
- Open a URL with a scheme registered by the target app from the sandboxed app.
- Trigger a Share/Action/QuickLook extension or file-provider extension hosted in the target app.
- Place a file in a shared location and ask the target app to open/import it.

The **distinct victim** is the target app process or its XPC service; the artifact is a unified log or file-system trace showing that victim read/wrote/deleted outside the sandboxed caller's container on the caller's behalf.

## 5. Gate-0 Verify

Required artifact:
- A real sandboxed app (Xcode App-Sandbox target or `sandbox-exec` App-Sandbox-equivalent profile) causes a distinct victim process (e.g., `Maps`, `Mail`, `mapspushd`, a Maps XPC service) to access a file or resource outside the sandboxed app's container.
- Unified logs showing the responsible process and the path outside the container.
- Differential: show that the same sandboxed app cannot access that path directly (EPERM / sandbox violation).

Static reach or a return code is not proof. A crash in the sandboxed app itself is not proof. The action must cross the sandbox boundary via a distinct victim process.

## 6. Known walls

- **Memory-safety-only audit of the app bundle.** A parser overflow inside the app is a separate class; this skill is for permission/entitlement/XPC confusion. Do not fold one into the other.
- **Self-to-self reach.** If the sandboxed app and the target app are the same process (e.g., the app hosts its own extension), it does not prove a sandbox escape.
- **No direct path denied baseline.** A sandbox escape claim requires proof that the direct path is denied to the same sandboxed process.
- **Target Flag confusion.** Most sandbox escapes do not modify TCC.db; mark `target_flag=not_applicable` unless the primitive actually writes TCC state (then load `apple-target-flags`).

## 7. The appleworm-mem loop

After each run:
- Win: `${MEM} observe -surface app-bundle-sandbox-escape -strategy <app>-<interface> -outcome escaped -novel -note "<victim> accessed <path> on behalf of sandboxed <caller>; direct access denied"`.
- Wall: `${MEM} learn -surface app-bundle-sandbox-escape -claim "<app>: <interface> dead on <build>; classes NOT attempted: <...>; reason different class cannot live: <...>"`.

Also load `sandbox-tcc-bypass` for TCC/privacy side-channel reads and `path-traversal-file-read` for directory-path confusion; this skill covers the app-bundle entitlement/permission class specifically.
