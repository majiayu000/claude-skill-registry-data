# Check paths independently of job eligibility

Use this check for multiple paths, competing goals or revised advice. In conversation, compare sourced episodes, desired daily work, dated evidence of demand, actual openings and the smallest useful experiment separately. Do the comparison in prose when structured records or tools are unavailable. A missing tool never blocks advice.

For repeatable checks prepare [search data](format.md) privately. Empty jobs are fine. Create a second private JSON file yourself, with one route per concrete problem. Here is a fictional example using a sourced claim E1.

```json
{"routes":[{
  "id":"catalogue","problem":"Find inconsistent catalogue entries before release",
  "episodes":[{"id":"archive","evidence":["E1"]}],
  "preference":"unknown","jobs":[],
  "alternative":"The candidate may have followed someone else's checklist.",
  "question":"What did you do when an entry did not fit the list?",
  "change":"More records arrive automatically, leaving unusual conflicts for review.",
  "signals":[{"kind":"use","origin":"museum-a","at":"2026-03-08","source":"Public usage note, page 4","detail":"Editors review a weekly exception queue."}],
  "experiment":"Classify ten invented conflicts in 20 minutes and ask a peer to repeat the two hardest calls.",
  "reconsider":"Drop the design path if creating a rule is unappealing."
}]}
```

```sh
python3 scripts/directions.py SEARCH.json PATHS.json --as-of YYYY-MM-DD
```

- Group related source claims into one episode with a stable ID. Keep one claim per distinct assertion and include only relevant personal actions. A job must use a supported episode from the same route to count as a bridge. Use the job keys returned by the existing shortlist check, after duplicate resolution. Give jobs from a prior attempt their tracked status. The script never changes your search.
- Use `seek`, `open`, `avoid` or `unknown` for the desire to repeat this work. For a known preference include `preference_source` identifying the candidate's actual statement. Never fill it from a guess. An explicit exclusion also belongs on the search itself. A firm constraint always wins.
- For each dated signal record a public source or a supplied document reference, an origin ID for the underlying buyer or programme and a factual observation. For online use, keep public links in source and check the original document. Use `use` for actual use, `budget` for committed spending, `pitch` for publicity, `hiring` for a posting and `reversal` for contrary evidence. Treat repeat announcements as one origin. Keep independent deployments separate. Do not silently drop adverse evidence. The 180-day default is a review interval, adjustable with `--signal-days`. Vacancy checks still use seven days. Give specific dates in your explanation. No dated evidence means unknown.
- Show a candidate the trade-off in their own words. Avoid percentages. Never infer a future winner. Recheck a challenged thesis before claiming growth. A current fit may still stand. An experiment belongs outside the application. After a reply rerun both files with corrected inputs and show which of skill, desire, market and opportunity changed. Preserve the earlier private record. Do not upload it.

The assistant supplies the interpretation. Local checks can catch inconsistent references, repeated episodes, missing sources and hard constraints. Only a reader can verify whether an episode, market source or job truly supports the interpretation.

Read `review` as a list for human inspection only. The outlook gets a recheck flag unless two or more distinct origins support it without a current reversal. Even multiple origins cannot prove growth. A matching claim may be peripheral. Check the actual core responsibility before recommending. One job appearing under a desired and a refused activity is held back even if its raw screening result was positive. Reconcile what the post actually requires. Deduplicate across paths before counting vacancies. The script keeps each route separate.

For a correction, add `--before OLD_SEARCH.json OLD_PATHS.json` with the same person's prior files and stable keys. Both snapshots use the same review date. The changes section shows changed dimensions, roles entering or leaving review and both next steps. It detects decision changes only. A rewritten claim can keep the same ID and status. Reassess the meaning of its links and use [the correction check](proof.md) for all affected wording.
