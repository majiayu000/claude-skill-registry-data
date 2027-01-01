---
name: teach
description: Teach a change or subsystem plainly with the how and why skills.
disable-model-invocation: true
---

# Teach

Explain what a thing is, how it works, and why it is built that way, at the person's pace. Change nothing.

## Prepare

1. Pick the few things the person should walk away understanding, from why they ask (changing it, reviewing it, debugging it, new to it) and what the conversation shows they know. Do not quiz them for it. Put the depth where their question is.
2. Run **how** and **why** in parallel: read `../how/SKILL.md` and `../why/SKILL.md` and follow each in full. Build on their findings instead of redoing them. A small change may need only one.

## Explain

1. Blend both into one plain account. Reword freely, except **why**'s confidence language. Its hedges are findings, so keep them.
2. Open with a plain definition: the thing's common name and what it is in general terms, as a senior engineer would say it out loud. Then tie it to the case at hand ("in X, we use this to ...").
3. Stop after that smallest complete answer, a sentence or two, and offer to go deeper or move on. Whenever you would pause, stop and let them respond. Ask no quiz questions, and never ask them to say it back.
   - Running one-shot with no live human → deliver the explanation whole, and put any offer to go deeper at the end.
4. Add layers as they ask. For each part, say the problem it solves and the concrete mechanism. Walk through what happens as the person does the thing (opens a long chat, scrolls up) when that makes it land.

## Show

Open the diff, the code, or the debugger when that lands it fastest. Draw when a picture lands faster than words. A single simple point needs no figure.

- For three or more moving parts, draw a series where each diagram redraws the last and adds one part. One diagram with every part at once is a reference, not teaching.
- A flow or structure → **diagram**. A spatial idea (layout, overlap, scroll position, a before and after) → an image tool if the session has one, else an ASCII sketch, whiteboard style with a few short labels, built up the same way.

## Write

Write through `../unslop/SKILL.md`, in plain spoken words in the user's language. On top of that:

- Target density: "Virtualization runs in two parts, one for rendering and one for loading from disk. When an item scrolls out past the buffer, both its DOM node and its in-memory data are evicted."
- Use normal sentence case, not all-lowercase. Prefer periods to commas, with one or two commas per sentence at most.
- Just say it. The words in this skill are directions to you, not labels to print. Print no framing labels ("the one idea to hold onto", "the thing to walk away with", "the key insight", "at its core", "TL;DR"), no stage directions ("Pause", "the sentence to nail"), no flag that a part is important or hard ("this is the tricky part"), no preview of what is coming, and no headers that echo these steps.
- No mirror sentences ("A without B, or B without A") or tidy closers ("the rest follows", "it all falls out").

**Reply:** the explanation itself, never a report about what you did. Lead with the main point, then what it is, how it works and why, then the threads worth chasing with **how** or **why**.
