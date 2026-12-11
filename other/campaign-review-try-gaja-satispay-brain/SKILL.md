---
name: campaign-review
description: "Review the outbound campaigns that ran: from the sequencer or CRM export of sends and replies and the reply classes reply-handler wrote, compute by script each campaign's positive replies per account touched, reply rate, opt-outs and bounces, and the same numbers by segment, signal, angle and touch, each with its sample size; give each campaign a verdict, keep, change or stop, with the numbers behind it and the one change to test; read what the result means for the segment, signal and messaging pages and propose the change, never applying it; write the result into the campaign's own file, where campaign-strategist reads it. Not for: planning the next campaign (campaign-strategist), classing and answering the replies (reply-handler), deals and the forecast (pipeline-review, forecast), the posts (post-performance-track)."
when_to_use: "'come sono andate le campagne?', 'review delle campagne outbound', 'quale campagna funziona?', 'reply rate per segmento', 'quale segnale risponde di piu'?', 'quale angolo converte meglio?', 'teniamo, cambiamo o fermiamo la campagna X?', 'ho esportato i dati del sequencer, analizzali', 'campaign review', '/campaign-review'. Fires when a campaign has run its sequence, and on the review cadence once reply-handler has classed the replies."
goal: "Every campaign that ran gets a verdict, keep, change or stop, on numbers that carry their sample size, and its result lands where the next campaign on the segment is planned."
outcome: "12-workspace/01-workstreams/gtm/02-prospecting/{YYYY-MM-DD}-campaign-review.md beside its evidence {YYYY-MM-DD}-campaign-review.csv, and the ## Result section of each reviewed 12-workspace/01-workstreams/gtm/02-prospecting/campaigns/{slug}.md; after the operator's ok, each replacing page change as a proposal in 08-inbox/knowledge/{YYYY-MM-DD}-campaign-review.md. Or a STOP record in .claude/skills/campaign-review/memory.md"
inputs:
  required: [sends]
  recommended: [campaign, reply-classes, since-date]
tier: shared
validation: outcome-anchored
status: draft
mcps_used: [crm, mail]
feeds_into: [campaign-strategist]
version: 1
last_updated: 2026-12-02
model: sonnet
---

# campaign-review, what each campaign that ran returned

The numbers come from a script and carry their sample size. The verdict is one of three, and it names the numbers it rests on. What the result means for the brain's pages is proposed and never applied. The result lands in the campaign's own file, so the next campaign on the segment starts from it.

## How it works

### Stop 0, memory, the campaigns and the data

- Read [[.claude/skills/campaign-review/memory.md]] first: its learnings patch the stops below.
- **The campaigns**: `campaign` named, its file in `12-workspace/01-workstreams/gtm/02-prospecting/campaigns/`, matched on the slug or on the segment in its heading. None named: every campaign the data holds. A name matching two files: `STOP: ambiguous campaign`, both named.
- **The sends and the replies**, from one source:

| Source | How it is read |
|---|---|
| an export the operator drops in | a CSV from the sequencer or the CRM, a path or pasted: one row per send, or one per contact with its steps |
| the CRM | the vendor of the CRM row of [[.claude/tools/connections.md]], read-only: the campaign's contacts, the sends and the replies logged on them since `since-date` |

- Nothing given and no CRM answering: `STOP: no data`, naming the columns of stop 1 an export needs. An export with no row for the campaign named: `STOP: no sends`.

### Stop 1, one row per send, then the classes

Write `12-workspace/01-workstreams/gtm/02-prospecting/{YYYY-MM-DD}-campaign-review.csv` with the columns `campaign, contact, company, segment, signal, angle, touch, channel, date, status, reply_date, class`: one row per send, `status` sent or bounced, a reply on the row of the last send before it. `contact` is the id the export gives a person, its email or its CRM id, and it stays in this desk file. Each attribute comes from the first place that holds it, and is never guessed:

| Column | Read from, in order | Nothing found |
|---|---|---|
| segment | the export; the heading of the campaign file; the Segments table of [[01-foundations/02-audience/01-icp/icp.md]] | `/` |
| signal | the export; the newest `*-signals.csv` that [[.claude/skills/signal-scan/SKILL.md]] wrote in `02-prospecting/`, by account | `/` |
| angle | the export; the angle used for that touch in `accounts/{slug}/outreach-log.md`, the log [[.claude/skills/outreach/SKILL.md]] keeps; the Angle section of the campaign file | `/` |
| class | the `class` column of the `*-replies.csv` files [[.claude/skills/reply-handler/SKILL.md]] wrote in `02-prospecting/`, matched on the email, else on name and company, a row marked `handled` skipped for the earlier file that holds its class; the export's own reply status when its values are those classes | `unclassed` |

