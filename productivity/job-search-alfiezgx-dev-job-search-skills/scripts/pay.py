#!/usr/bin/env python3
"""Compare annual gross base pay with supplied employer postings offline."""

import argparse
from collections import defaultdict
import json
from pathlib import Path
import re
from statistics import median

import assessment
from market import public
from shortlist import array, check, day, evidence_index, key_for, record, text, unique_fields


WINDOW_DAYS = 90
MIN_EMPLOYERS = 3
COMMON = "key company market function level currency basis"
BASE = "annual_gross_base"


def parse(row, path, *, role=False):
    extra = "target floor scope_proof" if role else "kind source checked low high"
    record(row, path, COMMON + " " + extra)
    item = dict(row, key=key_for(row.get("key"), path + ".key"))
    for name in ("company", "market", "function", "level", "basis"):
        value = row.get(name)
        if value is not None:
            value = " ".join(text(value, path + "." + name).casefold().split())
        item[name] = None if value in ("unknown", "unspecified", "n/a", "?") else value
    check(item["company"], f"{path} needs a known company")
    if item["market"] in ("remote", "global", "worldwide", "anywhere"):
        item["market"] = None
    code = text(row.get("currency"), path + ".currency")
    check(re.fullmatch("[A-Z]{3}", code) and code != "XXX", f"{path} needs a currency code")
    item["currency"] = code
    for name in (("target", "floor") if role else ("low", "high")):
        amount = row.get(name)
        if name == "target" and isinstance(amount, list):
            check(len(amount) == 2 and all(type(n) is int and n > 0 for n in amount)
                  and amount[0] <= amount[1], f"{path}.target needs an ordered pair of whole amounts")
            continue
        check(amount is None or type(amount) is int and amount > 0,
              f"{path}.{name} must be a positive whole amount or null")
        item[name] = amount
    if not role:
        if item["low"] and item["high"]:
            check(item["low"] <= item["high"], f"{path} has a reversed range")
        if item.get("source") is not None:
            item["source"] = public(item["source"], path + ".source")
        if item.get("checked") is not None:
            item["checked"] = day(item["checked"], path + ".checked")
    return item


def mismatch(role, row, as_of):
    if row.get("kind") != "employer":
        return "unverified_source_type"
    if not row.get("source") or not row.get("checked"):
        return "missing_source_or_date"
    age = (as_of - row["checked"]).days
    if not 0 <= age <= WINDOW_DAYS:
        return "future" if age < 0 else "stale"
    if not row["low"] or not row["high"]:
        return "incomplete_range"
    if row["basis"] != BASE or role["basis"] != BASE:
        return "basis"
    for field in ("currency", "market", "function", "level"):
        if not role[field] or role[field] != row[field]:
            return field
    return None


def collect(role, observations, as_of):
    """Collapse reposts, quarantine conflicting identities, give each employer one vote."""
    excluded, candidates = {}, []
    by_key, by_source = defaultdict(set), defaultdict(set)
    for i, row in enumerate(observations):
        reason = mismatch(role, row, as_of)
        if reason:
            excluded[i] = reason
            continue
        candidates.append((i, row))
        by_key[row["key"]].add((row["company"], row["low"], row["high"]))
        by_source[row["source"]].add(row["key"])

    bad = {key for key, quotes in by_key.items() if len(quotes) > 1}
    for keys in by_source.values():
        if len(keys) > 1:
            bad.update(keys)
    if any(company != role["company"] for company, _, _ in by_key[role["key"]]):
        bad.add(role["key"])

    def order(pair):
        row = pair[1]
        return -row["checked"].toordinal(), row["key"], row["source"]

    selected = {}
    for i, row in sorted(candidates, key=order):
        company = row["company"]
        if row["key"] in bad:
            excluded[i] = "conflicting_evidence"
        elif company == role["company"] and row["key"] != role["key"]:
            excluded[i] = "same_employer"
        elif company in selected:
            excluded[i] = "duplicate" if row["key"] == selected[company]["key"] else "same_employer"
        else:
            selected[company] = dict(key=row["key"], company=company, source=row["source"],
                                     checked=row["checked"].isoformat(), band=[row["low"], row["high"]])
    own = selected.pop(role["company"], None)
    status = "available" if own else "conflict" if role["key"] in bad else "unknown"
    audit = [dict(index=i, reason=excluded[i]) for i in sorted(excluded)]
    return status, own, list(selected.values()), audit


def overlap(left, right):
    if left and right:
        low, high = max(left[0], right[0]), min(left[1], right[1])
        if low <= high:
            return [low, high]
    return None


def comparison(target, status, band, sources):
    position = "unset" if target is None else "unknown"
    if band and target is not None:
        low, high = target if isinstance(target, list) else (target, target)
        if high < band[0]:
            position = "below"
        elif low > band[1]:
            position = "above"
        elif low < band[0] or high > band[1]:
            position = "partial"
        else:
            position = "inside"
    return dict(status=status, band=band, target_position=position, sources=sources)


