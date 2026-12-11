---
name: engagement-tracker
description: "Track how warm each account is from the touches your tools record: count per account the mail sent and replied, the CRM activities, the LinkedIn interactions where a Platform reader is connected and the meetings on the Calendar inside the scoring window, place each account on an awareness stage by the scoring of the awareness-stages page, show who moved since the previous run, and hand the changed stages to sync, variant crm, after the operator's ok. While that page is a skeleton it ranks the accounts by touch count and recency, assigns no stage and names the page. Feeds account-tiering. Not for: the fit score (icp-qualifier), the tier (account-tiering), the open deals and their stages (pipeline-review), the signals and POV of one account (research), a CRM write on its own (sync)."
when_to_use: "'engagement tracker', 'quanto sono caldi i miei account', 'chi si e' scaldato questa settimana', 'aggiorna gli awareness stage', 'quali account si sono mossi dall'ultima volta', 'chi ha risposto e chi e' sparito', 'conta i touch per account', '/engagement-tracker'. Fires on the weekly cadence of the desk rhythm, before account-tiering, and on demand on one list or on every account with an owner."
goal: "Every account in scope on its awareness stage, the touches behind it, and who moved."
outcome: "12-workspace/01-workstreams/gtm/02-prospecting/{YYYY-MM-DD}-engagement.md, then the changed stages handed to sync variant crm after the operator's ok, or a STOP-record in .claude/skills/engagement-tracker/memory.md"
inputs:
  required: [accounts, touch-source]
  recommended: [previous-run, mail-access, calendar-access, platform-reader]
tier: shared
validation: verifiable
status: draft
mcps_used: [crm, mail, calendar, platform-reader]
feeds_into: [account-tiering, sync/crm]
version: 1
last_updated: 2026-11-22
model: sonnet
---

# engagement-tracker, how warm each account is

Counts what the people at each account did inside one window, from the tools that recorded it, and places the account on the scale the awareness-stages page defines. The page owns the scoring; this skill collects the touches, runs the arithmetic by script and reports who moved.

## How it works

### Stop 0, memory and the previous run

- Read [[.claude/skills/engagement-tracker/memory.md]] first: its learnings patch the stops below.
- Find the newest `{YYYY-MM-DD}-engagement.md` in `12-workspace/01-workstreams/gtm/02-prospecting/`. It is the baseline the moves are read against; with none, every account is `new`.
- A file dated today already exists: say so and ask whether to reuse it or run again, `STOP: already run today` until the operator answers.

### Stop 1, the scoring, read from its page

Open [[02-wiki/04-revenue-operations/01-context/02-scoring/awareness-stages.md]] and set the mode:

| The page | Mode | What the run produces |
|---|---|---|
| the stage table carries numbers and at least one outcomes table carries points | `scored` | a stage per account, by the page's thresholds, window, caps and override |
| the guidance block is still there, or the score cells are placeholders | `ranked` | a ranking by touches from their side, then recency. No account is placed on a stage |

The window is the one the page declares. In `scored` mode, copy the page's rules into `scoring.json` in the shape of [[.claude/skills/engagement-tracker/schemas/scoring.md]]: each scored stage with its lower bound, the override the page declares, one row per outcome with its points and cap. A value the page lacks is left out and named in the report, never filled by this skill.

### Stop 2, the accounts in scope

Take, in this order, what the operator gave: a list in `12-workspace/01-workstreams/gtm/02-prospecting/lists/`, a CRM view or an owner, or every CRM company with an owner. Write `accounts.csv`: domain, name, and whether a deal sits in an open stage of [[02-wiki/04-revenue-operations/01-context/01-data-model/deal-record.md]].

- No list, no view and no CRM connected: `STOP: no accounts`.
- Up to 100 accounts per run. Past that, `STOP: blast radius` with the count and a split by owner or by list proposed.
- Two CRM companies on one domain: the account is left out, named in the report and routed to `dedup`.

### Stop 3, the touches, one row per touch

Open [[.claude/tools/connections.md]] and read only the roles whose state is `connected`. Each adds rows to `touches.csv` for the window, plus the meetings booked ahead:

