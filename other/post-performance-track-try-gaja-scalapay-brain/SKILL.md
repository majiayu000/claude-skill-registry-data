---
name: post-performance-track
description: "Close both content loops at the recurring review: flip each post the operator confirms went live to published with the text that actually went out, capture the voice delta between the first proposal and what was posted, log the metrics into the performance register, and report what the window says about pillars, formats and hooks, naming any edit that has recurred so distil, variant voice, can turn it into a rule. Not for: writing a post or its hook (write), planning one (content-plan), finding post ideas in the niche (post-ideas), or writing the voice file, which is distil."
when_to_use: "'analizza i post', 'ho pubblicato questi post', 'ecco le metriche dei post', 'review dei contenuti', 'aggiorna le performance', 'chiudi il loop dei contenuti', 'analisi trimestrale dei post', 'review the posts', '/post-performance-track'. Fires on the recurring review, every two weeks by default, on any batch of published posts with their numbers in hand, and on the quarterly pass over a wider window. Last stop of the content chain, and the one that feeds its first."
goal: "Both loops fed in one sitting: the voice delta captured and what the audience did measured."
outcome: "the post files under 12-workspace/01-workstreams/content/02-artifacts/posts/{YYYY-MM}/ flipped to status published, one delta entry appended to 12-workspace/03-learning/content-deltas/{YYYY-MM}-deltas.md per post, the metric rows appended under 12-workspace/03-learning/content-performance/, and the window read in chat. Or a STOP record in .claude/skills/post-performance-track/memory.md"
audience: prospect
inputs:
  required: [posts, metrics]
  recommended: [published-text, review-window]
tier: shared
validation: verifiable
status: draft
mcps_used: [document-store]
feeds_into: [content-plan, write, distil]
version: 2
last_updated: 2026-11-22
model: sonnet
---

# post-performance-track

The stop that makes the content chain a loop. It closes two axes in one sitting, what the audience did and how the operator's own hand differs from the draft, because they arrive together: the post that got published is the same object as the post that got edited.

## How it works

### Stop 0, memory and the posts

- Read [[.claude/skills/post-performance-track/memory.md]] first: its learnings patch the stops below.
- **The posts**: each one the operator confirms went live, matched to its file under `12-workspace/01-workstreams/content/02-artifacts/posts/`. No post named and none confirmed: `STOP: not published`. A post the operator only scheduled is not a published one, and flipping it early corrupts the register.
- **A post that matches two files** and nothing says which: `STOP: ambiguous post`, naming both.
- **Already tracked**: the file is `status: published` and the deltas file already holds its entry: say so and `STOP: duplicate` for that post, the rest of the batch going on.
- A reactive post written outside the chain has no file behind it: it is catalogued, written as a new file at `status: published`, and stop 3 is skipped, `STOP: no draft`.

### Stop 1, catalogue each post

For every post: the date, the text as published, the metrics the operator hands over (impressions, likes, comments, shares, saves where available), and the visual.

Then classify it:

- the pillar from [[02-wiki/02-demand-generation/01-context/04-content/pillars.md]] and the subtopic from [[02-wiki/02-demand-generation/01-context/04-content/subtopics.md]];
- the format, as the code and the name the page heads it with on [[02-wiki/02-demand-generation/01-context/04-content/formats-non-narrative.md]] or [[02-wiki/02-demand-generation/01-context/04-content/formats-storytelling.md]], read from the page every run and never from memory;
- the hook's first line verbatim, and its category and pattern from `Hook categories` of [[02-wiki/02-demand-generation/01-context/04-content/hooks.md]].

Engagement rate is `(likes + comments) / impressions * 100`, computed and never estimated. Where the pillar register is still empty, the pillar is `[UNAVAILABLE]` and everything else is classified.

### Stop 2, flip the post to published

The post file already exists and nothing moves: [[.claude/rules/knowledge-format.md]] section 3 gives a post one home and three statuses. Two edits in one write: `status` becomes `published`, and the body becomes the text that actually went out, which is the source of truth. The draft survives as the delta.

The post file stays pure copy: no metrics, no reasoning, no delta in it. Metrics live in the performance register, reasoning and delta in the deltas file.

### Stop 3, capture the voice delta

The baseline is the FIRST complete proposal, never the last draft, and the delta spans two phases:

1. **Writing phase**, first proposal to the scheduled version, already in the post file's `## Back-and-forth`.
2. **Publish phase**, the scheduled version against what got posted, diffed now.

Append one entry to `12-workspace/03-learning/content-deltas/{YYYY-MM}-deltas.md`:

- **Origin**, whose idea and why now, from the post's `## Reasoning`.
- **Delta**, the edits across both phases, with the category of each.
- **Before and after**, the snippet pairs for anything material, each tagged with its phase.
- **Rule candidate**, the generalisable lesson, when one is visible.

`Shipped as drafted` is written only when neither phase moved anything material, and it is a real entry.

### Stop 4, name what recurs, write nothing else

When the same kind of edit has appeared in two or three recent entries, name it in the report and hand it to [[.claude/skills/distil/SKILL.md]], variant `voice`, which owns the write into `12-workspace/01-workstreams/content/01-knowledge/voice.md`. This stop never writes the voice file: two writers of one file is how a voice starts disagreeing with itself.

A pattern that reads as a banned formula for everyone rather than a habit of this operator is proposed for [[.claude/rules/banned-formulas.md]] through `08-inbox/policy/`, because that file is constitutional and no skill edits it.

### Stop 5, the metrics

Append to `12-workspace/03-learning/content-performance/{YYYY-MM}-performance.md`, one row per post: date, topic, pillar, subtopic, format, visual, the hook's first line, impressions, likes, comments, shares, engagement rate. Update the summary only when the new rows move an average: a summary rewritten every fortnight on noise is a summary nobody trusts.

No metrics handed over: `STOP: no metrics` for the register, and stops 2 and 3 still run. The voice axis does not depend on the performance one.

### Stop 6, read the window

A short analysis that answers questions rather than listing numbers. The intended mix is the editorial calendar, the `Editorial calendar` row of [[02-wiki/02-demand-generation/02-docs/links.md]], the company's copy of the sheet read through the Document store of [[.claude/tools/connections.md]]; not readable from this run, the mix is `Weekly schedule` of [[02-wiki/02-demand-generation/01-context/04-content/funnel.md]], and the report says which one it used.

- Which pillar and which format are over and under represented against the intended mix.
- Which hook categories earned engagement, and which earned reach. They are different outcomes: a post can travel far and convert nobody.
- Which angles recurred, and whether repetition helped or flattened.
- What the next window should do differently, in one sentence.

The quarterly pass is the same work over a wider window, crossing pillars against formats against hook categories against the person addressed.

### Stop 7, feed the front of the chain

| It writes, or hands over | Who reads it |
|---|---|
| the performance register | `content-plan`, at its stop 0 |
| the deltas | `write`, at its stop 0, and `distil`, variant `voice` |
| a topic the comments surfaced, handed to `update`, variant `seed` | `content-plan` |
| a hook that landed on a pattern `Hook categories` does not hold, named in the report as a template row in that table's shape | the operator, who decides whether the hooks page takes it |

## Output

- The post files, `status: published` with the text as published, under `12-workspace/01-workstreams/content/02-artifacts/posts/{YYYY-MM}/`.
- The voice delta, `12-workspace/03-learning/content-deltas/{YYYY-MM}-deltas.md`.
- The metrics, `12-workspace/03-learning/content-performance/{YYYY-MM}-performance.md`.
- The window, read in chat.

**STOP record**, in chat and as a dated row `YYYY-MM-DD | post | reason` under `## STOP records` of [[.claude/skills/post-performance-track/memory.md]]:

- `not published`: no post confirmed live; nothing flipped.
- `ambiguous post`: two files match one post; both named.
- `duplicate`: the post is already published and its delta already captured.
- `no metrics`: no numbers for the register; the flip and the delta still ran.
- `no draft`: a reactive post with no file behind it; catalogued, no delta.

## References

- The pillars and the subtopics: [[02-wiki/02-demand-generation/01-context/04-content/pillars.md]], [[02-wiki/02-demand-generation/01-context/04-content/subtopics.md]]
- The formats and their codes: [[02-wiki/02-demand-generation/01-context/04-content/formats-non-narrative.md]], [[02-wiki/02-demand-generation/01-context/04-content/formats-storytelling.md]]
- The hook categories and their patterns: [[02-wiki/02-demand-generation/01-context/04-content/hooks.md]]
- The intended mix: [[02-wiki/02-demand-generation/02-docs/links.md]], the calendar row, and [[02-wiki/02-demand-generation/01-context/04-content/funnel.md]]
- The Document store role: [[.claude/tools/connections.md]]
- The voice rule writer: [[.claude/skills/distil/SKILL.md]]
- The seed writer: [[.claude/skills/update/SKILL.md]]
- The banned patterns, changed only through the inbox: [[.claude/rules/banned-formulas.md]]
- The post frontmatter and its three statuses: [[.claude/rules/knowledge-format.md]]
- Memory, learnings and STOP records: [[.claude/skills/post-performance-track/memory.md]]
