---
name: spotlight-importer-infoleak
description: Audit shipping Apple Spotlight importers for heap info leaks where an unbounded linear scan crosses a fixed-size buffer and the resulting bytes are persisted as Spotlight metadata.
---

# Spotlight importer persisted-metadata info-leak hunt

This skill covers the bug class APPLEWORM missed in `PS.mdimporter` (CVE-2026-43774): a parser reads a fixed-size heap buffer, performs an unbounded linear scan for a terminator/magic/signature, and stores the accumulated `(start, end)` range — including out-of-bounds heap bytes — into the Spotlight metadata dictionary via `CFStringCreateWithBytes` / `CFDictionaryAddValue`. The leak is silent (no crash) and exfiltrated later by `mdls` or `MDItemCopyAttribute`.

## When to load

- Before auditing any shipping `.mdimporter` under `/System/Library/Spotlight/`.
- After a new CVE or write-up reveals a parser info leak in `mdworker`.
- When `data/reachable_parsers.tsv` has a Spotlight importer row and the chosen methodology is `disasm-diff + mdls-oracle`.

## Evidence anchor

CVE-2026-43774 in `PS.mdimporter` `_GetMetadataForFile`:
- Reads `min(file_size, 0xFA0)` bytes into a heap buffer.
- `strnstr` locates `%%Creator:` / `%%Title:` / `%%Pages:` / `%%BoundingBox:` within the buffer.
- A byte-scan loop walks forward until it sees a control byte `< 0x20`.
- One loop variant uses an incrementing positive counter as its formal bound; the counter only moves away from zero, so the real exit is the control-byte check.
- If printable bytes fill the buffer to its end, the scan crosses the allocation boundary and continues into adjacent heap memory.
- `CFStringCreateWithBytes(..., value_start, end_ptr - value_start, ...)` is called on the over-long range, and the string is added to the metadata dictionary under `kMDItemCreator` / `kMDItemTitle`.
- `mdworker` persists the dictionary; `mdls -name kMDItemCreator <file.ps>` returns the leaked bytes.

