---
name: unprompted-copywriting
version: 4.3.3
license: MIT
description: >-
  Write direct, honest, human-cadence interface copy, headlines, microcopy,
  changelogs, and documentation free of AI hype, invented metrics, emoji
  crutches, and LLM sentence patterns. Load whenever writing or editing text.
compatibility: [windows, macos, linux]
metadata:
  author: mocasus
  category: copywriting
  repository: https://github.com/mocasus/unprompted
  openclaw:
    emoji: "✍️"
---

# unprompted-copywriting — Direct Prose & Interface Copy

Extends v4 `W-01…W-10`, `S-12`, and `A-07`. Load whenever writing landing page headlines, UI microcopy, onboarding flows, error messages, release notes, or READMEs.

---

## 1. Headlines & value claims (`W-01`, `W-02`)

### State mechanism + concrete outcome
A strong headline tells the reader **what the software actually does** and **what measurable change results**—without leaning on hype verbs.

| AI-slop headline (`FAIL`) | Unprompted headline (`PASS`) |
| :--- | :--- |
| *"Supercharge your cloud workflow with next-generation AI"* | *"Deploy Docker containers to Jakarta bare metal in 1.8 seconds."* |
| *"Unlock seamless team collaboration at scale"* | *"Review SQL migrations inline before they merge to main."* |
| *"Revolutionizing financial operations for modern teams"* | *"Reconcile BCA, Mandiri, and Stripe payouts in one daily ledger."* |

### Never invent numbers or quotes (`W-02`)
- Never fabricate `"10,000+ developers"`, `"99.999% uptime"`, `"10x productivity"`, star ratings, or fictional testimonials.
- When real figures are not yet known, write factual architectural statements (*"Single-binary Go collector, zero external runtime"*) or mark explicit bracketed slots (`[INSERT VERIFIED P99 LATENCY]`) for the user to supply.
- A placeholder is not proof. Label it as a placeholder so `W-02` can resolve honestly.

---

## 2. Eliminate LLM sentence fingerprints (`W-04`, `W-06`)

Cut these unmistakable AI prose habits on sight:
1. **The "Not just X, it's Y" antithesis**:
   - *Slop*: *"Kestrel isn't just a logger—it's a complete observability paradigm."*
   - *Fix*: *"Kestrel captures kernel trace spans directly to S3 Parquet files."*
2. **Rule-of-three adjective stacking**:
   - *Slop*: *"Fast, secure, and effortlessly scalable."*
   - *Fix*: State the actual latency, the actual encryption/isolation model, or delete the line.
3. **Throat-clearing openers & closers**:
   - Delete *"In today's fast-paced digital landscape..."*, *"Whether you're a startup or an enterprise..."*, and *"Ready to take your workflow to the next level?"*.
4. **Em-dash & bold-lead list overuse**:
   - Do not put an em-dash (`—`) in every second sentence or format every paragraph as `- **Bold Noun Phrase**: generic explanation`. Vary sentence length naturally; use plain prose paragraphs when a list adds no clarity.
5. **Emoji crutches (`W-06`)**:
   - Zero `✨`, `🚀`, `⚡`, `🔥`, `💡`, `🎉` in badges, headings, release notes, or bullet points.
6. **AI narration in comments (`W-04`)**:
   - No ASCII banner comments, comments that restate the next line, or comments that narrate the change. Comments explain non-obvious why only.

---

## 3. Microcopy, controls & error states (`W-03`, `W-05`, `W-07`, `W-08`, `S-12`, `A-07`)

- **Buttons & links (`W-03`)**: Pair a specific verb with the object acted upon:
  - Prefer *"Create API key"*, *"Export 412 rows (.csv)"*, *"Read wire protocol"* over *"Submit"*, *"Get Started"*, or *"Learn More"*.
- **Empty states (`W-08`, `S-12`)**: Tell the user what belongs here, why it is empty, and give one direct action to create the first item—no cute filler apologies.
- **Error messages (`W-07`)**: State **what failed**, **why**, and **how to recover** in plain language:
  - *Slop*: *"Oops! Something went wrong. Please try again later."*
  - *Fix*: *"Connection to `db-primary:5432` timed out after 5s. Check VPN status or retry connection."*
- **Links in prose (`A-07`)**: Do not rely on color alone; keep an underline or another non-color affordance.
- **Realistic sample data (`W-05`)**: Replace `Lorem ipsum`, `John Doe`, and `Acme Corp` with plausible domain data (real city names, realistic timestamps `2026-11-29 21:40 WIB`, realistic filenames `payroll_nov_2026.csv`).

---

## 4. Voice consistency & localization (`W-09`, `W-10`)

- Pick sentence case, tone, and terminology once; keep them across buttons, labels, errors, and docs.
- Avoid hardcoded left/right, directional icons that do not mirror, idioms, and strings that break under translation or RTL. Use logical properties (`margin-inline-start`, `text-align: start`) and leave room for 30–40% text expansion.
