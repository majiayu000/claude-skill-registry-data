#!/usr/bin/env python3
"""Join a frozen discovery trace to private assessments, then evaluate held-out roles."""

import argparse
from collections import Counter
import json
from pathlib import Path

from assessment import assess
from market import LABELS, audit, evaluate, public
from shortlist import array, check, unique_fields


def review(trace, assessments, labels=None):
    report = audit(trace)
    index = {url: g for g in report["groups"] for url in g["urls"]}
    # A previous disposition may contain application history. Compute the screen
    # independently, without using it as a label or as a shortcut to eligibility.
    rows, seen = {}, set()
    for data in array(assessments, "assessments"):
        result = assess(data)
        key = result["key"]
        check(key not in seen, "Duplicate assessment key")
        seen.add(key)
        url = public(data["employer"]["url"], "employer.url")
        group = index.get(url)
        check(group is not None, "Assessment absent from discovery. Check the URL or verified aliases")
        gid = group["id"]
        check(gid not in rows, f"{gid} has multiple assessments")
        check(group["candidate"] is not False, f"{gid} was marked as noise")
        # Remove only the effect of prior contact, never a constraint or closed listing.
        independent = assess(dict(data, history="new"))
        if result["gates"].get("listing") == "pass":
            check(url in group["employer_urls"], f"{gid} needs a confirmed employer URL")
        rows[gid] = dict(group=gid, key=key, fit=result["fit"], gaps=result["gaps"],
                         eligibility=result["eligibility"], screen=independent["action"],
                         screen_priority=independent["priority"], priority=result["priority"],
                         priority_basis=result["priority_basis"],
                         history=result["history"], action=result["action"])
    summary = dict(trace=report["counts"], assessed=len(rows),
                   unassessed_groups=len(report["groups"]) - len(rows),
                   actions=dict(Counter(r["action"] for r in rows.values())),
                   priorities=dict(Counter(r["priority"] for r in rows.values() if r["priority"])),
                   rows=list(rows.values()))
    if labels is not None:
        totals = {k: dict(reference=0, found=0, assessed=0, supported=0, passed_screen=0,
                          review_now=0) for k in LABELS}
        for item in evaluate(report["groups"], labels)["roles"]:
            t = totals[item["label"]]
            t["reference"] += 1
            t["found"] += item["group"] is not None
            row = rows.get(item["group"])
            if row:
                t["assessed"] += 1
                t["supported"] += row["fit"] in ("direct", "transfer")
                t["passed_screen"] += row["screen"] == "review"
                t["review_now"] += row["action"] == "review"
        summary["held_out"] = totals
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trace", type=Path)
    parser.add_argument("assessments", type=Path)
    parser.add_argument("--labels", type=Path)
    args = parser.parse_args()

    def read(path):
        return json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_fields)

    try:
        result = review(read(args.trace), read(args.assessments),
                        read(args.labels) if args.labels else None)
        print(json.dumps(result, indent=2, ensure_ascii=False))
    except (ValueError, OSError, RecursionError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