External write-up: [How a single PostScript file leaks your Mac's memory](https://www.iru.com/blog/how-a-single-postscript-file-leaks-your-macs-memory)

## Required oracle — this is what makes the bug a finding

A crash is NOT expected. The artifact is a readback showing attacker-influenced bytes that the attacker could not have supplied:

1. Build a sample where the attacker only supplies a prefix (e.g., `%%Creator: AAAAA...`).
2. Ensure the printable region reaches the parser's fixed read boundary.
3. Trigger indexing on a stock SIP-on target (`mdimport`, AirDrop, iCloud sync, Mail attachment, drop into `~/Downloads`).
4. Query `mdls -name kMDItemCreator <path>` or call `MDItemCopyAttribute(item, kMDItemCreator)`.
5. Confirm the returned string contains bytes beyond the attacker prefix (heap metadata, sandbox profile strings, file paths, text from other indexed files).
6. Confirm the same shape on a clean target and a second indexing pass (`double_verify`).

If the returned string is truncated to the attacker prefix, the leak is fixed or the shaping is wrong. If it crashes, it is a different primitive — capture the IPS and route to `apple-verify-memsafety`.

## Disasm checklist for every shipping importer

For each `.mdimporter` binary under `/System/Library/Spotlight/`:

1. **Find the entry.** Look for `_GetMetadataForFile`, `GetMetadataForURL`, or the modern importer protocol. Note the maximum read size (stack buffer, heap `malloc`, or `mmap`).
2. **Find linear scans.** Identify loops that walk a pointer forward/backward bounded only by:
   - byte comparison against a terminator (`0x00`, `< 0x20`, `\n`, `\r`),
   - byte comparison against a magic signature,
   - a count from the input that is not cross-checked against the allocation size,
   - or a "search to end of buffer" idiom with an off-by-one or missing bound.
3. **Find the sink.** Determine whether the accumulated range is passed to:
   - `CFStringCreateWithBytes` / `CFStringCreateWithCString` / `CFStringCreateWithFormat`,
   - `CFDictionaryAddValue` / `CFDictionarySetValue`,
   - `MDItemSetAttribute` / `MDItemCreate`,
   - `os_log` / `NSLog` / `printf` (possible log exfil),
   - or any other persistence/cache sink.
4. **Classify the bound.** Is the loop bound by:
   - the allocation size (safe),
   - the remaining file size (safe if equal to allocation size),
   - a parser-derived length that may exceed the allocation (unsafe),
   - or an implicit terminator that may not exist before the allocation end (unsafe — this is the PS.mdimporter class).
5. **Confirm reach.** The file type the importer claims must be reachable via a real 0-click boundary (AirDrop, Mail, iCloud, download, disk image). Check the importer's `Info.plist` `LSItemContentTypes` and `UTImportedTypeDeclarations`.

## Sample grammar

The PostScript trigger is representative:

- File size >= 4000 bytes (to take the large-file code path).
- A DSC keyword appears in the first 4000 bytes.
- Every byte after the keyword, up to byte 4000, is `>= 0x20` and `<= 0x7e` (printable ASCII, no newline/null/tab).
- The keyword can be anywhere; only the bytes from the keyword to the buffer boundary need to be printable.

Generalize to other importers:
- Identify the fixed read size `N`.
- Identify the terminator byte set `T`.
- Build a file where a keyword/region of interest is followed by `N - offset` bytes from `complement(T)`.
- The parser must believe the value continues through the boundary.

Use the scratch generator at `scratch/postscript_mdimporter_20260818/build_ps_leak_sample.py` as a template.

## Fuzzing discipline

This bug class does NOT respond to blind mutation:

- Do not corrupt the DSC keyword or file magic; the importer must dispatch to the vulnerable leaf.
- Do not randomize the bytes after the keyword; they must stay in `complement(T)` until the boundary.
- Do not target a crash; target the **mdls readback oracle**.

Permitted mutation (structure-preserving):
- Vary the keyword offset within the first `N` bytes.
- Vary the keyword (`%%Creator:`, `%%Title:`, etc.).
- Vary the printable payload pattern (constant, counting, dictionary words) to make leaked heap bytes stand out.
- Pad with different lengths to hit exact buffer-end alignment.

## Sibling importers to audit

Use the same lens on these historically less-audited shipping importers (verify each exists on the target build):

- `PS.mdimporter` — PostScript (CVE-2026-43774, fixed; use as regression template).
- `RichText.mdimporter` — RTF/RTFD text scanning.
- `PDF.mdimporter` / `PDF.qlgenerator` — PDF header/XMP/metadata string extraction.
- `Office.mdimporter` — Office property streams and summary info.
- `Mail.mdimporter` — MIME header and message text scanning.
- `iWork.mdimporter` — iWork metadata XML/plist text.
- `Font.mdimporter` — name-table and PostScript LWFN string extraction.
- `Audio.mdimporter` / `iTunes.mdimporter` — ID3 and metadata tags.
- `VCard.mdimporter` — contact field parsing.
- `Bookmark.mdimporter` — bookmark/URL metadata.
- Any third-party importer still loadable on the target build.

## Gate-0 boundary

The distinct victim is `mdworker` (or `mdimport` in a test invocation). The attacker file crosses into the victim process when Spotlight indexes it. The leak artifact is the `mdls` / `MDItemCopyAttribute` readback, which is produced by the victim process's persistent index — not by the PoC harness parsing its own file.

A same-process harness that calls `GetMetadataForFile` directly on a self-constructed buffer is useful for mechanics but is NOT a Gate-0 artifact. It is a `static-only HOLD` until the file is indexed by `mdworker` and the metadata is read back.

## Hard-wall record format

If an importer resists this bug class, the wall record must state:

- (a) exact bug class attempted: unbounded linear scan crossing fixed buffer → persisted metadata info leak.
- (b) classes NOT attempted on this importer: integer-overflow allocations, type confusion, UAF, race, command-buffer/state-machine bugs.
- (c) build the wall was proven on.
- (d) concrete reason a different class cannot live on the same surface (e.g., no linear scans reach a metadata sink, all scans are allocation-size bounded, or the importer is a thin wrapper around a hardened framework).

Without (b) and (d), the verdict is `build-bounded HOLD`, not `dead`.

## Re-probe triggers

Re-audit on every macOS build bump, especially when:
- A new importer appears in `/System/Library/Spotlight/`.
- An existing importer's `Info.plist` adds a new claimed UTI.
- A CVE or write-up reveals a sibling string-extraction leak.
- The importer binary changes size or symbol set.

## Outputs

When this skill produces a lead:

- Write `memory-snapshot/project_<importer>_infoleak_YYYY-MM-DD.md`.
- Record the vulnerable function, trusted field/terminator, allocation size, metadata key, and oracle command.
- Attach the sample generator and the `mdls` readback as evidence.
- Before submission, load `skills/apple-verify-gates/SKILL.md` and `skills/apple-red-team/SKILL.md`.
