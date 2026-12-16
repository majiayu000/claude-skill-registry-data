---
name: apple-red-team
description: >
  Rejection-first red-team of an Apple Security Bounty finding before you call it submittable.
  Role-play an Apple analyst trying to REJECT: the 15 rejection angles, the counter-argument
  survived/unsurvived rule, the named anti-pattern traps, and the loop's real false-positive
  taxonomy. Use before packaging ANY finding, and whenever a subagent/loop says "EXPLOITABLE"
  or "NEG" (both verdicts are untrusted until you verify the addresses yourself).
phase: expert-validation
prerequisites: validation_packet, runtime_artifact, appleworm_pass_provenance
chains_with: apple-submission-report, apple-verify-gates, apple-target-flags
gate_artifacts: redteam_verdict, evidence_claim_map
default_oracle: rejection-angle-review
validator_roles: independent-redteam, duplicate-checker, impact-calibration-checker
negative_policy_traps: weak-boundary, theoretical-chain, inflated-severity, loopback-leak
---

# Red-team an Apple finding (default stance: REJECT)

Survive every angle with concrete, reproducible evidence (file path, log line, register trace, disasm, API contract, Apple doc) or abandon. **Any unsurvived angle → DO NOT submit.** A weak/NEG submission is worse than none — each strike raises standing risk; Apple threatened program removal on 2026-05-29.

## The 15 rejection angles
1. **Return-codes-not-proof** — does output show a side effect or just kernel/daemon acceptance?
2. **By-design** — documented API behavior? Intended entitled-binary path?
3. **Duplicate** — prior CVE / blog? Check https://support.apple.com/en-us/100100.
4. **SIP-off artifact** — tested on SIP-on target version, or only 15.7.3/SIP-off? (Exception: App-Sandbox/Seatbelt/TCC boundaries are SIP-independent; a denied-baseline proves enforcement regardless of SIP.)
5. **Hedged impact** — "may weaken"/"could allow"/"potentially"? Analyst rejects hedges.
5a. **Measured impact numbers** — if the finding asserts bytes leaked, rows exposed, requests amplified, or key-hours stranded, the `appleworm-mem observe` row must carry the matching `-impact-*` field. A prose claim like "leaks heap bytes" with `impact_bytes_leaked=0` is a hedge; fill the measured field or downgrade the tier.
6. **Theoretical chain** — "chains with VULN-X" is speculative unless built + shown.
7. **No new capability** — reachable via a legitimate public API already? (run the §10 differential.)
8. **Attacker-input trap** — output bytes explainable by the attacker's own input? (wTotalLength / loopback pattern.)
9. **Caller defense** — any frame up the stack kills the primitive? (apple-verify-memsafety §9.)
10. **Too obvious** — 5-min-grep find? Likely already reported or by-design.
11. **3rd-party software** — software Apple does not deliver? Report to that vendor, not Apple. Third-party/open-source code Apple ships (e.g. OpenSSH, curl, libarchive in the OS) is in scope.
12. **Contrived execution environment** — only fires with shrunken pthread stack / lowered rlimit / GuardMalloc / DYLD_INSERT / custom allocator? Real target doesn't run that way. NEG.
13. **Static-only or self-boundary-only reach** — kernel/AMFI/daemon reach claimed via Ghidra call graph with no runtime panic IPS / log line / dtrace? Or standalone Apple-library harness corrupts only its own process/fake object with no distinct victim consumer? NEG/HOLD. `procName` must be the victim that ingested attacker input across the boundary. OE90000000000020 was closed duplicate/no-boundary despite real `libcorecrypto` leaf crash.
14. **Recoverable DoS without boundary bypass** — title/worst-case says "DoS"/"panic"/"crash"/"infinite recursion"/"stack overflow" and the process restarts clean? NEG. In-scope only when it bypasses a boundary: bootloop/unrecoverable state, persistent disable of AMFI/SIP/codesign/SSV, attacker-controlled data loss/corruption, lockscreen-DoS exposing data, persistent kill of a security-critical service.
15. **Target Flag omitted / weak / FABRICATED** — category supports a flag but the report ships a generic crash, a one-run miss, or `FLAG_NOT_CAPTURED` with no hard wall (under-claim); OR a `FLAG_CAPTURED` whose bits are partial / loopback / read in-process and embedded / captured in the same process that built the input (over-claim). Load **apple-target-flags** and run its capture-run audit.

