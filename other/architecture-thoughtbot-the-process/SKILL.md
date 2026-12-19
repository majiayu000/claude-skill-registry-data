---
name: architecture
description: Work out what a feature or critical path should allow, what must never happen, and what enforces it, before it's sliced or built. Use when someone asks for an architecture or design session, or wants to think through the statuses, rules, or data behind a path like booking or checkout. Not for explaining or drawing how code works today, or for a one-off code question like which lock to use or STI versus a polymorphic association.
argument-hint: "[a critical path, or the path to a domain model]"
---

# Architecture

A member can freeze their membership. Can they freeze it while they owe you money? If nobody asks, the code answers by accident, and by the time someone notices there are rows that depend on the answer. This is the session where it gets asked.

Two things come out:

- **Rules.** What can happen, and what never may, in words a customer would recognize. These shape the SPEC.
- **Storage decisions.** Only the ones that are hard to change once real data exists.

No classes, no file plan, no order of work. Whoever builds it will have read the code more recently than you. And no files: the answer is one reply, and the user decides whether it goes to Notion, into the next session, or nowhere.

## Workflow

1. Pin down the path.
2. Read what exists.
3. Interview: rules first, then storage.
4. Reply with a picture and the decisions.

### 1. Pin down the path

The path, if the user passed one: `$ARGUMENTS`

It may be a domain model, a file, or a sentence like "how a member books a class". If it's empty, ask. If it's a domain model, its words and rules are settled: use them, and don't ask again. If a question turns up a hole in it, say so.

One path per session. "Memberships" is several, so take the one with the most ways to go wrong, say which you took, and name the rest.

**"No design needed" is a good answer.** If nothing changes status, no two people can want the same thing, and nothing stored would be hard to change, say that in a line and stop.

### 2. Read what exists

On a new project there's nothing to read, so say so and move on. Otherwise read every table, status, and check this path touches, and write down:

- each status, and what moves a record into and out of it
- each rule the code checks, and whether the database would refuse it too
- what the code allows that nobody seems to have decided

If the repo has data you can read, such as an export or a development database, look for rows that already break a rule. Read only, and never production.

Tell the user what you found in 3 to 5 lines, before your first question. If you misread the code, this is where they catch it. No interview? Skip this. What matters goes in the reply, under **Why** or **Fix first**.

### 3. The interview

Rounds of 2 to 4 questions. Each round ends your turn: ask, then stop. Don't answer for them, and don't send the finished reply alongside a question.

If the user has already settled the rules, or asked you not to interview them, go straight to step 4 and put what's missing under **Open**.

**Rules first.** Work through these yourself, and ask only about the gaps that the code, the domain model, and the user haven't covered:

- **Every action from every status.** Make the grid: statuses down the side, actions across the top. Each empty cell is a question. _"Someone's payment failed last week and now they want to freeze. What happens?"_
- **Two at once.** Two people after the last spot. One person tapping Book twice.
- **Half done.** The card is charged, and then the booking fails. What does the customer have?
- **Taking it back.** Which moves are final? What does undoing one give back?
- **Time.** When does it expire, and on whose clock?

Ask about a person in a situation, not about the system. "Is cancelled a terminal state?" gets a shrug. _"Sam cancelled on Monday and changed their mind on Tuesday. Do they pick up where they left off, or start over?"_ gets an answer.

Offer a pick with one reason when you have one, then leave the decision with them. Silence isn't a yes: a pick they didn't answer goes under **Open**. So does "I'd have to ask".

**Then storage, and only what's hard to undo.** The test: _if this is wrong with 10,000 rows in it, what does fixing it cost?_ If the answer is "an afternoon", leave it to whoever builds it. For what's left:

- **Give every "never" something that refuses.** Where two requests can arrive together, a check in the code isn't enough, because both can pass it before either saves. That takes a constraint or a lock.
- **Don't store what can disagree.** `frozen` and `cancelled` as two separate flags allow a membership that's both.
- **Use an open standard for a stored format** when one fits what's needed today: IANA for time zones (`America/New_York`), ISO 4217 for currency (`USD`), E.164 for phone numbers (`+16175550123`), iCalendar RRULE for repeating events. Name it and say what it saves. The business's words win over a standard's, and so does a format the repo already uses.

**Stop** when every cell in the grid has an answer or is under **Open**, and every "never" has something that refuses it. After three rounds, stop anyway and reply with what you have.

### 4. Reply

**Draw it first.** Read `../visualize/SKILL.md`: its step 3 picks the technique, then read only that technique's reference. Read it, don't run it. Two things change here:

- It draws what the code does. You draw what was decided, including statuses the code doesn't have yet.
- It takes its words from the code. Yours come from the user.

Arrow labels are 6 words at most: "cancels, 2+ hours before". The full rule goes under **Rules**, so the picture needs no notes.

Draw one picture, of what was decided. Leave undecided moves out of it and put them under **Open**.

Then reply with this and nothing else. It starts at the `#` and ends at the last question: no intro, no notes after, no sign-off. Send it as plain Markdown, not inside a code fence, or the picture won't draw. This one is about the right size:

```
# How a customer spends a gift card

{the picture}

## Rules

- A card works until it's empty. It never expires.
- If the order costs more than what's left, they pay the rest another way.
- Two people spend the same card at once: the second sees what the first left.
- A refund goes back on the card it came from.

## Decisions

| Decision | Why | Enforced by |
| --- | --- | --- |
| Keep every spend | A balance alone can't show where $40 went | Balance is added up, never typed in |
| Lock the card while spending | Today two checkouts can both see $25 left | Row lock |
| Store the currency (`USD`) | Cards sell in Canada too | Required on every card |

## Fix first

- Card 118 is at -$12. The "never below zero" check won't go on until it's settled.
- Not checked: cards sold before 2024. They aren't in the export.

## Open

- Can a card be cashed out? (Finance)
- Who can cancel a stolen card? (Support)
```

Leave out **Fix first** when nothing is live yet, and **Open** when nothing is.

**Keep it under 300 words, not counting the picture.** People read this in a review, and nobody argues with a decision they skimmed.

- **Rules: 8 at most, 20 words each.** Merge the ones that say nearly the same thing. Never drop one to fit.
- **Decisions: 5 at most, 12 words a cell.** A cell that needs more is two decisions, or it's explaining how to build it.
- **Say each thing once.** A double booking you found goes under **Fix first**, not also in a **Why**. Something wrong in today's code goes in the **Why** of the decision that stops it. If no decision stops it, leave it out.
- **Rules name no tables or columns.** They get carried into a SPEC, and a SPEC is about behavior. "Two members go for the last spot: one gets it, the other sees that it's full" holds however it's built.
- **Decisions are only the ones that had a real alternative.** If nobody would have picked differently, it's a rule.
- **No queries.** Say what to look for, and whoever builds it can write the SQL.
- **Open: 5 at most, one short question each,** starting with the ones that would change a rule or a decision. Name any others together in one last line.
- **It has to stand alone.** Someone who wasn't here may read it in a review. Write "a member", not "Priya", the name you made up for a question. Nothing leans on "you said", and an open question names who can answer it by role, not "you".
