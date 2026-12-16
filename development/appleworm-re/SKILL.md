---
name: appleworm-re
description: >
  Structured reverse-engineering seam for Apple binaries. Use when you need a
  disassembly anchor, candidate trusted fields, and cached RE output without
  repeating manual otool/ipsw slicing.
---

# APPLEWORM-RE — Structured Reverse Engineering

Use this skill when you need to understand a closed-source Apple parser, daemon leaf, or framework function and want the result in a typed format that feeds directly into the fuzzing anchor gate.

## When to use

- You need the assembly for one function to fill `fuzzrunner.DisasmAnchor`.
- You are about to run `otool -tV ... | grep -A200` or `scripts/ipsw-bounded-disass.sh` by hand.
- You want a cached result so the next follow-up question is instant.

Do **not** use it when:
- The target is a huge daemon and you have not first narrowed the leaf function (use `skills/macos-re-proof-workflow/SKILL.md` for target profiling).
- You need Ghidra/Hopper decompilation or cross-references the local provider does not yet supply.

## CLI usage

```bash
# Extracted Mach-O
./bin/appleworm-re -binary /System/Library/Frameworks/ImageIO.framework/Versions/A/ImageIO \
  -function read_webp_chunk_header \
  -build 25G72

# Dyld shared cache
./bin/appleworm-re -binary /System/Library/dyld/dyld_shared_cache_arm64e \
  -function _AppleUSBHostBillboardDevice \
  -build 26A5388g

# Ghidra-backed decompilation and xrefs
./bin/appleworm-re -provider ghidra \
  -binary ./-/ImageIO_extracted/ImageIO \
  -function __ZN19AppleJPEGReadPlugin10initializeEP13IIODictionary \
  -build pilot

# JSON spec
./bin/appleworm-re -spec request.json
```

## From code

```go
runner := reanalysisrunner.NewRunner(config.ReAnalysisConfig{})
res, err := runner.Analyze(ctx, reanalysisrunner.AnalysisRequest{
    BinaryPath:     "/path/to/ImageIO",
    FunctionSymbol: "read_webp_chunk_header",
    Build:          "25G72",
})
```

## Feeding into a fuzz batch

```go
anchor := fuzzrunner.DisasmAnchorFromAnalysis(
    res,
    seedSHA256,
    "interesting32-le",
    "ImageIO::WebPChunkReader::read+0x4c0",
    "grep FZ .../__trig.out",
)
```

## Providers

### `local` (default)

Uses `otool`, `nm`, `strings`, and `ipsw`. Fast and cached, but limited:

- `"callers not implemented in local provider"` — use Ghidra for caller graphs.
- `"xrefs not implemented in local provider"` — same.
- `"strings are not cross-referenced to instructions"` — treat strings as leads, not proof.
- `"trusted-field candidates are heuristic only"` — validate every candidate with a coverage oracle or debugger before recording it as the anchor.

### `ghidra`

Runs Ghidra headless. Slower first run, but gives you:

- Decompiled pseudocode.
- Real callers and callees.
- Data references and referenced strings.
- More accurate trusted-field candidates when type recovery succeeds.

On the M2, Ghidra is discovered at `/Applications/Ghidra.app/Contents/Resources/ghidra/support/analyzeHeadless`. Override with `GHIDRA_HOME` or `APPLEWORM_GHIDRA_HEADLESS` if it lives elsewhere.

**M2 Java note:** Ghidra requires a working JDK. If `java -version` crashes with `SIGBUS` or a fatal JVM error, the provider returns a typed limitation naming the JDK failure. On the current M2 runtime host the crash is **not** a bad JDK install: every tested vendor (Temurin 17/21, Zulu 21, Corretto 21, Homebrew OpenJDK 21/27) fails with `SIGBUS (BUS_ADRALN)` in `CodeHeap::allocate` during JVM init. The trigger is `amfi_get_out_of_my_way=1` in the host's `boot-args`; with that flag set the kernel returns executable-memory mappings that the JVM code cache cannot use. The host now runs `cs_enforcement_disable=1 keepsyms=1` (AMFI disable removed).

**PyGhidra note:** The headless script is written in Python and must run through PyGhidra. The provider auto-detects a Python interpreter with `pyghidra` installed in this order: `APPLEWORM_GHIDRA_PYTHON`, `~/.pyghidra-venv/bin/python`, then `python3.13`, `python3.12`, `python3.11`, `python3`. To create the venv used on the M2:

```bash
python3.13 -m venv ~/.pyghidra-venv
~/.pyghidra-venv/bin/pip install --no-index \
  -f /Applications/Ghidra.app/Contents/Resources/ghidra/Ghidra/Features/PyGhidra/pypkg/dist \
  pyghidra jpype1
```

**Memory note:** Importing a full dyld shared cache into Ghidra needs far more than the default 2 GB headless heap. The provider sets `GHIDRA_HEADLESS_MAXMEM=8G` by default; raise `ghidra_max_mem` in config if you still see `OutOfMemoryError`.

## Caching

Results are cached under `.cache/appleworm-re/<build>/<sha>/<key>.json`. The cache is invalidated when the binary's size or modification time changes. If you patch or update the binary, the next run recomputes automatically.

## Headless / banned-surface caution

`appleworm-re` only reads binaries; it does not execute code. However, the findings it produces are still subject to the banned-surface and SIP gates when you turn them into a PoC or fuzz batch. Do not use `appleworm-re` output to justify skipping `pocRunner` verification or the distinct-victim Gate-0 check.
