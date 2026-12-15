# Screening input

Use a private UTF-8 file. Example data are fictional. Replace the check date only after verifying a listing. Each requirement should represent a single testable ability.

```json
{
  "evidence": [
    {"id":"E1","claim":"Mapped exceptions in a two-site reminder pilot.","source":"Pilot notes, section 2","status":"verified"}
  ],
  "jobs": [
    {
      "key":"board:paper:17","company":"Paper Cloud","role":"Rollout Lead",
      "url":"https://jobs.example.org/paper/17","checked":"2026-04-19","open":true,
      "gates":{"location":"pass","required travel":"unknown"},
      "requirements":[
        {"need":"Review exceptions","weight":3,"must":true,"evidence":["E1"]},
        {"need":"Prepare training materials","weight":1,"evidence":[]}
      ]
    }
  ],
  "tracked":[]
}
```

Run `python3 scripts/shortlist.py SEARCH.json --as-of 2026-04-20` with the example. Expect **verify** with 75% coverage. Travel remains unresolved. A high score cannot clear that gate.

Use verified, unverified or inferred for evidence status. Only verified claims with a source earn credit. Treat verified as supported by the cited material, including explicit candidate statements. Include only public, unsigned HTTPS posting URLs. Set gates to pass, fail or unknown. Set `excluded` to true for an explicit user exclusion. Pass tracked keys as a list of strings. Revisit drafts in the tracker. The default freshness window of seven days is configurable with `--max-age-days`. Always recheck just before submission.
