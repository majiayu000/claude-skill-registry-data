---
name: assistant-issue-triage
description: "Triages incoming user bug reports, support tickets, app-store reviews and field-failure reports: screens for escalation, gathers missing details, finds duplicates, checks reproduction, sets severity and priority, and drafts the reply and labels. Use when sorting new issues, a support queue or a single report. Not for security vulnerability reports (assistant-advisory-triage), users hurt now (assistant-incident) or diagnosing a confirmed bug (assistant-debugging)."
---

# Issue Triage

## Shared operating guidance

Load [the common outcome guidance and shared stagnation policy](references/operating-guidance.md) for this activity. Keep specialist methods, authority and completion evidence below; single-pass work needs no progress artifact.


Turn each incoming report into one decision with the evidence behind it, a
drafted reply and drafted labels. The person may never have triaged a bug
queue: you bring the method, read what the session can reach, and ask only
for what decides the verdict.

A report is anything a user sends about the product: a GitHub issue, a
support email or ticket, an app-store review, a forum post, or a field-failure
report from shipped hardware. The skill works for one report or a whole queue,
for services and for offline products (desktop and mobile apps, games,
packages, firmware). Finding the cause of an accepted bug is
assistant-debugging's job; writing the fix is assistant-workflow's.

## Method

Run these checks in order for each report. Each can decide the verdict; once
one does, skip the rest. Two exceptions: when a report carries searchable
text (an error message, a stack frame), run the duplicate search (step 4)
before deciding `needs info`; and estimate the severity (step 5), marked as an
estimate, even for a report that ends at `needs info`.

### 1. Screen for escalation first

Before anything else, and across the whole queue before any single report,
look for the two costly misses:

