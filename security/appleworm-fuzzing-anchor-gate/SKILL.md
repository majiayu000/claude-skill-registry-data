---
name: appleworm-fuzzing-anchor-gate
description: >
  Mandatory gate before any structure-preserving fuzz campaign. Ensures the campaign has a
  disassembly anchor, a documented attacker-controlled field, a coverage-gap target, and a
  structure-preserving mutator strategy. Use whenever the hunter plans to fuzz a parser leaf.
---

# Fuzzing Anchor Gate

Blind, random, or coverage-blind fuzzing is **banned** in APPLEWORM. This gate makes that ban structural by requiring four documented items before `${MEM} observe -method structure-preserving-fuzz` is valid.

## Required fields (all four)

Before starting or recording any fuzz campaign, write them down in the lead workspace notes and pass them to `${MEM} observe`:

1. **`disasm_anchor`** — exact `binary:function` or `binary:+offset` that reads the attacker-controlled field.
   - Example: `ImageIO:read_webp_chunk_header+0x1a4`
   - Vague names like `WebKit` or `image parser` are rejected.

2. **`trusted_field`** — the exact syntax element that feeds a copy, allocation, loop bound, or array access.
   - Name: e.g., `chunk_size`, `num_entries`, `width`, `bNumberOfAlternateModes`
   - Offset in the input format or struct: e.g., `box header bytes 4-7`, `descriptor @ offset 0x12`

3. **`coverage_gap_id`** — a concrete uncovered cell from `${MEM} coverage gaps` or the embedded coverage gaps.
   - Example: `ImageIO::WebPChunkReader::read+0x4c0 (build 25G72)`
   - Re-fuzzing a covered cell is banned; use a build-reopened or method-reopened cell.

4. **`mutator_strategy`** — how the sample will be mutated while staying parseable.
   - Example: `Mutate only width/height in IHDR; keep chunk lengths self-consistent; preserve PNG signature and IHDR CRC`
   - Must name the container syntax layer being preserved.

## Validation checklist

- [ ] I have read the disassembly of the target function and identified the exact comparison/copy/loop.
- [ ] I can point to the attacker-controlled field and its offset.
- [ ] I have a coverage gap that this campaign is intended to close.
- [ ] I have a real, decodable sample and a plan to keep mutations structure-preserving.
- [ ] I have not started the fuzzer until all four fields are documented.

## Recording the campaign

```
${MEM} observe -lead <slug> -surface <s> -strategy <x> -method structure-preserving-fuzz \
  -location <binary:function> \
  -note "anchor=<binary:+off> field=<name>@<offset> gap=<coverage_gap_id> mutator=<strategy>"
```

A missing `-note` with the four fields is auto-downgraded to `parsed` or `rejected`.

## What to do without an anchor

If you cannot document all four items, you are not ready to fuzz. Do one of:
- Disassemble the parser leaf until you can name `binary:function` and `trusted_field`.
- Pick a different uncovered cell that already has a reachable, decodable entrypoint.
- Use `-method disasm-diff` or `-method static-audit` instead until an anchor exists.
