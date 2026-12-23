---
name: interrogate-change
description: >
  Run a fresh-context or cross-model adversarial review of a candidate change
  where only findings proven by an executable failing reproducer survive and
  unverified nitpicks are explicitly dropped.
metadata:
  author: Literate AI maintainers <literate-ai-maintainers@users.noreply.github.com>
---

# Interrogate a candidate change

Perform adversarial review from a fresh context (or a second coding-model
vendor) before pushing or requesting human review. Do not inherit the author's
rationalizations; inspect only the exact diff, repository contracts, and live
command output.

## Executable-repro filter

Run the deterministic interrogation harness in `scripts/interrogate.py`:

```bash
python3 skills/agent/interrogate-change/scripts/interrogate.py \
  --repository . \
  --findings /path/to/candidate-findings.json \
  --output _build/interrogation-report.json
```

Each candidate finding in the input JSON declares `id`, `title`, `severity`,
`claim`, and an explicit argv list `command` (no shell interpolation). The
script executes every reproducer under bounded timeouts and emits a versioned
`literate-ai/interrogation-report@1` JSON report:

- **Surviving findings (`status: "proven"`):** only findings whose executable
  reproducer actually fails as claimed (nonzero exit code, plus optional
  stdout/stderr pattern match).
- **Dropped findings (`status: "dropped"`):** speculative concerns, style
  nitpicks, missing commands, or reproducers that exit `0`. Dropped entries are
  retained in the report with their explicit `drop_reason` so review noise is
  visibly pruned rather than turned into unverified blockers.

## Judgment Python cannot encode

1. **Fresh context or cross-model review:** Do not copy the implementation
   conversation into the interrogator. Supply only the diff, touched files, and
   governing specifications or contracts.
2. **Attack boundaries, not style:** Prioritize failing invariants, edge cases,
   missing fail-closed refusals, contract drift, symlink/path escapes, and
   regressions against declared tests.
3. **2-strike premise check:** If two attempts to fix a surviving finding fail
   with the same root-cause class, stop patching symptoms and challenge the
   underlying specification, contract, or design premise.

## Fail-closed boundaries

- Never mutate tracked source files during interrogation; run reproducers in
  read-only checks or isolated temporary directories.
- Never weaken security, source-custody, SBOM, execution-authorization, or
  release-gate checks to make a reproducer pass.
- This skill never enters a generation prompt and does not replace independent
  acceptance or release qualification.
