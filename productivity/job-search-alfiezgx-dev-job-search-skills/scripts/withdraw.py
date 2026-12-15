#!/usr/bin/env python3
"""Check a disputed contribution and its dependent claims without editing the search."""
import argparse
from datetime import date
import json
from pathlib import Path

import shortlist as sl


def assess(data, claims, as_of):
    """Rescreen with claims removed together. Compare by every original listing key."""
    baseline = sl.evaluate(data, as_of)["rows"]
    bank = sl.evidence_index(data["evidence"])
    ids = [sl.text(value, "claim ID") for value in sl.array(claims, "claim IDs")]
    sl.check(bool(ids) and len(ids) == len(set(ids)), "Provide distinct claim IDs")
    sl.check(all(bank.get(cid) == "verified" for cid in ids),
             "Every selected claim must already have verified support")
    removed = set(ids)
    changed = dict(data, evidence=[
        dict(item, status="unverified") if item["id"].strip() in removed else item
        for item in data["evidence"]])
    revised = sl.evaluate(changed, as_of)["rows"]
    # A duplicate group can have a different representative after a correction.
    # Resolve each row back to its original connected set before diffing.
    group = {}
    for job in data["jobs"]:
        k = sl.key_for(job["key"], "key")
        u = sl.clean_url(job["url"], "url")
        if k in group and u in group and group[k] is group[u]:
            continue
        left = group.get(k, {k})
        right = group.get(u, {u})
        if len(left) < len(right):
            left, right = right, left
        left.update(right)
        for token in right:
            group[token] = left
        group[k] = group[u] = left

    def stable(rows):
        return {id(group[row["key"]]): row for row in rows if row["verdict"] == "shortlist"}

    now, later = stable(baseline), stable(revised)
    sl.check(later.keys() <= now.keys(), "Withdrawing evidence must not add eligible roles")
    return {
        "hypothetical": True,
        "before": [r["key"] for r in now.values()],
        "recheck": [r["key"] for g, r in now.items() if g not in later],
        "still_supported": [now[g]["key"] for g in later],
        "lower_coverage": [now[g]["key"] for g in later if later[g]["coverage"] < now[g]["coverage"]],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("search", type=Path)
    parser.add_argument("claims", nargs="+", help="IDs of all claims relying on the disputed action")
    parser.add_argument("--as-of", help="date of review, defaults to today")
    args = parser.parse_args()
    try:
        data = json.loads(args.search.read_text(encoding="utf-8"), object_pairs_hook=sl.unique_fields)
        on = date.today() if args.as_of is None else sl.day(args.as_of, "--as-of")
        print(json.dumps(assess(data, args.claims, on), indent=2))
    except (ValueError, KeyError, TypeError, RecursionError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
