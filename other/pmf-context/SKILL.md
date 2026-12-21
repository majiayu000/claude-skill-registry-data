---
name: pmf-context
description: >
  Entry point for PMF Detective and the product's market context. Use when the user mentions
  "PMF", "product market fit", "PMF context", "PMF Detective", or asks who their customer is or
  how to position the product without naming a specific step. Also use before building anything
  customer-facing (copy, a landing page, a feature) when a pmf/ folder exists, to read what is known.
allowed-tools: Read, Glob
---

# PMF Context

PMF Detective keeps a founder's market assumptions on one map and helps them test the riskiest first. This skill decides where to send a request, and tells Claude how to use the map as context for other work.

This directory edition stores the map in `pmf/map.json` and summarizes it in Markdown. The full GitHub install at https://github.com/adidacta/pmf-detective adds the interactive HTML playground.

## Where things stand

Look for `pmf/map.json`.

**No map.** The founder is starting. Offer `/plan-pmf` in one line, or simply begin the `plan-pmf` flow if they have already described an idea.

**A map exists.** Read it and say where it stands in three lines or fewer:
- how many ICPs are live and which is chosen
- the furthest stage any branch has reached (message, offer, experiment, result)
- the riskiest live assumption (highest importance × (6 − evidence))

Then offer the next step for the furthest branch, not a menu.

## Routing

| The founder wants to | Skill |
|---|---|
| Start, or continue the guided flow | `plan-pmf` |
| See, restore or share the map; pasted "Update my PMF map" | `pmf-map` |
| Add, change or rule out who it is for | `icp-builder` |
| Find evidence, challenge an assumption | `assumption-research` |
| Write or test a message | `value-prop-builder` |
| Write an offer, design a test, record a result | `experiment-builder` |
| Prepare customer conversations | `outreach-builder` |

## Using the map as context

When asked to build anything for this product (copy, a page, a feature, a pitch), read `pmf/map.json` first. If `pmf/icp.md`, `pmf/value-prop.md` or `pmf/validation-plan.md` exist, read those too. They are written from the map.

- Write for the **chosen** ICP in **their** words (`language`), leading with the **chosen** message.
- Treat everything as an assumption unless its experiment has a Go. Say so when it matters: "this copy rests on an untested message".
- Never treat the generated documents as the source of truth. Changes go through the map.

## What this plugin does not do

It covers market assumptions: who, why, and how to find out. It does not scope an MVP, plan a build, or generate a landing page. Product and business-model assumptions appear on the map as a locked last step, opened when an experiment returns a Go.

## Attribution

Created by Adi Shmorak, The P/MF Detective. Feedback: `adi@adidacta.com`
