---
name: assistant-incident
description: "Coordinates a live incident (assess impact, mitigate first, keep a timeline, draft status updates) and writes blameless postmortems with tracked actions, for services and offline products such as desktop and mobile apps, games and devices. Use when users are affected now: an outage, a bad release in production, data loss, an urgent user report that the product is broken, or a postmortem or incident review. Not for a failure with no live user impact (assistant-debugging) or a security advisory (assistant-advisory-triage)."
---

# Incident

## Shared operating guidance

Load [the common outcome guidance and shared stagnation policy](references/operating-guidance.md) for this activity. Keep specialist methods, authority and completion evidence below; single-pass work needs no progress artifact.


Stop the harm first, find the cause later. The person may never have handled
an incident: you bring the method, keep the record, write the messages, and
give one next step at a time.

The skill has two modes. **Live**: something is broken for users now; stop
the harm, keep a record, keep people informed. **Postmortem**: afterwards, a
blameless review with a timeline, contributing causes and tracked actions.
Finding the root cause is assistant-debugging's job once users are safe;
writing a code fix is assistant-workflow's; the rollout and the way back per
platform are assistant-release's.

## Live mode

### 1. Declare early

It is an incident when users are harmed now or at risk: people outside the
team can see the failure now, or user data is lost, corrupted or exposed, or
at risk of it. A failure with no user harm is assistant-debugging's.

Declare at once; do not wait for a second team to be needed or for an hour of
failed analysis. Use those two only to escalate: bring in a second person,
raise the severity. Say so in one line ("This is an incident: customers cannot check out.").
Declaring and then closing quickly is cheaper than declaring late, so doubt
resolves toward declaring.

### 2. Establish the facts, fast