The classes are reply-handler's and are copied as written. Four carry a rule in the script: interested and referral are positive, unsubscribe is an opt-out, out of office and not a reply are not replies. A reply left `unclassed` counts as a reply and never as positive: the positive count is then a floor, and the report says so and names `reply-handler` as what sharpens it.

### Stop 2, the numbers, by script

```bash
python3 .claude/skills/campaign-review/scripts/rates.py 12-workspace/01-workstreams/gtm/02-prospecting/{YYYY-MM-DD}-campaign-review.csv --by segment,signal,angle,touch
```

Then once per campaign with `--campaign "<name>"`, for the breakdown its Result carries. The definitions are in the script: only the first real reply is scored, out of office is not a reply, positive is interested or referral, the headline is positive replies per account touched, the measure the `## How it is read` section of a campaign file names.

- **Thresholds**: the target the campaign file's How it is read states, passed as `--keep-at`. None stated: the defaults `--min-accounts 30 --min-cell 20 --keep-at 0.02 --max-bounce 0.05 --max-optout 0.02`, and the report says `generic thresholds`.
- **The verdict order** the script applies: delivery first (bounces over the cap: stop, and nothing is read about the message), opt-outs over the cap (stop), too few accounts (keep, too early, sending unchanged), the keep target met (keep), no positive from twice the floor (stop), otherwise change, with the layer the replies point at.
- A cell under `--min-cell` is marked `small` and no conclusion is drawn from it; a `/` cell is reported as unattributed.
- Every number in the report and in chat is copied from this output, never recomputed.

### Stop 3, the pages, compacted

Open one page at a time and take only what the reviewed campaigns touched:

1. Each campaign file: its segment, angle, offer, signals, seats, How it is read, and the Result of an earlier review.
2. [[01-foundations/02-audience/01-icp/icp.md]] and the segment page in `01-foundations/02-audience/02-segments/`: who the segment is and what it is said to buy on.
3. [[02-wiki/02-demand-generation/01-context/02-signals/signal-library.md]] and [[02-wiki/02-demand-generation/01-context/03-outbound/signal-to-outreach.md]]: the heat each signal is given, and the wedge and angles it is said to open.
4. [[02-wiki/01-product-marketing/01-context/01-messaging/messaging-matrix.md]]: the Lead USP and the secondary angle of the segment.
5. [[02-wiki/02-demand-generation/01-context/03-outbound/our-best-emails.md]] and [[02-wiki/02-demand-generation/01-context/03-outbound/our-best-dms.md]]: what is recorded as working.
6. [[02-wiki/03-sales-enablement/01-context/01-sales-process/objection-library.md]]: the objections the classed replies carry.

Compact them into a brief of at most 12 lines before any reading. Log each page opened, and each page skipped because it is still a skeleton (its guidance block, its placeholder rows) or missing. A skipped page never stops the run: the reading it would have fed stays at what the numbers say, and the report closes on a line naming it.

### Stop 4, the verdicts and what they mean

- **Per campaign**: the verdict and the reason as the script printed them. A `change` names one change to test, one variable only, the segment, the signal, the angle, the offer or a touch, picked from the cells that cleared the floor, with the result that would prove it. A delivery `stop` names the sending to fix and nothing about the message.
- **What the result says to the pages**: only cells that cleared the floor. Each reading names the page and its section, what the page says, what the numbers say, and whether the change adds or replaces, by the test of [[08-inbox/knowledge/README.md]]. Why it happened is ours, marked `[HYPOTHESIS]`. Typical readings: a signal the library rates hot that drew no positive from a full cell; a secondary angle beating the Lead USP of the matrix; a touch that drew most of the positives and is not among our best emails; an objection the replies repeat that the library lacks.

### Stop 5, write, check, show

1. Write the report in the shape under Output.
2. Write the `## Result` section into each reviewed campaign's file, after `## How it is read`, replacing the one an earlier review wrote. A campaign with no file keeps its result in the report, which says that campaign-strategist reads nothing for it until a file exists.
3. Run the check of the campaign file's owner on each file written: a finding in the Result is fixed before showing, a finding elsewhere is the strategy's and is named, not fixed.

```bash
python3 .claude/skills/campaign-strategist/scripts/check.py 12-workspace/01-workstreams/gtm/02-prospecting/campaigns/{slug}.md
```

4. Show in chat, at most ten lines: each campaign's verdict with its numbers, the strongest cell per dimension that cleared the floor, each proposed change, the path. Ask the ok on the proposals, then WAIT.

