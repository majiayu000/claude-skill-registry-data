---
name: product-management
description: Product management practice for CANdb Studio - personas and jobs-to-be-done, problem framing, prioritisation (RICE), roadmap slicing, acceptance criteria, success metrics, and the hobby-to-automotive-grade positioning. Use when grooming issues, scoping features, or planning releases.
---

# Product management

## Personas (and their job)
| Persona | Job to be done | Success looks like |
|---------|----------------|--------------------|
| Network architect | Define and review the CAN matrix | Confident diffs, no ID/signal conflicts |
| Function/ECU developer | Understand messages and simulate inputs | Fast decode, virtual bus, replay |
| Test/validation engineer | Reproduce and analyse bench/vehicle traces | Deterministic replay, BLF/ASC import |
| Calibration engineer | Measure signals in real time | Low-latency charts, reliable adapters |
| Diagnostics engineer | Read UDS/ISO-TP traces | Transport reassembly, DTC views (future) |
| Contributor | Fix and extend | Clear brief, fast loop |

## Problem framing
`<Persona> needs to <job> because <pain>; today they <workaround>; success = <measure>.` Evidence: issue reactions, user interviews, support threads. Mark assumptions. No invented user data.

## Prioritisation
RICE = (Reach x Impact x Confidence) / Effort, plus two overrides: **Trust** items (data integrity, security, correctness bugs) outrank features; **Unblockers** (adapters, formats) that gate other roadmap items rank up. Keep a visible "not now" list with reasons.

## Slicing
Ship vertical slices: smallest end-to-end value (e.g. "open BLF, list frames" before "replay"). Each slice has: spec change, tests, docs, release note, and a validation approach (who tries it on real data).

## Acceptance criteria
Observable, testable, with numbers: "opens a 1 GB BLF, first page < 2 s". Hand to `requirements-engineer` for scenarios.

## Roadmap themes toward automotive-grade
1. **Trust**: parser/codec correctness corpus, fuzzing, round-trip guarantees.
2. **Data**: BLF/ASC/MF4 read, recording, replay.
3. **Hardware**: SocketCAN, Kvaser, Vector, bit-rate settings.
4. **Analysis**: compare/merge, ISO-TP/UDS views, E2E checks.
5. **Process**: traceability, tool qualification kit, security posture, signed releases.
6. **UX**: accessibility, performance on large data.

## Metrics (privacy-respecting)
Time-to-first-decode, crash-free sessions (opt-in only), issue lead time, defect escape rate, test/requirement coverage, install and rating trends from the Marketplace.
