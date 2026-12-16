---
name: wireless-proximity-chain
description: Use for AWDL, AirDrop, BLE, Wi-Fi, Continuity, sharingd, wirelessproxd, rapportd, bluetoothd, or other proximity-triggered Apple daemon/parser leads targeting the high-value wireless proximity reward class.
---

# Wireless Proximity Chain

Goal: nearby attacker-controlled radio/proximity data reaches Apple-delivered code without user interaction and produces application-processor control, Target Flag path, or a strong primitive.

## 0. Admission gate — prove the lab resource first

Wireless/proximity leads are hardware-gated. Do not run a target trigger until you have recorded ONE of the following admission deltas:

- **Owned peer/session connected** — a real Apple device or Cynthion/GreatFET-emulated peer paired/visible to the M2; record `peer-session-admission=1`, `owned_peer=<name/address>`, `consumer_route=<daemon>`, `artifact=<path>`, `ready=1`.
- **Lawful capture baseline** — a pcap/controlled radio exchange you legally captured from your own hardware; checksums preserved.
- **Local radio loopback** — CoreBluetooth virtual peer, AWDL loopback, or Cynthion replay path that feeds the daemon without an external target.
- **Build delta** — a fresh parser change in `IO80211Family`, `IO80211DriverKit`, `sharingd`, `wirelessproxd`, `rapportd`, or `bluetoothd` on the current build vs N-1.

If none exist, record a typed blocker and release the lead:

```bash
${MEM} feedback observation -lead <lead> -outcome wall -oracle-result 'no complete owned peer/session admission record exists' -failure-class transient-infra -failure-subtype session-absent -next-action retry-later -memory-write 'retry wireless/proximity row only with complete peer/session-admission record'
```

See `skills/device-served-parser/SKILL.md` and `skills/cynthion-usb/SKILL.md` for the analogous USB admission pattern.

## 1. Reach Proof

- Capture a legal baseline exchange.
- Identify Apple process parsing it: `sharingd`, `wirelessproxd`, `rapportd`, `bluetoothd`, AirDrop/Continuity helpers.
- Preserve checksums, lengths, frame order, and pairing/discovery state.
- Record packet capture plus unified logs.

Derive candidate frames at runtime rather than hardcoding:

1. Enumerate `IO80211Family` / `IO80211DriverKit` parse tables via `ipsw dyld symaddr` on the current build.
2. Enumerate `sharingd` OPACK handlers and `rapportd` browse/handoff handlers from symbols.
3. Map AWDL/NAN action frames, AirDrop identity/ask/answer, BLE advertisement/connection events, and Continuity message types.
4. Start from a valid decoded sample and mutate structure-preserving fields.

Cross-reference component dossiers for known reach paths and walls:
- `skills/rapportd/SKILL.md` — handshake and browse handlers.
- `skills/airdrop-sharingd/SKILL.md` — AirDrop OPACK, JP2 feature gate, hardware walls.

## 2. Mutation Discipline

No blind radio fuzzing. Mutate structure-preserving fields:
- length/count/index/type fields
- nested TLV sizes
- service/identity metadata
- transfer negotiation state
- compression/image/contact-card payloads after protocol framing is valid

## 3. Escalation Target

Crash is only a waypoint. Push toward:
- controlled read/write or non-null fault in Apple daemon
- daemon state confusion with protected data/action
- cross-process primitive into AP-side service
- Target Flag or kernel/userspace control chain
- **policy-state applier failure** — a proximity/delivery daemon that WRITES files (sharingd/AirDrop, share-sheet, companion sync) is also a `com.apple.quarantine` applier. Audit its apply call sites with `gatekeeper-complete-bypass` §2b; a file delivered without the quarantine flag is a Gatekeeper-class win with no memory corruption required (CVE-2024-54564 shape).

## 4. Evidence

Package only with:
- transmitter/replay command
- packet capture or frame log
- victim process artifact
- default config and proximity assumptions
- negative control legal frame and malformed non-trigger frame

## 5. Walls

Check `known-walls`. A recoverable daemon crash with no boundary bypass is NEG; a loopback channel where the attacker controls both ends (NAN MINFO) is NEG; a frame dropped before the kernel/daemon parser (NAN NDC reach) needs a real OTA crash, not a local inject. Re-diff the parser on every daemon/framework build — a mitigation Apple removes is REVERSED = high-priority. CORRECTION 2026-12-13: the same MINFO path was a real cache-size vs in-memory-layout OOB write (CVE-2026-43666, fixed mDNSResponder-2881.120.11 / macOS 14.8.7, 15.7.7, 26.5). A loopback verdict kills only the leak claim; before walling, diff the rrtype's allocation size against its in-memory struct across SetRData/GetRDLength/putRData/GetRDLengthMem.

Common hard walls on the M2 host:
- **No owned peer/session** — record `transient-infra/session-absent`, do not trigger.
- **Cynthion/hardware contention** — a concurrent worker is using the same radio; record `transient-infra/hardware-contention` and retry with a preflight lock.
- **JP2 feature gate** in AirDrop — see `airdrop-sharingd` known-walls; pivot to OPACK fields.
- **NAN pre-kernel drop** — frames dropped in firmware before daemon parse; needs OTA crash evidence.

## 6. Autonomous-vs-assisted rules

- **Autonomous** (no human in the loop): USB via Cynthion, CoreBluetooth virtual peer, local AWDL loopback, scripted Cynthion replay where preflight passes.
- **Assisted** (requires human/lab session): real AirDrop to a second Apple device, BLE pairing that needs UI consent, Wi-Fi capture replay that needs a separate radio, Lockdown/MDM-managed proximity tests.
- For assisted leads, record the exact blocker and release; do not stall the worker waiting for a human.

## 7. The loop

Record each result:

```bash
${MEM} observe -surface wireless:<daemon> -strategy <field> -outcome <crashed|leaked|flagged|rejected|hold> -note "<victim proc + frame + effect + admission delta used>"
```

On a wall:

```bash
${MEM} learn -surface wireless:<daemon> -claim "<why the frame is dropped before the parser / why it is NEG / admission blocker>"
```
