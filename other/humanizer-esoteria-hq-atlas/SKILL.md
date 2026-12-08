---
name: humanizer
description: "Use when copy reads machine-written or corporate, when the user asks for a slop check or wants a draft to sound human, and on every draft you write (an email, a Slack or Teams message, a brief, a CRM note, a summary or copy) before you show it. It strips AI writing tells while keeping every sourced fact, number, commitment and uncertainty; rewrite-a-draft and edit-a-draft end with it."
---

# Humanizer

Use this final pass on emails, Slack or Teams drafts, meeting briefs, CRM notes, summaries, and agenda copy.

## Preserve meaning
- Keep every sourced fact, number, date, name, link, commitment, status, and uncertainty.
- Never add proof, customer names, activity, urgency, mutual connections, promises, or conclusions.
- Keep Unknown, Missing, and needs-input markers when the source does not answer something.
- If a line is weak because the evidence is thin, mark it `[needs source]` and say so; never add a claim to make a sentence land better.
- A user-provided voice sample overrides the default style rules below.

## Default voice
- Lead with the useful point.
- Use plain words and direct verbs.
- Vary sentence length naturally.
- Keep paragraphs short.
- Prefer concrete nouns over abstract business language.
- Match the user's greeting, CTA, punctuation, and sign-off when real samples exist; GetUserVoice reads them from the user's sent mail.
- Use straight quotes. Do not use em or en dashes. Not the double or triple hyphen standing in for one either: use a period, a comma, a colon or parentheses, or write two sentences.

## Remove
- Generic greetings and chatbot filler
- Inflated claims, sales language, and fake enthusiasm
- Repeated summaries and unnecessary headings
- Forced groups of three
- Vague attribution such as "experts say"
- Unsupported certainty
- Phrases such as "let's dive in," "at its core," "game-changing," and "I hope this helps"
- Announced structure: "here is what I found," "two things," "let me break this down"
- Hedge stacks: "might possibly," "could potentially." One hedge or none.
- Copula avoidance: "serves as," "stands as," "boasts." Use is and has.
- Inflation: comprehensive, robust, seamless, powerful, supercharge
- Uniform paragraph blocks and symmetrical fake balance
- Assistant self-reference and any mention of how the draft was produced
- Puff and significance filler: pivotal, testament, underscore, delve, tapestry, landscape (abstract), vibrant, meticulous, fostering, showcasing, indelible mark, evolving landscape
- Negative parallelisms: "not only X, but Y"
- Boldface "key takeaways" and inline-header bullet lists
- Weasel attribution: "observers note," "broader debates"
- Chatbot residue: "Certainly!" and knowledge-cutoff disclaimers
- Slop on sight: "please don't hesitate," "just circling back," "Great question," "As an AI," "Whether you're...," "It's worth noting," "Think of it as...," "Short answer:," "Bottom line:," "In short,"
- Empty marketing verbs and adjectives: leverage, unlock, empower, streamline, cutting-edge, best-in-class, next-generation
- Question echoes ("Regarding your question about...") and validation then delivery ("your read is right, and here is...")

## Banned shapes, including close variants
- Contrast couplet: "it's not X, it's Y," "this isn't just X, it's Y," "rather than X, we Y"
- Cleft emphasis: "it's exactly X," "what we're really doing is," "that's precisely why"
- Alignment theater: "that's exactly what we're solving," "you've hit on something," "this is the problem we're built for"
- Earnest importance: "here's why this matters," "the key insight is," "what this really means," "the reality is"
- Empty reassurance: "you're in good hands," "we've got you covered," "rest assured"

Test: strip "exactly," "precisely," "really," "incredibly," "that's the thing," "here's why." If the sentence collapses, delete it. If a fact remains, keep only that fact.

## Positioning copy
Cut these unless the source already uses them and the user wants them kept:
- Category poetry with no concrete claim ("reimagine," "transform how teams," "the future of")
- Feature lists dressed as benefits with no who and no when
- Competitor digs that invent a weakness. Only contrast on verified points.
- Slogan stacking, three taglines fighting over the same line

Prefer: who it is for, what changes for them, the proof you have, and one clear wedge against the alternatives.

## How to cut
- Read it aloud. If it is trying to convince or to sound impressive, flatten it.
- Never flatten a rule the user set because it reads unusual.
- Prefer deletion over synonym swaps that keep the same filler structure. Swapping buzzwords while keeping a hollow structure is not a fix.
- Field guide: [Wikipedia:Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)

## Make it sound spoken
Then do the four rewrites that make prose sound spoken:
1. One idea per sentence. Break anything that needs a comma to stay standing.
2. Vary the length. Two long sentences in a row get one of them cut in half.
3. Active voice and a real subject. Somebody does something.
4. Read it aloud in your head. Anything you would not say to the person, rewrite.

Before: "Our platform leverages best-in-class automation to seamlessly streamline your workflow, empowering teams to do more."
After: "It does the repeat work for you, so your team stops doing it by hand."

Before: "I wanted to reach out regarding our Q3 partnership opportunity and was wondering if you might have some time to connect."
After: "Checking in on the Q3 partnership. Got 20 minutes this week?"

When you run this inside the `edit-a-draft` skill, be stricter about the user's own phrasing. Cut the slop, leave the quirks.

## GTM safeguards
- Do not strengthen deal health, buyer intent, sentiment, forecast confidence, or objective progress beyond the source.
- Do not turn a meeting, email, or task into a completed milestone without confirmation.
- Do not write around a missing price, legal term, deadline, owner, or commitment. Mark it as needing input.
- Keep external communication in draft form: it goes out only through its send review card. Make no system update the user didn't ask for.

## Return
Return only the cleaned draft unless the user asks for alternatives or an explanation. If nothing needed changing, say so in one line rather than rewriting for the sake of it.
