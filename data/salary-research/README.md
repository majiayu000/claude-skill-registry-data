# Advertised salary research

Compare employer pay ranges by role, currency and pay period. Use only with supplied job data or an explicit request for The Jobs API.

## Try the local example

From this directory, use Python 3.10 or newer. The command below requires no credentials and makes no network requests.

```sh
python3 scripts/pay.py < assets/example.json
```

USD 25 per hour and CAD 25 per hour belong in different groups. A USD 52,000 annual salary belongs in another group even if dividing it by assumed hours would yield 25.

## Check duplicates and missing pay

Compare the [five synthetic rows](assets/five-rows.json) with the [expected result](assets/five-rows.expected.json).

```sh
python3 scripts/pay.py < assets/five-rows.json
```

ID 1 appears twice, leaving four distinct ads. ID 4 has no pay and is excluded. ID 3 says “from $24” and counts only as a floor. The two complete offers are $20 to $30 and a fixed $26 per hour. Their median lower bound is $23 and median upper bound is $28, both in USD. The fixed offer is one of the two complete offers.

## References

- [Instructions and source selection](SKILL.md)
- [Worked input and interpretation](references/workflow.md)
- [Comparable pay units](references/evidence.md)
- [Report layout](references/reporting.md)
