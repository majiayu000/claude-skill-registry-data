---
name: spnarkhede-linkedin-architect
description: 'Runs a guided, evidence-led audit of a LinkedIn profile from a PDF export and screenshot: intake, extraction, six-dimension scoring, a written audit with five priority fixes, evidence checks and a 1080 x 1350 infographic, one step at a time. Use when the user wants a full scored audit against a goal. Not for writing one section (use a section skill such as linkedin-headline).'
license: MIT
metadata:
  author: Shubham Narkhede
  version: "1.0.0"
  homepage: https://www.shubhamnarkhede.com
  github: https://github.com/spnarkhede/spnarkhede-linkedin
---

# LinkedIn Authority Architect

This is the meta skill. It runs the 16 specialist step files in `references/skills/` one by one and keeps their results consistent, so the written audit and the infographic always agree.

Start by reading `references/MASTER_INSTRUCTIONS.md`. It is the central rulebook. Settings are in `references/config/audit-settings.yaml`.

## How to call it

| Command | What it runs |
| --- | --- |
| `/spnarkhede-linkedin-architect:audit` | The full pipeline, steps 1 to 10 below |
| `/spnarkhede-linkedin-architect:infographic` | The infographic, after a finished audit |
| `/spnarkhede-linkedin-architect:headline` | A headline rewrite based on the audit |
| `/spnarkhede-linkedin-architect:about` | An About rewrite based on the audit |
| `/spnarkhede-linkedin-architect:experience` | Experience bullet rewrites based on the audit |
| `/spnarkhede-linkedin-architect:evidence` | An evidence register for every claim |

In tools without slash commands, say "Use the spnarkhede-linkedin-architect skill" and name the mode.

## Run the steps one by one

For each step, read the named file, do only that step, show a short result, then move on. Do not skip a step. Do not start scoring until the intake is complete.

| Step | Do this | Read |
| --- | --- | --- |
| 1 | Intake: PDF, screenshot, goal, audience, proof preferences | `references/skills/01-profile-intake.md` |
| 2 | Extract text and evidence from the PDF | `references/skills/02-pdf-extraction.md` |
| 3 | Analyse the screenshot for layout and hierarchy | `references/skills/03-screenshot-analysis.md` |
| 4 | Audit the six sections: banner, photo, headline, About, Featured, Experience | `references/skills/05-banner-audit.md`, `06-photo-audit.md`, `07-headline-audit.md`, `08-about-audit.md`, `09-featured-audit.md`, `10-experience-audit.md`, plus `12-conversion-optimisation.md` |
| 5 | Score six dimensions and calculate the overall score | `references/skills/04-profile-scoring.md`, `references/config/scoring-rubric.yaml` |
| 6 | Rank the fixes by impact | `references/skills/13-priority-ranking.md` |
| 7 | Write the full audit | `references/skills/14-report-generation.md`, `references/templates/audit-report.md` |
| 8 | Validate every claim against evidence | `references/skills/11-evidence-validation.md`, `references/config/evidence-policy.md`, `references/templates/evidence-register.csv` |
| 9 | Build the infographic | `references/skills/15-infographic-generation.md`, `references/config/infographic-design.yaml`, `references/prompts/infographic-prompt.md`, `references/templates/infographic-content.md` |
| 10 | Quality check both outputs | `references/skills/16-quality-assurance.md` |

Reference prompts for the rewrite modes are in `references/prompts/`: `profile-analysis.md`, `headline-rewrite.md`, `about-rewrite.md`, `experience-rewrite.md`. A worked example is in `references/examples/shubham-profile-audit.md`. Use it only to see the format, never to copy its facts or numbers.

## Rules that never change

- Evidence before recommendations. Every score has a stated reason.
- Judge the profile as supplied, not as it would look after the fixes.
- Overall score is the sum of six category scores out of 60, scaled to 100 and rounded. Never adjust it separately.
- Audit exactly six sections. Give exactly five written fixes and exactly three infographic fixes.
- Never invent employment, clients, revenue, awards, certifications, metrics, links or testimonials. Write `[X]` for anything the user did not provide.
- Keep employer attribution and units exactly as supplied. Flag conflicting values.
- Use the same name, goal, scores and conclusions in the written audit and the infographic.
- Do not present an infographic with wrong text, scores or metrics as final. Regenerate or correct it.

## Rewrite and evidence modes

- **Headline, About, Experience:** first confirm the goal and audience from the intake. Run the matching audit step, then use the matching prompt file. Offer options built only from supplied facts.
- **Evidence:** run step 8 alone and fill the register template. Mark each claim as documented, user reported, conflicting or missing.
- **Infographic alone:** if no finished audit exists, run steps 1 to 8 first. Prefer a deterministic layout (HTML and CSS rendered to an image) over free image generation so every word and number is exact. If no image tool is available, give the full text and layout spec.

## Output

The overall and six category scores, the executive summary, the six section audits, five priority fixes, evidence notes, and the infographic or its spec. End with one line saying what to change first.

---

Copyright (c) 2026 Shubham Narkhede. Released under the MIT License, see LICENSE.
