---
name: apktool
description: Decode and rebuild Android APKs the user owns with Apktool. Use when the user says use apktool, apktool, decode apk, decompile apk, unpack apk, rebuild apk, inspect AndroidManifest, or debug their own Android package resources/smali. Do not use for piracy, license bypass, or cracking third-party apps.
---

# Apktool (own APKs only)

[Apktool](https://github.com/iBotPeaches/Apktool) decodes an Android `.apk` into near-original resources + smali, then rebuilds after edits. Site: https://apktool.org

This skill is for **the user's APKs** (apps they build, debug, localize, or have written permission to inspect). It is not for piracy, paid-app cracks, license stripping, or malware distribution.

## Hard gates

1. Confirm the APK is theirs (built from this workspace, their Play/internal build, or they state they have rights). If it is a random third-party paid app, **stop**.
2. Do not add piracy, license bypass, or signature-spoofing steps.
3. After rebuild, a debug-signed APK is only for **their** device/emulator testing.

## When to run

| User says | Do |
|---|---|
| `use apktool`, decode this apk | `apktool d` into a project folder, then summarize manifest + res |
| Inspect strings / layouts / permissions | Decode, then Read `AndroidManifest.xml` and `res/` |
| Change a resource and rebuild | Edit decoded tree, `apktool b`, note they must sign |
| Crack / remove ads / unlock premium | Refuse |

## Prerequisites

Java 8+ (`java -version`). Install notes: [install-windows.md](install-windows.md).

Confirm:

```powershell
apktool --version
```

If missing, install the jar + `apktool.bat` and put them on PATH (do not copy into `C:\Windows` unless the user wants that).

## Decode

```powershell
apktool d path\to\app.apk -o path\to\decoded-app
```

Useful flags: `-f` force overwrite output dir, `-s` skip smali (resources only, faster).

After decode, read first:

- `AndroidManifest.xml` - package, components, permissions
- `apktool.yml` - version, compression, sdk
- `res/values/strings.xml` and `res/layout/` as needed
- `smali/` only when debugging **their** bytecode; keep notes high-level (class/method names), not a cracking guide

APK is a zip of compiled resources. Unzipping alone leaves binary XML/`resources.arsc`. Apktool is what makes them editable.

## Rebuild

```powershell
apktool b path\to\decoded-app -o path\to\app-unsigned.apk
```

The output is **unsigned**. For their own sideload test they must sign with **their** debug or upload keystore (Android `apksigner` / `jarsigner`). Do not use stolen keys. Do not document how to fake another app's signature.

If the build fails on resources or framework, they may need `apktool if framework-res.apk` **from a device/image they own** - ask before pulling system frameworks.

## Report back

- Package name, min/target SDK, permissions that matter
- What was changed (file paths)
- Rebuild output path and that signing is still required
- Do not dump entire smali trees into chat
