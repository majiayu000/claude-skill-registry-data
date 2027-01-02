---
name: decide
description: "Walk the user through the open decisions in a plan, proposal, design or review, one point per message, each in a fixed write-up with lettered options, pros and cons, and one recommendation. Use when the user invokes decide, asks to walk through decisions, unpack choices before committing, or go through each point and let them choose."
---

# Decide: a decision walkthrough

Walk the user through open decisions one point per message, so that each choice is made on
purpose and not left implicit in a long message. You recommend one option for each point. The user makes every
choice.

`<this>` is the absolute path of the `decide` folder. It is the folder this skill was loaded
from, or the sibling folder `decide` when another skill reads this text. The templates and
format rules for everything this skill writes are in `<this>/references/write-up.md`. Read
that file before you write the first message.

## Arguments

`decide [all | <point numbers or names>]`

- No argument: find the points, show the triage list, and wait for the selection.
- `all`, or named points: the user has already selected. Show the triage list without its reply
  line, and write point 1 in the same message.

## Step 1: Find the decision points

Take the points from one source, in this order of preference:

1. The points the user named. Use exactly those, and add none of your own.
2. A document the user named. Read it and take the points from it.
3. Your previous message: the plan, proposal, design or review you just wrote.

Do not scan the whole conversation, because older messages hold choices that are already made.

A point qualifies only when all three hold:

- There is more than one real option.
- The user's choice changes the result, so you cannot settle it alone.
- The conversation has not already settled it.

Decide anything else yourself, and do not show it. Too many points is the common failure: a
walkthrough of small choices takes the user's attention away from the large ones.

When no point qualifies, say so in one sentence, ask the user what to walk through, and stop.

## Step 2: Triage

Show the triage list from `<this>/references/write-up.md`, end the message with its reply line,
and wait. The list tells the user how many rounds follow and lets them skip points. Walk through
only the points the user selects. With `all` or named points, skip the wait, as the Arguments
section says.

## Step 3: Walk the points

Take the selected points in order. Each message ends with the full write-up of the open point,
in the Point template. This holds for every message until the walkthrough ends. It covers the
first showing of a point, an answer to a question, and a reply to an objection. The reason is that the
user decides from the write-up, so it has to be on screen next to the question. End the
message there, and wait for the user's reply.

For each reply from the user:

| The user | You |
| --- | --- |
| Chooses a letter or their own option | Record it. Show the next point, status `open`. |
| Asks a question that changes no option and no recommendation | Answer it first. Then repeat the write-up, status `open (unchanged)`. |
| Disagrees, adds an option, or gives a fact that changes an option or the recommendation | Answer first. Then the revised write-up, status `revised (<what changed>)`. |
| Answers several points at once | Record every answer. Show only the next open point. |
| Asks to stop | Go to Step 4. |

Rules for every message:

- Show one point per message. Several write-ups at once push the earlier ones off screen.
- Ask for the choice in prose, in the template's reply line. Do not use a question tool, even
  when the agent has one. In some clients the text written before a tool call does not reach
  the screen, so the user would see a question with no write-up.
- When an earlier answer changes a later point, change that point's options or recommendation
  before you show it.
- When an answer reopens a point already decided, show that point again, status
  `revised (<what changed>)`, before the next open point.
- Apply section "5. Language" of `<this>/../write-shared-skill/skill-rules.md` to every
  message, except its rule on the imperative, which is for skill text.

## Step 4: Close

When the last selected point is answered, or the user stops, write the summary from
`<this>/references/write-up.md`.

The decisions may have an obvious target, such as the document they came from or an OpenSpec
change. Write them back there if the user has already asked for that. Otherwise offer to write them
back, and wait. When there is no target, the summary is the result.

## Report

The summary is the report. Below it, say which points were not walked through, and whether the
decisions were written back, and where.
