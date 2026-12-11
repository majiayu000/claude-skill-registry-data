---
name: content-plan
description: "Plan the next post and specify it completely: the seed or the idea mapped to a pillar and a subtopic, to the person it is for and the pain it addresses, to a funnel stage read from the funnel page and to a format read from the two format pages, with the angle and the hook direction named. Opens the seeds and the performance register first, so the plan answers what is underrepresented and what has worked rather than what comes to mind. Not for: finding post ideas in the niche (post-ideas), writing the hook or the post (write), logging what a published post did (post-performance-track), or deciding the pillars themselves, which is a wiki decision and not a planning one."
when_to_use: "'pianifica i post', 'cosa scrivo questa settimana', 'pianifica la prossima settimana', 'ho un'idea per un post', 'mi serve un argomento', 'quale pillar sto trascurando', 'trasforma questo seed in un piano', 'plan the next post', '/content-plan'. Fires on a blank slate, on a half-formed idea, on a seed captured from a conversation, and on an audit of which pillar or person is underrepresented. First stop of the content chain."
goal: "One idea in, one fully specified post brief out, ready to be written."
outcome: "the plan presented in chat; after the operator's ok, a new post file at 12-workspace/01-workstreams/content/02-artifacts/posts/{YYYY-MM}/{YYYY-MM-DD}-{slug}.md at status draft, carrying the post frontmatter and the plan block. Or a STOP record in .claude/skills/content-plan/memory.md"
audience: prospect
inputs:
  required: []
  recommended: [topic, seed, persona, funnel-stage, target-date]
tier: shared
validation: outcome-anchored
status: draft
mcps_used: [document-store]
feeds_into: [write]
version: 2
last_updated: 2026-11-22
model: sonnet
---

# content-plan

What to write, for whom, why now, and in what shape. A plan that does not name the person and the pain is a topic, and a topic is not writable.

## How it works

### Stop 0, memory and the material already there

- Read [[.claude/skills/content-plan/memory.md]] first: its learnings patch the stops below.
- **The seeds**, `12-workspace/05-inbox/{YYYY-MM}-seeds.md`, the recent months. They come first, because a seed carries something somebody actually said and a blank-slate idea carries what the operator happens to think today.
- **The performance register**, `12-workspace/03-learning/content-performance/`: which pillar and which format are underrepresented, which angles landed, which did not.
- **The posts already planned**, the files under `12-workspace/01-workstreams/content/02-artifacts/posts/` of the last weeks. The same angle planned or published inside that window: show the file and `STOP: already covered`.
- **The week**, when the request is about a week: the editorial calendar, the `Editorial calendar` row of [[02-wiki/02-demand-generation/02-docs/links.md]], the company's copy of the sheet, read through the Document store of [[.claude/tools/connections.md]]. Not readable from this run: say so in one line and plan on `Weekly schedule` of the funnel page.

### Stop 1, the frame

[[01-foundations/04-narrative/positioning.md]] for the positioning statement and the two anchors, what the company is and on which dimension it competes; [[01-foundations/04-narrative/messaging.md]] for what the company says canonically. They frame the plan and never dictate it: a post that repeats the canonical messaging reads as a brochure, and one that contradicts it says something the company says nowhere else.

### Stop 2, the person and the pain

- The seat, from [[01-foundations/02-audience/03-archetypes/buying-committee.md]]; the human, from the persona profiles under `02-wiki/01-product-marketing/01-context/02-personas/`, [[02-wiki/01-product-marketing/01-context/02-personas/README.md]].
- The pain, from `Who feels it` and `The problem families` of [[01-foundations/01-identity/problem.md]], and the buyer's words for it under `The problem in their words` of [[02-wiki/01-product-marketing/01-context/01-messaging/voice-of-customer.md]].

The selection test: name the pain in one sentence. If the sentence fits three different people, the topic is a category. No person or no pain can be named: `STOP: no pain`, and the idea goes back to being a seed, handed to `update`, variant `seed`, rather than lost.

### Stop 3, the pillar and the subtopic

[[02-wiki/02-demand-generation/01-context/04-content/pillars.md]] for the pillar, [[02-wiki/02-demand-generation/01-context/04-content/subtopics.md]] for the subtopic under it. Every post belongs to one of each.

Both pages ship as skeletons and the team fills them. A pillar or a subtopic with no name yet is declared `[UNAVAILABLE]` and everything else is specified: a plan carrying an invented pillar name is worse than a plan declaring the gap, because the posts after it inherit the name.

### Stop 4, the funnel stage, then the format

