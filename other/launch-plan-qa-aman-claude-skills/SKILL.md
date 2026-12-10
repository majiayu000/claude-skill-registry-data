---
name: launch-plan
description: Builds a go-to-market launch plan for a product or feature - launch tier, target audiences, core message, channels, internal enablement, a week-by-week timeline from T-6 weeks to T+4 weeks, and success metrics. Use when the user says "launch plan", "go-to-market plan", "GTM plan", "plan the launch", "how should we launch this", "product launch", "feature launch", "what tier is this launch", "launch checklist", "launch timeline", "enablement plan", or "how do we get the first customers". Also use when a launch date exists but nobody agrees what success looks like. For a single campaign inside the launch, see campaign-brief. For the positioning the launch rests on, see positioning-doc. For the announcement itself, see press-release-writer.
metadata:
  grounded_in:
    - "Loved - Martina Lauchengco"
    - "Crossing the Chasm - Geoffrey Moore"
  reads:
    - knowledge/brand/voice.md
    - knowledge/icp/personas.md
    - knowledge/markets/positioning.md
    - knowledge/learnings.md
  writes:
    - output/launch-plan/
---

# launch-plan

Turns "we ship on a date" into a plan someone can run. A launch is not an announcement. It is the work of getting a specific customer to understand, try and keep using something, and getting the company ready to support them.

The skill decides how big the launch should be before it plans anything. Most failed launches are tier-5 effort on a tier-2 change, or the reverse.

## Method

| Part | Question it answers | Grounded in |
|---|---|---|
| Launch tier | How much effort does this change deserve? | Lauchengco, *Loved*: tiering launches by impact on customers and company |
| Target segment | Which single group do we win first? | Moore, *Crossing the Chasm*: beachhead segment, then the bowling-pin sequence |
| Whole product | What must exist around the product for this segment to succeed? | Moore: the whole product |
| Message | What do they hear, in their words? | Lauchengco: messaging comes from the positioning, not the other way round |
| Enablement | Do sales, support and success know what to say and do? | Lauchengco: internal readiness is part of the launch |
| Timeline | What happens when, with owners? | Lauchengco: launch as a sequence from readiness to learning |
| Metrics | How do we know it worked? | Lauchengco: measure adoption and outcome, not announcement reach |

## Process

1. **Load context.** Read `knowledge/markets/positioning.md`, `knowledge/icp/personas.md`, `knowledge/brand/voice.md` and `knowledge/learnings.md`. If a file is missing, say so once and continue in generic mode, with a warning in the output. Never claim the message matches the brand without the voice file.

2. **State what is launching.** One line: what it is, for whom, what changes for them. If the user cannot say what changes for the customer, stop and say the launch has no news yet. That is the first finding.

3. **Assign the tier** (see below). State the reasoning from the user's facts, not a guess.

4. **Choose the beachhead.** Name one segment to win first. If the user wants "everyone", ask which single group has the most urgent problem and the most reachable buyers. Moore's rule: a segment small enough to dominate, with a compelling reason to buy now.

5. **Check the whole product.** List what the segment needs beyond the core product to succeed: integrations, onboarding, documentation, support, pricing clarity, a reference customer. Flag each gap as a launch risk with an owner.

6. **Write the message** from positioning: who it is for, the problem, the outcome, the proof. Proof is only what the user supplies. Everything else is `[PROOF NEEDED: ...]`.

7. **Pick channels** from where the beachhead segment already pays attention, not from a standard list. Say why each channel is there.

8. **Build enablement.** What sales, support and success each need: a one-page brief, objection answers, a demo path, an escalation route, a date they are ready by.

9. **Lay out the timeline** from T-6 weeks to T+4 weeks.

10. **Set metrics** with a baseline, a target and a read date. Targets are the user's, never invented.

11. **Save** and list open questions.

## Launch tiers

| Tier | What it is | Effort | Typical channels |
|---|---|---|---|
| 1 | New product, new category, or a change to how the company is positioned | Whole company, full T-6 plan | Press, owned, paid, sales, partners, event |
| 2 | Major feature that opens a new segment or changes the pricing story | Cross-functional, 4-week plan | Owned, email, sales, selective press |
| 3 | Meaningful feature for existing customers | Product marketing plus success | In-app, email, changelog, success calls |
| 4 | Improvement or small feature | Light | Changelog, in-app note |
| 5 | Fix or internal change | None | Release note only |

Tier on three facts: how many customers it affects, how much it changes what they can do, and how much it changes what the company says about itself. If the user wants tier 1 treatment for a tier 3 change, say so and show what the effort would be spent on instead.

## Timeline