| Role | What it records | Direction |
|---|---|---|
| CRM | the activities logged on the account's people: calls, meetings, inbound messages, form fills | `in` when they acted, `out` when we did |
| Mail | the messages sent to the account's domain, and the replies from it | `out` for a send, `in` for a reply |
| Calendar | the meetings with an attendee on the account's domain, held or booked | `in` |
| Platform reader | LinkedIn: a connection they requested or accepted, a comment, a reply to a message | `in` |

- An export the operator hands over, a CSV from the CRM or the sequencer, is read as a source of its own.
- A role that is not connected is `[UNAVAILABLE]` in the report, never a zero.
- Neither the CRM nor an export answered: `STOP: no touch source`.
- In `scored` mode the `outcome` cell carries the page's own outcome name. A touch from their side the page does not score stays in the file and is counted apart.
- Every row carries a source a person can reopen: the activity, the thread or the event id.

### Stop 4, the arithmetic, by script

    python3 .claude/skills/engagement-tracker/scripts/engagement.py --accounts accounts.csv --touches touches.csv --window <days> --today <YYYY-MM-DD> [--scoring scoring.json] [--previous <last engagement file>] [--payload payload.json]

The script applies the window, caps per person and outcome, sums the people into the account, sets the override stage, and in `ranked` mode orders by touches from their side, then the date of the last one. It compares with the previous file and prints the report body: who moved, then the table. Its numbers are never redone by hand. Exit 2: its words verbatim, and the input it names is fixed before a rerun.

### Stop 5, the report

Write `12-workspace/01-workstreams/gtm/02-prospecting/{YYYY-MM-DD}-engagement.md`:

1. A header: the date, the window, the mode, the roles read, the roles `[UNAVAILABLE]`, the accounts in scope and those left out with the reason.
2. The script's body, unchanged.
3. What the score cannot read, one line each, from the page's own section and from the roles not connected.
4. In `ranked` mode the last line names the page that would sharpen it: `Stages need the thresholds and points of 02-wiki/04-revenue-operations/01-context/02-scoring/awareness-stages.md.`

Then print in chat the moves and the top ten accounts, with the path.

### Stop 6, the stages to the CRM, after the ok

`scored` mode only. Show in chat the accounts whose stage changed, before and after, and the CRM field that holds the stage, read from the page's `Where it lives` section or from the judgment fields of [[02-wiki/04-revenue-operations/01-context/01-data-model/company-record.md]]. No field found: no payload, and the report names the page that would hold it.

WAIT for the ok. Then hand `payload.json` to `sync`, variant `crm`, one company per item and only the changed stages. No ok: the CRM is untouched, `STOP: no ok`.

## Output

Declared home: `12-workspace/01-workstreams/gtm/02-prospecting/{YYYY-MM-DD}-engagement.md`, dated because each run is read against the one before it. `account-tiering` reads the newest file as its engagement half. The CRM receives only what the operator approved, through `sync`.

**STOP record**, printed in chat and written as a dated row `YYYY-MM-DD | scope | reason` under `## STOP records` of [[.claude/skills/engagement-tracker/memory.md]]:

- `STOP: already run today`: a file for today exists and the operator has not chosen to reuse or rerun.
- `STOP: no accounts`: no list, no view, no CRM.
- `STOP: no touch source`: neither the CRM nor an export answered.
- `STOP: blast radius`: more than 100 accounts, with the count.
- `STOP: no ok`: the stage changes were shown and not approved; the report stands and the CRM is untouched.

## References

- The stages, the window, the points, the caps and the override: [[02-wiki/04-revenue-operations/01-context/02-scoring/awareness-stages.md]]
- The tier this file feeds: [[02-wiki/04-revenue-operations/01-context/02-scoring/account-tiering.md]]
- The deal stages that say a deal is open: [[02-wiki/04-revenue-operations/01-context/01-data-model/deal-record.md]]
- The company fields, the stage field among them: [[02-wiki/04-revenue-operations/01-context/01-data-model/company-record.md]]
- Which role is connected, and through which vendor: [[.claude/tools/connections.md]]
- The three inputs of the script, column by column: [[.claude/skills/engagement-tracker/schemas/scoring.md]]
- The arithmetic: [scripts/engagement.py](scripts/engagement.py)
- The only writer of the CRM: [[.claude/skills/sync/SKILL.md]]
- Memory, learnings and STOP records: [[.claude/skills/engagement-tracker/memory.md]]
