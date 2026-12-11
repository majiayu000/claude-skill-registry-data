---
name: campaign-strategist
description: "Build the outbound campaign strategy for one segment: the angle, the offer, the signals to trigger on, the seats to write to, the channels and the outline of the sequence, read from the ICP, the segment page, the persona pages, the messaging matrix, the entry wedges, signal to outreach, the buying triggers, the outreach playbook and our best emails, with what converted before. Writes the strategy, never the messages. Not for: writing an email or a DM, which is outreach, one touch at a time; finding the accounts (list-build) or the signals on them (signal-scan); the angle for one named person (enrich-persona); the content calendar (content-plan)."
when_to_use: "'costruiscimi la campagna per il segmento X', 'strategia di campagna per', 'che campagna facciamo sulle aziende logistiche?', 'angolo, offerta e canali per questo segmento', 'disegna la campagna outbound', 'brief di campagna per il segmento', 'su quali segnali triggeriamo la campagna?', '/campaign-strategist'. Fires on one segment named by the operator, before list-build and signal-scan feed it accounts."
goal: "One segment in, one campaign strategy out: why this angle, which offer, on which signals, to whom, through which channels, in which order."
outcome: "12-workspace/01-workstreams/gtm/02-prospecting/campaigns/{slug}.md, the slug naming the segment, or a STOP record in .claude/skills/campaign-strategist/memory.md"
inputs:
  required: [segment]
  recommended: [persona, campaign-name, channel]
tier: shared
validation: outcome-anchored
status: draft
mcps_used: []
feeds_into: [list-build, signal-scan, outreach, reply-handler]
version: 1
last_updated: 2026-11-22
model: sonnet
---

# campaign-strategist, the strategy of one campaign

One segment in, one strategy out. The strategy says what every touch of the campaign stands on; the touches themselves are written later by `outreach`, each when the one before it has landed.

## How it works

### Stop 0, memory, the segment and the slug

- Read [[.claude/skills/campaign-strategist/memory.md]] first: its learnings patch the stops below.
- Resolve the segment: its row in the Segments table of [[01-foundations/02-audience/01-icp/icp.md]], and its page in `01-foundations/02-audience/02-segments/` when one exists.
- No segment named: when the ICP lists exactly one, take it and say so; otherwise `STOP: no segment`, with the segments the ICP lists. A name matching two segments: `STOP: ambiguous segment`, both named.
- The slug is the segment's name in kebab-case, or `campaign-name` when the operator gives one. A file already at `12-workspace/01-workstreams/gtm/02-prospecting/campaigns/{slug}.md`: `STOP: campaign exists`, its path named. A second campaign on the same segment needs its own `campaign-name`.

### Stop 1, the campaign brief, compacted

Open one page at a time, and take only what this segment needs:

1. [[01-foundations/02-audience/01-icp/icp.md]]: the segment's band, who signs, the sales cycle.
2. The segment page: the pains, the value proposition, the current alternatives, the barriers, the buying process, the channels.
3. The persona pages of the seats this segment buys with, at most two (the way in and the signer), from [[02-wiki/01-product-marketing/01-context/02-personas/README.md]]: the profile for the pains in their words, the approach for Lead with, the reframe and the objections. `persona` overrides the choice.
4. [[02-wiki/01-product-marketing/01-context/01-messaging/messaging-matrix.md]]: the rows of this segment, and its Lead USP and secondary angle.
5. [[02-wiki/02-demand-generation/01-context/01-motion/entry-wedges.md]]: the wedges whose For whom fits the segment or its personas.
6. [[02-wiki/02-demand-generation/01-context/03-outbound/signal-to-outreach.md]]: per group of signals, the wedge it opens, the pain and the angles.
7. [[02-wiki/02-demand-generation/01-context/02-signals/buying-triggers.md]]: the events that open the window and can be detected from outside, and the events that close it.
8. [[02-wiki/02-demand-generation/01-context/03-outbound/outreach-playbook.md]]: the channel principles and the opening altitude table.
9. [[02-wiki/02-demand-generation/01-context/03-outbound/our-best-emails.md]]: the emails that worked on this segment or these personas, and why.
10. The other files in `campaigns/` on this segment: their `## Result` section, written by `campaign-review`, when one was written.

Compact the ten into a brief of at most 15 lines before deciding anything: every later stop works from the brief. Log each page opened, and each page skipped because it is still a skeleton (its guidance block, its placeholder rows) or missing. A skipped page never stops the run: the decision it would have fed takes the generic default below, and the file closes on a line naming the page.

### Stop 2, the decisions, one default each

