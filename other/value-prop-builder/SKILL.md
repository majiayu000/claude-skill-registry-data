---
name: value-prop-builder
description: >
  Work out why the ICP should care: the value proposition assumptions on the PMF map,
  using the Callout + Magnet method and the kill tests.
  Use when the founder says "value prop", "value proposition", "positioning", "messaging",
  "headline", "why should they care", "kill tests", wants to add or change a message,
  or when the playground prompt asks to suggest value propositions.
allowed-tools: Read, Write, Edit, Glob, Bash, WebSearch, AskUserQuestion
---

# Value Prop Builder

A value proposition on the map is one line that should make a specific person stop and say "that's me, and I want that". It is the second market assumption. Each ICP gets a few candidates from different angles; most should die.

It needs an ICP with an experience and a feeling. If the map has none, or only a name, say so and go to `icp-builder`: a message written for a job title has nothing to call out.

## Callout + Magnet

Every message is built from two parts.

**The Callout** makes them recognise themselves: identity + situation + the feeling. Each part comes straight from the ICP card: identity from who exactly (`name`), situation from what they experience (`experience`), and the fear from how it makes them feel (`feeling`). "Dentists who run their own schedule and hate watching a chair sit empty."

**The Magnet** is the future they want: the experience gone and the feeling reversed. For a B2B role, tie it to the number their boss watches.

The Callout must make them feel **seen, never judged**. Sit on "there must be a better way", not "you're doing it wrong". A line that blames the reader is ruled out however accurate it is.

## Their world only

A value proposition answers one question: why should this person care? The answer lives entirely in their world. They do not care about the product, the company, or how the sauce gets made. They care about where they are now, and the gap between that and where they want to be.

So the message is written as if the product did not exist yet, by someone who knows only the customer:

- **In:** who they are, what they are living through (the card's `experience`), how it feels (`feeling`), and the future they want.
- **Out:** the product or its name, the company, "we", "our", "us", features, how it works, the technology ("AI-powered", "automated", "platform", "app", "dashboard", "integration"), the category ("the first ... for ..."), prices, and anything the customer would only know after hearing the pitch.

The Magnet is an outcome in their life ("a full chair every hour"), never a mechanism ("automatic waitlist matching"). If a sentence could only have been written by someone who has seen the product, it does not belong on this card.

The product enters one step later, in the offer. That division is the point: the message earns their attention, the offer tells them what to do with it.

Three quick tells that a line has left their world:
- It has a verb whose subject is the product or the company ("fills", "automates", "helps you", "lets you").
- It would still make sense on the company's About page.
- The customer could not have said it about themselves before meeting you.

## One reader per message

When the ICP has a `buyer` who is not the `user`, every message is written for one of them, and the card says which in `audience`. A line that tries to speak to both lands with neither: the user wants the pain gone, the buyer wants the number their boss watches to move.

Write for the one who decides first, unless the user is the one who brings the product in. If you write for both, they are two cards.

When the ICP is reached through a `platform`, the message also has to work where the platform shows it: a listing title, a thumbnail, a few words in a search result. Say in `scoreWhy` if the line depends on space it will not have.

## Start from their words

Before writing anything, collect the customer's language: the ICP's `language`, the quotes in `findings`, and the `experience` and `feeling` lines. If the ICP has no `language` yet, run a short pass with `assumption-research` to find how they talk, or say plainly that the wording is inferred and set `evidence` to 1.

Messages use their words, not yours. If they say "no-shows", the card does not say "appointment attrition".

## Angles

Write candidates from different angles so the founder is choosing between ideas, not synonyms:

- **Pain-led:** opens on the Callout's pain, resolves with the Magnet
- **Outcome-led:** opens on the Magnet, grounded by the Callout
- **Action-led:** opens on what changes for them
- **Identity-led:** opens on who they are

## The kill tests

Run every candidate through these before it reaches the map. They need no research.

1. **Competitor test.** Could a competitor print the same line unchanged? Then it says nothing.
2. **Shrug test.** Would the ICP read it and think "so what"? Name the consequence or cut it.
3. **Promise test.** Does it promise a future the product, as described, cannot deliver? (Check this against the idea without naming the product in the line.)
4. **That's-me test.** Does the Callout use a label they use for themselves?
5. **Blame test.** Does it imply they are careless, behind or stupid?
6. **Bar test.** Could the founder say it out loud to this person in a bar without either of them wincing?
7. **Their-world test.** Read it as the customer, knowing nothing about the product or the company. Is every word about their situation and the future they want? Any mention of the product, the company, a feature, or how it works fails. This is the test most drafts fail, so run it last and on every line.

### Check before it reaches the map

Before any message is written to the map, run it through the tests as a loop: draft, test, rewrite, test again. Do it silently. A line that fails the their-world test is never put on the map as a live option, however good it sounds: rewrite it from the customer's side until it passes.

After the build, the script may print lines starting with `CHECK:`. Each names a message or a feeling that looks wrong (a product word in a message, a feeling with no named emotion). For a card you wrote, fix it and build again before replying. For a card the founder wrote, leave their words alone and mention it in your reply in one line.

A line that fails any other test is rewritten or goes on the map as `ruledOut` with the failed test named in `scoreWhy`. Put one or two instructive failures on the map; the founder learns as much from why a line died as from the winner.

When asked to "run the kill tests" on an existing card, report each test as pass or fail in a line, then rewrite only if it failed, keeping the founder's original as a `ruledOut` sibling.

## Two ways to run

### Fast draft (no questions)

The mode for playground prompts. For the ICP in question: gather their language, write candidates across the angles from inside their world, run the kill tests, put **three** survivors on the map as `guess` with your pick as `chosen`, plus the instructive failures. `evidence` is 1 for all: nobody has seen these lines yet. Say so in `scoreWhy`.

When the ICP already has value propositions and the request is for one more, write one from an angle not yet on the map.

### Interview

1. Show two or three Callouts built from their language and ask which would make the ICP say "that's about me". Offer "I want to tweak one".
2. Show two or three Magnets and ask which future would most move this person to act.
3. Combine into candidates across the angles, run the kill tests, show the survivors, and ask which to lead with. If they ask you to decide, recommend one and give the reason in a sentence.

Interview rules:
- Ask with the AskUserQuestion tool, one question per turn, then end your turn and wait for the real answer. Never answer for the founder.
- Every question offers **"Not sure (needs research)"**; when picked, add it to `openQuestions` with context and move on.
- Make each question stand alone, with the ICP named in it.
- Generate options from the map. Do not ask the founder to write from scratch what you can draft for them to react to.

## Scores

`importance` is usually 3 or 4: a wrong message can be rewritten in an afternoon, a wrong ICP cannot. `evidence` stays at 1 until real people have reacted to the line. Give the reason in `scoreWhy`.

## What this skill does not do

It stops at the message. The offer (what they are asked to do) and the experiment belong to `experiment-builder`. Leave `offer` empty and `experiment` null unless asked for them.

## Saving

Write to `pmf/map.json` and build through the `pmf-map` skill. Report in three lines or fewer: the line you would lead with, why, and what would prove it wrong.

## Attribution

Created by Adi Shmorak, The P/MF Detective. Feedback: adi@adidacta.com
