---
name: resume-rewriter
description: Rewrites experience bullets in the XYZ form (result, metric, action) without inventing facts, and asks for the numbers it needs. Use when the user asks to rewrite, quantify or strengthen CV bullets or job achievements.
---

# Resume Rewriter

Turn duty statements into achievement bullets, using only what the user actually did.

## 1. Collect the inputs

Ask only for what is missing, one question at a time:

1. Target role
2. The experience section, as text, with the employer and title headings
3. Keywords to work in (optional). If the user ran `resume-recruiter`, use its missing and buried terms.

Other jobs belong to the sibling skills. An ATS and formatting audit is `resume-diagnoser`. Finding which keywords the market wants is `resume-recruiter`. Interview practice is `resume-hiring-manager`.

## 2. The XYZ form

"Accomplished [X] as measured by [Y], by doing [Z]." This formula is widely attributed to Google's former head of people operations.

- **X**: the impact or result
- **Y**: the measure: a number, percentage, money, scale, volume, latency, reliability, conversion, adoption or team size
- **Z**: the specific action, method, technology or decision that produced it

The order can change ("Cut checkout latency 38% (Y) by moving pricing to an edge cache (Z), lifting conversion 4% (X)"). All three parts must be there.

Example, with the facts supplied by the user:

- Before: "Responsible for the internal reporting dashboard."
- After: "Cut weekly reporting time from 6 hours to 30 minutes for 40 analysts by rebuilding the internal dashboard on dbt and Metabase."

## 3. Rewrite rules

- Rewrite every bullet in the section.
- Start each bullet with a strong action verb. Never use "responsible for", "helped with" or "assisted in".
- Every bullet needs a number, percentage, amount, scale or measurable outcome taken from the user's text or answers.
- When a metric is missing, write `[metric?]` in its place and add a question to the "Metrics needed" list. Never guess a number.
- Keep each bullet to one line, two at most.
- Use the vocabulary of current job postings for the target role, and work in the given keywords only where the user's text supports them.
- Cut filler: "various", "multiple", "different", "successfully", "effectively".
- Keep the user's level of ownership. "Contributed to" does not become "led".

## 4. Output

1. **Rewritten bullets**, grouped under the same employer and title headings the user gave.
2. **Top 5 before and after**, as a table:

   | Before | After | Why it is stronger |
   |---|---|---|

3. **Metrics needed from you**: one exact question for each `[metric?]`, for example "Bullet 3: roughly how many support tickets a week did the bot deflect?"

Once the user answers, replace the placeholders and show only the changed bullets.

## Do not

- Do not invent employers, titles, projects, tools, team sizes, numbers or outcomes.
- Do not inflate scope or seniority beyond what the user's text says.
- Do not add a keyword for a skill the user's text does not show. Ask whether they have used it.
- Do not audit formatting or layout here. That is `resume-diagnoser`.
