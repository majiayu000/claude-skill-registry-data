---
name: push-harder
description: Use whenever you are tempted to conclude "no bug / patched / dead" after one or two tries. Forces a method-challenge and budgeted iteration before any dead verdict. Counters the base model's single biggest failure — quitting too early.
---

# Push harder — the base model quits too early

Quitting early is the #1 failure mode. A no-crash from a broken harness is a METHOD bug, not a dead lead.

If a run produces a real runtime artifact but not the final conversion, keep the lead alive. Record the blocker and the lower-tier proof; do not throw it away just because Target Flag capture, PAC bypass, PC control, or code-exec conversion is not immediate. First-sight small-budget misses are HOLD/upgrade backlog (`FLAG_NOT_CAPTURED=temporary`, `PAC_BYPASS_NOT_YET`, `PC_CONTROL_NOT_YET`), not discard; 100+ shaping/delivery attempts can be normal before a real wall is proven.

## Before you EVER say dead / patched / no-bug — method-challenge (all must be YES)

- Did the harness FORCE full decode / parse / tessellation, not a lazy or deferred call?
- Was the entry surface the one that actually reaches the leaf function?
- Was the exact malformed input actually delivered to the target (not a clean file)?
- Did it run more than once?
- For an IOKit user-client selector, did you CHARACTERIZE the `kIOReturn` refusal (entitlement-STRING wall vs state-gated-init vs single-opener held) before calling it walled? A `BadArgument` on junk is a GREEN LIGHT (parser reached), and a `subs`-vs-bare-constant deny-branch is a setup gate to satisfy, not a lock — see `iokit-userclient-reach`.
- If your reach/recon conclusion was "framework/kext is a stub / 0 strings / not greppable this host", STOP — that is a METHOD failure, not a reach wall. Dyld-cached frameworks (WebKit, ImageIO, Foundation, …) and kernelcache kexts do NOT live on disk as the 560K stub; read the REAL code by extracting the single image (`attack-surface-map`: dsc_extractor on the **Cryptex** cache `/System/Volumes/Preboot/Cryptexes/OS/System/Library/dyld/dyld_shared_cache_arm64e`) or per-image `ipsw dyld symaddr <cache> '<symbol>'` then a bounded `ipsw dsc disass --vaddr <addr> --count <N>` (`macos-re-proof-workflow` — NEVER the full-cache `disass` / `symaddr -a` form: it blocks 90+ min and stall-kills the cycle). Evidence: WebKit exposes 126109 symbols this way on 25F84, incl. 54 initWithCoder/unarchiver symbols the WKWebViewConfiguration 0-click reach-recon needed.

If any is NO, it is a method failure. Fix the method and retry; do not record a dead lead.

## Iterate with a budget

- Outcome "parsed, no crash": vary the controlling field per the hypothesis — sweep counts/lengths/dimensions, try the alternate shape (e.g. 2-channel, quad vs tri). Call `appleworm-mem pick` for the next strategy.
- Outcome "rejected": the input was refused before the leaf — fix framing/validity so decode is reached, then retry.
- Keep a small iteration budget (e.g. 6). Push to the budget before concluding.

## Only when the precise recipe AND an alternate surface both fail

- Declare dead, and record WHY so it is never re-burned:
  `appleworm-mem learn -surface <s> -claim "<why this surface resists: e.g. caller bzeros + length-gates before the leaf>"`
- This turns a dead end into permanent knowledge instead of a wall you hit again next run.

## Gate 0c Hard-Wall Addendum

Evidence anchor: OE900000000025 and OE900000000026 were rejected after weak or fabricated Gate-0 / Target Flag captures; OE90000000000020 showed same-process Apple library self-corruption is not a boundary artifact. This addendum stops both under-claiming a real primitive too early and over-claiming a harness artifact.

A negative verdict is still a hypothesis after the budgeted method challenge. Only call a wall hard when all of these are recorded:

- exact primitive reached, or exact upstream gate proving no primitive can be reached
- exact target flag, victim boundary, or impact semantic attempted
- fresh oracle output from the failed conversion, such as IPS, panic, dtrace/log line, denied-baseline readback, `tccutil`, or verify-vm output
- at least one alternate shaping or delivery path tried
- root cause explaining why the primitive cannot meet the target semantic without becoming a different bug

Anything less is `temporary`, `retry-later`, `modify`, or `pivot`, not a terminal wall.

## Target Flag Rule

If a Target Flag applies, `FLAG_NOT_CAPTURED` is temporary unless the hard-wall bar is met. Same-process captures, embedded/commpage self-reads, SIP-disabled captures for SIP-dependent classes, and fake object/context captures do not count.

## Memory Record

Use a durable observation, not prose-only notes:

```sh
./bin/appleworm-mem feedback observation -id <action-id> -lead <slug> -outcome wall -oracle-result "<fresh failed oracle result>" -artifact "<path-or-NONE>" -failure-class reachability-wall -next-action suppress -memory-write "./bin/appleworm-mem observe -lead <slug> -surface <surface> -strategy <strategy> -outcome parsed -note 'HOLD hard_wall: primitive=<exact>; target=<flag/boundary>; failed_step=<step>; alternate=<shape>; root_cause=<why>'"
```

If any required field is missing, do not suppress. Requeue the smallest next mutation instead.

The `observe -note` above RECORDS the wall; it does not terminate the lead. Since 2026-09-02 the wall
transition is gated on a typed signal, never on `hard_wall:` prose in a free-text note, because a note
describing a walled CEILING ARM used to close the whole lead and make `package-lint` refuse an already
lint-clean package. To actually terminate a lead, use the typed route:

```sh
./bin/appleworm-mem escalate-close -lead <slug> -wall "hard_wall:<primitive>; flag=<target>; failed=<step>; alternate=<shaping>; root_cause=<why>"
```

(or `observe ... -wall-lead` for an observation that really is asserting the lead wall). Walling one arm
of a multi-arm lead is NOT a lead wall: record it with `observe -note` and leave the lead open.
