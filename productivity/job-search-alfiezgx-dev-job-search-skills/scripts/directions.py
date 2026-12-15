#!/usr/bin/env python3
"""Check career hypotheses against supplied episodes, choices, market signals and jobs."""

import argparse
import json
from pathlib import Path

import shortlist
from shortlist import array, check, day, key_for, record, text

KINDS = ("use", "budget", "hiring", "pitch", "reversal")
ROUTE_FIELDS = ("id problem episodes preference preference_source jobs alternative question "
                "change signals experiment reconsider")


def demand(items, as_of, days):
    """Count underlying origins rather than headlines. A reversal requires review."""
    origins, adverse, excluded = set(), set(), []
    sources = {}
    weak = False
    for i, item in enumerate(array(items, "signals")):
        path = f"signals[{i}]"
        record(item, path, "kind origin at source detail")
        origin = key_for(item.get("origin"), path + ".origin")
        source = text(item.get("source"), path + ".source")
        if "://" in source:
            source = shortlist.clean_url(source, path + ".source")
        canonical = " ".join(source.casefold().split())
        check(sources.setdefault(canonical, origin) == origin,
              f"{path} repeats a source under different origins")
        text(item.get("detail"), path + ".detail")
        kind = item.get("kind")
        check(kind in KINDS, f"{path}.kind must be one of {KINDS}")
        age = (as_of - day(item.get("at"), path + ".at")).days
        if age < 0 or age > days:
            excluded.append({"index": i, "reason": "future" if age < 0 else "old"})
        elif kind == "reversal":
            adverse.add(origin)
        elif kind in ("use", "budget"):
            origins.add(origin)
        else:
            weak = True
    if adverse:
        status = "challenged"
    elif len(origins) >= 2:
        status = "multiple-origins"
    elif origins:
        status = "one-origin"
    else:
        status = "indirect-only" if weak else "unknown"
    return dict(status=status, supporting=sorted(origins), contrary=sorted(adverse),
                excluded=excluded)


def episodes(items, evidence):
    """An episode is a bundle of necessary claims. Count only complete bundles."""
    seen, claimed, supported, unresolved = set(), set(), set(), []
    for i, item in enumerate(array(items, "episodes")):
        path = f"episodes[{i}]"
        record(item, path, "id evidence")
        label = key_for(item.get("id"), path + ".id")
        check(label not in seen, f"{path}.id repeats a single episode")
        seen.add(label)
        refs = array(item.get("evidence"), path + ".evidence")
        check(refs, f"{path} needs at least one source claim")
        keys = set()
        for value in refs:
            eid = text(value, path + ".evidence ID")
            check(eid in evidence, f"{path} cites unknown evidence")
            check(eid not in claimed, f"{path} reuses a claim in this route")
            keys.add(eid)
            claimed.add(eid)
        missing = sorted(key for key in keys if evidence[key] != "verified")
        if missing:
            unresolved.append(dict(episode=label, check=missing))
        else:
            supported.update(keys)
    count = len(seen) - len(unresolved)
    status = "repeated" if count > 1 else "single-example" if count else "unproven"
    return dict(status=status, count=count, check=unresolved, usable=sorted(supported))


