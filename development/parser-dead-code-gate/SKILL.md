---
name: parser-dead-code-gate
description: Use when a lead depends on a parser function that changed between builds or lives in a codec/framework. Gate on real inbound callers before burning reachability cycles.
---

# Parser Dead-Code Gate

A binary diff or static hypothesis is NOT reachability. A changed parser function is only hunt-worthy if attacker-controlled bytes can actually invoke it in a distinct Apple victim process.

## When to apply

- The lead comes from `appleworm-mem diff -old N-1 -new N` or a research-intel parser cue.
- The target is a parser leaf in ImageIO, CoreMedia, VideoToolbox, CoreText, USD, or any codec/bundle.
- The lead assumes the function is reached by file thumbnail, Spotlight import, XPC, Mail/ Messages preview, AirDrop, etc.

## Required reachability proof (do ONE before escalating)

1. **Dynamic invocation proof (preferred)**
   - Build a minimal valid file for the assumed boundary (e.g. a HEIC for QuickLook).
   - Set an `lldb` pending breakpoint on the exact parser symbol:
     `b <Binary>::<Function>::readFromStream` or the exact mangled symbol.
   - Run the stock consumer (`qlmanage -t`, `mdimport`, the XPC trigger, etc.).
   - If the breakpoint **does not hit**, the function is dead for that boundary. Stop and record:
     `appleworm-mem observe -lead <slug> -surface <s> -strategy static-audit -outcome rejected -note "dead-code: lldb breakpoint on <binary>:<function> not hit by <boundary>; live parse uses different code path"`.

2. **Static inbound-caller proof**
   - Find at least one caller chain from a reachable surface to the target function.
   - Acceptable evidence:
     - `ipsw dyld xref <DSC> <vaddr>` showing a caller in the target boundary image/process.
     - Decompiled source (e.g. public firmware decompilations) showing the function called from a live file/XPC path.
     - `nm`/objdump of an extracted dylib showing the symbol is exported AND referenced from another reachable image.
   - Internal serialization helpers (`writeToStream`, `createDataRepresentation`, `Global*Info::readFromStream` that only feed outbound blobs) do **not** count as inbound callers.

   For a leaf in a system shared library, a dyld-cache xref does not enumerate
   every stock on-disk executable that imports its public API. Before declaring
   a reachability wall after a cache xref timeout, run a bounded reverse import
   sweep over the relevant stock executable roots with `nm -u` for the exact
   public symbol. Record the source build and raw result, then rank candidate
   Apple consumers by their actual privilege and delivery boundary. An import
   is only a candidate: trace its caller path to the changed leaf and identify
   attacker-controlled input before escalating to runtime verification. A
   timed-out cache xref remains `invalid-command`, not negative reachability.

   For `ipsw dyld xref`, use the repository's portable outer deadline:

   ```sh
   scripts/bounded-command.sh --deadline 120 -- \
     ipsw dyld xref --image <dylib> <DSC> <vaddr>
   ```

   Do not improvise a Perl `alarm`, GNU `timeout`, or `gtimeout` wrapper. The shared wrapper terminates the command and its descendants, preserves ordinary exit codes, and exits 124 with `DEADLINE_EXCEEDED=1` when the deadline fires. A deadline result is `invalid-command`, never negative reachability evidence.

   Use `--image <dylib>` first to keep the search bounded. Choose exactly one scope: `--image`, `--all`, or `--imports`. On the installed `ipsw`, never combine `--all` and `--imports`: that invalid scope panics in `dyld_xref.go` instead of returning a usage error. An `ipsw` panic is also `invalid-command`; repair the scope and rerun before drawing a reachability conclusion.

   Cross-image callees (an exported function called from another dylib) are reached through stub islands (`j__<sym>`: adrp/add/ldr/braa), so `--image <caller>` xref on the callee vaddr returns XREF_NO_MATCH even for real callers (observed 26C5056a: positive control `_applejpeg_decode_create` from ImageIO). The wrapper prints `XREF_CROSS_IMAGE_STUBS_NOT_COVERED=1` alongside NO_MATCH for `--image`. Treat NO_MATCH as `invalid-command`, not negative evidence, unless a positive control xref of a known-called sibling export passes in the same run. Working method: `ipsw dyld macho <DSC> <caller> -n` to confirm the undefined import, resolve the stub with `ipsw dyld disass --vaddr <bl-target> -c N` (symbolicated `j__<sym>`), then grep the caller's `--quiet` disassembly for `bl <stub>` sites.

3. **Falsifiable reachability proof from a coverage campaign**
   - A structure-preserving fuzzer that reaches the function with a real boundary consumer and records a coverage hit.
   - Coverage alone from an in-process dlopen lab does **not** count; the consumer must be the real Apple victim.

## What does NOT count

- The function is in a framework known to parse the format.
- A prior CVE or blog post mentions the same format.
- The old build has fewer bytes / no guard.
- A same-process harness crashes in the function.

## Failure mode

If no proof is found after a bounded search (≤3 distinct methods or ≤30 minutes), treat the lead as a **reachability wall**, not a hardware blocker. Record the exact negative evidence and close or pivot. Do not re-lease the same lead with the same assumed boundary without a new inbound-caller finding.
