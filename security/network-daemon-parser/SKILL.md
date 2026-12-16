---
name: network-daemon-parser
description: Audit macOS/iOS network daemons (mDNSResponder, configd, IDS, racoon, wirelessd) for missing rdlength/size validation on fixed-length record parser arms.
---

# Network daemon fixed-length record parser audit

Scope: macOS/iOS network daemons that parse attacker-reachable protocol records — mDNSResponder/Bonjour, configd, IDS/IDSFoundation, racoon, wirelessd, etc. The target class is **missing size validation on a fixed-length record arm** inside a switch over record types.

## Why this class matters

Apple fixed CVEs in 26.6 where a daemon read a fixed byte count for a record type (e.g., mDNSResponder `SetRData()` TSR record type 65323) without first verifying `rdlength >= expected_size`. Neighbouring fixed-length arms in the same switch *did* validate `rdlength`. The miss is a **differential pattern**: the vulnerable arm is the one that skipped the check.

## Hunt workflow

1. Pick a network daemon that parses records/TLVs from the local network or a peer.
2. Locate the record-dispatch switch (often named `SetRData`, `parse_record`, `handle_*`, `process_*`).
3. Build an exhaustive arm inventory from source or disassembly before writing any bounded/NEG verdict. Common record types are not enough; include private, vendor, high-number, and default arms visible in the dispatch.
4. For every arm that reads a fixed number of bytes:
   - Confirm the code first checks `rdlength` (or equivalent length field) against the fixed size.
   - If the check is missing, that arm is a candidate.
5. Build reachability proof: show the daemon actually receives and dispatches that record type from the network path (not just an in-process parser lab). Use `fs_usage`, packet capture, or a minimal socket/server.
6. Build a malformed response/query with `rdlength < fixed_size` and verify the daemon crashes or leaks memory.
7. Root-cause the fault with disassembly: identify the exact load size, the length register, and the missing comparison.

## Required audit artifact

Every parser-switch audit that records `bounded`, `NEG`, or "all arms checked" must include this machine-checkable block in the memory/worklog artifact. A bounded verdict is invalid if any fixed-width arm observed in the named source/disassembly is missing from `arms`.

```text
PARSER_SWITCH_AUDIT
target: <binary:function>
source: <path-or-build-id>
disasm: <path-to-disassembly-or-NONE>
selector_field: <wire field or register>
length_field: <wire field or register>
arms:
  - selector: <numeric type, e.g. 0xff2b>
    fixed_read: <bytes-read-before-variable-parse-or-0>
    guard: present|missing|not-applicable
    guard_evidence: <source line, address, or reason>
    status: candidate|hold|neg
```

If disassembly is the authority, derive the arm list from immediate compares, jump tables, and default targets before interpreting neighbouring guard checks. Sibling arms with correct checks do not cover an omitted fixed-width arm.

## Fuzzing guidance

- Structure-preserving: keep the outer DNS/mDNS/DNS-SD packet valid; vary only the target record's `rdlength` and type.
- Sweep every fixed-length arm in the switch, not only the one from a known CVE.
- For each crash, check whether the same pattern exists for sibling record types in the same function.

## Proof requirements

- A packet capture or `fs_usage` trace showing the daemon processed the crafted input.
- A daemon crash or memory-disclosure artifact (panic, crash report, leak bytes).
- Disassembly showing the missing `rdlength >= size` check on the faulting path.
- A baseline showing that a correct-length record does not crash.

## What is NOT enough

- In-process parser lab without proving the daemon reaches the same code from the network.
- A crash that only occurs when the parser is called directly from a harness.
- Loopback bytes presented as an infoleak (bytes must be attacker-unknowable).
