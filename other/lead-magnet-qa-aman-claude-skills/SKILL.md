---
name: lead-magnet
description: Pick and outline a lead magnet (checklist, template, calculator, mini-course, or other format) that fits a specific offer and ICP, then write the opt-in page copy and the delivery email. Use when the user says "lead magnet", "what should I give away", "freebie idea", "opt-in", "email list builder", "lead magnet ideas", "write the opt-in page", "delivery email", "how do I get more leads", "gated content", or has an offer and an audience but no way to capture interest. Never invents results, subscriber counts, or conversion rates. For the full landing page, see landing-page-writer. For the follow-up email sequence, see email-nurture. For the offer and positioning itself, see positioning-doc.
metadata:
  grounded_in:
    - "$100M Leads - Alex Hormozi"
  reads:
    - knowledge/brand/voice.md
    - knowledge/icp/personas.md
    - knowledge/markets/positioning.md
    - knowledge/learnings.md
  writes:
    - output/lead-magnet/
---

# lead-magnet

Chooses one lead magnet that solves a narrow, real problem for the ICP and points toward the paid offer, then produces the outline, the opt-in page copy, and the delivery email.

A lead magnet is a small, fast win that makes the prospect think "if the free thing is this good, the paid thing is worth it." A generic download that anyone could have made does the opposite.

## Method and sources

| Part | What it does | Grounded in |
|---|---|---|
| Core four and lead types | Frame the lead magnet as one of the ways to get known and bring in leads with warm outreach, content, cold outreach, and ads each needing something worth responding to | Hormozi, *$100M Leads* (the core four, lead magnets) |
| Value and offer link | The lead magnet is a taste of the main offer, not a separate product | *$100M Leads* (lead magnets, the offer connection) |
| Problem selection | Solve one narrow problem completely rather than many problems partially | *$100M Leads* (lead magnet: solve a narrow problem) |
| Format choice | Reveal the problem and sell the solution without giving everything away; deliver fast, with high perceived value | *$100M Leads* (lead magnet types: reveal the problem, sample, free trial) |
| Opt-in promise | A specific, believable promise with a clear benefit and time frame | *$100M Leads* (naming and packaging the lead magnet) |
| Follow-up | Capture, deliver, then continue the conversation | *$100M Leads* (nurture and follow-up) |

## Process

1. **Load context.** Read personas, positioning, voice, and `knowledge/learnings.md`. If the ICP or offer is missing, say so once and continue in generic mode. Do not guess the ICP's problem; ask the user for it or mark it `[NEEDS INPUT]`.

2. **Define the offer and ICP.** State back in three lines:
   - **Paid offer:** what the lead magnet leads to
   - **ICP:** who, in one sentence
   - **Their sharpest problem right now:** the one the paid offer solves first
   If any of the three is unknown, ask. A lead magnet built on a guessed problem is the main failure mode.

3. **Generate candidates.** List four to six lead magnet ideas across at least three formats. For each: the problem it solves, the format, the time to value (how fast the user gets a win), and the link to the paid offer.

4. **Score and choose one.** Score each 1 to 5 on the criteria below. Recommend one, and say why the runner-up lost.

5. **Outline the chosen one**: what is in it, in what order, how long it takes to use, and what it deliberately leaves out.

6. **Write the opt-in page copy** (headline, subhead, bullets, form prompt, button, proof slot).

7. **Write the delivery email** (and the first follow-up pointer).

8. **Run the checks, then save.**

## Selection criteria

| Criterion | Question | Weak sign |
|---|---|---|
| Narrow problem | Does it solve one specific problem completely? | "Ultimate guide to marketing" |
| Fast win | Can the reader get a result in minutes, not weeks? | A 60 page ebook |
| Perceived value | Would the ICP pay for this if it were a product? | Content that is a repackaged blog post |
| Offer link | Does using it make the paid offer the obvious next step? | Unrelated to what is sold |
| Effort to produce | Can the user make it with what they have this month? | Needs a software build the user does not have |

Total out of 25. Recommend the highest score. If the top score is under 15, say none is strong enough and ask for a better problem rather than ship a weak one.

## Format guide

