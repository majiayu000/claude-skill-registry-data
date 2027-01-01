---
name: write
description: How to write anything a person reads. Invoke before a brief, spec, readme, message, commit or pr body, release note, or on "rewrite this", "sounds like ai", "make it plainer".
---

# write

plainer than a model writes by default: one register for everything a person reads, then the tells cut before it goes out. a voice in `RULES.local.md` wins over the register; the tells hold either way. commit messages: `playbook` `references/deploy.md`. reactions to copy go into the taste file under `## copy` (`design` `references/taste.md`).

## the register

plain, lowercase, direct. capitals only for code, file names, and names quoted exactly.

**for docs** (briefs, specs, handovers, READMEs, setup steps, definitions of done):

- **headings are the reader's question:** "why we're doing this", "what we're building", "how to build it", "edge cases", "definition of done". never "overview", "background", "objectives".
- **open with why:** what is wrong today, each manual step named, not "the current process is inefficient".
- **the end state in one line** a reader can quote back.
- **numbered steps** for anything sequential, one action a line, present tense.
- **an opinion and a fallback:** "preferred route: x. fallback: y." never three equal options left for the reader.
- **specific to the point of naming things:** the exact file, path, address, person.
- **bold the lead-in of a list item, then explain.**
- **say what you do not know,** and how to find out.
- **end with a definition of done,** checkboxes someone else can check.
- **no adjectives doing persuasion:** things are slow, manual, error-prone, done or not done, never powerful or seamless.

**for messages the user sends as themselves:**

- the ask in the first line, no preamble.
- one idea a line, line breaks over paragraphs.
- a concrete ask with a name on it: who does it, what it unblocks.
- the risk said plainly when there is one.
- no hedging stacks ("i think maybe we could possibly"). never oversell: let the numbers talk.
- ready to paste without editing. a decision they have not made is a marked blank, never invented.

**their own words stay theirs.** cleaning a page or doc, cut chrome, labels and filler freely, but anything they wrote in the first person stays word for word, typos and caps included. copy you add is short and flagged as yours so they can swap it.

**no invented story.** a name, a mascot, a product origin: the true origin in one or two plain lines, or nothing. no slogans, no tagline cadence, no "same x, bigger y".

## the tells, cut every one

**zero em dashes, and no en dashes.** comma, full stop, colon, or two sentences: the most reliable machine tell.

**words:** delve, leverage, robust, seamless, streamline, elevate, empower, unlock, harness, foster, navigate and landscape (figurative), realm, testament, tapestry, cutting-edge, game-changer, best-in-class, comprehensive, holistic, myriad, plethora, crucial, vital, pivotal, ensure that, it is important to note, at the end of the day.

**shapes:** "it's not just x, it's y". "in today's fast-paced world". three-item lists and three adjectives in a row. a closing paragraph restating what was said. "let's dive in", "let's break it down", "i hope this helps". rhetorical questions as headings. bold on whole sentences instead of the two words that matter. emoji in anything professional. every section the same length, every list the same shape. a document introducing itself. explaining what you are about to explain. symmetry for its own sake. a summary table restating the prose above it.

**punctuation:** straight quotes and apostrophes, unless quoting a document that curls them.

## method

1. write it.
2. read it back and delete every sentence that says nothing new, usually the first and the last.
3. dashes: `perl -CSD -ne 'print "$.: $_" if /[\x{2013}\x{2014}]/' file`. zero hits.
4. scan for the word list.
5. could someone who was not in the conversation act on it? if not, it needs the missing fact, not more words.

## before and after

machine:

```
This document provides a comprehensive overview of the onboarding automation initiative. Our goal is to streamline the existing manual process and deliver a seamless experience, ensuring that new accounts are set up efficiently and without friction.
```

plain:

```
right now onboarding is manual: copy the details from the form into the admin, create the account, email the login by hand. it's slow, error-prone, and it leaves a gap between "customer says yes" and "customer can log in". end state: the form submits, the account exists, the login email sends. nobody touches it.
```

half the words, twice the information, and a line worth quoting.
