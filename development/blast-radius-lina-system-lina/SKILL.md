---
name: blast-radius
description: "Find what a change could break somewhere else before it ships, beyond the diff, and prove the one fact it's safe because of by running real code instead of writing it up. Use for 'blast radius of X', 'what could this break', or reviewing a small diff you don't trust."
disable-model-invocation: true
---
# Blast radius

Find what a change breaks outside the diff before it ships (beyond `how` = mechanics and `why` = intent; not just grepping callers). Don't hand back a plausible writeup; find the 1-2 load-bearing safety facts and prove them by running real code.

## Confidence ladder & Steps
Push each safety fact as far down as is cheap and report where it stopped: (1) asserted; (2) pointed at `file:line`/library source; (3) walked failure path to rule out; (4) ran a script/test calling the real shipped code; (5) reproduced in the running app.
1. Read the diff, added/changed/deleted symbols, PR/commits, and implicit behavioral changes.
2. Find the single load-bearing safety fact (spend time here, not on a long list of maybes).
3. Look past grep: read pinned dependency source/local patches, execution timing (microtasks, teardown, framework lifecycles), API JSON, DB columns, wire formats, cross-language readers, feature flags, and downstream callers.
4. Assess each risk honestly (likelihood, severity, `file:line`; separate confirmed risks from checked/cleared items; never invent callers/APIs).
5. Run a script/test exercising the real code and paste output; for large/wide changes, run as an `arena` across models.

## What to hand back
Include **What it does**, **The one fact it's safe because of** (rung reached + proof, or `unproven`), **Risks** (how it breaks, `file:line`, likelihood/impact, check + proof), **Cleared**, and **Before you merge** (cheapest repro/script). Run through `unslop`, cite real code, and strip private data before public sharing.
