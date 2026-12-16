---
name: beta-lockdown-differential
description: Use to attach Apple beta, regression, or Lockdown Mode multiplier evidence to an already real remote, browser, attachment, or proximity vulnerability.
---

# Beta And Lockdown Differential

Goal: add payout multipliers to a real bug without letting bonus hunting replace Gate-0 proof.

## 1. Base Bug First

Do not start here unless the lead already has or is one step from a Gate-0 artifact:

- distinct victim crash/panic/log, or
- protected side effect/readback, or
- Target Flag capture/hard-wall path

Bonus evidence never rescues static-only or same-process artifacts.

## 2. Beta Matrix

Run the same payload and harness on:

- current public release
- current public beta or developer beta available on the test lane

Record exact OS version/build, Safari/WebKit build if relevant, device model, SIP/Lockdown state, and identical command lines. Divergence is useful only when payload and environment are otherwise equivalent.

## 3. Lockdown Matrix

For Messages, Safari/WebKit, attachment parsers, fonts, image/video/document preview, AirDrop, wireless/proximity, and other protected surfaces:

- run Lockdown Mode disabled
- run Lockdown Mode enabled
- keep delivery path and payload identical
- capture settings proof, logs, and artifact in both states

If Lockdown Mode is not expected to cover the surface, say that and do not force the claim.

## 4. Upgrade Use

Attach the differential to the report only after the core report can already stand alone. The multiplier section should state what changed, exact builds, and why it changes reward class.
