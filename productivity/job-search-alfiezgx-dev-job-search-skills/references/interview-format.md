# Optional check for a difficult choice

The assistant prepares the snapshot privately. A conversation works without files. Use this when several questions compete or when an application review needs a compact record. No network, free-text classification, public upload, automated eligibility determination or submission occurs. The assistant must check meaning, dates, source attribution and exact boundaries.

## Minimal input

Save as a private UTF-8 JSON file. Run `python3 scripts/interview.py snapshot.json` from this skill directory. This fictional snapshot shows two plausible readings of an event. Neither hypothetical becomes a fact.

```json
{
  "as_of":"2026-04-20",
  "sources":[
    {"id":"cv","kind":"incident","note":"CV, library. Sent a revised timetable."},
    {"id":"jd","kind":"role","dated":"2026-04-19","note":"Example brief. Choose replacement slots."}
  ],
  "routes":[{"id":"visits","jobs":[]}],
  "questions":[{
    "id":"allocation","refs":["cv","jd"],
    "observation":"You told teachers the new time.",
    "rival":"Someone else may have chosen the slot.",
    "prompt":"What happened the last time the visits overlapped?",
    "effort":1,
    "effects":[{"route":"visits","dimension":"can","a":"demonstrated","b":"gap"}]
  }]
}
```

- Use short opaque lowercase IDs. Keep references specific enough to verify privately. Use one `incident` for each sourced personal example. Use `role` for the supplied or researched work, `market` for a weighed outlook, `preference` for the person's own statement and `check` for dated access evidence. Use the actual observation date. Keep the date of the underlying event in the note. For open conditions leave the judgment out. Verify vacancy status separately. Do not mix candidates.
- On a route set a dimension with an object such as `{"state":"maybe","ref":"reply2"}`. An omitted dimension stays unknown. `can` accepts demonstrated, transfer or gap from an incident. `want` accepts yes, maybe or no from a preference. `future` accepts supported, mixed or adverse from market evidence. `access` accepts blocked or clear from a check. Only set clear after every known constraint passes. Specify exact job keys under `jobs`, or an empty array for an idea. Use separate routes when a preference or check applies to only some jobs. A check older than seven days or market assessment older than 180 days reopens that dimension. Always refresh the evidence at the time of use. Keep current refusals explicit.
- Use one stable topic ID even if the wording changes. Write one neutral prompt with a grounded observation and rival account. Link a personal incident and relevant role or industry evidence when available. Resolve contradiction and safety issues first. Propose opposing outcomes under `effects` for a personal decision (can, want or personal access). These are private thought experiments. Never ask a person to certify employer policy or predict market adoption.
- Use effort 1 for an easy recall, 2 for a comparison and 3 for substantial reconstruction. Questions that would change the next step come first. Then compare distinct affected directions per effort, context and effort. Vacancy count does not amplify a direction. The ordering is a heuristic. Reject a loaded or low-value question even if it ranks first.
- After each answer, update the snapshot explicitly. Add `"history":[{"id":"allocation","outcome":"answered"}]` for covered topics. Also accept skipped, unsure or other. A new interpretation can replace both hypotheses. Never copy a branch blindly. Rebuild stale questions, preserve the history of skipped topics and invalidate any derived assertions after a correction. Complete the task with `"mode":"finish"` or bypass questions with `"mode":"skip"`. The default budget is three topics. Set `budget` from 0 to 6. Every topic consumes one turn. Empty questions are valid.
- A return value of `compare` means a direction deserves comparison. A route can have weak long-term prospects regardless of current eligibility. Always explain this distinction. Only the host can judge the substance or generate new questions.

## Carry decisions forward privately

Use `python3 scripts/interview.py snapshot.json --brief` to print the minimal versioned record. It contains a version, the review date, route IDs, job keys, four judgments and the original `access_checked` date for each clear route. Regenerate it after changes. A missing, future or older-than-seven-day review date holds review. Check access again if the original check is missing, later than the review or older than seven days. Rewriting the brief cannot renew a check. Redirect to a new private file. Never publish it. Keep working notes, questions, private explanations and hypotheses out of recruiter materials. A new snapshot replaces the previous handoff and never edits past submissions.

For a full search, reconcile exact refusals and gate changes on each relevant role before shortlisting. Run the existing assessment and history checks. Revisit affected CV text and cited proof even if the order does not change. If the full workflow has an indexed packet, pass the current brief to `next_move.py` via `--brief brief.json` and the complete matching assessment **input** via `--assessment assessment.json` when available. A brief is never a substitute for role verification. Without an indexed packet, apply the same checks in prose.

If a direction is refused or blocked, redirect. If unclear, keep work provisional. An unanswered preference permits conditional options. Respect a skip without repeating the question. A missing job mapping needs reconciliation. Newly changed or withdrawn evidence needs a fresh assessment. A tracked role still requires its original record. No script submits anything.