### Stop 6, after the ok

- Each approved replacement: one typed row `target · what · why · suggested action · source · gaps`, marked `[PROPOSED]`, in `08-inbox/knowledge/{YYYY-MM-DD}-campaign-review.md`, then `.claude/hooks/inbox-pr.sh` on that file.
- Each approved addition is left to the operator, who lands it with [[.claude/skills/save/SKILL.md]]. This skill writes no page of `01-foundations/` or `02-wiki/`.
- A `stop` is carried out by the operator in the sequencer: nothing is paused, sent or deleted from here.

No ok: the proposals stay in the report marked `proposed`, and nothing reaches the inbox.

## Output

**Declared home:** `12-workspace/01-workstreams/gtm/02-prospecting/{YYYY-MM-DD}-campaign-review.md`, dated because reviews accumulate, beside its evidence `{YYYY-MM-DD}-campaign-review.csv`. Counts only: no reply quoted and no person named.

    ---
    status: emergent
    scope: personal
    description: "Campaign review YYYY-MM-DD"
    last-reviewed: YYYY-MM-DD
    tags: [gtm, outbound, report]
    related: []
    ---

    # Campaign review, YYYY-MM-DD

    Campaigns, where the data came from, the window, thresholds (the campaign's or generic), replies unclassed.

    ## Verdicts             the script's Campaigns table
    ## By segment           the script's tables, one per dimension
    ## By signal
    ## By angle
    ## By touch
    ## What to change       per change: the one variable, the test, the result that proves it
    ## Proposed changes     | Target | Adds or replaces | The page says | The numbers say | Gaps |
    ## Sharpen with         one line per skipped page, its wiki-link
    ## Opened               each file opened, each skipped and why

**The Result section** of `12-workspace/01-workstreams/gtm/02-prospecting/campaigns/{slug}.md`, the result of a past campaign that [[.claude/skills/campaign-strategist/SKILL.md]] reads at its stop 1, item 10, and cites under What converted before:

    ## Result

    As of YYYY-MM-DD, from the campaign review of YYYY-MM-DD: **keep | change | stop**, the reason with its numbers.

    | Accounts touched | Contacts reached | Replies | Positive | Positive per account | Opt-outs | Bounced |

    - Worked: the cells that cleared the floor and led, with their numbers, and why, [HYPOTHESIS]. Or /.
    - Did not: the same for the cells that fell behind. Or /.
    - Next test: the one change, or /.

**STOP record**, printed in chat and appended as a dated row `YYYY-MM-DD | campaign | reason` under `## STOP records` of [[.claude/skills/campaign-review/memory.md]]:

- `STOP: no data`: no export given and no CRM answering; the columns an export needs are named.
- `STOP: no sends`: the data holds no row for the campaign named.
- `STOP: ambiguous campaign`: the name matches two campaign files, both named.

## References

- Memory, learnings and STOP records: [[.claude/skills/campaign-review/memory.md]]
- The numbers and the verdicts, and their tests: [[.claude/skills/campaign-review/scripts/rates.py]]
- The campaign file, its shape and its check: [[.claude/skills/campaign-strategist/SKILL.md]], [[.claude/skills/campaign-strategist/scripts/check.py]]
- The reply classes: [[.claude/skills/reply-handler/SKILL.md]]
- The signal per account: [[.claude/skills/signal-scan/SKILL.md]]
- The angle per touch, in the outreach log: [[.claude/skills/outreach/SKILL.md]]
- The CRM role and its vendor: [[.claude/tools/connections.md]]
- The segments: [[01-foundations/02-audience/01-icp/icp.md]], [[01-foundations/02-audience/02-segments/_TEMPLATE/segment.md]]
- The signals: [[02-wiki/02-demand-generation/01-context/02-signals/signal-library.md]], [[02-wiki/02-demand-generation/01-context/03-outbound/signal-to-outreach.md]]
- The messaging: [[02-wiki/01-product-marketing/01-context/01-messaging/messaging-matrix.md]]
- What worked before: [[02-wiki/02-demand-generation/01-context/03-outbound/our-best-emails.md]], [[02-wiki/02-demand-generation/01-context/03-outbound/our-best-dms.md]]
- The objections: [[02-wiki/03-sales-enablement/01-context/01-sales-process/objection-library.md]]
- Add or replace, and the proposal row: [[08-inbox/knowledge/README.md]]
- An approved addition: [[.claude/skills/save/SKILL.md]]
- The hypothesis mark: [[.claude/rules/knowledge-format.md]]
