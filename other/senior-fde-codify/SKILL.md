---
name: senior-fde-codify
description: Harvest reusable assets from the engagement (skills, templates, patterns, product-feedback tickets) into docs/CODIFY.md so the next deployment starts further ahead. Use as the final step after senior-fde-rollout stabilises. Do NOT use mid-engagement or before production is live.
license: MIT
author: Harry Patria (https://www.patriaco.co.uk)
---

# Senior FDE Step 11: Codify Reusable Assets and Product Feedback

## Why this step exists

OpenAI, Anthropic, and Databricks all describe the FDE's second job as closing the loop between the field and the product. If what you learned stays in one customer's repo, the next deployment pays the same tuition. CODIFY.md turns a one-off deployment into a reusable playbook.

## Instructions

### Step 1: Gate
Verify production has been live and stable for at least 14 days (reference ROLLOUT.md's final ramp timestamp).

### Step 2: Write docs/CODIFY.md with four sections

1. **Reusable skills or templates** – list every file in `skills/`, `references/`, or `mvp/` that could seed another engagement. One line each: what it is, where it lives, what to change per customer.
2. **Patterns learned** – surprises that cost time (for example "always check censoring before quoting P90"; "mock-ERP must support force-429 or breaker tests are dishonest"). Each pattern cites the incident or commit that taught it.
3. **Product-feedback tickets** – requests that belong in the vendor product, not this customer's code. Each item: title, one-line rationale, link to the internal ticket.
4. **Anti-patterns** – things the next FDE should NOT copy, with the reason.

### Step 3: Push upstream
Open a PR into the shared senior-fde repo for each reusable skill or template; attach ticket links for each product-feedback item.

See `references/codify-template.md`.
