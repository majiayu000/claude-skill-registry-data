---
name: xnu-source-audit
description: >
  Use when a lead, coverage gap, wall record, or advisory names open-source kernel code (XNU bsd/,
  osfmk/, iokit/, libkern/, skywalk, netinet). Materialize the newest published XNU source, reason
  about invariants in source, and confirm every claim on the shipping kernelcache before any verdict.
phase: context-enrichment, hypothesis-generation
entrypoint_types: syscall, mach, iokit, network-stack
chains_with: deferred-metadata-trust-inversion, integer-overflow-alloc, race-toctou, appleworm-pass-provenance
gate_artifacts: shipping-kernelcache address for every guard or guard absence claimed
default_oracle: shipping kernelcache disassembly
negative_policy_traps: source-only verdict, hardcoded tag, stale-provenance guard
---

# xnu-source-audit

XNU is the one large Apple component with published source. Disassembly diffs alone miss invariant-level bugs that are cheap to see in source: coordinate-frame mismatches, deferred writers, and the order of trust decisions. On 2026-10-16 the coverage ledger held 4 `xnu:` cells out of 4,950, no APPLEWORM tool read kernel source, and APPLEWORM had never reported an XNU bug.

## When to load

- A lead, research-intel cue, or advisory row names XNU source paths or kernel subsystems (BSD networking, skywalk, VFS, Mach IPC, VM).
- A class skill such as `deferred-metadata-trust-inversion` needs the producer and every consumer of a kernel metadata field.
- A wall record for a kernel surface lists a class as not attempted.

## Procedure

1. Derive the newest published tag at run time; never hardcode it: `git ls-remote --tags --refs https://github.com/apple-oss-distributions/xnu.git 'xnu-*' | awk -F/ '{print $3}' | sort -V | tail -2`. The last line is the newest tag; the line before it is the diff base.
2. Materialize into the runtime cache, never into committed source: `git clone --depth 1 --branch <tag> https://github.com/apple-oss-distributions/xnu.git work/cache/xnu/<tag>`, skipped when already present. A missing checkout is an actionable prerequisite, not a fold.
3. Record provenance (load `appleworm-pass-provenance`): the source tag and the shipping kernel version of the target (`uname -v` on the victim, or the kernelcache version string). Published source lags shipping builds, so every source claim is provisional until step 5.
4. Reason in source. Name the invariant the class skill asks for, locate the validator and every consumer of the same field, and list each with `path:line`. A tag-to-tag diff (`git diff <base-tag> <tag> -- <path>`, after fetching the base tag) exposes silent fixes; a fix is a variant spec for its siblings.
5. Confirm on the shipping kernelcache before recording any verdict. Stage it with the existing flow (`scripts/variant-kernel-stage.sh`) or decompress it with `ipsw kernel dec`, locate each function through unique strings or error-message xrefs, and confirm the guard, the absence of a guard, or the frame arithmetic in disassembly. Record the addresses.
6. Copy/advance consistency: for every `bcopy|memcpy|memmove|SOCKADDR_COPY(src, P, LEN)` followed within 3 lines by `P += ADV`, require ADV == LEN or an ALIGN/roundup of LEN, and cross-check ADV against the length the allocation-size function sums (e.g. `key_getspreqmsglen`). The copy is correct so sink and fortify scanners are blind; the bug is the sibling field on the advance line. Emit hits as typed leads. Evidence anchor: CVE-2026-28972 (`bsd/netkey/key.c:key_sp2msg` copied `dst.ss_len`, advanced by `src.ss_len`). Run `scripts/xnu-copy-advance-scan.py <xnu-tag>/bsd` on each newly fetched tag and on IOKit/kext sources.
7. Record coverage with `-location 'xnu:<path>:<function>'` and `-build <shipping build>`. A source-only result is a HOLD.

## Walls

- A guard present in the shipping binary but absent from published source: KILLED-FP `-disproof-class stale-provenance`.
- Code compiled out of the shipping configuration (`DEVELOPMENT` or `DEBUG` only, or an architecture Apple does not ship) has no reach.
- Assertions that compile out of RELEASE (`ASSERT` in several subsystems) are not guards; check the macro for the shipping configuration before citing one.

## Evidence anchor

- 2026-05-24 source audit: published `xnu-12377.1.9` `osfmk/kern/zalloc.c` `from_current_stack` matched the pre-fix shape of CVE-2026-28952, and the shipping 26.5 kernel's per-CPU stack-base check confirmed the fix in disassembly. Source located the bug class; the shipping binary settled the verdict.
- 2026-10-16 measured gap: 4 of 4,950 coverage cells were `xnu:` locations, and no tool under `internal/`, `cmd/`, `scripts/`, or `runner/` referenced a kernel source checkout.
- 2026-10-16 stale-source false positive: a local `xnu-12377.1.9` checkout showed a skywalk TX checksum-offset copy bounded only by a RELEASE-noop `ASSERT`. The newest published tag (`xnu-12377.121.6`) and the shipping 27.0.1 kernelcache (`xnu-13432.1.9`) both return `ERANGE` on that path. A verdict from the stale checkout would have reported a fixed bug as live, which is why steps 1 and 5 are mandatory.
