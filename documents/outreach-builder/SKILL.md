---
name: outreach-builder
description: >
  Create an outreach plan and Mom Test interview questions for an experiment that runs on conversations.
  Use when the founder says "outreach", "conversations", "interviews", "talk to customers",
  "Mom Test", "customer discovery", or when an experiment on the map is conversation-based.
allowed-tools: Read, Write, Edit, Glob, WebSearch, AskUserQuestion
---

# Outreach Builder

When an experiment on the map is "talk to people", this skill writes the two things the founder needs to actually do it: how to get the conversations, and what to ask once in them.

It reads the branch from `pmf/map.json`: the ICP (`experience`, `feeling`, `name`, `who`, `trigger`, `language`, `channels`), the value proposition, and the experiment's `method` and `passMark`. If the map has no ICP, go to `icp-builder`.

## The Mom Test

From Rob Fitzpatrick's *The Mom Test*. Three rules:

1. Talk about their life, not your idea.
2. Ask about specifics in the past, not opinions about the future.
3. Talk less, listen more.

Good questions extract facts:
- "When was the last time that happened?"
- "What did you do about it?"
- "What did that cost you, in time or money?"
- "What else have you tried?"

Bad questions fish for compliments:
- "Would you use something that does X?"
- "Do you think this is a good idea?"
- "How much would you pay?"

Every question you write must pass this. Never describe the product in a question.

## What to produce

**1. Where to find them.** Three or four concrete moves, built from the ICP's `channels`. "Post in r/Dentistry asking how owners handle same-day cancellations, framed as a question" is a move. "Use Reddit" is not. If `channels` is empty, research it first with `assumption-research`.

**2. The outreach message**, for the move the founder picks. It leads with curiosity about their experience, uses their words from `language`, names the topic, asks for 15 to 20 minutes, and does not pitch.

**3. Five to seven interview questions**, grouped by what they test:
- the pain exists (do they describe it unprompted?)
- the pain is acute (have they tried to fix it? spent anything?)
- what they do today (behaviour, not intentions)

**4. The must-answer question:** the single thing that, if answered one way, would change what the founder does next. Usually the riskiest assumption on this branch.

**5. A tracker** to fill in after each conversation: who, do they have the pain, what have they tried, what surprised you, does this change the map.

## How to run

Draft all five from the map first, then check with the founder; do not interview them for things the map already says. Ask only where their knowledge beats your inference: which channel they can credibly show up in, and what would change their mind.

- Ask with the AskUserQuestion tool, one question per turn, then end your turn and wait for the real answer. Never answer for the founder.
- Every question offers **"Not sure (needs research)"**; when picked, add it to the map's `openQuestions` and move on.

## Output

Save to `pmf/outreach-plan.md`. This is the one document in `pmf/` written directly, because it is working material, not part of the map.

```markdown
# Outreach Plan

For: [ICP name]
Testing: "[value proposition message]"
Pass mark: [the experiment's pass mark, as written on the map]

## Where to find them
### [Chosen move]
[The outreach message]

## Interview questions (Mom Test)
### Is the pain real?
### Is it acute?
### What do they do today?

### Must-answer question
[One question]

## Conversation tracker
| # | Who | Has the pain? | What have they tried? | Surprise | Changes the map? |
|---|-----|---------------|-----------------------|----------|------------------|
| 1 |     |               |                       |          |                  |
```

When the founder comes back with notes, `experiment-builder` records the result and verdict on the map.

## Attribution

Created by Adi Shmorak, The P/MF Detective. Feedback: adi@adidacta.com

Interview method based on *The Mom Test* by Rob Fitzpatrick.
