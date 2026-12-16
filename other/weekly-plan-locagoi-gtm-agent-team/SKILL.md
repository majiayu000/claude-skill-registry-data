---
name: weekly-plan
description: 'Build a concrete plan for the next week: per day what you do, what the agents do, how many contacts, and how you see on Friday whether it works. Use after /setup and every Monday.'
---

# Weekly plan

> First `brain-read` (context). Last `brain-write` (result with source).

A plan that a human with little time and no connected tools can work through. No org chart, no theory.

## Inputs
- `firma/kennzahlen.md`: goal, baseline, hours per week.
- `firma/zielgruppe.md`, `firma/werkzeuge.md`.
- The current sequence in `ergebnisse/` (or `ops/tasks/`).
- `docs/lernen/erkenntnisse.md`, `brain/learnings/` and last week's numbers, if they exist.
- The hub loop (`loops/hub.md`): bottleneck, approved decisions, extended tests from all loops.

## Steps
1. **Calculate backwards.** From the goal (e.g. 10 first calls per month) to contacts per week. Without your own numbers, use the threshold from `docs/playbooks/kennzahlen.md` (`MAX_EMAILS_PER_POSITIVE` emails per real positive reply) as a cautious planning figure and write it visibly as `Annahme` (assumption), with the sentence "will be replaced by your numbers from week 2". Note: the value counts **emails**, not contacts. Divide by the emails per contact in your sequence to get contacts per positive reply. Write the calculation out. Do not invent any other rate. Why: mixing up emails and contacts makes a plan look several times more hopeless than it is. The assumption is a planning figure, not evidence. It never goes into an outbound message.
2. **Check against the time.** If the volume does not fit into the hours per week, say so clearly and propose what to drop or how to move the goal.
3. **Plan from today, not from next Monday.** The plan covers the next five working days starting today. Why: in testing, `/setup` ran on a Thursday and the plan only started on Monday. Four days without a task, and the momentum was gone.
4. **Per day**, define: what the human does (with minutes), what the agents deliver, which number is in `firma/kennzahlen.md` in the evening.
5. **Without tools**, say concretely what works by hand: find companies with the search recipe from `ergebnisse/zielgruppe.md`, contacts on LinkedIn or the website, copy the message from the sequence, paste the reply into the chat, get a draft back. With tools connected, name them as the recommended route: Research Agent MCP for companies and contacts, GTM GOAT MCP (or the `gtm` plugin) for sending and replies.
6. **Last day of the plan:** count and score honestly. With a small n: "unclear, keep going". Never claim success.

## Format (file `ergebnisse/wochenplan-<date>.md`)
```
# Week from <today's date>
Goal of the week: <number> new contacts reached · <number> replies · <number> first calls
Calculation: <goal per month> → <per week>. Assumption: <...>
Time: <hours> h · enough / not enough, because <...>

| Day | You (minutes) | Agents deliver | Number in the evening |
|---|---|---|---|
| <day 1, today> | ... | ... | ... |
| <day 2> | ... | ... | ... |
| <day 3> | ... | ... | ... |
| <day 4> | ... | ... | ... |
| <day 5> | Count, answer 3 questions (15 min) | Scoring per variant | Contacts, replies, calls |

Only once this runs: <one step for week 2, e.g. connect a mailbox, LinkedIn post>
```

## Rules
- At most one new thing per week that goes beyond prospecting. Why: whoever starts posts, articles and sequences at the same time in week 1 measures nothing cleanly.
- The first send of every new sequence stays bound to the human's approval. The plan names the day for it.
- No number stated as fact unless it is in `firma/belege.md` or in counted data.
