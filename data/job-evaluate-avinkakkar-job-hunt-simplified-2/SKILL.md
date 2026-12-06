---
name: job-evaluate
description: Deep evaluation of a single job (or a shortlist) against the Professional Bible and Search Brief. Reads the full posting, maps every requirement to real evidence, scores fit 1 to 5, checks legitimacy and red flags, and writes a report with a clear apply / skip recommendation. Use when the user shares a job link or JD, or after job-scrape produces a shortlist.
license: MIT
---

# Job Evaluate: should the user apply?

The rule-based score from `job-scrape` only reads keywords. This skill reads the job the
way a sharp recruiter and a candid friend would, together.

Inputs: the posting (URL or pasted text), the Bible, the Search Brief, the positioning.
Output: `workspace/reports/{NNN}-{company}-{role}.md` (template:
`templates/report.template.md`) and a row in `workspace/tracker.csv` with status
`Evaluated`.

Resolve paths from the repo root (the folder with `AGENTS.md` and `RULES.md`).

## Steps

### 0. Get the full posting
Fetch the URL, or ask the user to paste the text. If the page shows the job is closed,
expired, or redirects to a generic careers page, say so and stop (status `Closed`).
Save the full description into the report; postings disappear.

Check the tracker first: if this company and role were already evaluated or applied
to, say so and stop unless the user wants a re-evaluation.

### 1. Role summary (Block A)
Company, title, location and mode, seniority, team, salary if shown, experience asked,
must-haves vs nice-to-haves, and what the job actually is in one or two plain sentences.
Flag at once any **hard mismatch** with the Search Brief: wrong city with no remote,
an excluded industry, work authorization the user does not have, pay clearly below the
floor, a level two steps away.

### 2. Requirement match (Block B)
List each requirement from the posting (10 to 20). For each:

| Requirement | Importance | Evidence from the Bible | Strength |
|---|---|---|---|
| "5+ years in market research" | must | 4.1-4.4: 6 years across 4 research roles | strong |
| "SQL" | nice | none (Bible: Never claim) | gap |

- Importance: must / should / nice, from the posting's wording.
- Evidence: cite Bible sections or project IDs. If there is none, write "none".
- Strength: strong / partial / gap.

Write the evidence column only from the Bible. Never from what the posting implies the
user might have.

### 3. Level, strategy, and story (Block C)
Is this the right level? How should the user pitch themselves for it (which positioning
variant)? What is the honest answer to the biggest gap?

### 4. Pay and demand (Block D)
Stated pay vs the Search Brief's target and floor. If not stated, give a cautious
estimate only if you have a real basis (market data the user provided or a reliable
source), and label it as an estimate.

### 5. Legitimacy and red flags (Block G)
Separate from the score. Look for: a reposted-for-months listing, no company named, a
staffing agency hiding the client, vague duties, pay too good to be true, requests for
money or personal documents up front, a mismatch between title and duties.
Verdict: High confidence / Proceed with caution / Suspicious.

### 6. Score (1 to 5)
One holistic score from five dimensions:

| Dimension | Question |
|---|---|
| CV match | How much of the must-have list does the evidence cover? |
| Goal alignment | Does it fit the Search Brief's target roles, industries, and story? |
| Level | Is the level right, a sensible stretch, or a step down? |
| Pay | Does it meet the target, or at least the floor? |
| Red flags | Deal-breakers, culture flags, and risks (pull the score down) |

Interpretation:
- **4.5 to 5.0**: strong match, apply today
- **4.0 to 4.4**: good match, apply
- **3.5 to 3.9**: only with a specific reason (referral, dream company)
- **below 3.5**: recommend against applying

Be honest about weak matches. A good evaluation says "skip" often. The user's time is
better spent on fewer, stronger applications.

### 7. Plan (Blocks E and F)
If 4.0 or above:
- Positioning variant to use, the headline, and the 3 proof points to lead with
- 15 to 20 keywords from the posting that the user genuinely matches (for the CV)
- The likely application channel: portal form, email to a named recruiter (only an
  address in the posting), referral, or LinkedIn message
- 3 likely interview questions and the Bible story that answers each

### 8. Record
Save the report. Add or update the tracker row:
`python scripts/tracker.py add --company "..." --role "..." --score 4.2 --status Evaluated --url ... --report reports/012-...md`
(or write the CSV row directly).

## Batch mode (a shortlist or the pipeline)
1. **Liveness sweep.** Open each link. Closed, expired, "no longer accepting", or a
   redirect to a generic careers page: mark `Closed` and drop it.
2. **Triage (cheap pre-screen, a few lines each).** Read the title, company, location,
   level, and the first screen of the posting. Skip at once, with a one-line reason,
   anything that hits a hard mismatch from the Search Brief (excluded industry or role
   family, wrong level by 2+ steps, city with no remote, pay clearly below the floor,
   work authorization) or that duplicates a tracked role. Record skips in
   `workspace/jobs/discard.log` as `date | url | company | title | reason`, and mark the
   pipeline line `- [x] ... | skipped: {reason}`.
3. **Full evaluation** for the survivors, best first.
4. **One table** for the user, sorted by score, and newest posting first within the same
   score (applying early matters): company, role, location, score, posted date,
   recommendation, and how to apply (email address from the posting, or portal link).
   Ask which to apply to.
Prefer depth over speed: 5 good evaluations beat 20 shallow ones.
## Hand-off
For each role the user chooses: `cv-tailor`, then `apply-assist`.

---
*Credit: the A to G evaluation blocks, the 1 to 5 global score, the apply thresholds, and the separate posting-legitimacy check are adapted from career-ops (`modes/oferta.md`, `modes/_shared.md`), MIT License. See CREDITS.md.*
