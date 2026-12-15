# Learn from replies without treating silence as rejection

Record observations as they happen. For comparable searches, tag each distinct role with a family, geography and seniority before learning the outcome. Filter out duplicate job keys and reconcile reposts. Keep all dates and observations private.

With Python available, create a private UTF-8 file like this. Include pending submissions and attempted applications too. Use short category codes made of letters, underscore or hyphen. Start with a letter.

```json
{"applications":[{"key":"sample:1","family":"delivery","geography":"west","level":"mid","events":[{"stage":"confirmed","at":"2026-03-01"},{"stage":"interview","at":"2026-03-23"}]}]}
```

Use prepared, uncertain, sent, confirmed, interview, offer, rejected or withdrawn as observed. Never fabricate missing stages or dates. Without a reliable date, flag a record separately. To use an existing local application ledger, omit events for every key and provide the database with --db. Only the key, stage and date are read. Check the untagged total before drawing conclusions.

```sh
python3 scripts/outcomes.py HISTORY.json --as-of YYYY-MM-DD --window-days 21 --json
python3 scripts/outcomes.py TAGS.json --db JOBS.db --as-of YYYY-MM-DD --window-days 21 --json
```

Choose the time window before seeing outcomes. Compare families only at the same geography and level. The denominator includes every submission observed long enough, even unanswered ones. The first observed send or receipt starts day zero. Count the first recorded interview invitation on or before the window end. Count invitations arriving later separately. Show immature applications, cases with missing starts and pending cases separately. An invitation followed by a rejection remains an invitation.

Report raw counts and uncertainty. Avoid naming a winning strategy from a few cases. Check whether a nearby cutoff reverses the story and report it alongside the original window. Late replies, channel, timing, role scope and referrals can confound differences. Do not infer rejection reasons. Revisit the original career hypothesis. Check separately whether employers replied, which work the candidate actually wants after interviews, and whether the role owns the promised decision. A strong response rate cannot decide personal preference. Identify what the person learned about themselves, what would falsify the market assumption and one truthful change to test in the next comparable batch. Never apply twice to run an experiment.
