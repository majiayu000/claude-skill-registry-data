---
name: tracker-followup
description: Keeps the application tracker accurate, drafts polite follow-ups when they are due, logs replies and rejections, and runs a weekly review that turns outcomes into changes to the search config, positioning, and CVs. Use when the user asks "what needs follow-up?", reports a reply or rejection, or once a week.
license: MIT
---

# Tracker and Follow-up

Paths in this skill are relative to the repo root: the nearest folder containing `AGENTS.md` and `RULES.md`. Read `RULES.md` first if you have not already.

File: `workspace/tracker.csv` (script: `scripts/tracker.py`; or edit the CSV directly).

## Statuses (use exactly these)
`Evaluated` -> `Applied` -> `Responded` -> `Interview` -> `Offer` -> `Accepted`
Side exits: `Rejected`, `Ghosted` (no reply 30+ days after the last follow-up),
`Withdrawn` (the user pulled out), `Skip` (evaluated, chose not to apply),
`Closed` (posting gone before applying).

Change a status only on evidence: the user says so, or an email or portal message they
showed you says so. Never mark `Applied` before the user confirms they submitted.

## Daily: what is due
1. `python scripts/tracker.py due` (or filter the CSV: status Applied or Responded,
   follow-up date today or earlier).
2. For each, draft a follow-up:
   - **First follow-up** (7 to 10 days after applying): 50 to 90 words. The role and
     date applied, one new and specific line of value (a relevant result, or a
     thought on something the company announced), the CV re-attached, a simple ask.
   - **Second follow-up** (7 to 10 days later): 40 to 60 words, a polite last nudge.
   - **After that:** stop. Mark `Ghosted` after 30 days of silence.
   Only to addresses from the posting, the recruiter's own emails, or the user.
   Drafts only; the user sends.
3. After the user sends, set the next follow-up date in the tracker.

Portal-only applications usually have no one to follow up with. Suggest finding the
recruiter or hiring manager on LinkedIn instead (a message the user sends).

## When a reply arrives
The user pastes or shows it. Classify: interview invite, assessment, request for
information, rejection, or auto-acknowledgement. Update the status and notes. For an
interview or assessment: hand off to `interview-prep`, and note the date. For a request:
draft the reply. For a rejection: one line of what is known about why, and move on;
consider asking for feedback if there was an interview.

## Weekly review (15 minutes)
Run `python scripts/tracker.py stats` and look at the last 2 to 4 weeks:
1. **Volume:** applications this week vs the Search Brief's capacity.
2. **Reply rate by channel, variant, and score band.** Referrals and direct emails
   usually beat portals; is that true here?
3. **Patterns in rejections and silence:** level too high? Wrong industry? A must-have
   the user keeps lacking?
4. **Scraper quality:** of the last shortlists, how many did evaluation rate 4.0+? If
   few, tighten the config. If the user keeps finding good roles the scraper missed,
   widen queries or add companies.
Propose 1 to 3 concrete changes (to `search-config.json`, `positioning.md`, or a CV
variant), get a yes, apply them, and log them in `workspace/notes/config-log.md`.

## Hygiene
- One row per company + role. Before adding, check for an existing row.
- Keep notes short and dated.
- When a posting reappears after a rejection, note it; usually skip.

---
*Credit: canonical statuses and the follow-up cadence are adapted from career-ops (`set-status.mjs`, `modes/followup.md`), MIT License. See CREDITS.md.*
