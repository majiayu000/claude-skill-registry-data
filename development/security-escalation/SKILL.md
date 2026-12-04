---
name: security-escalation
description: Daily check for serious security issues across the org's repos (Dependabot, code scanning, secret scanning, private advisories, platform advisories). Escalates only what matters, excluding purely transitive vulnerabilities inherited from Home Assistant or SignalK.
context: fork
agent: infra-lead
---

# Daily security escalation

Silence is the expected outcome. What is escalated is decided by
`policies/security_escalation.md`.

## Gather, per repo in `products.toml`

In a cloud routine the alert APIs are blocked: read the alert lists from the latest
`hq-private/data/github/YYYY-MM-DD.json` instead (fields mirror the API below; `{"error": ...}` means the
snapshot couldn't read it). Private advisories still work via `gh api`.


- Dependabot: `gh api repos/<org>/<repo>/dependabot/alerts?state=open --paginate`
  (fields: `security_advisory.severity`, `security_vulnerability.package`, `dependency.relationship`
  `direct|transitive|unknown`, `dependency.scope` `runtime|development`, `dependency.manifest_path`)
- Code scanning: `gh api repos/<org>/<repo>/code-scanning/alerts?state=open` (404/403 = not enabled; note it, don't fail)
- Secret scanning: `gh api repos/<org>/<repo>/secret-scanning/alerts?state=open`
- Privately reported advisories: `gh api repos/<org>/<repo>/security-advisories?state=triage`

Once per run, not per repo:

- uv advisories, since uv builds, locks and packages every Python repo but never shows up as a
  Dependabot alert: `gh api "repos/astral-sh/uv/security-advisories?state=published"` (in a cloud
  routine, WebFetch https://github.com/astral-sh/uv/security/advisories instead). Only those
  published since the previous report.
- Node.js security releases, since every SignalK plugin runs on Node and Node CVEs never reach
  Dependabot: WebFetch https://nodejs.org/en/feed/vulnerability.xml (posts listed at
  https://nodejs.org/en/blog/vulnerability). Only posts since the previous report. A
  pre-announcement gives the lines and top severity but no details; note it in one line and
  check again once the release post is out.
- Platform advisories, since Home Assistant and SignalK flaws hit our users whatever our own
  dependencies say: `advisories` in the latest `hq-private/data/github/YYYY-MM-DD.json`, one list
  per package in `security_watch` in `hq.toml` (reviewed GitHub advisories from the last 30 days,
  with `epss` and `kev_added`). An advisory listed under two packages is one item. New means its
  `ghsa` isn't in the history of `hq-private/reports/security/current.md` (`git log -p`).
- OpenSSF Scorecard, a weekly supply-chain view per public repo with a `scorecard.yml` workflow: WebFetch
  `https://api.securityscorecards.dev/projects/github.com/<org>/<repo>` (no key; 404 = not yet published,
  note it once). If the host is blocked in the routine's network, that is a one-line data gap, not a failure. What to
  escalate is in the policy; compare with the last version of `hq-private/reports/security/current.md`.
- Exploitation: `kev_added` on Dependabot alerts and advisories is the date it entered CISA's Known
  Exploited Vulnerabilities catalog (null if it isn't there), and `epss` the estimated chance of
  exploitation (0 to 1). If `kev` in the snapshot is `{"error": ...}`, null means unknown: note the
  gap.
- Advisory text, for judging exploitability: `advisory_text["<CVE or GHSA id>"]` in the snapshot,
  for every id in an open code-scanning rule or Dependabot alert (OSV: summary, details, CVSS
  vector, references; for CVEs also the Debian releases with a fixed package, which says whether a
  base-image bump fixes a Grype/Trivy alert). Don't WebFetch osv.dev, NVD or distro trackers from a
  cloud routine; they're blocked. Only an `{"error": ...}` entry or a missing id is a data gap.

## Providers and merging

The providers are listed under `[capabilities.security]` in `hq.toml` (evidence in
`reference/skill_providers.md`). This skill is the step that merges them: it doesn't scan anything itself.

- Code scanning holds several tools: group its alerts by `tool.name` (CodeQL, Grype, Scorecard, zizmor, and any
  other provider added there). A tool name that isn't a provider in `hq.toml` is still read; mention it once
  so the list can be updated.
- A provider whose `status` is `candidate` may not be running yet. Its absence isn't a data gap.
- **One finding, several reports**: merge before applying the rules, keeping every source's link.
  - The same advisory (GHSA or CVE id) in the same repo, from Dependabot and Grype: one finding. Dependabot's
    relationship and scope decide rule 4. Grype's says whether it's in the published image.
  - The same workflow file and line from CodeQL (`actions/` queries) and zizmor: one finding. Use zizmor's audit
    name, which is more specific.
  - A Scorecard check failing for the same cause as a zizmor finding (Token-Permissions ↔ `excessive-permissions`,
    Dangerous-Workflow ↔ `dangerous-triggers` or `template-injection`, Pinned-Dependencies ↔ `unpinned-uses`):
    report the zizmor finding, which has the location, and leave the Scorecard check out of the count.
- In the counts table, count a merged finding once, under the tool that decides it.

## Escalate

Apply `policies/security_escalation.md`: its numbered rules (rules 4, 6, 7 and 8 also say what
stays exposed and what to tell the maintainer), the Scorecard rule, the order, and when an alert already escalated
is escalated again. Compare with the last version of `hq-private/reports/security/current.md` and its history (`git log -p`).

## Output

Always rewrite `hq-private/reports/security/current.md` (see "Rolling reports" in `AGENTS.md`), short (see "Working rules" in `AGENTS.md`); its git history is the audit trail. Nothing
to escalate → one line, plus a line per data gap (e.g. snapshot missing or stale). Otherwise the
escalations, each with its hq issue link. Add the table of counts per repo (escalated /
excluded-transitive / other open) only when a count changed, and only the changed rows; on the
first run of each month write the full table and the repos with scanning not enabled.

Escalations become hq issues per "Issues and PRs" in `AGENTS.md`: labels `security-escalation` plus
the area (the repo's product line: `homeassistant`, `signalk`, `picoware`, `mqtt`, `hq`, `org`), assigned to the
maintainer, one issue per escalation, never a standing one: titled with the fix and severity, e.g.
`homeassistant: upgrade aiohttp in supernotify (high, CVE-2026-1234)`. Alerts fixed by the same
action (one package across repos) share an issue, one checklist item each: repo, alert link,
severity, why it matters, and what the human must do. If an issue for the same package is open, add
to it and post a flagged comment; close issues whose alerts have all closed.
Where the fix is a change an agent can make (a pin bump, a CodeQL config, a small code fix), build
it as a PR in the product repo and link it, so the human only reviews and merges. This is what pages
the maintainer.
Never paste secret values into the report or issue, only alert links.
