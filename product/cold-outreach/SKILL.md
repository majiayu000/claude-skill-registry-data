---
name: cold-outreach
description: Build a short multi-touch prospecting sequence (email, LinkedIn message, call opener) for a named account or persona, anchored on a real trigger and a problem the prospect plausibly owns, not on a product pitch. Use when the user says "write cold outreach", "cold email", "prospecting sequence", "outbound cadence", "LinkedIn connection message", "cold call opener", "write a touch sequence", "first touch to this prospect", "how do I reach out to [account]", "outbound email that gets replies", or pastes a prospect's name, role and a trigger event. Refuses to invent facts about the prospect; every personalised line traces to the input or becomes a [NEEDS INPUT] placeholder. For the first meeting after they reply, see discovery-call. For objections raised in replies, see objection-handling. For deciding whether a reply is a real opportunity, see deal-qualification.
metadata:
  grounded_in:
    - "Fanatical Prospecting - Jeb Blount"
    - "Predictable Revenue - Aaron Ross"
  reads:
    - prospect name, role, company, and the trigger (pasted by the user)
    - knowledge/icp/personas.md
    - knowledge/markets/positioning.md
  writes:
    - output/cold-outreach/
---

# cold-outreach

Builds a short, multi-channel sequence for one account or one persona. The sequence is built on a trigger (why now) and a problem (why you), never on a feature list. The goal of every touch is a reply or a short conversation, not a sale.

## Overview

Two ideas do the work. Blount's point in *Fanatical Prospecting* is that prospecting fails on volume of attempts and on mixing channels, so a sequence uses several channels over a short span rather than one long email. Ross's point in *Predictable Revenue* is that cold outreach should be short, written for one role, and ask for interest, not for a meeting slot or a demo.

## Method

| Part | What it does | Source |
|---|---|---|
| Trigger | A dated, observable reason to write now (hire, funding, launch, post, tool change) | Ross, "Cold Calling 2.0" |
| Problem hypothesis | One problem this role plausibly owns, stated as a question | Ross, the "pain" email |
| Short email | Under 90 words, one idea, one low-friction ask | Ross, *Predictable Revenue* |
| Multi-channel cadence | Email, LinkedIn, call across about 10 days, spaced | Blount, *Fanatical Prospecting* |
| Opener structure | Who I am in one clause, why I called, a question | Blount, the call opener |
| Ask for interest | "Worth a conversation?" not "Can I have 30 minutes?" | Ross |
| Personalisation audit | Every specific line traced to a source | this skill |

## Process

1. **Load context.** Read `knowledge/icp/personas.md` and `knowledge/markets/positioning.md` if they exist. If missing, say so once and continue in generic mode. Never claim persona-matched output without the persona file.
2. **Collect the five inputs.** Prospect name and role, company, trigger event with its date and source, your offer in one sentence, and the channels you can use. If the trigger is missing, stop and ask. A sequence with no trigger is a mass email, and you should say so.
3. **Fact ledger.** List every fact you were given about the prospect, each with its source (pasted text, link, user said). This ledger is the only material personalisation may use.
4. **Pick the problem hypothesis.** One problem, phrased as something the role would recognise, tied to the trigger. Mark it `[HYPOTHESIS]` so it is never presented as known fact about this prospect.
5. **Draft the sequence** (template below): five touches over about 10 days across email, LinkedIn and phone.
6. **Personalisation audit.** For each line that refers to the prospect, name the ledger row it comes from. A line with no row is rewritten as a generic observation or replaced with `[NEEDS INPUT: ...]`.
7. **Check and save.**

## Worked detail

### The trigger
A good trigger is observable, dated and about them: a new role (first 90 days), a funding round, a product launch, a public post about a problem, a tool change, a hiring spree in one function. A bad trigger is a compliment ("loved your company") or an invented one. If the user gives only a name and a title, the honest sequence is a role-based one, built on the persona's usual problem, and it must say it is not personalised.

### The email (touch 1 and 4)
Four lines: the trigger, the question about the problem, one clause on who helps, the interest ask. Target under 90 words. Subject line under 6 words, lower case, no pitch words. No attachment, no link in touch 1, no calendar link.

### The call opener
"Hi [name], it is [me] from [company]. I know I am calling out of the blue, do you have 30 seconds to tell you why I called?" then the trigger, then the problem question. Prepare for three outcomes: yes, not now (book a callback time), and gatekeeper (ask the gatekeeper a question, do not pitch). Voicemail is 20 seconds, trigger plus a reason to call back.

### Cadence
Day 1 email, Day 1 LinkedIn connection request (under 200 characters, no pitch), Day 3 call, Day 5 email with a different angle, Day 8 call plus voicemail, Day 10 short break-up email. Each touch adds a new angle, never "just bumping this".

## Output template

```markdown
# Cold outreach: [prospect role] at [company]

**Trigger:** [what, date, source]
**Problem hypothesis:** [HYPOTHESIS] [one sentence]
**Persona file:** [loaded | MISSING - generic mode]

## Fact ledger
| # | Fact about the prospect | Source |
|---|---|---|

## Sequence
### Touch 1 - Day 1 - Email
Subject: [..]
[body, under 90 words]
**Traces to:** ledger #[n]

### Touch 2 - Day 1 - LinkedIn request
### Touch 3 - Day 3 - Call opener and voicemail
### Touch 4 - Day 5 - Email (new angle)
### Touch 5 - Day 10 - Break-up email

## Open placeholders
[NEEDS INPUT: ...] list
```

## Anti-patterns

- Opening with who we are and what we do. The reader decides in two lines whether it is about them.
- A fake personal line ("saw you love hiking") with no source. This is the most damaging failure, because it is detectable and ends the thread.
- Asking for 30 minutes in touch 1. Ask whether the problem is real for them.
- Long paragraphs, three asks, attachments, or links in the first touch.
- "Circling back", "just checking in". Every follow-up carries new information.
- Stating the hypothesis as a fact ("you are struggling with churn"). Ask it.

## What this skill cannot know

- Whether the trigger is still current, or whether the prospect has already replied elsewhere.
- Whether the contact data is accurate, or whether the person has opted out. Check your suppression list and local rules on unsolicited contact (consent, opt-out, call windows) before sending.
- Reply rates for your market. Any figure must come from the user's own data, or write `[NEEDS INPUT: your reply rate]`.
- What the prospect actually cares about. The problem is a hypothesis until they confirm it.

## Quality checklist

- Every prospect-specific line maps to a fact ledger row
- No invented company news, mutual connection, quote, metric or customer name
- Touch 1 is under 90 words with one ask for interest, not a meeting slot
- Each follow-up has a new angle
- Phone opener is under 20 seconds spoken
- The hypothesis is labelled and phrased as a question
- Compliance gap is flagged to the user, not silently ignored
- If there is no trigger, say so and mark the output as role-based

## Rules

- Never invent a fact, event, connection or number about the prospect. Use `[NEEDS INPUT: ...]`.
- Do not proceed to a personalised draft without a sourced trigger. Offer the role-based version and label it.
- Save to `output/cold-outreach/<DD-MM-YYYY>-<account-slug>.md`.

## Related skills

- `/discovery-call` to prepare the first meeting once they reply
- `/objection-handling` when a reply pushes back
- `/deal-qualification` to judge whether a reply is a real opportunity
- `/account-plan` when the account justifies a longer campaign
