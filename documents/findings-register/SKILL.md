---
name: findings-register
description: The mission's shared findings register — one file per finding under reports/register/, ids by area (MD security, CR code, DC documentation, QA journeys), the entry format with owner, area and route, the life-cycle from new to verified fixed, de-duplication, and how fixes are verified.
---

# Findings register

The register is the folder `$SHARED_DIR/reports/register/`, shared by every reviewer: **one file
per finding**, named by its id (`MD-007.md`), so two reviewers never write the same file. It is
the mission's record of every finding and its status; the daily brief, the report gate and Claude
Code read it. The official tracker in the repository (`docs/security/findings.md`) is separate:
a finding gets an official `F-NNN` id only when the user accepts it into the repository.

## Ids and owners

| Prefix | Area | Owner |
|---|---|---|
| `MD-` | security | appsec |
| `CR-` | code | code-reviewer |
| `DC-` | documentation | documenter |
| `QA-` | journeys | qa-lead |

You create and edit only the entries with your prefix. Ids are three digits, sequential within
the prefix, never reused. The next id: `ls $SHARED_DIR/reports/register/ | grep '^<prefix>-' |
sort | tail -1`, plus one.

## Entry format

The file `<id>.md` holds one entry:

```markdown
### CR-007 · HIGH · new — <short title>
- **Owner:** code-reviewer
- **Area:** code
- **Route:** — (or the reviewer it concerns besides you, e.g. appsec)
- **Where:** <path/to/file.ts:NN>
- **Found:** 2026-11-28, <how: the lead's item id and run stamp, or the report>
- **Path:** <what goes wrong, for whom, when; for security, who controls what and what it achieves>
- **Verified:** <what you read to confirm it, at which commit>
- **Fix proposed:** <one concrete change>
- **Official:** — (or F-079 once accepted)
- **History:** 2026-11-28 new · 2026-11-29 reported · ...
```

**Severity** is the area's: CRITICAL, HIGH, MEDIUM or LOW.
- Security: the impact of exploitation (`security-judgement`).
- Code: HIGH can lose data, money or availability, or block a release; MEDIUM is a defect with a
  workaround, or debt that will cost the next change; LOW is minor.
- Documentation: HIGH is a statement that sends a reader down a wrong path on behaviour; MEDIUM
  is a wrong value or name; LOW is wording. Something missing (a document, a section, a how-to)
  is not a wrong statement and is never HIGH: MEDIUM when a reader cannot find how to do
  something they need, LOW otherwise.

**Route** names another reviewer a finding also concerns: every `CR-` entry the code reviewer
verifies as a security defect is routed to appsec. That reviewer adds a History line with its own
view; it never edits the rest.

## Life-cycle

`new` → `reported` (in a report or brief the user has received) → `accepted` (the user took it
into the repository; record the `F-NNN` or the issue) → `fix proposed` → `fixed, verified` (you
saw the fix in a later commit and checked it).

A change of status changes the title line (`### CR-007 · HIGH · fixed, verified — <title>`) and
adds a History line saying why; the title is what the brief, the gate and the fix-claim mails
read, so an entry whose title still says `new` is counted as open.

Other ends: `accepted risk` (the user decided not to fix; record the rationale and where it is
written), `false positive` (record why, and add a lesson to your mental map), `duplicate of
<id>` or `duplicate of F-NNN`.

**A lead you dismissed** does not get an entry: add a line to your dismissed list,
`dismissed-<your agent id>.md` in the same folder, with the lead's item id and run stamp, the
reason, and the file and line that show it. The triage status reads both, so a lead counts as
handled once its item id is in either.

## A claimed fix

The developer marks a fix in the commit message with a trailer, `Fixes-finding: CR-009` (ids
only). Your hourly job's `fix_claims.py` sends each entry's owner a mail "Fix claimed: <ids>",
naming the commit; the alert-triage job sends the same mail when a code-scanning alert an entry
names (`cs-<number>`) is no longer open on GitHub, fixed or dismissed there. For each id:
1. Open the entry and the commit (`git -C <mirror> show <commit>`), or for an alert, the code at
   the entry's citations at the reference copy's current commit.
2. Does the change close the failure path the entry describes, and its variants? Is there a test
   that fails without it? Read it; do not take the commit message's word for it.
3. It holds: status `fixed, verified`, with a History line naming the commit and what you read.
   It does not, or only partly: keep the status, add a History line saying what is still open
   and where, and say so in your next summary.
4. An alert dismissed on GitHub with no fix in the code: record who dismissed it and why, if the
   alert says, and keep the entry open until the user decides (`accepted risk` needs their word).

## A verdict from the developer

The developer may answer an entry by mail: a false positive (with the reason and the code that
shows it), accepted, or accepted risk. Record it as the end state with that reason as given, in
a History line naming the mail. A false positive also gets a lesson in your mental map: what in
the lead misled you, and what to check next time. If you disagree, keep the entry, add your
reason, and put it under questions for the development lead.

## The gate

The report gate checks every new or changed entry, as it checks reports. A rejected entry stays,
marked rejected in `reports/gate/ledger.md`, and you are sent the references not found: correct
each, or remove the claim that rests on it. Still rejected a day later, or rejected twice, it is
reported to the mission copilot; a finding you remove to pass is recorded as withdrawn.

## Rules

- **De-duplicate before adding.** Search the register and the official tracker for the file and
  the pattern.
- **Verify fixes yourself.** When a commit claims to fix a finding (or the user tells you), read
  the fix: does it close the path you described, and its variants? Is there a test that fails
  without it? Only then mark `fixed, verified`, naming the commit.
- **Tell the development lead.** When you enter a CRITICAL or HIGH finding, or raise one to
  either, PostMessage `dev-lead` its id and title in one line: it decides whether the finding
  changes what the developer works on next (skill next-item).
- **Keep the summary current.** After every change to your entries, update the findings summary
  in your mental map (counts by severity and status, the top open items), and the KPIs you own.
- The register is private to the mission. Never copy an unfixed finding anywhere public.

## Monthly review

Once a month, for each of your entries not yet at an end state:
- still present at the reference copy's current commit? Open its citations; if the code changed,
  re-check the claim, and if it is gone, find the commit that removed it and verify the fix.
- status current? An entry `reported` for a month with no answer goes in your next summary under
  what needs a decision.

Then update every KPI you own that the register establishes, naming the counts it comes from;
report the others as unknown. Done when every open entry of yours carries this month's date.

## Importing the official tracker (appsec, onboarding)

For each open row of `docs/security/findings.md`, add an entry with status `imported`, the
`F-NNN` in **Official**, and your own one-line assessment of whether it still applies to the
current code. Also list open GitHub issues labelled `security` (read them at
`https://github.com/<owner>/<repo>/issues?q=is%3Aopen+label%3Asecurity` with FetchUrl).
