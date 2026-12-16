---
name: cynthion-usb
description: Drive the Cynthion r1.4 on the live M2 to serve mutated USB descriptors and endpoint bytes to macOS USB parsers. Use for USB device-served parser Gate-0 work when the Cynthion preflight passes. Covers autonomous hardware rules, backend setup, same-host reliability, loopback traps, and evidence requirements.
---

# Cynthion USB Harness

`device-served-parser` finds the parser shape. This skill fires the runtime artifact using the Cynthion attached to the live M2. Without a victim-side artifact, a USB lead is HOLD and never a submission.

## Autonomy Rule

Hardware does not imply assisted. Run Cynthion work autonomously when all of these are true:

- The required resource is present in `config/lab-resources.yaml` and the preflight below passes.
- The run is bounded by `./bin/appleworm-mem verify-gate -- <cmd>` and has cleanup.
- No human action is required during the run.
- The experiment is not expected to panic/reboot the host. Panic-class kernel/IOKit/driver work must use `verify-vm` or an explicitly isolated target.

Mark the lead assisted/HOLD only when assistance is actually required: physical replug or PROGRAM button, cable movement, pairing/trust/unlock, GUI consent, paid entitlement, separate host setup, or a host-risky action that cannot be isolated.

## M2 Tooling State

Preflight facts:

- `/usr/bin/python3` imports `cynthion` 0.2.5, `facedancer`, and `apollo_fpga` 1.1.1. Homebrew Python does not have the needed Cynthion module.
- This Facedancer install selects the Moondancer backend with `BACKEND=cynthion`. Do not use `BACKEND=moondancer`; in this version `MoondancerApp.appropriate_for_environment("moondancer")` returns false and can fall through to the misleading HydraDancer autodetect failure.
- **Only live `IOUSBHostDevice` enumeration counts.** `ioreg -l` may contain stale or transport-layer entries for the Cynthion (`Product = "Facedancer"`, Vendor ID `7504` / `0x1d50`, Product ID `24923` / `0x615b`, serial `276585df30c460de`) even when the board is not actually enumerated as a usable USB device. Always check `ioreg -p IOUSB -l -w0` or `pyusb` for the live `1d50:615b` device.
- The `apollo` CLI is installed via Homebrew (`/opt/homebrew/bin/apollo`). Do not use `/usr/bin/python3 -m apollo`; `/usr/bin/python3` resolves to Xcode python, which lacks the `apollo` CLI module.

Run the deterministic preflight before leasing or running USB hardware work:

```bash
scripts/cynthion-preflight.sh
```

The script checks, in order:

1. `/usr/bin/python3` has `cynthion`, `facedancer`, `apollo_fpga`.
2. `ioreg -p IOUSB` shows the expected VID/PID/serial as a live `IOUSBHostDevice`.
3. `apollo info` returns within 15 s.
4. `cynthion.Cynthion()` opens within 15 s and reports `supports_api("moondancer")` plus `BACKEND=cynthion` appropriateness.

It exits `0` only when the board is software-driveable. Any other exit means stop and record the typed blocker below.

## Auto-Recovery (Software-Only)

APPLEWORM can attempt bounded software recovery before escalating to a human:

```bash
scripts/cynthion-auto-recover.sh
```

This tries, in order:

1. Return immediately if `cynthion-preflight.sh` already passes.
2. Reap stale `usb_desc_fuzz/facedancer/apollo/cynthion` Python processes.
3. `apollo force-offline` with a 15 s timeout.
4. `pyusb dev.reset()` on the specific `1d50:615b` device, but only if it is still enumerated.

If it prints `RECOVERED_BY_*` and exits `0`, re-run `cynthion-preflight.sh` and proceed. If it prints `NEEDS_PHYSICAL_RECOVERY` and exits `1`, stop all autonomous USB work and follow the recovery checklist below. Never loop the recovery script.

Safety limits:

- Do not reset the whole USB bus or unload kernel drivers on the live M2; that would drop other devices.
- Do not run destructive reflash commands while Apollo handoff is unresponsive.
- If the board is not enumerated as an `IOUSBHostDevice`, no software command can bring it back.

## Failure Signatures and Recovery

Current blocked state observed on M2, 2026-07-22:

- **Absent live enumeration**: `ioreg -p IOUSB` shows no `Facedancer`, `Cynthion Project`, or live `1d50:615b` `IOUSBHostDevice`. `pyusb` only finds the unrelated Apple `Debug USB` (`05ac:1881`). Stale `ioreg -l` transport-layer entries for the Cynthion may still exist; they do not mean the board is usable.
- **Apollo langid error**: `apollo info --force-offline` fails with `ValueError: The device has no langid`. Apollo cannot read the descriptor; the control MCU is wedged.
- **Apollo handoff timeout**: `apollo force-offline` fails with `USBTimeoutError: Handoff request failed`. The Apollo stub cannot be promoted to full control.
- **PyUSB reset timeout**: a direct `pyusb` `dev.reset()` on `1d50:615b` times out (`Errno 60`).
- **HydraDancer fallback**: `facedancer` autodetect falls through to HydraDancer and prints `FacedancerApp failed to autodetect any Facedancer devices.` This happens when the Cynthion has the analyzer/Facedancer gateware loaded (Apollo in stub mode) instead of the Moondancer emulation gateware that the `BACKEND=cynthion` path needs.

Treat any of the above as `transient-infra/cynthion-control-plane`. Do not retry the target run, do not interpret target behavior, and do not run destructive reflash commands remotely while handoff is unresponsive.

Recovery checklist (pick the first that restores preflight exit 0):

1. **Run software auto-recovery once**: `scripts/cynthion-auto-recover.sh`. If it succeeds, continue. If it fails, do not loop it.
2. **Physical PROGRAM-button reset**: hold the PROGRAM button on the Cynthion while briefly pressing RESET (or unplug/replug), then release PROGRAM. Re-run `scripts/cynthion-preflight.sh`.
3. **USB power cycle**: unplug the Cynthion from the M2 for 10 s, plug back into a direct USB-C port (no hub/dock). Re-run preflight.
4. **Host reboot** (last-resort, interrupts live hunter/overseer): rebooting the M2 power-cycles the USB controllers and has recovered the Cynthion when the control plane was wedged. Use only when the above are impractical.
5. **Separate control host**: connect the Cynthion to a Raspberry Pi or other host, flash the Moondancer/Facedancer gateware there, then return it to the M2.
6. **Reflash gateware once communication is restored**: with Apollo answering normally, run `apollo info` to confirm, then `cynthion flash --force` or the documented `facedancer`/`moondancer` flash target for r1.4.

Record the exact recovery action and result with `feedback observation` so ranking learns not to credit phantom USB runtime positives.

## Running

Use the salvaged kit in `usb-rce/` or a lead-specific producer. Always run under the verify lock:

```bash
./bin/appleworm-mem verify-gate -- env BACKEND=cynthion /usr/bin/python3 usb-rce/usb_desc_fuzz.py --case <N>
```

For lead-specific scripts, keep the same interpreter and backend:

```bash
./bin/appleworm-mem verify-gate -- env BACKEND=cynthion /usr/bin/python3 <producer.py> <bounded-seconds>
```

Capture the victim side separately while the producer is alive:

- Crash or panic IPS with the vulnerable Apple victim/driver/parser on the faulting thread.
- dtrace/kernel log line showing the privileged leaf executed attacker bytes.
- IOKit readback such as `usb-rce/wtotallength_poc.c`, but only if the bytes returned are not attacker-supplied loopback.

## Same-Host Reliability

The Cynthion control host and the victim are both the M2. This can trigger libusb/Moondancer control timeouts, especially after a failed emulation disconnect. If one run times out, first record it as `transient-infra`, then require a physical replug/PROGRAM-button reset, a separate control host, or standalone gateware before retrying. Do not turn a same-host timeout into a target negative.

## Loopback Trap

Bytes the attacker's Cynthion put on the wire are not a leak. A device-served info leak must show bytes the attacker provably could not supply: kernel pointers, other-process heap, adjacent kernel heap residue, or true uninitialized memory. Cross-reference every claimed leaked byte against the exact producer payload.

For the `wTotalLength` class, Apple's prior rejection was correct: padded `0xCC` readback only proves macOS returned bytes the device sent. A real resubmission needs the short-packet condition plus victim-side bytes past the sent payload, for example bytes 74..199 after a 74-of-200 phase-3 response.

## Gate 0

- `ldr` at the faulting PC is an OOB read/info-leak candidate; `str` is a write candidate. Do not title a read as a write.
- `FAR=0` is NULL-deref DoS and NEG unless there is a separate security effect.
- Distinct victim evidence is required. The producer may create malicious USB traffic; the proof must be in the Apple victim/driver/parser or in victim-side readback of non-attacker bytes.

## Write-Back

Use `feedback action|observation` around non-trivial hardware runs. Then record:

```bash
./bin/appleworm-mem observe -lead <slug> -surface device-served:usb -strategy <field> -outcome <crashed|leaked|hold|parsed> -evidence <ips-or-log> -note '<exact victim artifact or exact blocker>'
```

Use `crashed`/`leaked` only for Gate-0 evidence. Use `hold` for a runtime-positive primitive without packageable victim proof. Use `parsed` for clean parser reach or lab-control blockers, paired with a `feedback observation -failure-class transient-infra` when the blocker is the lab/control plane.
