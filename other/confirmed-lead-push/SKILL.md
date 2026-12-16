---
name: confirmed-lead-push
description: Convert static leads with a concrete disasm anchor into packaged, submission-ready Apple bug reports. Enforces boundary-crossing reproduction, artifact capture, and parallel packaging tracks so concrete primitives do not rot in memory files.
---

# Confirmed-lead push discipline

Use this skill once a vulnerability has a concrete disasm anchor + a plausible trigger path. The goal is to convert static leads into packaged, submission-ready Apple bug reports instead of letting them sit in memory files.

## Do not drop the lead

- A concrete primitive (trusted length/count/index from attacker input reaches copy/alloc/loop/divisor) is submission-grade, not "info" or "maybe".
- If runtime reproduction is blocked by one dependency (KDC, VM, debugger, hardware), escalate or find a local substitute; do not deprioritize without a hard-wall write-up.
- When multiple leads exist, run the reproduction/packaging tracks in parallel via subagents or background tasks.

## Reproduction checklist

1. Build the smallest trigger that crosses a real Apple boundary (network, USB, IPC, file, mount, etc.). Self-corruption in a harness is not proof.
2. Log every protocol step; fix verifier/auth/length errors iteratively until the victim accepts the payload.
3. Capture the crash/panic/exfil evidence. Kernel bugs: `.panic`/`.ips`. User bugs: crash report + sample. Network bugs: pcap + server log.
4. Verify the artifact matches the disasm anchor (register values, fault address, function offsets).

## Packaging checklist

1. Self-contained source + build/run script + Xcode/CLI wrapper if feasible.
2. Report with exact version, addresses, bad values, impact, and fix suggestion.
3. Evidence files named by date/time: panic log, server log, pcap, screenshots.
4. Final zip in `~/Downloads/` and a copy in the project submission directory.
5. Open the report in Sublime Text for review before sending.

## Apple submission notes

- Keep portal replies under 5000 characters; attach technical detail.
- macOS reproduction evidence is preferred over iOS panic logs.
- If the bug is a device/network-served kernel OOB read/write, treat it as high/critical payout regardless of whether a full chain exists.
