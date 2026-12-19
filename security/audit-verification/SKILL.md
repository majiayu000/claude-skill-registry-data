---
name: audit-verification
description: When an automated audit tool or multi-agent pipeline produces findings, verify each one against the actual code state before reporting or remediating. Use whenever audits drive a remediation task — they have non-trivial false-positive rates.
effort: high
---

# Audit Verification Before Remediation

## When to use

Any time an automated audit produces findings you're about to act on:

- SEO audits (claude-seo:seo-audit, Lighthouse, Screaming Frog)
- Security scans (Snyk, Dependabot, custom security agents)
- Lint reports treated as authoritative
- Accessibility audits
- Multi-agent audit pipelines where individual agents may have stale or partial context

Especially when remediation involves editing code or content the user trusts is correct.

## When NOT to use

- Spot fixes — single finding, obvious, takes 30 seconds to validate while fixing
- The audit IS the source of truth (test failures from `mix test`, type errors from `tsc`) — verify what failed, don't second-guess the failure itself
- Audits with a known clean track record on this exact codebase

## How to use

### 1. For each finding, identify a verification command

| Finding type | Verification |
|---|---|
| "X is missing on page Y" | `curl -sS <url> \| grep "X"` or Playwright DOM eval |
| "Config Z has wrong value" | Read the config file directly |
| "Function F doesn't exist" | grep for it |
| "JSON-LD block missing" | curl + extract `<script type="application/ld+json">` blocks |
| "Schema field W invalid" | Parse actual JSON-LD output |
| "File `X` doesn't have attr `Y`" | grep -n |

### 2. Batch-verify in a single tool call

Use Bash with `&&` chaining or parallel curls. Don't trust the audit; trust your own observation.

### 3. Reconcile each finding to one of three states

- **CONFIRMED** — proceed to remediation
- **ALREADY-DONE** — no-op; note in report so future audits don't re-surface
- **INACCURATE** — audit was wrong; skip remediation, document the mistake

### 4. Report the reconciliation explicitly

When summarizing to the user, list which findings were verified-no-op or inaccurate. This prevents busywork and gives the user calibration on the audit tool's reliability.

## Why it matters

False-positive rates of ~15-20% are normal for automated audits, and most false positives are already-fixed items the tool never re-checked. Remediating them unverified adds duplicate or conflicting code — net-negative changes driven by trust in the audit.

## Anti-patterns

- ❌ Bulk-apply remediation from an audit without per-finding verification
- ❌ Trust the audit's verdict on items you can independently observe in 30 seconds
- ❌ Skip the reconciliation report — future audits will re-surface the same items unless documented
- ❌ Treat audit-agent confidence scores as accuracy; verify regardless of stated confidence
