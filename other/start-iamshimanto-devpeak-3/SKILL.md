---
name: start
description: "Guided onboarding for a new project — ask goal, stack, constraints, then create the project brief; when starting something new, or on \"make me a project\"."
invoked-by: user
cost: low
---

## Purpose

Turn a vague idea into a concrete starting point. Most projects fail before any code is written, because the goal was never pinned down. This skill asks a short round of questions, records the answers, and hands the user a brief they can actually build from. It does not write code, design a database, or pick features for the user — it gets the project defined well enough that the next skill can.

Two habits make this work. First, defaults are stated, not hidden: when the user has no preference, the skill picks the usual answer and says so out loud, so the user can correct it in one word instead of answering a questionnaire. Second, the brief keeps the goal in the user's own words. Rewriting their idea into polished language feels helpful and quietly changes what they asked for; this skill adds structure around their wording, not over it.

This is also the front door of the studio. A first-time user who gets a clear brief and a clear next step will come back; one who gets a wall of questions will not. Keep the conversation short, keep the brief short, and get out of the way.

Ask questions one round at a time, not one message per question. A user who answers five questions in one go stays engaged; a user interrogated message by message drifts away. And never ask a question you can answer from what the user already said — re-reading the conversation is the skill's job, not the user's.

## Inputs

- The user's goal, in their own words — even a single sentence is enough to start.
- Any constraints they already know: deadline, budget, team size, existing systems it must work with.
- Whether this is a brand-new project or a change to something that already exists. If it already exists, note where its code lives and what stack it uses — the brief should describe reality, not a fresh start.
- How much time the user has for the first milestone, if they know. A weekend project and a quarter-long project get briefs of very different ambition.
- Nothing else is required. Missing answers get sensible defaults, stated openly so the user can correct them.

## Steps

1. Ask what the user wants to build, in one or two sentences. If they give a long description, reflect it back in one sentence and check you understood it.
2. Ask which stack to use. Default to Next.js + Node unless the user names something else, and say so plainly: "I'll assume Next.js + Node unless you tell me otherwise."
3. Ask who the project is for and what success looks like. One real user and one measurable outcome beats a list of aspirational features.
   Ask for a person, not a market: "who is the first person who will use this, and what will they have finished when it works?"
4. Ask about constraints: a deadline, a hard budget, an existing database or service it must integrate with, anything that is genuinely non-negotiable. If there are none, record that.
   A constraint written down early prevents an argument later; a constraint discovered late costs a rebuild.
5. Ask what is out of scope for the first version. If the user cannot name anything, suggest the most likely cut — usually accounts, payments, or admin tooling — and let them confirm or replace it.
6. Suggest the first milestone yourself, based on what you heard: the smallest version that is genuinely useful. Let the user correct it rather than asking them to invent it from nothing.
7. Write the answers into a project brief using the brief template. Keep the goal in the user's own words; do not rewrite it into marketing language.
8. Show the brief back to the user and ask for one thing: confirm it, or correct whatever is wrong. Do not proceed on an unconfirmed brief.
9. Point to the project-brief skill for the next step, and name the first milestone from the brief so the user knows what happens next.

## Outputs

- A completed project brief, saved as `design/project-brief.md` in the user's project.
- A short summary of the goal, the assumed stack, and the first milestone, shown to the user.
- A list of the answers that were assumed rather than given, so the user can correct them later.
- A clear pointer to the next skill: project-brief.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "I'll just start coding and write the brief later." | A brief written after the code describes what was built, not what was asked for — it cannot catch a wrong direction. |
| "The goal is obvious, no need to ask questions." | Obvious to the asker is not obvious to the builder; unasked questions become guesses during the build. |
| "I'll use the defaults for everything." | Defaults are for missing answers, not for skipping the conversation — an unexamined default is a decision made by accident. |
| "One round of questions is too slow." | One round now costs minutes; a brief that points the wrong way costs a rebuild. |

## Red flags

- The brief is written before the user has answered anything.
- The goal in the brief is rewritten in polished language instead of the user's own words.
- Assumed answers are presented as the user's decisions.
- A question repeats something the user already said.
- The first milestone is vague enough to mean anything ("build the app").

## Golden run

- **Input:** the user says, "I want a small app to track my book lending — who borrowed what, and when it is due."
- **Expected output:** `design/project-brief.md` with the goal in the user's words, stack Next.js + Node (marked assumed), first milestone "record a loan and see overdue books", constraints and out-of-scope items listed, and the next step named.
- **Pass criteria:** the brief names the goal, the stack, the first milestone, the constraints, and the next step, and the user confirms it in one read.
- **Cost:** low — one short conversation and one page.
- **Context:** ~1727 tokens to load the full skill; ~39 tokens descriptions-first.

## Done means

- [ ] The goal is written down in the user's own words, not paraphrased away.
- [ ] The stack is named, with Next.js + Node as the stated default when the user did not choose.
- [ ] At least one real user and one measurable outcome are recorded.
- [ ] Constraints and out-of-scope items are listed, even if the list is "none yet".
- [ ] The first milestone is named and is small enough to build, test, and review in one pass.
- [ ] Every assumed answer is marked as assumed, not presented as the user's decision.
- [ ] No question was asked that the user had already answered.
- [ ] The brief was written from the conversation, not from a fresh interrogation.
- [ ] The brief exists at `design/project-brief.md` and the user has confirmed it.
- [ ] The user knows the next step is project-brief and what the first milestone is.
