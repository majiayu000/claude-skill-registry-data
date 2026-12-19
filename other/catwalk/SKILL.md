---
name: catwalk
description: "Show how code runs as a Blueprint-style node graph: step through the wires, zoom in to read the real source."
disable-model-invocation: true
license: MIT
metadata:
  reviewed: "2026-12-17"
  sources: "original"
---

# catwalk

Turn one flow into an interactive node graph in a single HTML file. You read the code and write the graph; `scripts/render.py` rejects nodes whose source isn't there and calls the caller never makes, then draws it. Works for any language.

## 1. Pick the flow

One entry point, one outcome: "what happens when a job is submitted", not "the backend". If the user named a file or module, take its busiest entry point and say which one you chose.

Done when: you can name the entry point as `path:line` and the outcomes it can reach.

## 2. Read it

Follow execution from the entry point through every branch, early return, exception handler, loop, queue hop and external call. For indirect hops (signals, task names, routes, injection), find the registration.

Collapse logging, formatting and plain getters into the node that uses them. Aim for 10 to 30 nodes; the limit is 60. Past that, keep the top level here and offer the biggest call as its own graph.

Done when: every branch you read ends in a node, a return or an error.

## 3. Write the graph

Write `graph.json` in a temporary folder, following [the graph format](references/graph-format.md).

- Title nodes by what they do in the domain ("Reserve stock"), with the function name in `match`.
- One group per function, with `src` covering the whole function. Zooming in shows it beside its steps, with lines you left out dimmed.
- Data pins only for values that explain the flow. Skip `self`, loggers and config.

Done when: `python3 <this skill>/scripts/render.py graph.json --root <repo> --check` prints `valid:`. Fix errors by re-reading the source, not by loosening `match`. Resolve each warning against the code.

## 4. Show it

Run it again with `--out <path>.html` in place of `--check`. Open the page with the host's HTML preview if it has one, otherwise `open` (macOS), `xdg-open` (Linux) or `start` (Windows). Look at the rendered page yourself when you can.

The page embeds the source lines it shows. Keep it out of the repo unless asked, and say so before anyone shares it.

Done when: the user has the page and its path, plus a short reply: the main path in one or two sentences, anything the graph exposed (a silent dead end, a swallowed exception, a repeated query) with `path:line`, and what you collapsed or left out.

## Neighbours

A worded explanation belongs to `teach`, checking invariants to `statechart`, and deciding what to change to `architecture`.
