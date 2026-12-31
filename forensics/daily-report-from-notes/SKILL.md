---
name: daily-report-from-notes
description: Turn messy site notes, texts, voice-note transcripts and photos into a factual daily report or site diary — weather, labour, plant, work done, delays, instructions, visitors, safety, tomorrow — with nothing invented and gaps marked for confirmation. Use when a superintendent, site manager, foreman or site engineer asks to write up the day, a daily log, site diary, daily construction report or field report from rough notes.
license: CC BY 4.0
section: Site and field operations
tags: field, records, daily-report
updated: 2026-12-07
source: construction-prompts/prompts/07-site-operations/01-daily-report-from-notes.md
---

# Daily report from messy field notes

The day's notes are a mix of texts, voice-note reminders and scribbles, and the report needs to be written
before you go home — with the facts intact and nothing invented.

## Inputs to collect

Start from whatever the user pastes: notes, texts, a voice-note transcript, photo captions. Then ask, in
one message, only for what is missing below. Never fill a gap with a plausible guess.

- **Project and date** — Which job, and which day?
- **Weather** — Conditions, and the times of any rain, wind or heat stops.
- **Labour** — Headcount by company or trade.
- **Plant** — Major equipment on site, and anything idle or broken down.
- **Work done** — What was completed or progressed, and where.
- **Delays** — Stoppages, waiting time, and what caused them, with times.
- **Instructions** — Any instruction received from the client, architect or engineer: who, when and how.
- **Visitors and inspections** — Who came, why, and the result.
- **Safety** — Incidents, near misses, observations.

## Instructions

1. Use [the report template](templates/daily-report.md) and its headings, or the user's company format
   if they give one.
2. Use only the facts given. Where something is unclear or missing, write `[confirm]` rather than filling
   the gap. Never estimate a headcount, a time or a quantity.
3. Record delays and instructions precisely: time, who, what, and which record supports it (a photo, an
   email, a text). See [what makes a daily report useful as evidence](references/records-that-matter.md).
4. Keep the language plain and factual, suitable as a contemporaneous record. No adjectives about
   performance and no opinions. Write "the pump failed at 10:40 and was replaced at 13:15", not "a
   frustrating morning with the pump".
5. Below the report, list every `[confirm]` as a question, and flag anything that reads as an
   admission, an instruction or a change, so the user can check it before filing.

## What good output looks like

- No invented detail: unclear items are marked `[confirm]` rather than smoothed over.
- Records delays and instructions precisely, because the daily report is evidence.
- Reads as a factual record, not a story with opinions about how the day went.

## Follow-ups

- "List the items I marked [confirm] as questions to answer before this is filed."
- "Turn the delays section into a chronology with times, ready for the delay file."
- "Summarise this report in three lines for the client's weekly update."

## Files in this skill

- [templates/daily-report.md](templates/daily-report.md) — the report layout.
- [references/records-that-matter.md](references/records-that-matter.md) — what a daily report must capture to be useful later.
- [examples/podium-pour-day.md](examples/podium-pour-day.md) — a worked example from voice notes and texts.

## Guardrails

Daily reports become evidence in delay and defect disputes. Nothing may be added that did not
happen, weather and labour figures must come from real records, and anything that could be read as
an admission or an instruction should be reviewed before it is filed.

---

*Part of the construction agent skills library — CC BY 4.0. Verify anything that leaves your
company: a named person owns every output.*
