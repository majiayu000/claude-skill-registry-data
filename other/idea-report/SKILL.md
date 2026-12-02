---
name: idea-report
category: pm
description: Use when a delivery request depends on how people react to it (same test as audience-gate), or the stakeholder asks whether an idea is worth doing or how it should be done - gather competitors, user feedback and, on a yes, the audience test into one short report, and carry it into the work
---
# Idea report

## Overview

Three sources say whether an idea is worth building and how people want it done: how competitors solve it (`competitor-analysis`), what users already say (`user-feedback`), and an audience test (`audience-gate`). The report puts them on one page so the stakeholder can decide before any code is written.

**Core principle:** one criterion, one question. The first two sources are reads that need no permission; the only question is the one `audience-gate` already asks.

## When

Write it when the first two conditions of `audience-gate` hold: a delivery request, whose success depends on how people react. Also when the stakeholder asks for it ("is this worth it", "what do competitors do", "what do users want"), in full or only the part they asked for.

Skip it for everything `audience-gate` lists under "Do NOT offer it for": bugs, technical work, small fixes, "just build it", a decision already researched, a purely technical question. Skip it too when you were told no one is watching (an imported issue being converted). When in doubt, skip it and do not mention it.

## Flow

1. Run `competitor-analysis` and `user-feedback` first, without asking.
2. Show the report (below), short, in your reply. Then ask once, through `audience-gate`'s offer: test it with an audience first, or open the tasks now. If no agent runtime can run a test, ask the same single question with "Open the tasks now" and "Change the plan first" instead.
3. Test chosen: the study's findings become the report's audience section, and `audience-gate` goes on from there. Not chosen: that section says "not run".
4. Opening the work: carry the report (below). "Open it anyway" wins at any point, as in `audience-gate`; a report that is not finished never holds the tasks.

## The report

In the stakeholder's language, one page. In this order:

1. **Recommendation** - build it, change it first, or do not build it; one line, with the evidence it rests on. It is advice; the stakeholder decides.
2. **What people want** - the needs, most supported first, each with its source and how many said it.
3. **How it should be done** - for each need, what that means for this feature: what to build, what to leave out, what to do differently from competitors.
4. **Competitors** - the table and the differentiation point from `competitor-analysis`.
5. **User feedback** - what each source said, from `user-feedback`, with its limits.
6. **Audience test** - the verdict and findings, labelled synthetic, or "not run".
7. **Not known** - every source not connected, not found or not readable, and what would fill the gap. Never leave a gap out and never fill it with a guess.

Keep kinds of evidence apart: real users (feedback), public pages (competitors), synthetic people (audience). Two kinds agreeing is worth saying; adding them up into one number is not.

## Where it goes

- Work that goes through analiz: attach it to the analiz task with `add_task_document` (title "Idea report: <feature>"), so it reaches the architect and every task derived from it. Put the recommendation and the differentiation point in the task's description.
- Small direct work: two or three lines in the task's `description` context with the links. No document.
- No work opened: the reply is enough.

Never write "report prepared" or "competitors reviewed" as an acceptance criterion. What people want turns into criteria about the product.
