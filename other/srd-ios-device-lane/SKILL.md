---
name: srd-ios-device-lane
description: Use for SRD/iPhone/iOS/device-class leads, especially remote, wireless, browser, kernel, Target Flag, beta, or Lockdown Mode paths.
---

# SRD / iPhone Device Lane

Goal: move promising macOS or harness primitives into Apple’s higher-value device reward classes.

## 1. Device Proof

- Record device model, OS version/build, beta/public state, Lockdown Mode state.
- Trigger through the real delivery boundary: Messages, Safari, AirDrop, wireless, app sandbox, or physical access.
- Collect sysdiagnose, crash/panic logs, unified logs, and exact trigger command.
- Separate SRD-only instrumentation from production-device relevance.

## 2. Target Flag

If the category requires a Target Flag, run the real flag capture after the vulnerable path crosses into the victim. Same-process flag reads, custom-entitlement shortcuts, and synthetic values are invalid.

## 3. Multipliers

Run the same trigger on public release and beta when practical. For remote/browser/attachment/proximity surfaces, run Lockdown Mode disabled/enabled and preserve both transcripts.

## 4. Stop Condition

Do not call an SRD-only artifact submittable unless the report explains why the same vulnerable Apple code/path applies to stock targets, with a stock-equivalent artifact or a clear Apple-accepted SRD reproduction shape.