def compare(search, plan, as_of, signal_days=180):
    """Keep factual support, preference, outlook and current screening independent."""
    check(type(signal_days) is int and signal_days >= 0, "Invalid signal review interval")
    record(plan, "plan", "routes")
    rows = {r["key"]: r for r in shortlist.evaluate(search, as_of)["rows"]}
    evidence = shortlist.evidence_index(search["evidence"])
    reports = {}
    for i, route in enumerate(array(plan.get("routes"), "routes")):
        path = f"routes[{i}]"
        record(route, path, ROUTE_FIELDS)
        rid = key_for(route.get("id"), path + ".id")
        check(rid not in reports, f"{path}.id repeats a route")
        for field in ("problem", "alternative", "question", "change", "experiment", "reconsider"):
            text(route.get(field), path + "." + field)
        pref = route.get("preference")
        check(pref in ("seek", "open", "avoid", "unknown"), f"{path}.preference invalid")
        if pref != "unknown" or "preference_source" in route:
            text(route.get("preference_source"), path + ".preference_source")
        skill = episodes(route.get("episodes"), evidence)
        market = demand(route.get("signals"), as_of, signal_days)
        jobs, bridges = {}, []
        for raw in array(route.get("jobs"), path + ".jobs"):
            key = key_for(raw, path + ".jobs")
            check(key in rows, f"{path} needs an existing deduplicated job key")
            check(key not in jobs, f"{path} duplicates a job key")
            row = rows[key]
            common = sorted(set(skill["usable"]).intersection(row["matched"]))
            jobs[key] = dict(screen=row["verdict"], overlap=common)
            if row["verdict"] == "shortlist" and common:
                bridges.append(key)
        if pref == "avoid":
            action = "exclude"
        elif not skill["count"]:
            action = "test-skill"
        elif pref == "unknown":
            action = "check-preference"
        elif bridges:
            action = "review-fit"
        elif any(v["screen"] == "verify" and v["overlap"] for v in jobs.values()):
            action = "check-requirements"
        else:
            action = "explore"
        reports[rid] = dict(problem=route["problem"], ability=skill, preference=pref,
                            market=market, jobs=jobs, next_step=action,
                            review=sorted(bridges) if action == "review-fit" else [],
                            recheck_outlook=market["status"] != "multiple-origins")
    # If one position is mapped to both a desired and a refused activity,
    # withhold it until that conflict is resolved. Preserve the original screen.
    refused = {key for route in reports.values() if route["preference"] == "avoid"
               for key in route["jobs"]}
    for route in reports.values():
        conflict = sorted(refused.intersection(route["jobs"]))
        route["conflicts"] = conflict if route["preference"] != "avoid" else []
        route["review"] = [key for key in route["review"] if key not in refused]
        if route["next_step"] == "review-fit" and not route["review"]:
            route["next_step"] = "resolve-conflict"
    return {"as_of": as_of.isoformat(), "routes": reports}


def changes(before, after):
    """Compare two candidate-specific assessments at one review date."""
    old, new = before["routes"], after["routes"]
    result = {}
    for key in sorted(old.keys() | new.keys()):
        if key not in old or key not in new:
            result[key] = {"route": "added" if key in new else "retired"}
            continue
        revised = [k for k in ("problem", "ability", "preference", "market", "jobs", "conflicts")
                   if old[key][k] != new[key][k]]
        gained = sorted(set(new[key]["review"]) - set(old[key]["review"]))
        lost = sorted(set(old[key]["review"]) - set(new[key]["review"]))
        if revised or gained or lost or old[key]["next_step"] != new[key]["next_step"]:
            result[key] = dict(changed=revised, added_to_review=gained, removed_from_review=lost,
                               previous_step=old[key]["next_step"], next_step=new[key]["next_step"])
    return result


def read_files(paths, as_of, days):
    data = [json.loads(p.read_text(encoding="utf-8-sig"), object_pairs_hook=shortlist.unique_fields)
            for p in paths]
    return compare(*data, as_of, days)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("search", type=Path)
    parser.add_argument("plan", type=Path)
    parser.add_argument("--as-of", required=True, metavar="YYYY-MM-DD")
    parser.add_argument("--signal-days", default=180, type=int)
    parser.add_argument("--before", nargs=2, type=Path, metavar=("OLD_SEARCH", "OLD_PLAN"),
                        help="compare two private snapshots of this search on the same review date")
    args = parser.parse_args()
    try:
        as_of = day(args.as_of, "--as-of")
        result = read_files([args.search, args.plan], as_of, args.signal_days)
        if args.before:
            before = read_files(args.before, as_of, args.signal_days)
            result["changes"] = changes(before, result)
    except (ValueError, OSError, RecursionError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
