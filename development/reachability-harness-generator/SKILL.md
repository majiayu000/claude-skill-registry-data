---
name: reachability-harness-generator
description: Use when a static or library lead needs conversion into a stock target runtime artifact through QuickLook, Spotlight, XPC, Mach, LaunchServices, TCC, daemon, or parser reachability.
---

# Reachability Harness Generator

Goal: turn static reach, standalone library crashes, and same-process labs into Gate-0 artifacts from a real Apple victim.

## 1. Boundary First

Name the boundary before coding:

- file auto-processing: QuickLook, thumbnails, Spotlight, Mail/Messages preview, icon services
- local IPC: XPC, Mach/MIG, LaunchServices, tccd, configd, sharingd, rapportd
- sandbox/TCC: denied baseline, protected data/action, app container proof
- device/proximity: AirDrop, AWDL, BLE, USB/Thunderbolt descriptor, attachment delivery

If no boundary exists, keep the lead as a lab primitive and chain component.

## 2. Harness Shape

Generate a harness directory with:

- producer: creates attacker-controlled input only
- trigger: invokes the stock consumer or delivery path
- observer: captures logs, crash/panic IPS, sysdiagnose, unified logs, side-effect readback
- negative control: valid input or denied public API baseline
- manifest: maps each output file to the claim it proves

The crashing or leaking `procName` must be the Apple victim for boundary claims.

## 3. Parser Lab Use

In-process labs are allowed for root cause and control:

- dlopen framework/bundle
- force software decode path when possible
- install SA_SIGINFO handler for FAR/register decode
- classify read versus write and attacker control

Lab evidence supports exploitability; it does not replace distinct-victim reach.

## 4. Package Readiness

Before red-team, require:

- exact build command and run command
- runtime artifact path
- OS version/build from artifact
- SIP/default-runtime state
- denied baseline for data/action claims
- Xcode App-Sandbox project and codesign entitlements for sandbox-reach claims
