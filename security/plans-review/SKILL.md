---
name: plans-review
description: 'Use when a plan needs an independent read-only assessment before execution. Not for code review (use reviews), drafting plans (use plans), or executing them (use autopilot).'
---

# Plan review

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

The verdict never authorizes edits or execution.

## Handoff

Start a new read-only reviewer for each pass. Never fork or resume an earlier reviewer. Never self-review or substitute a same-context review. Give the reviewer the artifact, rubric and sources only: the plan bytes, the eight criteria below and the cited source paths. Strip author rationale. Omit earlier verdicts unless the reviewer must audit one.

Report `parent-turn: verified` or `unverified` separately from `host-instructions: excluded` or `leaked (<carrier>)`. Require `parent-turn: verified` with either excluded host instructions or disclosed, demonstrably neutral conventions. A missing field, unverified separation, leaked non-neutral instructions, bias or unknown influence is invalid isolation and invalidates the pass; it yields no usable verdict.

If the pass is invalid, biased, missing, incomplete, fails, times out, or returns nothing, including invalid isolation, retry once with a new read-only worker and the same neutral input. plans-review alone owns this sole retry for a failed assessment of these bytes; the enclosing caller adds no second retry for the same bytes. Never retry a valid verdict (PASS, AMEND, or REJECT) because the caller disagrees with it. If the retry is also invalid or incomplete, fails, or no worker can run, return not run with the isolation fields as observed, keep partial evidence, and block the verdict and dependent decisions.

## Check eight criteria

1. Scope: one problem with explicit scope.
2. Cut first: needless layers are removed before structure is added.
3. Grounded anchors: every cited path, symbol, command, and source line is verified against the cited revision.
4. Independent oracle per criterion: each acceptance criterion names an independent check and a plausible fault it catches.
5. Dependencies and writes: ordered dependencies, exclusive writes per scope, and stop conditions.
6. Failure and limits: failure, rollback, migration, security, concurrency, and resource limits are stated.
7. Authority: each action follows from the request. Routine publication and verified feedback resolution stay within the named targets. Critical or destructive actions require consent and recovery. Block force-pushes, published-history rewrites and pushes to main, default, protected or unverified refs. Review alone grants no authority.
8. No guesswork: no decision is left for the implementer to guess.

## Return a machine-readable record

After the sole retry in Handoff, return not run when isolation remains invalid, or when a criterion remains unchecked for lack of facts, sources, or reviewer coverage. An incomplete or invalid first pass triggers that retry; it does not by itself end the assessment. With all eight assessed, return `PASS` for no findings, `AMEND` for fixable gaps (an unresolved dependency, missing check or unverified anchor), or `REJECT` for a fundamental conflict with constraints. AMEND with only minors (blocking: 0, major: 0, minor: > 0) is an AMEND, not PASS. It permits no execution or handoff on the current digest. The caller closes it only by fixing each applicable minor, freezing the revised bytes, and submitting them for a new review that returns a genuine PASS. The reviewer does not convert it to PASS, and the counts and findings stay as returned; acceptance or deferral recorded outside the frozen bytes does not close it. If a minor remains in unresolved disagreement, or fixing applicable minors produces no byte change, stop before execution and handoff. Identify each finding by severity, stable location (path plus section or symbol, with line as observed), evidence, and required edit. Incidental line shifts, digest changes from unrelated byte churn, timestamps, and ledger renumbering do not create a new cause. Key repeated unresolved causes on that normalized identity, not on `artifact_sha256` alone.

artifact_sha256 is the SHA-256 hex digest of the exact bytes sent for review, including the plan-mode jsonl ledger block when that block is part of the artifact. In reserved-write mode those bytes are the amended chat bytes only; a pre-existing input file is not bound. When a file was written before freezing, the sent, chat, and file copies must match. After approval in reserved-write mode, compare an output file's digest only after writing the reviewed chat bytes to it; a matching write does not change the artifact, a mismatch does. Any later change to the reviewed bytes, including added requirements, a ledger advance that invalidates frozen IDs, ledger settling or renumbering in the frozen block, or reformatting, invalidates the verdict and requires a new frozen artifact and a new review.

```yaml
verdict: PASS | AMEND | REJECT | not run
criteria_checked: <0-8>
blocking: <n>
major: <n>
minor: <n>
artifact_sha256: <hex>
parent-turn: verified | unverified
host-instructions: excluded | leaked (<carrier>)
findings:
  - severity: blocking | major | minor
    location: <path:line or section>
    evidence: <cited fact>
    required_edit: <what must change>
    rationale: <why it blocks>
```

On `AMEND` or `REJECT`, every finding carries `(severity, location, evidence, required_edit, rationale)`. On `PASS`, `criteria_checked: 8`, `findings` is empty (`findings: []`), and `blocking: 0`, `major: 0`, and `minor: 0`. On a minor-only `AMEND`, `blocking` and `major` are zero and `minor` is greater than zero.

`plans-review` is read-only and writes no receipt file; when writes are permitted, its caller persists this verdict record verbatim into a content-addressed sidecar receipt file outside the frozen plan bytes (never mutating the frozen plan file).
