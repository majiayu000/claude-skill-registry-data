---
name: present-well
description: Runs explain-well and then turns the checked text into slides - the text is written, checked and read, slides are made from it, their figures are drawn, and it ends as one HTML presentation with pictures of the key slides. Called by the user only.
argument-hint: "[what to present, or the file to make slides from]"
disable-model-invocation: true
---

# present-well

One command for something to be presented as slides. What was asked for: $ARGUMENTS

**This is `explain-well` with slides made from its text.** Read `${CLAUDE_SKILL_DIR}/../explain-well/SKILL.md` to the end and follow it: its order, where to start, what to do after a read, what to skip. Only what differs is here.

## What to present

**The subject is the thing the user points at, and nothing wider.** "This", "that" or "your last message" means that one message or file, not the whole session around it. When the words fit two subjects, ask once before writing.

A file that is already a finished, checked text is not written again: start at step 5 here.

## The order

Steps 1 to 4 are those of `explain-well`: the text is written, cleaned and read by the two readers. **The text is checked before any slide exists,** because a slide adds no fact of its own. In step 2 mark no `Figure:` line in the text for the sake of the slides: the slides get their own.

| Step | Skill | Done when |
|---|---|---|
| 5 | `slide-writing` makes `slides.md` beside the text | the last line of `slide_check.py slides.md TEXT` starts with `OK` |
| 6 | `draw-figures`, when a slide has a `Figure:` line | the last line of `figures.py check slides.md` starts with `OK`, and each picture was looked at |
| 7 | `render-presentation`, with `--png key` | the last line of `presentation_check.py` starts with `OK`, and `present.py` said that all the cards were made |

**A fix in steps 5 to 7 is made in the slides, never in the text.** When a slide needs a word or a number the text lacks, the text is missing it: that is a change of the text, so it goes back to step 4 for one more read by `check-sources`, within its two reads.

**A short text still gets its slides.** Under about 300 words write it with `skimmable-writing` alone, as `explain-well` says, then run steps 5 to 7. It may be three slides.

## Showing it

1. Open the presentation for the user: in the browser on their machine, and sent as a file when they follow from another device. Send the pictures of the key slides with it.
2. Report after it, in place of the text: the presentation's whole path first, then what the report of `explain-well` holds. Add the number of slides, which ones are marked as key and why those, the number of figures, and where the pictures are.
3. When the pictures were not made, say so in plain words.