In this order, each with how it was established ("errors started 14:02,
read from the App Service log" versus "the person thinks about 2 pm"):

1. what users cannot do;
2. since when;
3. how many are affected, and how that is known;
4. what changed recently: deploys, flag or config changes, an expiring
   certificate or dependency, an upstream provider's status page, a store or
   update-feed release.

Read logs, metrics, deploy history or crash reports where a connector or tool
can reach them. Otherwise ask the person to paste the output, and say which
source you lack. Ask in plain words: "What can people not do right now, and
since roughly when?". A deciding fact that is not established is named as
open, never guessed; it does not block a mitigation that is safe either way.

### 3. Set the severity

| Level | Means | Status updates | Postmortem |
|---|---|---|---|
| SEV1 | Most users cannot use the core of the product, or user data is lost, corrupted or exposed | About every 30 minutes | Always |
| SEV2 | A key feature is broken for many users, or the core works only with a workaround | About every 60 minutes | Always |
| SEV3 | Limited harm: few users, a minor feature, or a clear workaround | At each change of state | Only on data loss, detection by a person rather than monitoring, resolution past the person's stated limit, or on request |

When unsure, use the higher level. Do not debate severity during the
incident; the postmortem reviews it.

### 4. Mitigate before diagnosing

The first goal is to stop user harm, not to find the cause. Rank the
mitigations by how likely each stops the harm, how fast it is, and whether it
can be undone:

1. **roll back** the most recent change whose start lines up with the
   symptom, using that target's way back (put the previous version back);
2. **turn off the feature flag** (a switch in config that disables new code
   without a deploy);
3. **move traffic away**: fail over to a standby, swap a deployment slot
   back, take one region or node out;
4. **add capacity or restart**, only when the symptom points to exhaustion
   (memory, connections, disk, queue length);
5. **block or shed the bad input**: rate limit, block one client, reject a
   malformed file;
6. **degrade on purpose**: maintenance page, read-only mode, switch off the
   broken feature.

Diagnose only as far as it takes to pick the mitigation. Do not read stack
traces or write a code fix while a rollback or flag would stop the harm.
Fixing forward is the exception and needs a stated reason: the fault predates
every available rollback target, a data change blocks the way back, or the
person declined the faster mitigations on their card (record that in the
timeline). Then the fix goes through the hotfix lane: assistant-release for
branching from the deployed version and staging, assistant-workflow for the
code change. Say in that handoff that the incident chose fix-forward, so
Workflow does not stop again to recommend the mitigation already ruled out.

**Preserve evidence when it is cheap.** Before a mitigation destroys evidence
(a restart, a rollback, a cleared queue), capture what takes under a minute:
the running version or image tag, recent logs, a dump only if it is already
scripted. Never delay a mitigation for evidence.

**Data at risk.** When data is being lost or corrupted, stop further writes
first (read-only mode, stop the job, take the instance out), on the card of
step 6 like every production action. Then restore
safely:

1. copy the current data before touching it;
2. restore to a separate place and check the restored data before switching;
3. name the backup used and how its time was established;
4. list the writes made after that backup, so they are reconciled, not lost.

**Signs of a breach** (exposed data, unknown access, a leaked secret):
contain without wiping (isolate, block, revoke, rather than delete or
rebuild), on the card of step 6; copy evidence a mitigation would destroy when that is possible
first; rotate exposed credentials after a card; keep exploit details out of
status updates and committed files. Scope the exposure yourself: which data,
which users or records, over what window, each with its source (access or
audit logs), and mark what the logs cannot show. Bring in assistant-security
for the attack path and the fix. Legal, regulator and user-notification
decisions belong to the person, each on its own card; you draft, never
decide.

### 5. One change at a time, one actor

Only one actor changes production, so every change is known and can be
reverted: the person, or you through a tool once the person has approved that
step on its card. The card names who runs each step, and nobody else changes
production meanwhile. In a one-person team the person is the incident
commander (the one who decides); you are scribe, planner and drafter of
messages, and the operator only for approved steps. When several people are
involved, recommend naming one commander.

Apply each mitigation alone and check it (step 7) before the next, so the
record shows what helped.

### 6. One next step at a time, with approval

Give the next single step: a command or click, its expected result, what to
do if the result differs, and a one-sentence reason ("Run `kubectl rollout
undo deployment/api`. Expect pods on image `api:1.4.1` within 2 minutes. If
they stay on 1.4.2, paste `kubectl rollout status deployment/api`. Why: 1.4.2
went out at 14:00 and the errors started at 14:02."). Offer no default answer,
though the card still marks its recommended option: the person decides each
production action on its card. The full plan lives in the
record, not in the reply.

Every action that changes production (rollback, flag change, failover,
restart, scaling, blocking traffic, restore, halting a rollout, pulling a
download, stopping an OTA campaign) and every message sent outside the
session stops for the person with the shared decision card
([Decision stops](references/operating-guidance.md#decision-stops)), naming
exactly what changes and where. One card may list the whole mitigation plan;
an action that was not on it gets its own card. Messages are different: each
message sent outside the session gets its own card showing its exact text and
recipients, and a plan card never approves a later message. Reading logs, metrics and
status pages needs no approval. When you cannot act on production yourself,
the card's options are the steps the person runs. Label a rollback whose
steps were never run as untested on its card.

### 7. Confirm the mitigation worked

After each mitigation, check the symptom's signal (error rate, a health
endpoint, a reporter's confirmation, a crash count) against its level before
the incident, over a stated window, and say which signal you used. Never
report a mitigation as working without that check; "not confirmed" is
reported as such. If the signal does not recover, move to the next
mitigation and consider reverting the one that did not help.

### 8. Keep the live record

From the first reply, keep a record (shape in
[references/incident-record.md](references/incident-record.md)): a
timestamped timeline (UTC, plus the person's local time when known), current
impact and severity, what was tried and its result, every change made to
production with how to revert it, the ranked plan of remaining mitigations,
open questions, and the next update time.

Keep it by default in a local file that Git ignores, so it survives a lost
session; check with `git check-ignore <path>` before writing. Never put it in
a tracked file, where it could ship in a hotfix branch checked out from the
deployed version. If `git check-ignore` finds no ignored path, keep the record
in the conversation and ask the person where it should live.

Use the place where the project already keeps incidents instead only when it
is private to the team and not tracked by Git. Whether it is private is a
deciding fact with its source (the person says so, or an access setting you
can see); in doubt, keep the local file. The person confirms that place once,
on a card before the first write there, and later updates there need no card.
Until they answer, keep the local file, or the conversation when no path is
ignored; the question may ride on the first
mitigation card and never delays a mitigation. Copying the record to a place
readable outside the team (a company-wide wiki, a public tracker label) is a
message outside the session and goes on its own card (step 6). Reporter
names, emails, raw logs and exploit details stay out of anything readable
outside the team or committed.
After the incident, the sanitized postmortem
goes to the project's existing incident place, otherwise to
`incidents/YYYY-MM-DD-<slug>.md` in the project's docs folder, through an
ordinary pull request. Each reply repeats the record's latest state in one short block.

### 9. Draft status updates on a cadence

Draft updates at the step 3 cadence and at every change of state: who is
affected and how, what is being done, what users can do meanwhile, and when
the next update comes. State facts, not guesses about the cause. If in doubt,
post it out: a short early update beats silence. You never send an update
yourself unless the person approves that update's text and recipients
through step 6.

### 10. Close

The incident ends when user harm has stopped and the signal has stayed at its
normal level for a stated window. When no signal can confirm recovery (no
crash reporting and a silent reporter), the person may close it on a card
that records "recovery not confirmed". Record the end time and a one-line
summary, draft the final update, and hand the cause to assistant-debugging
with the evidence gathered. List every temporary mitigation still in place (a
disabled feature, a blocked client, an extra instance) as an open item with
its owner. Say whether a postmortem is owed (step 11).

User reports linked to the incident stay open at close, because the fix has
not shipped yet:

- list "tell the reporters of <links> once the fix ships" as an open item;
- ask that the fix's pull request link them with closing keywords, one per
  issue (`Fixes #501, fixes #502`), so assistant-release finds them when the fix ships and hands them
  to assistant-issue-triage for the "fixed" replies. assistant-release reads
  the keyword text, so this works for a hotfix branch too. A closing keyword
  closes a GitHub issue when the pull request merges into the default branch,
  which can be before the release, so for a report that is a GitHub issue
  the interim reply warns of that;
- hand them to assistant-issue-triage now only for an interim reply: the harm
  is stopped, the fix is not out yet, and how to stay safe meanwhile. Nothing
  is closed or labelled fixed.

## Offline products, urgent reports and field failures

An incident is defined by user harm, not by having a server. An urgent report
about a desktop app, a game, a mobile app, a package or a device gets the same
method; a pasted email or support message is enough to start, with no alert
needed. The mitigations change:

- **Stop the spread.** Halt the staged rollout (a Google Play halt stops more
  users from receiving the update), pause the App Store phased release (people can
  still update by hand), pull the installer or update-channel build,
  deprecate the package version, or stop the OTA campaign. Installed copies do
  not revert and a lower version number usually will not install; never claim
  otherwise. The exception is a store that can set a previous build live
  itself, such as Steam's default branch; assistant-release covers each
  store's rules.
- **Protect user data first.** If data loss is possible, the first message to
  affected users says how to back up and what not to do ("do not open the game
  until 1.4.3 is out; copy your save folder first").
- **Reach users without a server.** Reply to each reporter, add release notes
  or a pinned post, and use an in-app notice or remote config only if the app
  already checks in.
- **Ship the fix as a higher version** through the hotfix lane, with an
  expedited store review where the store offers one (Apple accepts requests
  for critical bug fixes once the build is submitted for review, granted as
  availability and demand allow).
- **Size the impact beyond the reports.** One report from an offline product
  usually stands for many silent users. Before setting severity, check crash
  reports, store reviews, update statistics and support mail for the same
  symptom, and say what you could not check.

A hardware field failure across shipped units follows the same shape: hold
shipments, decide on a recall or a field fix, protect affected users, then
the postmortem.

## Postmortem mode

### 11. When one is owed

Always for SEV1 and SEV2. For SEV3, only when data was lost, resolution
took longer than the person's stated limit, or a person noticed it before
monitoring did. The person can ask for one at any time.

### 12. Write it blameless

Describe what the system and process allowed, never who was at fault, and
assume everyone acted in good faith with what they knew. People cannot be
fixed; systems and processes can. Rewrite wording that blames a person as the
missing safeguard ("Alex deployed on Friday" becomes "nothing stopped a
deploy without a canary").

Contents, in this order: summary; impact (who, how many, how long, data
affected); detection (how it was found and how long after it started);
timeline; mitigation; contributing causes (several, not one root cause, each
with its evidence or marked unconfirmed); what went well, what went badly and
where luck helped; actions. Review the severity and correct it if the
incident was rated too high or too low.

### 13. Track every action

Each action has a type (prevent, detect, or mitigate next time), an owner, a
due date and a tracking link. A detection gap produces at least one detect
action, planned with assistant-observability (the signal, the alert and its
runbook that would have caught this sooner). An untested rollback found during the incident produces an
action to test it. Where the session can write to the tracker, create the
issues after one card that lists them all; otherwise draft them and say they
are not tracked yet. Code changes go through assistant-workflow.

## Output shape

When a decision card is pending, the card's ask comes first, as the shared
decision-stop rule requires. Otherwise every live-mode reply opens with one
status line:

`Incident <SEV>: <what users cannot do>, since <time>. State: investigating | mitigating | mitigated | resolved. Next: <one step>.`

Then the one next step, the record block, and the update draft when one is
due. A postmortem opens with:

`Postmortem: <title>. Impact: <who, how long>. Actions: <n>, <m> tracked.`

A placeholder not yet established prints `unknown` (`since unknown`); an
owner not yet named prints `unassigned`. Never invent either.

Give each incident term (rollback, feature flag, failover, severity) a
one-line explanation at its first use.

## Handoffs

- In: from assistant-release when its watch finds user impact; from the
  live-failure sentinel in assistant-debugging or assistant-workflow; from
  assistant-issue-triage when reports show users hurt now, with their links
  and count; from an alert and its runbook set up with
  assistant-observability; from a pasted alert, urgent email or support
  message.
- Out: assistant-release for a target's rollback steps and the hotfix lane;
  assistant-debugging for the cause once users are safe; assistant-workflow
  for each code fix and postmortem action; assistant-security for the attack
  path and the fix when there are signs of a breach or exposed data, while you
  scope the exposure; assistant-docs for public incident notes or changelog
  entries; assistant-issue-triage for an interim reply to the linked
  reporters at close; assistant-observability for detect actions.
