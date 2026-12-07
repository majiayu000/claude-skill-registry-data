---
name: spaced-repetition
description: Spaced repetition with active recall. Short questions on what you have learned, brought back by FSRS (the Anki scheduler) right before you forget.
disable-model-invocation: true
argument-hint: "[add <topic> | list | <topic>]"
---

Keep what the user has learned alive: **spaced repetition** decides *when* a card comes back, **active recall** is *how* it is reviewed. A **card** holds one concept and its points; you write a fresh question for it at every review.

`scripts/sr.py`, next to this file, owns the cards, the queue, the limits and every date. Report its output as given. Run it without arguments for its usage; send JSON through a quoted heredoc (`<<'EOF'`). Speak the user's language.

| Argument | Do |
|---|---|
| none | **Review** what `next` returns |
| `add <topic>` | **Add** |
| `list` | Show `list` as a table, due first, with the learn queue separate |
| `<topic>` | Match it to ids in `list`, then **Review** `next <ids>`. No match: offer to add it |

Pausing, resuming, removing, undoing a rating and moving to or from the learn queue are plain requests ("pause kafka"). Confirm before `remove`: it deletes the history.

## Add

Read [`CARDS.md`](CARDS.md), check `list` for a card that already covers the topic, and save. Adding only records: the first question waits for a review. Done when you have told the user, in one line per card, what was saved.

## Review

Run `next` once, then take its cards in the order given, **one question per message**. No cards: say so, give `next_date`, and offer to review a card early (`next <ids>`). `skipped` ids are paused or in the learn queue; offer `resume` or `ready`.

1. **Ask** 3 questions about the concept, one per message, headed "📚 <Concept> (<topic>) · question <n> of 3"; the first message of the session also names the concepts of the session, and the first question of each concept opens with "Topic: <Concept>" and one line saying what area it belongs to, without giving away any point; after each answer, go straight to the next question and keep the correction for the end. 1 and 2 are **short**: one sentence, answerable in one sentence, each about a different point of the card. 3 is **open**: one sentence that makes them explain the concept as a whole in 2–4 sentences, the way an interviewer would ask, ideally on a concrete case. Use `history` to start with what they missed and to vary the angle (a new case, a failure, a comparison). The wording leaves the answer for the user to recall, and a technical term they have not used yet comes with a short definition in parentheses, unless the term is the answer. Done when all 3 are answered.

2. **Correct** the short answers against only what each question asked; a point they said in any of the 3 answers counts. The open answer passes when its central idea is right (what it solves and how); a detail left out goes in its row as 💬 "you could add…" and leaves the rating alone. A hint makes the attempt *Again*.

3. **Rate.** The correction and the rating are one message, in this shape and nothing else:

   | <Concept> | <n> of 3 | 💡 Model answer |
   |:---|:---|:---|
   | ✅ 1 | what they got right | one sentence, as the user would say it in an interview |
   | ❌ 2 | a full sentence naming what they did not say: "You didn't say what the server does when the same key arrives again" | … |
   | ✅ 3 | the central idea they got · 💬 you could add… | 2–3 sentences |

   | 🎯 | How hard was it to recall? | 📅 Returns in |
   |:---|:---|:---|
   | 🔴 1 Again | didn't recall it, or needed a hint | 1 day |
   | 🟠 2 Hard | recalled with a lot of effort | … |
   | 🟢 3 Good 👈 | recalled with normal effort | … |
   | 🔵 4 Easy | recalled at once | … |

   Markdown tables, which the terminal draws with borders. It centers the header row, so the header holds only the title and content starts on the next row. The score counts the right answers among all 3. 👈 goes next to the rating's name. The days come from the card's `days_if_rated`.

   - A short answer wrong or missing, the open one without its central idea, or a hint needed: put 👈 on **Again** and go to 4. If they contest it, recheck against the source, `undo` and rate again.
   - Otherwise put 👈 on **Good**, or on **Hard** when the answers were hesitant or roundabout, and go to 4 without asking. **Easy** is the user's to claim, since only they know the effort. If they name another rating, `undo` and rate again.

4. **Save** with `rate` (the 3 questions, a short summary of the answers saying which ones they missed, the rating). Done when "📅 **<Concept>** returns on <next_date> (in N days)" is on screen; put the next concept's first question in the same message. If they knew nothing about a `new` card, or the result says `struggling`, offer to move it to the learn queue, where `/lesson` (or any study) comes before more review.

**Close** with one table (concept, rating, next date, source to reread if Again) and `left_after_this`; if it is above zero, offer another round.

Every message holds only the question, the tables and the next date.