| Format | Best when | Risk |
|---|---|---|
| Checklist | The task has clear steps and people skip some | Too obvious if the steps are common knowledge |
| Template | The reader wants to start from something, not a blank page | Template too generic to be useful |
| Calculator | The reader wants a number about their own situation | Inputs and logic must be correct, and the user must supply them |
| Mini-course | The offer needs the reader to learn a method first | Completion is low unless each lesson is short |
| Teardown or audit of the reader's own input | The offer is a service that diagnoses | Costs the user time per lead |
| Swipe file or examples | The reader needs ideas fast | Examples must be real and permissioned |

Pick the format that gets the ICP to a win soonest.

## Opt-in page copy

Write these elements:
- **Headline:** the specific outcome, for the specific reader, in a stated time or effort. Not the file name.
- **Subhead:** what it is and who it is for, in one line.
- **Bullets (3 to 5):** each a concrete thing the reader will be able to do or know, no vague benefits.
- **Form prompt:** ask for the minimum (usually email). Each extra field costs completions; justify any additional field.
- **Button:** the action in the reader's terms ("Send me the checklist"), not "Submit".
- **Proof slot:** `[PROOF NEEDED: testimonial or result from a real user]` unless supplied. Never invent one.
- **Privacy line:** `[NEEDS INPUT: your privacy policy link and consent wording]`. Consent wording is a legal matter, see below.

## Delivery email

- Subject line states what they asked for and that it is inside.
- Body: deliver the link first, then one line on how to use it for a fast win, then one line on what comes next.
- One link to the asset, one soft pointer to the paid offer, no hard sell in the delivery email.
- A reply invitation ("hit reply with your biggest question") so deliverability and conversation both start.
- Hand off to `/email-nurture` for the follow-up sequence.

## Output format

```markdown
# Lead magnet: [working title]

**Paid offer:** [what it leads to]
**ICP:** [one sentence]
**Problem solved:** [one sentence]
**Context files:** [loaded | MISSING - generic mode]

## Candidates
| # | Idea | Format | Problem | Time to value | Score /25 |
|---|---|---|---|---|---|

## Recommendation
[chosen, why, why the runner-up lost]

## Outline
[contents in order, time to use, what is left out]

## Opt-in page copy
Headline / Subhead / Bullets / Form / Button / Proof slot / Privacy line

## Delivery email
Subject / Body

## Placeholders to fill
[each [NEEDS INPUT] and [PROOF NEEDED] listed]

## Next
/landing-page-writer for the full page, /email-nurture for the sequence
```

## Anti-patterns

- A lead magnet unrelated to the paid offer.
- A long ebook where a one-page checklist would get the win faster.
- Giving away the whole solution so the paid offer feels redundant.
- Headlines that name the file ("Free Ebook") rather than the outcome.
- Invented testimonials, subscriber counts, or conversion rates.
- Asking for phone, company, and role when only an email is needed.
- Treating the download as the finish; no follow-up planned.

## What this skill cannot know

- Whether the ICP's problem is real and urgent, without the user's research or sales conversations.
- What conversion rate the opt-in page will achieve; it depends on traffic source and audience.
- Legal requirements for consent, data storage, and email marketing in the user's market, including consent wording. These need review by someone qualified.
- Whether a calculator's formulas are correct; the user supplies the logic.
- Whether examples or quotes used in a swipe file are permissioned.
- Email platform specifics, such as how to deliver the asset automatically.

Never invent a result, testimonial, subscriber count, or benchmark. Use `[PROOF NEEDED: ...]` or `[NEEDS INPUT: ...]`.

## Quality checklist

- Offer, ICP, and problem stated before any idea
- At least three formats considered, scored out of 25
- Chosen lead magnet solves one narrow problem and gives a fast win
- Clear link from the lead magnet to the paid offer
- Headline states the outcome, not the file type
- Form asks for the minimum fields
- Proof slot is a placeholder unless the user supplied real proof
- Consent and privacy wording flagged for review, not invented
- Delivery email contains one asset link and no hard sell

## Save

Save to `output/lead-magnet/<DD-MM-YYYY>-<slug>.md`.

## Related skills

- `/landing-page-writer` to build the full page around the opt-in
- `/email-nurture` for the follow-up sequence after delivery
- `/positioning-doc` if the offer or ICP is not yet defined
- `/icp-research` to define who the lead magnet is for
- `/growth-experiment` to test the opt-in page with pre-committed thresholds