## Static-RE proof audit
If any claim depends on static app/helper behavior, endpoint construction, ObjC/Swift branch reasoning, Mach-O offsets, or `.ips` root cause, require a `macos-re-proof-workflow` note: target profile -> static clue -> runtime probe -> observed state -> victim artifact. Strings, symbols, decompiler branches, and endpoint URLs do not survive red-team without that note.

## Counter-argument rule
For each angle: attempt a counter with concrete reproducible evidence → classify **survived** or **unsurvived**. Any unsurvived → do not submit; state the gap work. All survived → attach the red-team transcript.

## Subagent / loop verdicts are untrusted (both directions)
- "EXPLOITABLE" from a subagent ≈ 85% fabrication on exploit claims. Verify every address/instruction yourself. Safe to trust only for factual enumeration (strings, symbols, class names).
- "NEG / can't-reach / hardened / app-only" is ALSO a hypothesis, not a result. Break the wall yourself before folding: synthesize the seed via the platform's own write/encode API, lldb-break the sink on the REAL delivery path (don't infer app-only from "the thumbnailer maps the lib" — breakpoint the function), runtime-test the primitive. A found-primitive behind an UNTESTED gate is a keep-pushing HOLD. Verify the WIN as hard as the wall.

## Kill-claim discipline (verify a "dead" as hard as an "exploitable")
Flip the question from "is this a bug?" (invites optimism + selective reading) to "what concrete facts would KILL this lead?" — but a fabricated kill-claim is indistinguishable in TONE from a real one. So: (1) pin ground-truth facts from your OWN RE pass first (`length_field_checked=no` = w2 flows to the memcpy size with no `cmp`/`b.hs`; `count_field_checked=yes` = `cmp w3,#0x100; b.hi`); (2) verify each kill-claim against those pinned facts; (3) discard the false ones — and note a surviving kill-claim can still be TRUE-BUT-OFF-TARGET (the count was bounded but the overflow was via the length). The non-skippable rule: NEVER close a lead on a claimed guard you have not SEEN in the disassembly with your own eyes (pairs with GATE 0c / push-harder — a "NEG/hardened" is a hypothesis until you've seen the guard).

## Early rabbit-hole detection (a multiplier that was ZERO from the start)
Distinct from GATE 0c (hard-to-reach ≠ dead): a rabbit hole is a lead where reach × impact × novelty × proof had one term at ZERO from the start, and because the technical work is real you can dig for weeks before the zero surfaces. Score each 0–3 and read the WEAKEST term so it can't hide behind three strong ones. The five, each with its early tell:
- **opens-unprivileged mirage** (reach=0): you got excited at `IOServiceOpen` success but never probed the EXACT target selector — probe it first with junk (`iokit-userclient-reach`).
- **trust-on-read tease** (impact=0): your corruption is a READ and you're assuming it "leads to" a write — grade it as disclosure until you SHOW the write.
- **fresh-kext grind** (no bug to score): your only reason to stay is the code is new and it keeps checking out clean — set a falsification budget up front and honor it.
- **null-deref that won't upgrade** (impact=0): tiny FAR (`0x28` = base 0 + field offset) — you can't map the zero page so no groom lands; upgrade only with a one-sentence exact mechanism.
- **structural ceiling you refuse to accept** (impact capped): a value truncated through a 32-bit register can never form a kernel pointer; a device bounds-rejects every I/O; an assertion fires first. File the precise partial-control finding, don't argue past the ceiling.

## Distinct-victim boundary (Gate 0 boundary clause)
A crash IPS must fault inside a DISTINCT VICTIM that ingested the attacker input across a delivery/privilege boundary (sandboxed app target, system daemon, BlastDoor, QuickLookThumbnailsAgent, Spotlight mdworker, WindowServer) — not your own PoC harness parsing a file it created in the same process/uid. Check `procName` in every IPS. Self-inflicted same-process same-uid crash = HOLD (Apple closed OE900000000025 on exactly this).

## App-Sandbox reach proof
A sandbox-reach claim must be reproduced by a **real codesigned App-Sandbox `.app`** with `com.apple.security.app-sandbox = true` and no temporary mach-lookup entitlement, or by a runtime probe from such an app. `sandbox-exec` with a permissive profile — especially `(allow default)` or an explicit `allow mach-lookup` grant for a service not globally allow-listed — is simulation, not proof. Either verify the service is in the real `/System/Library/Sandbox/Profiles/application.sb` allow-list or attach `sandbox_check`/denied-baseline evidence from the real container.

## Named anti-pattern traps
- **err=0**: `if(err==0)printf("EXPLOITED")` — verify visually or via readback.
- **Readback ≠ real**: API updates internal state but the daemon/compositor ignores it. Verify the observable effect.
- **Reached-but-aborted**: daemon dispatched then returned a late-stage error. Reaching error N ≠ proof N+1 ran. Privilege = observable mutation of state the caller cannot otherwise cause.
- **Device-served loopback**: "0xCC recovered" but the device/daemon was sent 0xCC. Info leak must show bytes the attacker could NOT supply (kernel ptrs, cross-process data, true uninit).
- **By-design**: `networksetup`/`defaults`/`tccutil`/clipboard/keychain-metadata changes from the entitled uid = documented. Not a vuln.
- **Caller-owned metadata**: changing metadata you own isn't a vuln unless a privileged Apple component demonstrably trusts it and takes a new action (need before/after from the privileged side).
- **Public-capability differential (§10)**: run the public-CLI equivalent (`diskutil`/`bless`/`nvram`/`defaults`/`tccutil`/`system_profiler`) as the same uid; if the same bytes/effect are obtainable, the daemon dispatch is not a vuln.

## The loop's real false-positive taxonomy (don't repeat)
Flag-contrivance (sandbox-exec custom-allowing a service NOT in real `application.sb` — the airportd trap; verify the global-name is in `/System/Library/Sandbox/Profiles/application.sb` or that a genuine codesigned app-sandbox `.app` reproduces) · huge-FAR OOM dressed as controlled write · own-harness self-crash · pixel-blind thumbnail FP (QL returns a generic gray icon to the sandboxed caller, not content — pixel-diff it) · in-process unarchive "flag" with no boundary.

Do NOT switch to cheerleader mode when the user wants a submission. Defend or fold. When all angles survive, load **apple-submission-report**.

## XPC PoC correctness and the Code=4097 "looks-dead" trap (verify the WALL as hard as the WIN)

A NEG / "doesn't reproduce" / "VM quirk" verdict on an XPC PoC is a hypothesis,
not a result — most often it is a PoC bug, not a fixed target. Before you fold an
XPC lead or attribute a failure to environment/SIP/VM/"clean session":

**1. Read the DESTINATION process's log, not just the client error.** The client
usually sees only `NSXPCConnection` error `NSCocoaErrorDomain Code=4097`
(interrupted) or `4099` (invalid). The real reason is in the target daemon's
unified log:
`log show --last 3m --predicate 'process == "<daemon>"'` then grep
`undecodable|incompatible .* reply block signature|entitlement|rejected`.
"received an undecodable message (incompatible reply block signature for …)" means
the PoC's method shape is wrong — the finding is alive, the PoC is broken. A PoC
that only ever yields Code=4097 is a BROKEN PoC, not a dead finding; it must not be
packaged as evidence, nor explained away as a capture-host/VM/clean-session quirk.

**2. Get the reply-block signature right.** `[NSXPCInterface interfaceWithProtocol:]`
on a runtime-obtained `Protocol *` cannot recover a reply block's inner arity from
the plain method encoding (a block is just `@?`). Read the EXTENDED encoding and
match it exactly:
`_protocol_getMethodTypeEncoding(proto, sel, isRequired, isInstance)` (dlsym from
libobjc) returns e.g. `v…@?<v@?i>…` — `@?<v@?i>` is a reply block
`void (^)(int)`. Never ship a guessed `void (^)(void)`; a mismatched reply block
is exactly what triggers the Code=4097 above. Confirm the win: the privileged side
effect must land on disk / in the victim log, not merely return a reply.

**3. Reach requires the right session for session-scoped endpoints.** Services that
hand out an anonymous endpoint tied to the GUI/Aqua login session (e.g.
`loginwindow`/`logind` `SessionAgent` via `LFSMCopySessionAgentEndpoint`) return
nil to a process outside that session (a raw SSH shell, a LaunchDaemon). Launch the
sandboxed PoC through LaunchServices (`open -g -n …`) inside the target user's
session before concluding "endpoint null / unreachable". Do not claim "any local
process"; claim the context you proved (e.g. an App-Store-class app the user runs).

**4. Prove a high-impact selector before claiming high impact.** If the interface
exposes a severe selector (credential-store write, forced session control) and you
only ran a benign one, the severe impact is inferred, not proven — red-team rejects
it as theoretical-chain. Prove it safely: on the capture host snapshot the target
bytes as root, run, verify + decode the side effect, then restore to the original
hash in a trap; or run in a throwaway SIP-on VM. Record the restore. Only then may
the report headline that impact.