| When | Work | Owner |
|---|---|---|
| T-6 to T-5 weeks | Confirm tier, beachhead, whole-product gaps. Lock positioning. Name an owner per workstream. | Product marketing |
| T-4 weeks | Message and proof drafted. Pricing and packaging decided. Beta or reference customers confirmed. | Product marketing, product |
| T-3 weeks | Assets in production. Enablement drafted. Support reads the product. | Marketing, enablement |
| T-2 weeks | Sales and support training. Dry-run demo. Documentation live in draft. Go/no-go checklist reviewed. | Sales, support |
| T-1 week | Final review. Embargoed briefings if used. Scheduled sends loaded. Rollback plan agreed. | Launch owner |
| T-0 | Go live. Announce to the beachhead first. Monitor support and sign-ups daily. | Launch owner |
| T+1 week | First read of adoption. Fix the biggest friction. Collect first customer quotes with permission. | Product, success |
| T+2 to T+3 weeks | Second wave: wider audience, content from early customers, partner or press follow-up. | Marketing |
| T+4 weeks | Retro against the metrics. Decide: expand, hold or fix. Write the learnings. | Launch owner |

Compress for tiers 3 and 4: keep T-2 weeks, T-0 and T+2 weeks. A tier 5 needs no timeline.

## Worked detail

**Beachhead versus market.** Moore's point is that early mainstream buyers want a complete solution and a reference from someone like them. A launch aimed at the whole market gives nobody a reason to act. Pick the segment, win it, then name the adjacent segment as the next pin.

**Whole product gaps.** A common gap is a feature that works but has no onboarding path. Another is a pricing page that does not mention the new capability. List them. Each is a reason the launch can succeed in the announcement and fail in the second week.

**Metrics.** Use three levels. Reach (who saw it), adoption (who tried it, who kept using it), outcome (revenue, retention or support load). Weight adoption and outcome. Reach alone says the announcement worked, not the launch.

## Output format

```markdown
# Launch plan: [name]

**Launch date:** [date or [NEEDS INPUT: date]]
**Tier:** [1-5] - [reasoning in two lines]
**Beachhead segment:** [one segment]
**Context files:** [loaded | MISSING - output is generic]

## What changes for the customer
[two sentences]

## Whole-product check
| Need | Status | Owner | Risk |
|---|---|---|---|

## Message
- Who it is for:
- Problem:
- Outcome:
- Proof: [supplied proof or [PROOF NEEDED: ...]]

## Channels
| Channel | Why this segment is there | Asset | Owner |
|---|---|---|---|

## Enablement
| Team | What they need | Ready by |
|---|---|---|

## Timeline
[table T-6 weeks to T+4 weeks]

## Success metrics
| Metric | Baseline | Target | Read date |
|---|---|---|---|
| [metric] | [NEEDS INPUT] | [NEEDS INPUT] | [date] |

## Risks and open questions
```

## Anti-patterns

- Planning channels before choosing the segment.
- Treating the press release as the launch.
- A launch with no enablement date, so sales learns about it from the announcement.
- Targets copied from "typical" launches instead of the company's own baseline.
- Naming proof that does not exist: logos, quotes, numbers, awards.
- Tier 1 effort for a feature the customer will not notice.

## What this skill cannot know

- Whether the product is actually ready. Engineering and QA own that.
- Your baseline numbers and what a good target is for your business.
- Which customers will agree to be named or quoted. Ask them first.
- Current platform specs, embargo norms or press interest in this news.
- Legal, regulatory or contractual constraints on what can be claimed.
- Team capacity. The timeline assumes owners exist; confirm they do.

## Rules

- Never invent a metric, target, customer, quote, award or date. Use `[NEEDS INPUT: ...]` or `[PROOF NEEDED: ...]` and continue.
- If positioning does not exist, say the launch rests on an unwritten message and point at `/positioning-doc` before building more.
- One beachhead. Do not list three.
- Do not proceed to channels if the tier is 5.

## Quality checklist

- [ ] Tier stated with reasoning from the user's own facts
- [ ] One beachhead segment named
- [ ] Whole-product gaps listed with owners
- [ ] Every proof point supplied by the user or tagged `[PROOF NEEDED]`
- [ ] Enablement has a ready-by date per team
- [ ] Timeline covers T-6 weeks to T+4 weeks, scaled to the tier
- [ ] Every metric has a baseline, target and read date, or a `[NEEDS INPUT]`
- [ ] Missing context files are stated in the header

## Save

Save to `output/launch-plan/<DD-MM-YYYY>-<slug>.md`.

## Related skills

- `/campaign-brief` for one campaign inside the launch
- `/positioning-doc` when positioning is missing or weak
- `/press-release-writer` for the announcement
- `/email-nurture` for the post-launch sequence
- `/retro` at T+4 weeks to write the learnings
- `/tracking-plan` so measurement is live before T-0
- `/partner-marketing` for an integration launch with a partner