- **The stage**, from `Funnel stages` of [[02-wiki/02-demand-generation/01-context/04-content/funnel.md]]: what the post does at that stage, the pillars it serves and where it sends the reader. With a target date, the day's row of `Weekly schedule` on the same page names the stage and the pillar.
- **The format**: the family first, by the rule of thumb each format page opens with, an insight that stands on its own goes to [[02-wiki/02-demand-generation/01-context/04-content/formats-non-narrative.md]], one that needs a journey to land to [[02-wiki/02-demand-generation/01-context/04-content/formats-storytelling.md]]. Then the format whose `Goal` matches what the post has to do and whose `Funnel` row fits the stage. Write it as the code and the name the page heads it with, read from the page every run and never from memory: the set changes when the page does.

### Stop 5, the angle and the hook direction

The angle is the specific perspective, not the topic restated. The hook direction names the intent of the post, one row of `Selection by intent` on [[02-wiki/02-demand-generation/01-context/04-content/hooks.md]], and what the hook has to accomplish; `write`, variant `hook`, decides how.

### Stop 6, validate the combination

If the combination feels forced, reframe the topic or change the person: a forced fit reads as written to fill a slot. A combination that does not hold after one reframe: `STOP: forced`, naming the pairing that failed.

- The pain is specific enough that one person recognises it and two do not.
- The format matches what the post has to do, not what is convenient to write.
- Only this company could have written it.
- Where a seed exists, its angle is in the plan. A seed reduced to a topic has lost what made it worth capturing.

### Stop 7, present, then open the file

Present the plan in chat and wait for the operator's ok on it: an ok given before the plan was shown approves nothing. On the ok, open the post file at `status: draft`. No ok: `STOP: not approved`, nothing written.

## Output

`12-workspace/01-workstreams/content/02-artifacts/posts/{YYYY-MM}/{YYYY-MM-DD}-{slug}.md`, opened at `status: draft` with the four keys the `post` family of [[.claude/rules/knowledge-format.md]] section 3 requires, `date`, `pillar`, `subtopic`, `format`, and the plan block:

    ## Plan
    person      the seat and the persona
    pain        one sentence, the buyer's words where the page has them
    stage       the stage as the funnel page names it, and where it sends the reader
    angle       the specific perspective
    hook        the intent row and what the hook has to accomplish
    seed        the seed row it came from, or none
    opened      the pages read, and the ones found empty

One home for the whole life of a post, from `draft` to `scheduled` to `published`. There is no queue file: the queue is a grep for `status: scheduled`.

**STOP record**, in chat and as a dated row `YYYY-MM-DD | topic | reason` under `## STOP records` of [[.claude/skills/content-plan/memory.md]]:

- `no pain`: the topic cannot name one person and one pain; the idea is handed back as a seed.
- `forced`: the combination does not hold; the failed pairing named.
- `already covered`: the same angle is planned or published inside the window; the file named.
- `not approved`: the operator did not ok the plan; nothing written.

An empty pillar register is never a STOP: the gap is declared inline and the plan proceeds.

## References

- The seed, when the idea goes back to being one: [[.claude/skills/update/SKILL.md]]
- The editorial calendar, the company's copy of the sheet: [[02-wiki/02-demand-generation/02-docs/links.md]]
- The Document store role: [[.claude/tools/connections.md]]
- How the company positions itself and what it says, read as a frame: [[01-foundations/04-narrative/positioning.md]], [[01-foundations/04-narrative/messaging.md]]
- Who the reader is: [[01-foundations/02-audience/03-archetypes/buying-committee.md]], [[02-wiki/01-product-marketing/01-context/02-personas/README.md]]
- The pains and the buyer's words: [[01-foundations/01-identity/problem.md]], [[02-wiki/01-product-marketing/01-context/01-messaging/voice-of-customer.md]]
- The pillars and the subtopics: [[02-wiki/02-demand-generation/01-context/04-content/pillars.md]], [[02-wiki/02-demand-generation/01-context/04-content/subtopics.md]]
- The stages and the week: [[02-wiki/02-demand-generation/01-context/04-content/funnel.md]]
- The formats: [[02-wiki/02-demand-generation/01-context/04-content/formats-non-narrative.md]], [[02-wiki/02-demand-generation/01-context/04-content/formats-storytelling.md]]
- Selection by intent: [[02-wiki/02-demand-generation/01-context/04-content/hooks.md]]
- The post frontmatter: [[.claude/rules/knowledge-format.md]]
- Memory, learnings and STOP records: [[.claude/skills/content-plan/memory.md]]
