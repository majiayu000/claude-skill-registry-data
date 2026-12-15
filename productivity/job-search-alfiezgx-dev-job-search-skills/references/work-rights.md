# Check work-rights answers privately

Use one local file per vacancy. This check compares candidate-confirmed facts with yes/no choices and the options actually displayed on the form. It cannot determine immigration status, interpret a law, fill a form or authorize submission. A `clear` result covers only the supplied questions. Keep all other eligibility checks in place.

## Before selecting an option

1. Confirm the exact job, place of work and start conditions with the candidate. Give the job and market neutral codes. Record those codes independently on the form and the confirmed facts. Check them again if the work location or terms change.
2. Keep the candidate's actual permission separate from any planned application, extension or change. Use `basis: "granted"` only for an existing, applicable right. A plan alone takes `planned` and an unresolved basis takes `unknown`. Both hold the review. Set `confirmed` to true only for the candidate's own confirmation. Recheck after seven days or sooner if anything changes.
3. Copy each relevant question verbatim into the private file. A person maps its meaning and polarity. Use `ambiguous` for either field when unclear. Stop for compound qualifications, unrestricted or permanent status, unfamiliar option labels or unclear time periods. English wording checks catch some mistakes. They cannot validate the interpretation.
4. Record the proposed `selected` option. Omit `readback` until the person has checked the actual selected label on the live form. Repeat after any edit or page change. Leave attestations to the applicant.

Use `yes`, `no` or `unknown` for the three facts. Never turn silence into a negative answer.

| Question kind | What a direct yes means |
| --- | --- |
| `authorized_now` | Has permission to do this work in this location now |
| `sponsor_at_start` | Needs employer sponsorship to start |
| `sponsor_future` | Needs employer sponsorship later |
| `sponsor_ever` | Needs sponsorship at the start **or** later |

Use `inverse` when yes means the opposite, as in the example. For a combined “now or later” question, one confirmed need is enough for yes. No requires two confirmed negatives. An unknown future alone does not block a question limited to the start.

“Do you currently require employer sponsorship, or will you need it at any point during employment?” covers both periods. Map it to `sponsor_ever` if that is the applicant's reading. A confirmed no at the start and yes later make a combined no inconsistent, even if the form displays exactly what was selected. Stop for questions about continuous permission, a fixed duration, past sponsorship or work for any employer.

## When the form has no relevant questions

Only after the applicant has checked the whole form, keep the same confirmed facts and use `"questions": []` with a separate confirmation at the top level, for example `"no_questions_checked": {"key": "demo:1", "market": "m1", "checked": "2026-04-20", "confirmed": true}`. Both records must match this vacancy and market and be at most seven days old. Keep any unresolved access restriction in the job's access gate. An unchecked form, missing questions list, or a plan for future permission stays on hold. If a question appears, remove the confirmation and review the exact wording and selection.

## Example

Keep the input outside shared folders, application packets, public searches and version control. Omit names, documents, visa identifiers and contact details. Even redacted review results are private.

```json
{
  "key": "demo:1",
  "market": "m1",
  "facts": {
    "key": "demo:1",
    "market": "m1",
    "checked": "2026-04-20",
    "confirmed": true,
    "basis": "granted",
    "authorized_now": "yes",
    "sponsor_at_start": "no",
    "sponsor_future": "unknown"
  },
  "questions": [
    {
      "question": "Can you start without employer sponsorship?",
      "kind": "sponsor_at_start",
      "polarity": "inverse",
      "selected": "yes",
      "readback": "yes"
    }
  ]
}
```

From the skill folder, run the check with the actual review date.

```sh
python3 scripts/work_rights.py /private/path/form.json --as-of 2026-04-20
```

This example returns `clear`. Adding a direct question about future sponsorship would produce `hold` with `confirm-fact`. Resolve scope, date or access issues before reviewing individual options. Question indices start at zero. On `review-wording`, recheck the complete question and options with the applicant. On `option-conflict` or `readback-conflict`, stop and reconcile the discrepancy privately. The script prints codes and positions only.
