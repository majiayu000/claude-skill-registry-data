---
name: kb-triage
description: "CVE workflow: fingerprint to PoC, safe verification, severity, report template"
metadata:
  tags: "methodology, fingerprint, verification, evidence, severity, cvss, report"
  category: "exploit"
---

# Methodology — index

Part of the CVE knowledge base skill. Read this before opening a category: it fixes the
order of work, the evidence standard, and how a confirmed vulnerability is written into
KESTREL's report. No specific CVEs here.

## Order of work

**identify the asset → fingerprint → version → match an entry → minimal verification →
exploit → forensics → cleanup**

## Entries

| File | Contents |
|---|---|
| [fingerprint-workflow.md](references/fingerprint-workflow.md) | Asset classification and fingerprint-to-entry matching |
| [safe-verification.md](references/safe-verification.md) | Tiered verification, blast radius, evidence and cleanup rules |
| [report-template.md](references/report-template.md) | Report structure: title, summary, reproduction, impact, remediation |

## Three iron rules

1. **No conclusion when the version does not match.** A PoC that got no response could
   be a patch, a WAF, or a version outside the range. Write the three apart; do not
   collapse them into "not vulnerable".
2. **Read-only first, write later.** Prove the fact with `GET /version`, `INFO`,
   `/actuator`, a config read. Write-type PoCs (webshell, config change) are a second
   step and need explicit authorization.
3. **Every conclusion carries a minimal reproducible proof:** one command and one raw
   response, as text. Screenshots and a scanner's "vulnerable" banner are not evidence.

## Severity (the values KESTREL reports use)

| Situation | severity |
|---|---|
| Unauthenticated RCE, domain or device takeover, anything that moves money | critical |
| RCE from a low-privileged account, arbitrary file read, unauthorized read of sensitive data, credential disclosure | high |
| Information disclosure under narrow conditions, enumeration, low-frequency abuse | medium |
| Hardening note or methodology, no direct impact | (not a finding) |

CVSS in an entry is a reference; the reported severity follows this table. On conflict
this table wins. A money-flow issue is **critical** even when CVSS computes 8.x, and the
write-up must say whether the state change was actually proven to reach funds.

## Writing the finding into KESTREL

A confirmed vulnerability is recorded with the platform's own tools, not with a shell
one-liner:

1. `report_finding` with `vulnclass`, `severity` (`critical|high|medium|low`),
   `summary`, `evidence` (raw request/response or command output, redacted),
   `intent_id` (the intent you are working), plus `asset_ids` and `traffic_refs` when
   you have them. It returns a `finding_id`.
2. `update_finding_report` with that `finding_id` and the full Markdown write-up —
   structure it like [report-template.md](references/report-template.md): asset and version,
   root cause, reproduction, impact, remediation. It replaces the previous text
   wholesale, so send the complete document.
3. `list_findings` first if you suspect this was already reported: a re-test of the
   same issue updates the existing finding instead of adding a near-duplicate.

Do not write a finding for something you have not reproduced. If a PoC is inconclusive,
say so in the intent's result and move on — a false positive costs more than a gap.

## Working the engagement, not a checklist

KESTREL runs a goal graph, not a fixed pipeline. Each round:

1. Read the intent you were given and the "what is already dead" block: it lists what
   this engagement has already ruled out. Do not re-run a dead technique.
2. Load this skill's category index for the target's fingerprint
   (`references/<category>/index.md`), pick the entry, read it.
3. Verify against the entry's pass/fail criteria. On a hit, record the finding; on a
   miss, say which of the three reasons applies and move to the next candidate.
4. Report the result of the intent (`goal_met` / result text) with the exact command and
   the exact output. The planner uses that to choose the next intent.

One technique per intent, every step persisted. If a step needs a decision you cannot
make, stop and say what you need rather than guessing.
