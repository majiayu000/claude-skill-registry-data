#!/usr/bin/env python3
"""Compare recorded interviews over equal follow-up windows. Local, read-only."""

import argparse
from collections import defaultdict
from contextlib import closing
from datetime import date
import json
from math import sqrt
from pathlib import Path
import re
import sqlite3


STAGES = ("prepared", "uncertain", "sent", "confirmed", "interview", "offer",
          "rejected", "withdrawn")
OUTCOMES = STAGES[4:]
TAGS = ("geography", "level", "family")
SMALL = 10


def day(value):
    if not isinstance(value, str) or not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
        raise ValueError("Dates must use YYYY-MM-DD")
    try:
        return date.fromisoformat(value)
    except ValueError:
        raise ValueError("Invalid calendar date") from None


def unique_fields(pairs):
    data = dict(pairs)
    if len(data) != len(pairs):
        raise ValueError("Duplicate JSON field")
    return data


def tag(value):
    if not isinstance(value, str) or not re.fullmatch(r"[A-Za-z][A-Za-z_-]{0,31}", value):
        raise ValueError("Use a short public category code with letters, - or _")
    return value.lower()


def ledger_events(path):
    history = defaultdict(list)
    uri = Path(path).expanduser().resolve().as_uri() + "?mode=ro"
    with closing(sqlite3.connect(uri, uri=True)) as db:
        for key, stage, at in db.execute("SELECT key, stage, at FROM events ORDER BY id"):
            history[key].append({"stage": stage, "at": at})
    return history


def milestones(events, as_of):
    """Keep the first observation per stage. Preserve input order on tied dates."""
    if not isinstance(events, list) or not events:
        raise ValueError("Each application needs dated events")
    observed = []
    for event in events:
        if not isinstance(event, dict) or set(event) != {"stage", "at"}:
            raise ValueError("Events require only stage and at")
        if event["stage"] not in STAGES:
            raise ValueError("Unknown observation stage")
        at = day(event["at"])
        if at <= as_of:
            observed.append((at, event["stage"]))
    first = {}
    previous = None
    for at, stage in sorted(observed, key=lambda event: event[0]):
        if previous and previous != stage and (
            previous in ("rejected", "withdrawn") or STAGES.index(previous) > STAGES.index(stage)
        ):
            raise ValueError("Conflicting stages. Check the key and observation dates")
        first.setdefault(stage, at)
        previous = stage
    return first


def interval(hits, n):
    """Wilson score interval for the observed interview fraction."""
    z = 1.959963984540054
    p = hits / n
    center = (hits + z**2 / 2) / (n + z**2)
    radius = z * sqrt(n * p * (1 - p) + z**2 / 4) / (n + z**2)
    return [max(0.0, center - radius), min(1.0, center + radius)]


def summarize(family, timelines, window):
    counts = dict.fromkeys(("mature", "immature", "pending", *OUTCOMES, "later_interview"), 0)
    for age, elapsed in timelines:
        if age < window:
            counts["immature"] += 1
            continue
        counts["mature"] += 1
        within = [stage for stage, days in elapsed.items() if days <= window]
        counts["pending"] += not within
        for stage in within:
            counts[stage] += 1
        counts["later_interview"] += elapsed.get("interview", 0) > window
    n, hits = counts["mature"], counts["interview"]
    return dict(counts, family=family, small_sample=n < SMALL,
                interview_rate=hits / n if n else None,
                interval_95=interval(hits, n) if n else None)


