---
name: slide-writing
description: Use when a finished text is to become slides - asked for slides, a deck, a presentation, a talk, or a few cards to post in a chat - or when a file of slides is to be checked or made easier to take in.
---

# slide-writing

A slide is seen for a few seconds, often alone: on a screen while someone talks, or as one picture in a chat. So a slide carries one claim, and it can be read with nobody speaking over it.

**The text owns every fact.** Slides are made from a text that is finished and checked. A slide says less than the text and never more: each word and number on it stands in the text.

## A slide has four parts

| Part | What it is |
|---|---|
| Place | its place in the series. The presentation shows it as a line of progress |
| Title | the claim of the slide, as a sentence |
| Body | one figure, or a few lines, a short list or a small table |
| Takeaway | one line that works for a reader who sees only this slide |

**The title states the claim; it does not name a topic.** "The guard made every check pass", not "Results". A reader who reads only the titles, in order, gets the story.

**The takeaway is what stays** when the slide is posted alone. It says what follows from the slide, and it does not repeat the title word for word.

## Which slides to make

1. **Find the claims the text's point rests on.** Its opening and its headings name most of them. A text of ten sections is often six slides.
2. **One claim a slide.** Two claims are two slides. A claim that needs a paragraph to be said stays in the text.
3. **Put them in the order of the argument:** the main point first, then what shows it, then what it does not show, then the next step.
4. **Leave out what only supports.** How the work went, a definition, a list of terms and a source's path stay in the text. A limit of the result is a claim and gets its slide.

## Each slide continues the one before

A row of true claims is not yet a story. A reader who meets slide after slide with nobody speaking has only the slides to say why one follows the other.

**Write all the titles first, and read them as one text.** Each title after the first takes up one thing the slide before it showed, by its name, and says one new thing about it. Then write the bodies.

- **Ask what the slide before leaves open, and put next the slide that answers it.** "The guard made every check pass" leaves open how. "The guard now runs first" answers that. "One run on one machine showed it" does not, so it comes later.
- **The tie is found in the text, never made.** Where the text does not connect two claims, no title connects them: not with "so" or "because", and not with a word borrowed from the slide before. Change the order, or let the slide start anew.
- **Name the thing again.** "It", "This" or "Also" at the start of a title points at a slide the reader may not see: a slide is often seen alone.
- **A slide that opens a new part names what it belongs to.** "One run on one machine does not show a second machine", not "What this does not show".
- **Two slides that could change places with nobody noticing are not yet in a story.** Move one, until the order shows.

## What goes on a slide

- **Few words:** a body of 40 words at most, a title of 14, a takeaway of 20. What needs more stays in the text.
- **The form follows the content,** as in a text: steps are a numbered list, the same facts over a few cases are a small table, an argument is one or two sentences.
- **A figure where the structure is the point.** `draw-figures` says which claims get one. A slide has at most one, and its other lines are then few.
- **Numbers agree across the slides.** A count, a date or a total is the same on every slide that gives it, and a sum adds up.
- **A verdict is shown by a word or a shape, never by colour alone.** Write "passed" or "failed".

## The file

The slides are one Markdown file, `slides.md` beside the text:

```
# The title of the presentation

## The guard made every check pass

- Before the guard 3 of 8 checks passed
- After it all 8 pass

Takeaway: A bad header no longer registers.
Key: yes
Notes: One run on one machine showed it.

## The next slide's claim
```

| Line | What it does |
|---|---|
| `# ` | the title of the presentation. Lines under it, above the first slide, stand on the title slide |
| `## ` | starts a slide; the heading is its title |
| `Figure: ` | marks the slide's figure with the sentence it shows, as `draw-figures` says. The title is its caption |
| `Takeaway: ` | the slide's takeaway. Every slide has one |
| `Key: yes` | marks a key slide |
| `Notes: ` | a line for the speaker. It is not on the slide |

## The key slides

**Mark the few slides that tell the story alone,** about four: often the main point, the result it rests on, its limit and the next step. They are the ones saved as pictures for a chat, where more than a few is too much for a thread.

**A chat shows the key slides and no other, so pick them as one path through the slides.** Start at the main point. As the next key slide take the one that answers what the last key slide leaves open. A limit or a next step, when it is among them, comes last.

Then read the titles of the key slides alone, in order.

When a key slide relies on a thing that only a slide you left out showed, the reader of the chat never met that thing. Mark the slide that introduces it as key, or name the thing in the title. The name of the subject is no tie: nearly every slide holds it.

The user may change the pick before any picture is made. Say in your report which slides you marked.

## Check

`python3 ${CLAUDE_SKILL_DIR}/scripts/slide_check.py slides.md TEXT` until its last line starts with `OK`. `TEXT` is the text the slides were made from.

It lists a slide with no takeaway, with two figures or with too many words, and **a word or a number on a slide that the text does not hold.** Small words that carry no fact, such as "the", "is" and "they", are not looked up; "not", "no" and "all" are. For a word it lists, say it in the text's words. If the slide needs it, the text is missing it: add it there first, where it is checked with the rest.

A line that starts `WARN` is one of five things. Fix it, or say why it stays.

| `WARN` | What it found |
|---|---|
| `label-title` | a title that names a topic |
| `long-list` | a list of more than five items |
| `many-key-slides` | more than five key slides |
| `key-no-link` | a key slide whose title takes up no word that the key slide before it showed |
| `pointer-title` | a title that opens with a pointing word, such as "It" or "Also" |

For `key-no-link` a word counts in its longer forms too (`interrupt`, `interrupted`). Small words such as "not" and the speaker's notes tie nothing. From five slides up, neither does a word that over six slides in ten hold: the subject of them all.

**Do not bend a title to clear `key-no-link`.** Mark another slide as key, or leave the line and say why in your report.

Without `TEXT` the check cannot compare, and its last line says `with no text to compare`. Say so in your report.

The numbers 40, 14, 20, five and six in ten are house style, chosen so that a script can count them. No study tests them.

## What a clean check does not show

A last line that starts with `OK` shows the form and where the words came from. **It does not show that the slides carry the text's point,** or that the order argues it. Read the titles alone, in order: they should tell the story.

A shared word is the least a tie needs. Two titles can share one and tell no story, and a key slide can continue the one before it with no word in common. Whether one slide continues another, only a reader can tell.

## With the other skills

**This skill owns the slides: which claims get one, and what each says.** The text comes first: `skimmable-writing` writes it, and `check-sources` and `cold-read` read it before any slide is made. `draw-figures` draws a slide's figure, and `render-presentation` makes the presentation and the pictures of the key slides. Each works without the others.
