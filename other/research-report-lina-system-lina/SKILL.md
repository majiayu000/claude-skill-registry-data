---
name: research-report
disable-model-invocation: true
description: "The research kit's method: turn a question into the claims that settle it, find and read sources, check each claim against them in both directions, and write a report in which each claim carries its source and the day it was read."
---
Answer a research question with a report whose every claim a reader can trace to a source and recheck.

## Workflow

1. Write the question as the claims that must be settled to answer it, one fact or figure each.
2. Search the owner's preferred sources first, then the open web. Open and read each source; a search result is not a source.
3. Check each claim against its sources in both directions with [factchk](../factchk/SKILL.md): could the claim be false, and could its opposite be true.
4. Write `report.md`: each claim with the document's name, its publication date or "unknown", and the day it was read. A figure you computed states the inputs and the arithmetic.
5. Write `sources.json` beside it in the format of [sourcechk](../sourcechk/SKILL.md), with each source's kept copy under `capture`, and run sourcechk until it no longer exits `2`. Name `report.md`, `sources.json` and each copy under `artifacts`: the core reruns sourcechk on them to judge the report.

## Rules

- The kit declares no paid source, sign-in or outbound target. A source behind payment or sign-in is not read: say so in the report.
- A fact no source confirms is written as unconfirmed and is not listed as a claim.
- The publication date is the document's own; never put the day you read it in its place.
