#!/usr/bin/env python3
"""Find which evidence questions could change a shortlist, and which claims support it."""

import argparse
from collections import defaultdict
from datetime import date
from itertools import combinations
import json
from pathlib import Path

import shortlist


MAX_QUESTIONS = 32


def _questions(plan, evidence):
    shortlist.record(plan, "plan", "questions")
    items = shortlist.array(plan.get("questions"), "questions")
    shortlist.check(len(items) <= MAX_QUESTIONS, f"Use at most {MAX_QUESTIONS} questions")
    questions, seen = {}, set()
    for i, item in enumerate(items):
        path = f"questions[{i}]"
        shortlist.record(item, path, "id claim ask")
        qid = shortlist.text(item.get("id"), path + ".id")
        claim = shortlist.text(item.get("claim"), path + ".claim")
        ask = shortlist.text(item.get("ask"), path + ".ask")
        shortlist.check(qid not in questions, f"{path}.id duplicates {qid}")
        shortlist.check(claim not in seen, f"{path}.claim duplicates {claim}")
        shortlist.check(evidence.get(claim) == "unverified",
                        f"{path}.claim must reference an unverified evidence ID")
        questions[qid] = dict(id=qid, claim=claim, ask=ask)
        seen.add(claim)
    return questions


def _aliases(jobs, rows):
    """Keep the original display key if scoring selects another copy of a vacancy."""
    links = defaultdict(set)
    for job in jobs:
        key = shortlist.key_for(job["key"], "key")
        url = shortlist.clean_url(job["url"], "url")
        links[key].add(url)
        links[url].add(key)
    aliases = {}
    for row in rows:
        pending = [row["key"]]
        while pending:
            node = pending.pop()
            if node not in aliases:
                aliases[node] = row["key"]
                pending.extend(links[node])
    return aliases


def _effects(search, rows, evidence, questions, as_of):
    """Only rescreen a listing for changes to evidence it actually cites."""
    aliases = _aliases(search["jobs"], rows)
    copies = defaultdict(list)
    for job in search["jobs"]:
        copies[aliases[shortlist.key_for(job["key"], "key")]].append(job)
    by_id = {item["id"].strip(): item for item in search["evidence"]}
    gains = {ids: set() for size in (1, 2) for ids in combinations(sorted(questions), size)}
    losses = defaultdict(set)

    for row in rows:
        key = row["key"]
        if row["verdict"] in ("skip", "tracked"):
            continue
        candidates = set(gains)
        for job in copies[key]:
            refs = {ref.strip() for req in job["requirements"] for ref in req.get("evidence", [])}

            def passes(changes, status):
                # Leave sources intact. The original scorer decides whether to give credit.
                items = [dict(by_id[ref], status=status) if ref in changes else by_id[ref]
                         for ref in refs]
                result = shortlist.evaluate({"jobs": [job], "evidence": items}, as_of)
                return result["rows"][0]["verdict"] == "shortlist"

            if row["verdict"] == "shortlist":
                for ref in refs:
                    if evidence[ref] == "verified" and not passes({ref}, "unverified"):
                        losses[ref].add(key)
                continue

            # A group qualifies only when every copy passes independently. Unrelated
            # questions share the same local result, including the unchanged case.
            outcomes = {}
            for ids in tuple(candidates):
                changes = frozenset(questions[i]["claim"] for i in ids) & refs
                if changes not in outcomes:
                    outcomes[changes] = passes(changes, "verified")
                if not outcomes[changes]:
                    candidates.remove(ids)
            if not candidates:
                break
        if row["verdict"] == "verify":
            for ids in candidates:
                gains[ids].add(key)
    return gains, losses


def analyse(search, plan, as_of: date):
    """Compare independent scenarios against one immutable baseline."""
    rows = shortlist.evaluate(search, as_of)["rows"]
    evidence = shortlist.evidence_index(search["evidence"])
    questions = _questions(plan, evidence)
    baseline = [r["key"] for r in rows if r["verdict"] == "shortlist"]
    gains, losses = _effects(search, rows, evidence, questions, as_of)
    pairs = []
    for ids, new in gains.items():
        if len(ids) == 1:
            questions[ids[0]].update(gain=len(new), new_jobs=sorted(new))
        else:
            joint = new - gains[(ids[0],)] - gains[(ids[1],)]
            pairs.append(dict(ids=list(ids), gain=len(new), new_jobs=sorted(new),
                              joint_only=sorted(joint)))

    ranked = sorted(questions.values(), key=lambda q: (-q["gain"], q["id"]))
    pairs.sort(key=lambda p: (-p["gain"], p["ids"]))
    best = None
    if ranked and ranked[0]["gain"]:
        first = ranked[0]
        best = dict(ids=[first["id"]], gain=first["gain"], new_jobs=first["new_jobs"],
                    joint_only=[])
    if pairs and pairs[0]["gain"] > (best["gain"] if best else 0):
        best = pairs[0]

    withdrawals = [dict(claim=claim, loss=len(lost), lost_jobs=sorted(lost))
                   for claim, lost in losses.items()]
    withdrawals.sort(key=lambda w: (-w["loss"], w["claim"]))
    return dict(as_of=as_of.isoformat(), baseline=baseline,
                hypothetical=dict(questions=ranked, pairs=pairs, best=best, withdrawals=withdrawals))


def _print(report):
    baseline, scenarios = report["baseline"], report["hypothetical"]
    print(f"Current shortlist ({report['as_of']}) · {len(baseline)}")
    print(", ".join(baseline) or "None")
    print("\nHypothetical only. No evidence or decisions have changed.")
    best = scenarios["best"]
    if best:
        print(f"Best if supported: {' + '.join(best['ids'])} +{best['gain']} "
              f"({', '.join(best['new_jobs'])})")
        if best["joint_only"]:
            print("Requires both answers:", ", ".join(best["joint_only"]))
    else:
        print("No single question or pair would add a job.")
    for q in scenarios["questions"]:
        print(f"  {q['id']} [{q['claim']}] {q['ask']}")
        print(f"    +{q['gain']} alone · {', '.join(q['new_jobs']) or 'none'}")
    print("\nIf one verified claim were withdrawn")
    for item in scenarios["withdrawals"]:
        print(f"  {item['claim']}  -{item['loss']}  {', '.join(item['lost_jobs'])}")
    if not scenarios["withdrawals"]:
        print("  No current role would leave the shortlist.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("search", type=Path, metavar="SEARCH.json")
    parser.add_argument("plan", type=Path, metavar="PLAN.json")
    parser.add_argument("--as-of", required=True, metavar="YYYY-MM-DD")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    try:
        search, plan = [json.loads(p.read_text(encoding="utf-8"),
                                   object_pairs_hook=shortlist.unique_fields)
                        for p in (args.search, args.plan)]
        report = analyse(search, plan, shortlist.day(args.as_of, "--as-of"))
    except (ValueError, OSError, RecursionError) as exc:
        parser.error(str(exc))
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        _print(report)


if __name__ == "__main__":
    main()
