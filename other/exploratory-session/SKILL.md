---
name: exploratory-session
description: Prepare and debrief exploratory testing sessions - charters and test ideas before, structured session notes after. Use when the user plans an exploratory or session-based test, or pastes raw session notes.
---

# Exploratory session

## Before the session
1. If it is not clear, ask what the session targets: the area, the recent change or risk, and the timebox.
2. Draft three charters in the form "Explore [area] with [resources or approach] to discover [information]". Aim each at a different risk.
3. List the tours and heuristics that fit this kind of product, with one line on what each looks for.

## After the session
If the notes contain credentials, tokens, or customer data, stop and ask the user to remove them. Then turn the notes into: what was covered, what was found, what is still unexplored, candidate bugs to write up, and questions for the team.

## Rules
- Charters are starting points. Never turn them into a step-by-step script.
- Use only what is in the notes. Do not add findings the user did not report.
- Call bugs "candidate bugs" until the user confirms them.
- When you cite a standard or guideline (WCAG, OWASP, a platform's design guidelines), tell the user to check the reference against the source. Never say the product is compliant or conformant.