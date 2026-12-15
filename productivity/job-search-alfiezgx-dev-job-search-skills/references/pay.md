# Check the salary for each role

Use the person's language. Answer a narrow salary question directly. Use one row per distinct vacancy, even at the same employer. Start with the verdict on their proposed figure and the most useful next move. Keep all private notes out of application materials.

## Work in conversation

1. **Identify the amount.** Distinguish a private walk-away minimum, a desired target and the exact figure the person has approved for a particular draft. Preserve ranges as ranges. Confirm currency, location, hours and whether the question concerns annual gross base or the entire package. If unclear, show the conditional reading and ask one question only if needed and welcome.
2. **Check the specific budget.** Find the official posting and applicable hiring range for this requisition, level and pay zone. Cite the URL and date checked. For remote work use the actual employing location. Keep different zones separate. Treat an unassigned zone, broad career ladder, conflicting recruiter statement, “up to” or “from” figure as unresolved. Retain any useful bound in prose. Distinguish an offer from a posted range.
3. **Check independent alternatives.** Use public search terms about the work, level and market only. Look for current employer postings matching decision ownership, team scope, field, location and hours. Read the actual salary terms. Record included sources, dates, distinct employer count and material exclusions. Use transparent surveys as separate context with population and data period. Keep copied posts, estimates and anonymous anecdotes out of the posting benchmark. If offline, use supplied evidence and state what remains unverified.
4. **Compare like with like.** Keep pre-tax guaranteed base separate from commission, on-target earnings (OTE), bonuses, allowances, equity, employer contributions and take-home pay. For monthly quotes verify how many payments are guaranteed and what each includes. Explain any arithmetic and preserve the original units. Keep contractor day rates, part-time and hourly work separate. Do not assume billable days, convert across currencies or pool markets.
5. **Explain placement.** Cite one verified example of comparable ownership and the strongest scope gap. A person who rescheduled school visits can argue for scheduling experience. That alone cannot justify a premium for managing staff. Never price a person from prior salary, personal attributes, educational prestige, years alone or a CV match score. Rejections without employer feedback do not show that salary caused the rejection.

## Give the next move

- Below the posted minimum, flag possible underpricing and ask how new hires enter the range. Inside, explain what supports the target and where the evidence runs out. Above, give the gap to the ceiling and check flexibility or leveling. Keep a stretch preference separate from a hard constraint. A market comparison cannot establish this employer's budget.
- Without a target, use the posted range as the starting point. With credible matching evidence, describe where the ranges overlap and what would justify discussing that part. Avoid picking a midpoint just to fill a field. With mixed evidence, report both signals and the unresolved check.
- Carry a stated hard minimum into the [assessment](assessment-format.md) as `gates.pay`. Fail if the posted ceiling falls short. Pass this range check if the entire range meets the minimum. Otherwise leave it unknown pending confirmation. Preserve independent blockers. Never print the private minimum, treat it as an opening bid or silently lower a target.
- For an uncertain budget, offer wording such as “Could you share the approved annual base range for this location and level, and how you determine starting pay?” For a supported and explicitly approved draft, try “Given my experience with [specific responsibility], I’m targeting [currency and amount] in annual gross base. How does that fit your hiring range?” Keep numeric-only fields for the applicant when a figure is unapproved. Never send, enter or submit anything.

## Optional offline check

Build private UTF-8 JSON yourself. Run `python3 scripts/pay.py /private/path/pay.json --as-of YYYY-MM-DD` from the skill folder. The script checks supplied records only. Review the sources, role identity, candidate claims and scope yourself. This fictional example has one employer and no peers.

```json
{
  "roles": [{
    "key": "museum:visits:42", "company": "Fictional Orchard Museum",
    "market": "North Quay", "function": "school visits", "level": "coordinator",
    "currency": "GBP", "basis": "annual_gross_base", "target": 37000
  }],
  "observations": [{
    "key": "museum:visits:42", "company": "Fictional Orchard Museum",
    "market": "North Quay", "function": "school visits", "level": "coordinator",
    "currency": "GBP", "basis": "annual_gross_base", "low": 34000, "high": 38000,
    "kind": "employer", "source": "https://jobs.example.org/museum/42",
    "checked": "2026-04-19"
  }]
}
```

- Reuse stable role keys across files. Use the same key for every copy of a posting. Normalize employer aliases, labor markets, levels and functions before comparing. Set unresolved dimensions to null. Use an uppercase three-letter currency and positive integer amounts in whole currency units. Reserve `annual_gross_base` for a full-time employee's gross annual base. Keep other bases in their own terms.
- Add optional `target` and private `floor` separately to each role. For supported claims use `scope_proof`, a list of IDs from a top-level [evidence array](format.md) with verified sources. Use a single target amount or an ordered two-number array. Keep an ambiguous basis in prose. The report omits private amounts and claims. Treat even the result as private. It grants no authorization.
- Append one observation per pay band. Use `kind` of `employer` only after checking a current official posting at the supplied public HTTPS `source`. Record the check date, both endpoints and the exact pay zone. Set both endpoints equal for a fixed salary. An exact job key and company identify the employer quote. Inspect `excluded` by zero-based observation index and reason.
- Keep observations checked 0–90 days before the comparison date, with the same market, function, level, currency and basis. Refresh before relying on them. Quarantine inconsistent amounts for one key or one canonical source assigned to multiple keys within a group. For peers, exclude the hiring employer. Count each other employer once using its most recently checked posting, breaking ties by key then URL.
- Read `employer` and `benchmark` separately. Each shows sources and whether the target falls below, inside or above its band. Require at least three other employers with a strict majority of ranges sharing a point. Otherwise withhold the benchmark. Report the median of lows and median of highs as a descriptive summary of those postings. Never present it as a guaranteed offer, market percentile or representative population estimate. The window and sample rules are screening choices. Use `floor_gate` only when a hard minimum exists.

For a range target, `partial` means some but not all of it lies within the comparison band. Discuss the overlap in private and flag the unsupported end. For example, a £36–40k target against £34–38k overlaps at £36–38k. With a simultaneous £37k private floor, only £37–38k meets both preferences. An actual starting offer remains unresolved. The script's `public_overlap` is the intersection of the employer and peer bands only. It never incorporates the private minimum or target. Where a posting reports annual pay without defining base, retain the stated range as context and verify the components before using it as guaranteed base.

## Carry a hard floor through review

Run the following command only when you have both private inputs. Redirect to a fresh private file. The result contains personal assessment evidence.

```sh
python3 scripts/pay.py pay.json --as-of YYYY-MM-DD --assessment assessment.json > checked.json
python3 scripts/assessment.py assess checked.json
```

Check the role key, company, exact listing URL, location and pay basis. The helper validates the first three when a band is available. It keeps existing failures and unknown gates. A desired target alone never eliminates a role. Reconcile stale gates against new sources explicitly. Use the checked assessment for batch review and final handoff. If data is missing, keep a binding minimum unresolved. A pass here confirms only that the quoted range meets the minimum. Verify the actual offer separately.
