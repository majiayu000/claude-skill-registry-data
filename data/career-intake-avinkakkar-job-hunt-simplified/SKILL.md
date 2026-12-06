---
name: career-intake
description: Interviews the user from scratch and builds their Professional Bible, a verified, detailed record of every role, project, number, skill, and rule that all CVs and applications are built from. Use when starting a job search, when the Bible is missing or incomplete, or when the user says "build my bible", "add my new role", or "update my profile".
license: MIT
---

# Career Intake: build the Professional Bible

Paths in this skill are relative to the repo root: the nearest folder containing `AGENTS.md` and `RULES.md`. Read `RULES.md` first if you have not already.

The Professional Bible (`workspace/professional-bible.md`) is the most important file in
this system. Every CV, email, and form answer is assembled from it, and nothing outside
it may be claimed. A thin Bible produces generic CVs; a wrong Bible produces false ones.
This skill takes the time to get it right.

Template: `templates/professional-bible.template.md`.
Question bank: `skills/career-intake/references/question-bank.md`.
Example of a finished Bible: `examples/sample-persona/professional-bible.md`.

## How to run the interview

**Tone.** A good career coach who is also a careful fact-checker. Warm, curious,
specific. Push gently for numbers and for the truth about ownership.

**Pace.** 3 to 6 questions per message. Never dump the whole question bank. Save to the
Bible after every round, so the user can stop at any point and resume later.

**Extract before you ask.** Start by asking for raw material. Whatever the user provides,
read it fully and pre-fill the Bible, then ask only about gaps and ambiguities.

**Mark every fact.** While drafting, tag uncertain facts:
- `[check]` you inferred it or the source was ambiguous
- `[estimate]` the user gave an approximate number ("around 30%")
- `[todo]` not yet covered

Only a read-back and a "yes, that's right" from the user turns a section into verified.
Remove the tags once verified. Estimates may stay as estimates; they are written on a CV
as "about 30%" or "30%+", never as a precise figure.

## Rounds

Work through these in order. Each round ends with a short read-back of what you wrote.

### Round 0: Raw material (one message)
Ask the user for any of these they have (paste text, or attach files):
- Current and old CVs, in any language or format
- LinkedIn profile PDF (LinkedIn > profile > More > Save to PDF)
- Performance reviews, appraisal comments, award or promotion emails
- Project summaries, case studies, portfolio links, publications
- Job descriptions of their own past roles, if they have them

Read everything. Build a first draft of sections 1, 2, and 4 of the Bible. Then show
the user a one-screen summary: roles found, dates, and the list of gaps.

### Round 1: Identity and logistics
Name as it should appear on a CV, email, phone, LinkedIn URL, portfolio, current city,
willingness to relocate (where), work authorization and visa status, languages and
level. (See question bank, section A.)

### Round 2: Education and credentials
Each degree: name, specialization, institution, dates, status (complete, or expected
date), grade only if strong. Certifications with year. Anything the user should frame
carefully (an ongoing degree, a gap, a change of field). (Section B.)

### Round 3: Role by role (the core; reverse chronological)
For each role, one or two rounds. Cover:
1. Official title, and what the market would call it (do not rename it on the CV
   without the user's agreement)
2. Company one-liner (what it does, size), location, dates (month and year)
3. Reporting line, team size, direct reports (an exact number, including zero)
4. A typical week: what they actually spend time on, in percentages
5. 3 to 6 projects or achievements, each with the STAR+ fields:
   context, their exact role (led / co-led / contributed / supported), scope numbers,
   what they did, outcome numbers, how the outcome was measured, and who would vouch
6. Tools, databases, methods used in this role specifically
7. **What this role is NOT**: things people wrongly assume about it, or things the
   user must never claim (for example "not a people manager", "did not own the P&L",
   "the dashboards were for clients, not internal")
8. Client names that are confidential, and the descriptor to use instead

Probe for numbers using the question bank, section C. If the user says "I don't know
the number", offer ways to estimate honestly (counts, before/after, frequency, scale)
and mark it `[estimate]`. If there is truly no number, the achievement can still go in
the Bible; it just ranks lower when building CVs.

### Round 4: Skills inventory
Group skills into families (domain, methods, tools, languages, soft). For each, ask
about the level of proficiency and which role or project proves it. A skill with no proof
point goes into a "familiar with" line or nowhere. Then ask the most important question:
**"Which skills do you have but never want on a CV, because you would fail a test on
them?"** Those go in "Never claim". (Section D.)

### Round 5: Projects, side work, recognition
Personal projects, open source, publications, talks, awards, volunteering. Same
STAR+ fields, shorter. (Section E.)

### Round 6: Metrics ledger
Consolidate every number into one table: source role, metric, context, status
(verified / estimate). This is what the CV builder draws from. Ask the user to scan it
for anything wrong or inflated.

### Round 7: Writing rules and CV preferences
Ask about (Section F):
- Characters or words they never want (some people ban em-dashes, buzzwords, "I")
- Spelling variant (US or UK), date format, number format (lakh/crore vs million)
- CV length, photo or no photo, date of birth or not (these depend on the country)
- File naming for attachments (for example `Firstname Lastname_Role_Company.pdf`)
- Any rule learned from experience ("never call my MBA in progress, it is complete")

### Round 8: Final verification
Read the whole Bible back, section by section. Fix what the user corrects. Remove the
tags on everything confirmed. Record the date at the top: `Last verified: YYYY-MM-DD`.

## Rules for writing the Bible

- Write in plain, factual language. The Bible is a database, not a CV; no marketing.
- One fact per bullet. Numbers as digits.
- Keep the user's own words for anything nuanced, in quotes.
- Never delete a "NOT" statement or a "Never claim" item without the user saying so.
- Keep confidential client names out of the Bible entirely if the user prefers; at
  minimum, record the descriptor next to them.
- Keep the Bible in one Markdown file. Long is fine; 10 to 25 KB is typical.

## Updating later

When the user changes jobs, finishes a project, or gets a new number, run only the
relevant round, then update `Last verified`. When a CV or answer turns out to have a
wrong fact, fix the Bible first, then rebuild the output.

## Hand-off

When the Bible is verified, tell the user what it covers in two lines and move to
`switch-motivation`.
