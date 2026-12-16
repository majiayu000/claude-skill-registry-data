---
name: zero-click-scout
description: Use for bounded plain-LLM scout passes that seek new 0-click or no-user-interaction Apple leads from existing APPLEWORM intel, active leads, and submission history before committing to RE, fuzzing, or packaging.
---

# Zero-Click Scout

Goal: recover the useful plain-model simple-prompt scout behavior without bypassing APPLEWORM gates. Use the available fallback order instead of pinning this lane to one backend: Claude, then Codex, then Kimi K3, then local MLX advisory text when enabled.

This is a scout lane, not a verdict lane. It may propose concrete leads and first cheap proofs. It may not mark a finding verified, package-ready, duplicate, dead, or hard-wall.

## Inputs Required

Read all four before proposing a candidate:

1. Research intel cue or bounty row: component, boundary, bug class, primitive, harness idea, artifact requirement.
2. Current APPLEWORM state: active queue row, open escalation, recent `yield-plan next`, or recent feedback blocker.
3. Previous work: confirmed findings, package statuses, crash/ignored audits, and package notes.
4. Submission history: submitted-surface token count or package/submitted ledger signal; use it to avoid exact repeats and to hunt siblings instead.

If one input is missing from the scout packet, stop and repair the packet before brainstorming.

## Candidate Shape

Return 2-4 candidates (or the zero-candidate block below). Each candidate must fit this structure:

```text
candidate=<short id>
source_intel=<cue/package/current-lead ids used>
apple_victim=<real process/service/consumer>
delivery=<Messages/BlastDoor, Mail preview, QuickLook thumbnail, Spotlight, AirDrop/AWDL, ShareKit/WebKit, or other no-user-interaction path>
attacker_field=<exact field/count/index/type/path/length under attacker control>
primitive_hypothesis=<OOB read/write, UAF, type confusion, policy confusion, parser trust bug>
first_cheap_proof=<one command or bounded RE step>
expected_gate0=<IPS/log/readback/sysdiagnose/side effect from distinct Apple victim>
not_duplicate=<submitted/package/current-lead cross-check>
next_skill=<specific skill to load if promoted>
```

## Zero-Candidate Outcome

If the packet truthfully yields no concrete candidate, do not pad with repeat or user-interaction-only candidates. Return exactly one block and no `candidate=` lines:

```text
no_candidate=<no-delivery-bridge|cue-covered-by-existing-leads|victim-absent-on-build|packet-out-of-scope>
source_intel=<packet cue/lead>
exclusion=<packet-linked evidence for why no candidate exists>
next_evidence_needed=<evidence that would reopen this cue>
```

`runner/llm-scout.mjs` validates the typed reason and the packet cue/lead reference. The queue command records it as `outcome=hold`, `failure_class=none`, `next_action=pivot` with the artifact, which parks the scout row for the recent-service window instead of relaunching the same packet. A newer failure or no-progress row on the cue reopens it.

## Allowed Work

- Read files, disassembly notes, package summaries, ledgers, and public-intel manifests.
- Rank likely Apple victims and delivery paths.
- Produce a scout artifact under `work/leads/zero-click-scout_*/zero_click_scout.md`.
- Start with `appleworm-mem feedback action` and end with a paired `feedback observation`; when invoked through `runner/llm-scout.mjs`, the wrapper command owns that feedback pair.

## Not Allowed

- No blind fuzzing. Any fuzzing proposal must name the leaf, trusted field, offset, mutation strategy, and coverage target first.
- No package-ready, submit-ready, verified, duplicate, or dead verdicts.
- No same-process library self-corruption as proof.
- No target trigger until the candidate names a real victim/consumer and an expected Gate-0 artifact.
- No generic list of surfaces. A candidate without an attacker-controlled field and cheap proof is not a candidate.

## Promotion Rule

Promote exactly one candidate only when it has:

- a real Apple victim/consumer,
- a no-user-interaction or remote/proximity delivery route,
- a named attacker-controlled field,
- a first cheap proof that can be run within one cycle,
- a not-duplicate rationale against current leads and prior submissions.

Promotion means create or lease a concrete APPLEWORM lead and route to the named skill. It does not mean reporting to Apple.
