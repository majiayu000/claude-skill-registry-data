---
name: interview
description: "Asks the user every open choice, a few tabs at a time, and writes each answer to a notes file. Use when the user says 'interview me about X'. Not for writing a plan."
argument-hint: "topic"
disable-model-invocation: true
---

# Interview

**Only the user's choice counts.** A default Claude fills in is a choice the user never made.

## Start

1. Take the topic from `$ARGUMENTS`. Without one, ask what to talk about, with up to 3 topics from the conversation as options, and pick none.
2. Write the notes to `docs/notes/<topic>.md`, `<topic>` being a short ascii kebab slug. When that file exists, ask whether to continue in it or start a new one.
3. Look up every fact you can in the code, files, folders and the web, and ask only choices.
4. When the topic is the user's own way of working, such as a new exo skill, one fresh `exo:researcher` (`Sources: brief`, `~/.claude/projects`) searches past sessions as `exo:learn` mine does. It picks how many sessions give enough context and returns conclusions only.

## Ask

Open in plain, non-technical words about what the user wants, and go on naturally from there.

Ask with the AskUserQuestion tool, up to 4 questions per call that do not depend on each other, each in its own tab. A question that depends on an answer waits for that answer.

- Give each question 2 or 3 real options, one of them unusual, without marking it as unusual.
- Mark one option `(Recommended)` and give its reason.
- Take nothing as accepted without the user's choice, and never offer `ok` as the way to accept.

## Answers

- When a new answer contradicts an earlier one, show both and ask which holds.
- When an answer clashes with a fact or adds bloat, say so with the evidence and steer to a choice that works. Keep asking until it is settled.
- An empty answer, a time-out or "I don't know" becomes an open point. Declined again at the end, weigh each option's pros and cons, pick the winner and write it under `## Claude chose`.

## Notes

Write the notes after each answer, re-read them after a compaction, and never commit them. Keep the headings in English, so `exo:spec` can copy them:

```markdown
# <topic>
Goal: <why, one line>. Updated: <date>, after question <n>.

## Decisions
- <question> -> <option>. Why: <short>.
## Claude chose
- <question> -> <option>. Why: <short>. (You declined twice; change it if wrong.)
## Open points
- <open point>
## Non-goals
- <not doing>
## Facts
- <fact> (<path:line or URL>)
```

## Stop

Ask each open point once more, then stop when you can name no open assumption, or earlier when the user says stop. Put what is left under `## Open points`. End with a status line, at most 3 bullets (choices by the user, choices by Claude, open points) and the relative path of the notes.

Next: `exo:spec` or `exo:ideas` with the notes path.
