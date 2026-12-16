---
name: font-parser-table-index
description: Hunt out-of-bounds reads/writes in Apple font parsers where the code indexes a fixed-size lookup table using an attacker-controlled byte or count without validating the table size first.
---

# Font-parser table-index hunt

## Invariant

A font parser trusts the input font to declare or imply a table size, then indexes that table with a value derived from attacker-controlled font bytes (e.g., `char >> 8`, glyph ID, segment count). If the actual table is smaller than the assumed fixed size, the access is out of bounds.

## Derive-don't-hardcode

1. Extract the target font parser from adjacent macOS/iOS builds (`ipsw dsc macho` / `ipsw extract -d`). The relevant images are:
   - `/System/Library/Frameworks/CoreText.framework/CoreText`
   - `/System/Library/PrivateFrameworks/FontParser.framework/FontParser`
   - `/System/Library/PrivateFrameworks/FontServices.framework/FontServices`
2. Cross-version symbol/size diff. Functions that **gained** a `validateArray`-style bounds check in the newer build are confessions of a prior bug.
3. Inside the patched function and its siblings, look for:
   - table indexing by `high_byte = byte >> 8` assuming 256 entries,
   - indexing by `segmentCount` or `glyphCount` declared in the font,
   - `ldrh/ldrb [base, index, lsl #n]` where `index` comes from the input and `base` points to a table whose size is not verified before the access.
4. The fingerprint of the fix (from CVE-2025-24182):
   ```asm
   mov     x1, x22
   mov     w2, #0x100
   bl      validateArray
   ...
   ldrh    w8, [x22, w8, uxtw #0x1]
   ```
   A sibling function with the same `ldrh` table access but **no** preceding `validateArray` is a live candidate.

## Gained-guard differential

Patched (N): `validateArray(tablePtr, expectedCount)` before indexed access.
Vulnerable (N-1 or unpatched sibling): direct indexed access with no size check.

## Trigger surface / reach

- Any process that parses attacker-supplied fonts: Preview, QuickLook, Safari web fonts, Messages link previews, AirDrop, font registration APIs.
- The parser may be reachable inside sandboxes (e.g., `blastdoor-messages` for certain font-adjacent surfaces, or `quicklookd`).
- Reach requires forcing the vulnerable leaf, not just metadata extraction. Common triggers:
  - `CTFontManagerRegisterFontsForURL`
  - `CGFontCreateWithDataProvider` + drawing a string
  - QuickLook on a font file

## Gate-0 Verify

1. Craft a font whose declared table size is smaller than the parser's assumed size (e.g., cmap high-byte table with <256 entries).
2. Run the trigger and capture the crash IPS.
3. The faulting thread must show the parser function (e.g., `TcmapUnicodeTable::MapGlyphs<uint16_t>`) and the FAR must be near a mapped table region or a heap chunk boundary with attacker-derived bytes.
4. If the FAR is `0x0`, the parser may have NULL-checked the table pointer; re-examine whether the OOB is reachable.

## Known walls

- Many font tables have a hard 256-entry convention; malformed fonts may be rejected by an earlier parser layer.
- Shared allocators: if Apple fixed a shared table loader, all callers are closed on N. Check whether the patched function is a leaf or a shared helper.
- Lazy parsing: font metadata extraction may not touch the vulnerable leaf. Force glyph mapping or rendering.
- The EXR-style dimension-cap wall also applies: if a maximum table-size check exists upstream, the OOB is unreachable.

## The appleworm-mem loop

Record a successful finding:
```bash
./bin/appleworm-mem observe -lead <slug> -surface <parser-dylib> -strategy font-parser-table-index -outcome crashed \
  -note "<function> indexes <table> by <field> without validateArray; OOB read at <offset> with FAR=<far>"
```

Record the reusable heuristic:
```bash
./bin/appleworm-mem learn -surface <parser-dylib> -claim "font parser indexes fixed-size table by attacker byte without size validation; diff validateArray additions to find siblings" -validated
```

## Evidence anchor

macOS Sequoia 15.4 fix for CVE-2025-24182: `FontParser` `TcmapUnicodeTable::MapGlyphs<uint16_t>` added `validateArray(x22, 0x100)` before the high-byte table lookup. The vulnerable 15.3.2 path did `ldrh w8, [x23, w8, uxtw #0x1]` with no size check.