def benchmark(target, peers):
    bands = [row["band"] for row in peers]
    if len(bands) < MIN_EMPLOYERS:
        return comparison(target, "insufficient", None, peers)
    # A majority must cover at least one common point before summarising the sample.
    if not any(sum(lo <= x <= hi for lo, hi in bands) > len(bands) / 2 for x, _ in bands):
        return comparison(target, "conflict", None, peers)
    return comparison(target, "available", [median(side) for side in zip(*bands)], peers)


def guidance(role, employer, market, gate):
    if gate == "fail":
        return "The published ceiling misses a hard condition. Hold unless the budget changes."
    target = role["target"]
    lower = target[0] if isinstance(target, list) else target
    if lower and role["floor"] and lower < role["floor"]:
        return "Resolve the conflict between your target and private minimum before quoting."
    if employer["status"] == "conflict":
        return "Resolve the conflicting employer figures for this opening before quoting."
    if not employer["band"]:
        return "Ask for the approved annual base range for this location and level before quoting."
    if gate == "unknown":
        return "Confirm the starting base meets your requirement before relying on the range."
    position = employer["target_position"]
    if position == "partial":
        return "Only part of the target overlaps the posting. Discuss the overlap and check flexibility."
    if position == "below":
        return "Avoid anchoring below the posted minimum. Ask how starting pay is set."
    if position == "above":
        return "Ask whether the budget or level is flexible before quoting above the ceiling."
    if position == "unset":
        return "Ask how the employer places new hires within this range."
    if market["status"] == "conflict" or market["target_position"] in ("above", "below", "partial"):
        return "The target fits this posting. Check scope and placement against the mixed peer evidence."
    if not role.get("scope_proof"):
        return "The target fits the posting. Establish comparable responsibilities before arguing placement."
    return "Consider the target for discussion. Explain the matched responsibility and ask about placement."


def assess(data, as_of):
    record(data, "input", "roles observations evidence")
    evidence = evidence_index(data.get("evidence", []))
    rows = array(data.get("observations", []), "observations")
    observations = [parse(row, f"observations[{i}]") for i, row in enumerate(rows)]
    roles = array(data.get("roles"), "roles")
    check(roles, "Supply at least one role")
    results, seen = [], set()
    for i, raw in enumerate(roles):
        path = f"roles[{i}]"
        role = parse(raw, path, role=True)
        key, target, floor = role["key"], role["target"], role["floor"]
        check(key not in seen, f"{path} repeats a role key")
        seen.add(key)
        for ref in array(role.get("scope_proof", []), path + ".scope_proof"):
            check(evidence.get(text(ref, path + ".scope_proof ID")) == "verified",
                  f"{path} needs verified, sourced scope evidence")
        status, own, peers, excluded = collect(role, observations, as_of)
        band = own["band"] if own else None
        employer = comparison(target, status, band, [own] if own else [])
        market = benchmark(target, peers)
        gate = None
        if floor is not None:
            gate = "unknown"
            if band and floor > band[1]:
                gate = "fail"
            elif band and floor <= band[0]:
                gate = "pass"
        result = dict(key=key, company=raw["company"].strip(), currency=role["currency"],
                      basis=role["basis"], market=role["market"],
                      employer=employer, benchmark=market, excluded=excluded,
                      public_overlap=overlap(band, market["band"]),
                      guidance=guidance(role, employer, market, gate))
        if gate:
            result["floor_gate"] = gate
        results.append(result)
    return dict(as_of=as_of.isoformat(), window_days=WINDOW_DAYS, min_employers=MIN_EMPLOYERS,
                review_only=True, roles=results)


def attach(data, report):
    """Produce a private assessment input, preserving all prior blockers and the frozen criteria."""
    key = assessment.assess(data)["key"]
    employer = data["employer"]
    rows = [r for r in report["roles"] if r["key"] == key]
    check(len(rows) == 1, "Supply the pay role matching this assessment")
    row = rows[0]
    check(" ".join(row["company"].casefold().split()) ==
          " ".join(employer["company"].casefold().split()), "Check the employer identity")
    url = public(employer["url"], "employer.url")
    check(all(q["source"] == url for q in row["employer"]["sources"]),
          "Reconcile the pay source with the original listing")
    gates = dict(data.get("gates", {}))
    if "floor_gate" in row:
        # Never clear a previously unresolved or failed check by attaching a range.
        priority = ("pass", "unknown", "fail")
        gates["pay"] = max(gates.get("pay", "pass"), row["floor_gate"], key=priority.index)
    return dict(data, gates=gates)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--as-of", required=True, metavar="YYYY-MM-DD")
    parser.add_argument("--assessment", type=Path, help="Emit private assessment input with a pay gate")
    args = parser.parse_args()
    try:
        data = json.loads(args.file.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_fields)
        result = assess(data, day(args.as_of, "--as-of"))
        if args.assessment:
            raw = json.loads(args.assessment.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_fields)
            result = attach(raw, result)
        print(json.dumps(result, indent=2))
    except (ValueError, OSError, OverflowError, RecursionError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