def report(data, as_of, window_days=21, db=None):
    if type(window_days) is not int or window_days < 1:
        raise ValueError("Use a positive whole number of days")
    if as_of > date.today():
        raise ValueError("The observation cutoff cannot be in the future")
    if not isinstance(data, dict) or set(data) != {"applications"} or not isinstance(data["applications"], list):
        raise ValueError("Expected an object with an applications array")
    history = ledger_events(db) if db is not None else None
    fields = {"key", *TAGS} if history is not None else {"key", *TAGS, "events"}
    seen = set()
    cohorts = defaultdict(lambda: defaultdict(list))
    stats = dict.fromkeys(("applications", "drafts", "uncertain", "missing_start", "submitted",
                           "confirmed", "immature", "mature", "pending", *OUTCOMES), 0)
    for index, row in enumerate(data["applications"], 1):
        try:
            if not isinstance(row, dict) or set(row) != fields:
                raise ValueError("Expected only " + ", ".join(sorted(fields)))
            key = row["key"]
            if not isinstance(key, str) or not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_.:-]{0,127}", key):
                raise ValueError("Invalid application key")
            key = key.lower()
            if key in seen:
                raise ValueError("Duplicate application key. Combine its observations")
            seen.add(key)
            geography, level, family = (tag(row[name]) for name in TAGS)
            if history is not None and key not in history:
                raise ValueError("No matching ledger key")
            first = milestones(history[key] if history is not None else row["events"], as_of)
        except ValueError as exc:
            raise ValueError(f"Application {index}. {exc}") from None
        if not first:
            continue
        stats["applications"] += 1
        for stage in ("confirmed", *OUTCOMES):
            stats[stage] += stage in first
        start = first.get("sent") or first.get("confirmed")
        outcomes = {stage: first[stage] for stage in OUTCOMES if stage in first}
        if start is None:
            bucket = "missing_start" if outcomes else "uncertain" if "uncertain" in first else "drafts"
            stats[bucket] += 1
            continue
        age = (as_of - start).days
        stats["submitted"] += 1
        stats["immature" if age < window_days else "mature"] += 1
        stats["pending"] += not outcomes
        elapsed = {stage: (at - start).days for stage, at in outcomes.items()}
        cohorts[geography, level][family].append((age, elapsed))

    if history is not None:
        stats["untagged"] = sum(any(day(e["at"]) <= as_of for e in events)
                                for key, events in history.items() if key not in seen)
    groups = []
    for (geography, level), by_family in sorted(cohorts.items()):
        rows = [summarize(family, timelines, window_days)
                for family, timelines in sorted(by_family.items())]
        matched = sum(row["mature"] > 0 for row in rows) >= 2
        groups.append(dict(geography=geography, level=level, matched=matched, families=rows))
    notes = [
        "Only submissions observed for the full window enter the interview denominator.",
        "Pending means no interview, offer, explicit rejection or withdrawal recorded by that cutoff.",
        "Milestones overlap. Silence never counts as rejection.",
        "95% Wilson intervals describe sampling uncertainty only. Timing, referrals and missing records can bias comparisons.",
        "These counts cannot explain a rejection or predict an interview.",
    ]
    if any(row["small_sample"] for group in groups for row in group["families"]):
        notes.append(f"Small sample below {SMALL} mature submissions. Avoid ranking families.")
    if not any(group["matched"] for group in groups):
        test = "Collect a full window for two families in the same geography and level before comparing."
    else:
        test = ("Try alternating two truthful opening bullets within one family, geography and level. "
                "Log the version actually sent, keep the channel steady and recheck after equal follow-up.")
    return dict(as_of=as_of.isoformat(), window_days=window_days, stats=stats, groups=groups,
                notes=notes, next_test=test)


def display(result):
    print("Observed through", result["as_of"])
    print("  ".join(f"{key}={value}" for key, value in result["stats"].items()))
    print(f"By day {result['window_days']} after send or receipt")
    for group in result["groups"]:
        print(group["geography"], "/", group["level"],
              "— matched families" if group["matched"] else "— no matched comparison")
        for row in group["families"]:
            rate = "no mature submissions"
            if row["mature"]:
                lo, hi = row["interval_95"]
                rate = (f"{row['interview']}/{row['mature']} interviews "
                        f"({row['interview_rate']:.1%}, 95% Wilson {lo:.1%}–{hi:.1%})")
            print(" ", row["family"], rate, " small sample" if row["small_sample"] else "")
            print("   ", "  ".join(f"{k}={row[k]}" for k in
                                   ("pending", "rejected", "offer", "withdrawn", "later_interview", "immature")))
    for note in result["notes"]:
        print(note)
    print("Next test —", result["next_test"])


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="private applications or ledger tags JSON")
    parser.add_argument("--db", type=Path, help="read observations from an existing ledger")
    parser.add_argument("--as-of", required=True, help="observation cutoff YYYY-MM-DD")
    parser.add_argument("--window-days", type=int, default=21)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    try:
        data = json.loads(args.input.expanduser().read_text(encoding="utf-8"), object_pairs_hook=unique_fields)
        result = report(data, day(args.as_of), args.window_days, args.db)
    except (OSError, sqlite3.Error, UnicodeError, RecursionError, json.JSONDecodeError):
        parser.error("Cannot read the input JSON or application ledger. Check paths and formats")
    except ValueError as exc:
        parser.error(str(exc))
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        display(result)


if __name__ == "__main__":
    main()