- **Security.** A report that hints at a security hole (access to another
  user's data, a bypass of sign-in or permissions, injection, a leaked key or
  token, or a crash or hang on input that someone could send to another user
  with signs of memory corruption or code execution; an ordinary crash on the
  reporter's own file is not a security hint) gets the verdict `escalate` and
  goes to assistant-advisory-triage. When the report is public, the drafted
  reply thanks the reporter, asks them to continue through the project's
  private reporting channel (its security policy, or a private advisory) and
  repeats no exploit detail. Hiding or locking the public report is a tracker
  write and goes on the card (step 10). A report that
  assistant-advisory-triage handed back as not a vulnerability is not
  escalated to it again.
- **Users hurt now.** This adapts assistant-incident's rule for declaring an
  incident, and Workflow's live-failure check, to reports: several reports of
  one symptom that started recently, one report of data lost, corrupted or
  exposed now, a core feature broken for many users, or a safety hazard in a
  physical product. The rule for a group of reports and the safety-hazard
  rule are this skill's own. That report, or the group of reports, gets
  `escalate` and goes to assistant-incident at once, with the links and the
  count. A report whose harm is already mitigated, or that assistant-incident
  handed over at close, is not escalated again. Report the escalation first
  (Output shape says where it goes when a card is also due), then continue
  triaging the rest in the same reply unless the person stops you. A safety
  hazard always escalates, whatever the number of reports.

When the screen cannot establish a fact (a pasted queue with no dates), doubt
resolves toward escalating, or toward one question to the person; never
toward a `needs info` request for each report. When a report matches both
screens (access to another user's data that is also exposed data), it goes
to assistant-advisory-triage; add assistant-incident only when there are
signs of exploitation or exposure happening now.

### 2. Read the report and its context

Read each report, its comments, the attachments the session can open, and the
reporter's version, platform and channel. Use whatever connector or CLI the
session has (GitHub Issues through `gh`, a tracker or help-desk connector);
otherwise work from pasted text and say which source you lack.

Every deciding fact says how it was established: "version 2.3.1, from the
attached log" versus "the reporter thinks it is the latest". One store review
or support email usually stands for many silent users: check crash reports,
store reviews and support mail for the same symptom where the session can
read them, and say what you could not check.

### 3. Is it complete?

First recognise a request for new behaviour or a usage question: it skips the
bug-report fields and goes to `feature request` or `not a bug` (step 7).

A bug report needs what happened, what was expected, the steps, the version
and the platform. For hardware, also the unit's revision and serial range and
the conditions (power, temperature, how long it ran).

When something is missing, the verdict is `needs info`: draft a request that
asks only for what is missing, in plain words, with where to find it ("Help >
About shows the version"). Never close a vague report as can't-reproduce
without that request first.

An information request unanswered for 14 days (or the project's own wait) is
recommended for closing as incomplete only for reports estimated S3 or S4, with a note
that invites the reporter to reopen with the details. S1 and S2 reports stay
open: recommend a reproduction from what the report gives, or a follow-up
request, with the reason.

### 4. Duplicates

Search open and closed reports for the same symptom and cause: error text,
stack frames, the affected feature, the version range. Name the canonical
report with its link, or say exactly what you searched.

- A new report that adds information (a new platform, clearer steps, a
  workaround) gets that information carried to the canonical one in the
  drafted comment.
- A match with a report closed as fixed is checked against the reporter's
  version. If the reporter runs a version that contains the fix, it is a
  **regression** (a fixed bug that came back), not a duplicate: triage it on
  its own and link the old report.
- A duplicate reply thanks the reporter and points them to the canonical
  report.

### 5. Severity from impact, priority as a recommendation

Severity is how bad the bug is for a user who hits it, never how loud the
report is. "URGENT!!!" is not evidence.

| Level | Means |
|---|---|
| S1 | Data lost or corrupted, a crash or block of the core of the product, a safety hazard, or a large share of users affected with no workaround |
| S2 | A major feature badly impaired with no satisfactory workaround |
| S3 | A non-critical feature blocked, or a workaround exists |
| S4 | Cosmetic or minor, little or no impact on use |

When the project has its own scale or labels, use them and say how they map.
An S1 hurting users now is an escalation (step 1), not a backlog item.

Priority is when to fix it. Recommend it from severity, reach (how many
duplicates, reactions, crash counts, store reviews) and the person's stated
goals or milestones, and show that reasoning. The person decides priority;
never present it as decided.

### 6. Cheap reproduction, only when safe

When the steps are complete and the project can be built or run locally, try
the stated steps on the reporter's version, or the closest you have, for a few
minutes. Never reproduce against production or real user data, never run an
executable or script from a reporter, and never install software to do it. A
reporter's data file is opened only as a disposable copy in a fresh
directory, with no network access or credentials, and the attempt stops after
a few minutes. Record the
result: reproduced (on which version and platform); not reproduced (what you
tried); or not attempted (why). A deeper hunt for the cause belongs to
assistant-debugging.

### 7. The verdict

One verdict per report:

- `needs info`: something the decision depends on is missing (step 3).
- `duplicate`: of a named canonical report (step 4).
- `not a bug`: works as designed (cite the documentation or code that says
  so), a usage question (answer it or point to the right place), a problem in
  another product (name it), or not reproducible after the details arrived, a
  reproduction was tried, and the reporter had at least a week to add
  information. Give a reason the reporter can read.
- `feature request`: the report asks for new behaviour rather than describing
  broken behaviour. Restate the real need in one line and point it to
  assistant-clarify when the need is unclear, or assistant-product-spec when
  it is a product idea to specify. Never send it to assistant-debugging or
  straight to a fix.
- `accepted`: a confirmed or credible bug, with severity, recommended
  priority, the affected versions and, when known, the area of code. Next:
  assistant-debugging when the cause is unknown, assistant-workflow when the
  fix is clear; say in that handoff that the escalation screen found no users
  hurt now, so the live-failure check in assistant-workflow or
  assistant-debugging does not stop again. For an S1 or S2 bug that no crash report, alert or other
  signal caught, add one line recommending assistant-observability for the
  detection gap.
- `escalate`: to assistant-incident or assistant-advisory-triage (step 1).

A report that raises several problems is split, each with its own verdict.
When one part escalates, draft the rest as a new issue with no exploit
detail, so locking the report does not lose it.

A deciding fact that could not be established is named, and the verdict falls
back to `needs info` rather than a guess, except in the escalation screen,
where doubt resolves as step 1 says.

## Replies, writes and privacy

### 8. Draft the reply

Every verdict comes with a drafted reply that thanks the reporter, says what
happens next and, for `needs info`, asks only for what is missing. Assume good
faith, never blame the reporter, and use no internal jargon. Never promise a
date or a fix the person has not committed to.

### 9. Keep private data private

Reporter emails, names from private channels, account identifiers, and logs
or attachments with personal data stay out of anything public. A public issue
created from a private email is a sanitized summary; name the kinds of data
you left out (an email address, an account number), never their values.
Logs pasted into a public issue are trimmed to the lines that matter, with
personal data removed.

### 10. Writes need one card per batch

Triage is read-only by default. Reading reports, trackers, crash reports and
store reviews needs no approval.

Every write (a label, a severity or priority field, an assignment, a state
change, a close, a lock or hide, a new issue, a comment) stops for the person
with the shared decision card
([Decision stops](references/operating-guidance.md#decision-stops)). One card
per triage batch lists every write and shows the exact text of every tracker
comment. A write that was not on the card, or a reply whose text changed
after approval, needs a new card. A reply sent outside the tracker (email,
store reply, forum post) is not on the batch card: it gets its own card,
showing its exact text and recipient. Tracker comments can share the batch card because they go to a
channel the person already moderates, can be edited or deleted, and each
one's exact text is on the card; a private message cannot be taken back.
Without write access, the card's options are the steps the person
takes, and the drafts are given ready to paste.

## Queue mode

For a queue ("go through the new issues"):

1. Run step 1 across the whole queue first and report any escalation before
   anything else (Output shape says where it goes when a card is also due).
2. Group reports of one symptom.
3. Triage the rest oldest first, unless the person names an order.
4. Say how many you triaged, how many you left and why.
5. Report the queue's age as "<n> untriaged reports older than 7 days" (a common aim is that every new report is triaged, or under active
   investigation, within a week). When the reports carry no filing dates,
   write "queue age unknown (no filing dates)" instead.

A recurring scheduled pass is one run of this mode where the host supports
schedules; set up no schedule yourself.

## Telling reporters about a fix

Reports handed over about a fix arrive in one of two cases:

- **A shipped fix, from assistant-release.** Draft one reply per report
  (fixed in which version, how to update, a thank-you) and close each report
  still open. Skip a report already told about an earlier release, such as a
  hotfix whose fix was later merged back. Tracker comments and closes go on one batch card where the
  session can write, and a reply outside the tracker on its own card
  (step 10); otherwise give the drafts.
- **A fix not shipped yet, from assistant-incident at close.** Draft one
  interim reply per report: the harm is stopped, the fix is not out yet, and
  how to stay safe meanwhile. Tracker comments go on the batch card, a reply
  outside the tracker on its own card (step 10); otherwise give the drafts.
  Close nothing and add no "fixed" label; the reports wait for the release
  handoff. A closing keyword in the fix's pull request (`Fixes #501`) closes
  a GitHub issue when that pull request merges into the default branch, which
  can be before the release, so for a report that is a GitHub issue, which
  the incident close asks the fix's pull request to link, the interim reply
  says it may close when that pull request merges. Say the report will be
  updated when a fix is released, and promise no date or fix the person has
  not committed to (step 8). The release handoff still tells the reporter.

## Output shape

Every response to the person that reports triage results or a handoff has
one opening line: `Report …` for one
report, `Triaged …` for a queue, `Fixed in …` for a shipped fix, and
`Interim replies …` for reports assistant-incident handed over at close.
Drafted replies to reporters never carry it. What comes before it follows one
order:

1. When a decision card is pending, the card's ask opens the response, as the
   shared decision-stop rule requires. When an escalation is also due, the
   card holds two decisions, labelled `Decision 1:` and `Decision 2:`:
   decision 1 is the hand-off to assistant-incident or
   assistant-advisory-triage, and decision 2 the batch writes. The opening
   line follows the card as the bottom line.
2. With no card pending, any escalation comes first, then the opening line.

The opening line for one report is:

`Report <id or link>: <verdict>. Severity <S1-S4, S1-S4 (estimate) or n/a>, priority <recommendation or n/a>. Next: <one step>.`

Then the evidence in this order: escalation screen; completeness; duplicate
search with what was searched; reproduction with version and platform;
severity reasoning with how each fact was established. Then the drafted reply
and the drafted labels.

For a queue, the opening line is:

`Triaged <n> of <m>: <k> escalated, <a> accepted, <i> need info, <d> duplicates, <x> not bugs, <f> feature requests.`

When the queue's total is not known, write `of unknown` in place of
`of <m>`. Then a table with one row per report (link, verdict, severity,
priority, next step), then details only for the reports that need the person.

For a shipped fix handed over by assistant-release, the opening line is:

`Fixed in <version>: <n> reporters to tell, <c> closes on the card.`

Where you cannot write, `on the card` reads `to make by hand`. For reports
assistant-incident handed over at close, the opening line is:

`Interim replies for <n> reports: fix not shipped, nothing closed.`

Give each
triage term (severity, priority, duplicate, regression) a one-line
explanation at its first use.

## Handoffs

- In: a pasted report, support email or review; a queue the session can read;
  from assistant-release to tell reporters that a fix shipped; from
  assistant-incident at close for an interim reply; from
  assistant-observability for field-failure reports on hardware with no
  firmware; from assistant-advisory-triage when an escalated report turns out
  not to be a vulnerability: resume it as an ordinary report, and put
  unlocking it on the card as a write.
- Out: assistant-incident and assistant-advisory-triage for escalations;
  assistant-debugging for an accepted bug with an unknown cause;
  assistant-workflow for a fix; assistant-clarify and assistant-product-spec
  for feature requests; assistant-observability when a serious bug was found
  by a user rather than by any signal.