| Decision | Read from | Default when the page is empty |
|---|---|---|
| Angle, a lead and a second | the Lead USP and secondary angle of the matrix, the persona's Lead with | the segment's first pain, said as the situation they are in |
| Offer | the entry wedge whose For whom names the persona; a custom wedge for the accounts worth one | a standard wedge: something useful the same day, free, ending on the question the offer answers |
| Signals to trigger on | three to five rows of signal to outreach and the buying triggers detectable from outside, each with its wedge; the closing events listed as exclusions | the trigger families of the signal library: funding, leadership change, hiring in the function, expansion |
| Who we write to | the opening altitude table of the playbook against the lead signal | the seat that owns the problem below the signer, the signer once that seat engaged |
| Channels | the segment's Channels, the playbook's LinkedIn and email | email for the first touch, LinkedIn to validate and to carry the second |
| Sequence outline | the playbook's cadence when it states one | four touches over three weeks, each on a new beat |
| What converted before | our best emails and the earlier campaigns, each named by its section and why it worked, never its text | "nothing recorded yet" |
| How it is read | positive replies per account touched, read by `reply-handler` | the same |

**The sequence outline is a plan of beats, never of copy.** Per touch: its number, its day offset, its channel, the beat (what it gives the reader that the previous touch did not), and the condition that must hold before `outreach` writes it. No subject line, no greeting, no sentence a buyer would read.

### Stop 3, write, check, show

- Write the file in the shape under Output.
- Run the check, and fix what it reports before showing anything:

```bash
python3 .claude/skills/campaign-strategist/scripts/check.py 12-workspace/01-workstreams/gtm/02-prospecting/campaigns/{slug}.md
```

- Show the strategy in chat: angle, offer, signals, seats, channels, the outline, and the Sharpen line.
- Asked to write the emails too: say that the messages are `outreach`, one touch at a time, and name the first touch it would write.

### Stop 4, hand off

The file closes on its next moves, run on the operator's word, never by this skill: `list-build` for the accounts when the segment has no list yet, `signal-scan` on that list for the trigger signals, `outreach` for each touch (variant `signal-led` on a fired signal, `cold-outbound` otherwise), `reply-handler` once replies arrive.

## Output

**Declared home:** `12-workspace/01-workstreams/gtm/02-prospecting/campaigns/{slug}.md`, one per campaign, edited and never dated: a correction from the operator edits it in place.

    ---
    status: emergent
    scope: personal
    description: "Campaign strategy, {segment}"
    last-reviewed: YYYY-MM-DD
    tags: [gtm, outbound]
    related: []
    ---

    # Campaign: {segment}

    Segment, personas, date, the pages the brief was compacted from.

    ## Angle
    ## Offer
    ## Signals to trigger on       | Signal | Pattern | Wedge | Where it is read |
    ## Who we write to             | Seat | Persona | Altitude | Why this seat |
    ## Channels
    ## Sequence outline            | Touch | Day | Channel | Beat | Written when |
    ## What converted before
    ## How it is read
    ## Next
    ## Sharpen with                one line per skeleton page, its wiki-link

**STOP record**, printed in chat and appended as a dated row `YYYY-MM-DD | segment | reason` under `## STOP records` of [[.claude/skills/campaign-strategist/memory.md]]:

- `STOP: no segment`: no segment named and the ICP lists none or several, those it lists named.
- `STOP: ambiguous segment`: the name matches two segments, both named.
- `STOP: campaign exists`: the file for this slug exists, its path named, to edit it or to give a `campaign-name`.

## References

- Memory, learnings and STOP records: [[.claude/skills/campaign-strategist/memory.md]]
- The segments side by side: [[01-foundations/02-audience/01-icp/icp.md]]
- The segment page, its shape: [[01-foundations/02-audience/02-segments/_TEMPLATE/segment.md]]
- The seats of a purchase: [[01-foundations/02-audience/03-archetypes/buying-committee.md]]
- The personas, profile and approach: [[02-wiki/01-product-marketing/01-context/02-personas/README.md]]
- What each persona hears: [[02-wiki/01-product-marketing/01-context/01-messaging/messaging-matrix.md]]
- The offers: [[02-wiki/02-demand-generation/01-context/01-motion/entry-wedges.md]]
- Signal, wedge, pain and angles: [[02-wiki/02-demand-generation/01-context/03-outbound/signal-to-outreach.md]]
- The events that open and close the window: [[02-wiki/02-demand-generation/01-context/02-signals/buying-triggers.md]]
- The channels and the opening altitude: [[02-wiki/02-demand-generation/01-context/03-outbound/outreach-playbook.md]]
- What worked: [[02-wiki/02-demand-generation/01-context/03-outbound/our-best-emails.md]]
- The check: `.claude/skills/campaign-strategist/scripts/check.py`
- The writer of each touch: [[.claude/skills/outreach/SKILL.md]]
