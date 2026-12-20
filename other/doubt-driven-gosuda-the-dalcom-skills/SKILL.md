---
name: doubt-driven
description: 'Use when a non-trivial decision sits under uncertainty and correctness matters more than speed. Not for patch review: use reviews.'
---

# Doubt-driven development

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Some decisions are too important to trust to the person who just made them, including you. This skill sets up a hostile reading of your own work: you state the decision plainly, hand the bare evidence to a critic who has not seen your reasoning, and answer every objection before the decision ships. Everything here is read-only and runs in chat. Suggested fixes come back as recommendations you may apply yourself, never as edits this skill makes.

Use it for a non-trivial decision under uncertainty, for any claim the type system or compiler cannot check, and before committing non-trivial code. Do not use it for patch review. Skip it for trivial edits (typos, comments, a one-line config tweak) and for facts you can check directly yourself; when skipping an expected check, note the skip in one line.

## State the decision as a claim

Name the decision compactly so it can actually be attacked:

```
CLAIM: "<statement>"
WHY THIS MATTERS: <consequence>
```

If you cannot state it that compactly, you do not have a decision yet; you have a vibe. Surface that and stop; nothing below can review a feeling.

## Isolate what the critic gets to see

Pull out the smallest unit that fits in one read: the artifact (a diff, function, proposal, or assertion plus its supporting evidence), the contract (the constraint the artifact must satisfy), and paths to referenced sources. Strip out your CLAIM, reasoning, deliberation, narrative self-report, and on-disk deliberation notes before handing it over. A reviewer who sees your conclusions will validate them instead of breaking them. A 500-line PR is not one unit; decompose it first.

## Get a hostile reading from an isolated subagent

Spawn one new read-only reviewer subagent per cycle (never fork or resume an earlier reviewer) and give it this adversarial prompt verbatim, so it overrides any default balanced-response shape:

```
Adversarial review. Find what is wrong with this artifact.
Assume the author is overconfident. Look for:
- Unstated assumptions
- Edge cases not handled
- Hidden coupling or shared state
- Ways the contract could be violated
- Existing conventions this might break
- Failure modes under unexpected input

Do NOT validate. Do NOT summarize. Find issues, or state
explicitly that none could be found after thorough examination.

ARTIFACT: <paste artifact>
CONTRACT: <paste contract>
SOURCES: <referenced source paths, if any>
```

Send artifact, rubric and sources only: the ARTIFACT, CONTRACT, and SOURCES fields above. Strip author rationale, including the CLAIM, WHY THIS MATTERS, narrative self-report, and on-disk deliberation notes. If a specialized reviewer's default shape cannot be overridden to issues-only, use a generic read-only subagent carrying the same prompt.

If a reviewer subagent fails, times out, returns empty output, receives biased context, or omits the isolation fields, retry once with a new read-only subagent. If the retry fails, times out, returns empty, receives biased context, or omits those fields, or if subagent spawning is unavailable (including inside a nested subagent), stop and report `not run`; never report zero findings. Never self-review. Record isolation per cycle on two separate axes instead of claiming bare "fresh": `parent-turn: verified` or `parent-turn: unverified`, and `host-instructions: excluded` or `host-instructions: leaked (<carrier>)`, naming any carrier-injected `AGENTS.md` or `CLAUDE.md` the harness cannot exclude.

## Answer every finding honestly

Re-read the artifact against each finding before classifying it. Rubber-stamping the critic fails just as surely as ignoring it. Take each finding in this order: first match wins.

1. Contract misread: the CONTRACT was unclear or incomplete. Clarify the CONTRACT in the critic packet (or recommend updating the source contract) and re-classify next cycle.
2. Valid and actionable: a real issue. Recommend the artifact change for the user or caller to apply before the next cycle.
3. Valid trade-off: real, but fixing costs more than accepting. Document the trade-off.
4. Noise: correct under context the reviewer lacked. Note it, and consider adding that context to the contract.

For the highest-severity valid finding, name the cheapest check that would overturn it (a file read, a single command, a minimal reproduction) and run that check before looping again. When no check is cheaper than the fix, record null with the reason instead of inventing one.

Watch for doubt theater: across 2 or more cycles where the critic surfaced substantive findings, zero findings classified as actionable means the critic is validating, not doubting. Stop and escalate to the user.

## Knowing when to stop

Stop when the next iteration returns only trivial or already-considered findings, when 3 cycles are done, when subagent review cannot run (`not run`), or when the user explicitly says to ship. Three cycles is the bound, not a suggestion: do not grind a fourth alone; escalate to the user instead. If 3 cycles still surface substantive issues, that is information about the artifact: it may not be ready, so say so. If 3 cycles is obviously insufficient because the artifact is large, the artifact is too big. Go back, decompose it, and review the pieces. Never lift the bound to fit the artifact. Across a single task, cap separate consults at four; if the work needs more than four, split the task or ask the user instead of consulting again.

A stopped cycle with every finding classified is a valid partial result. Unclassified or rubber-stamped findings are not.

## What you hand back

A report listing each CLAIM, the per-cycle isolation (`parent-turn: verified | unverified` and `host-instructions: excluded | leaked (<carrier>)`), the reviewer findings (or `not run` when spawning failed after one retry or is unavailable), each finding's classification (contract misread / valid + actionable / valid trade-off / noise), and the stop condition met. Actionable findings carry a recommended artifact change, stated as a recommendation, not an applied edit.
