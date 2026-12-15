#!/usr/bin/env python3
"""Evaluate supplied vacancy checks and evidence links locally, without network access."""

import argparse
import json
import re
from datetime import date
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

# Keep ref. On some boards it is the only vacancy ID. Identical job keys
# still merge even when their referral values differ.
TRACKING = {"gclid", "fbclid", "gh_src", "source", "trk", "referrer", "trackingid"}
PRIVATE = {"access_token", "api_key", "password", "signature", "x-amz-signature", "sig", "token"}
ORDER = {"shortlist": 0, "verify": 1, "skip": 2, "tracked": 3}


def check(condition, message):
    if not condition:
        raise ValueError(message)


def text(value, path):
    check(isinstance(value, str) and value.strip() and value.isprintable(),
          f"{path} must be nonempty single-line text")
    return value.strip()


def record(value, path, fields):
    check(isinstance(value, dict), f"{path} must be an object")
    unknown = value.keys() - set(fields.split())
    check(not unknown, f"{path} has unknown fields {sorted(unknown)}")


def array(value, path):
    check(isinstance(value, list), f"{path} must be an array")
    return value


def key_for(value, path):
    key = text(value, path).lower()
    check(re.fullmatch(r"[a-z0-9][a-z0-9_.:-]{0,127}", key),
          f"{path} must match [a-z0-9][a-z0-9_.:-]{{0,127}} ignoring case")
    return key


def day(value, path):
    if isinstance(value, str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        try:
            return date.fromisoformat(value)
        except ValueError:
            pass
    raise ValueError(f"{path} must be a calendar date in YYYY-MM-DD format")


def clean_url(value, path):
    """Keep job IDs and hash routes. Never follow links or check hosts over the network."""
    url = text(value, path)
    error = f"{path} must be an absolute HTTPS URL with a public domain and no credentials"
    check(not re.search(r'[\s\\<>"`]|%(?![a-f\d]{2})|%(?:[01][a-f\d]|7f)', url, re.I), error)
    try:
        parts = urlsplit(url)
        host = parts.hostname or ""
        valid = parts.port in (None, 443) and parts.username is None
    except ValueError:
        raise ValueError(error) from None
    check(valid and parts.scheme == "https" and parts.netloc.lower() in (host, host + ":443")
          and len(host) <= 253 and "." in host and host.rsplit(".", 1)[1].isalpha()
          and not host.endswith((".localhost", ".local", ".internal"))
          and all(re.fullmatch(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?", label)
                  for label in host.split(".")), error)
    params = parse_qsl(parts.query, keep_blank_values=True)
    check(not any(name.lower() in PRIVATE for name, _ in params),
          f"{path} looks private or signed. Supply a public listing URL")
    query = [(name, val) for name, val in params
             if name.lower() not in TRACKING and not name.lower().startswith("utm_")]
    fragment = parts.fragment
    if fragment.lower() in {"apply", "details", "description", "top"}:
        fragment = ""
    return urlunsplit(("https", host, parts.path.rstrip("/") or "/",
                       urlencode(sorted(query)), fragment))


def evidence_index(items):
    evidence = {}
    for i, item in enumerate(array(items, "evidence")):
        path = f"evidence[{i}]"
        record(item, path, "id claim source status")
        eid = text(item.get("id"), path + ".id")
        check(eid not in evidence, f"{path}.id duplicates {eid}")
        text(item.get("claim"), path + ".claim")
        status = item.get("status")
        check(status in ("verified", "unverified", "inferred"),
              f"{path}.status must be verified, unverified or inferred")
        source = item.get("source")
        check(source is None or isinstance(source, str), f"{path}.source must be text")
        evidence[eid] = "missing source" if status == "verified" and not (source and source.strip()) else status
    return evidence


def score(job, path, evidence, as_of, max_age_days):
    record(job, path, "key company role url checked open excluded gates requirements")
    row = {name: text(job.get(name), f"{path}.{name}") for name in ("company", "role")}
    row["key"] = key_for(job.get("key"), path + ".key")
    row["url"] = clean_url(job.get("url"), path + ".url")
    blockers, checks = [], []
    check(type(job.get("excluded", False)) is bool, f"{path}.excluded must be true or false")
    if job.get("excluded"):
        blockers.append("Excluded by preference")
    is_open = job.get("open")
    check(is_open is None or type(is_open) is bool, f"{path}.open must be true, false or null")
    if is_open is False:
        blockers.append("Listing closed")
    elif is_open is None:
        checks.append("Confirm the listing is open")
    if job.get("checked") is None:
        checks.append("Missing listing check date")
    else:
        age = (as_of - day(job["checked"], path + ".checked")).days
        if age < 0:
            checks.append("Check date is in the future")
        elif age > max_age_days:
            checks.append(f"Recheck listing last checked {age} days ago")

    gates = job.get("gates", {})
    check(isinstance(gates, dict), f"{path}.gates must be an object")
    if not gates:
        checks.append("Confirm hard constraints")
    for name, outcome in gates.items():
        text(name, path + ".gates name")
        check(outcome in ("pass", "fail", "unknown"),
              f"{path}.gates.{name} must be pass, fail or unknown")
        if outcome == "fail":
            blockers.append(f"Failed gate: {name}")
        elif outcome == "unknown":
            checks.append(f"Check gate: {name}")

    matched, gaps, seen, ignored = set(), [], set(), set()
    earned = possible = 0
    for i, req in enumerate(array(job.get("requirements"), path + ".requirements")):
        field = f"{path}.requirements[{i}]"
        record(req, field, "need weight must evidence")
        need = text(req.get("need"), field + ".need")
        identity = " ".join(need.casefold().split())
        check(identity not in seen, f"{field}.need repeats {need}")
        seen.add(identity)
        weight, must = req.get("weight", 1), req.get("must", False)
        check(type(weight) is int and weight > 0, f"{field}.weight must be a positive integer")
        check(type(must) is bool, f"{field}.must must be true or false")
        possible += weight
        hits = set()
        for ref in array(req.get("evidence", []), field + ".evidence"):
            eid = text(ref, field + ".evidence ID")
            check(eid in evidence, f"{field}.evidence references unknown ID {eid}")
            if evidence[eid] == "verified":
                hits.add(eid)
            else:
                ignored.add(eid)
        if hits:
            matched.update(hits)
            earned += weight
        else:
            gaps.append(need)
            if must:
                checks.append(f"Verify required skill or experience: {need}")
    if not earned:
        checks.append("No verified, sourced matches" if possible else "Identify job requirements")
    coverage = (200 * earned + possible) // (2 * possible) if possible else 0
    verdict = "skip" if blockers else "verify" if checks else "shortlist"
    reasons = blockers + checks + [f"Verified evidence covers {earned}/{possible} points"]
    if ignored:
        reasons.append("No credit for " + ", ".join(f"{k} ({evidence[k]})" for k in sorted(ignored)))
    return dict(row, verdict=verdict, coverage=coverage, matched=sorted(matched), gaps=gaps,
                reasons=reasons)


def evaluate(data, as_of: date, max_age_days: int = 7):
    """Return one decision per connected group of keys and canonical vacancy URLs."""
    check(type(as_of) is date, "as_of must be a date")
    check(type(max_age_days) is int and max_age_days >= 0, "max age must be a nonnegative integer")
    record(data, "input", "evidence jobs tracked")
    evidence = evidence_index(data.get("evidence"))
    tracked = {key_for(key, f"tracked[{i}]")
               for i, key in enumerate(array(data.get("tracked", []), "tracked"))}
    groups, aliases = {}, {}
    for i, job in enumerate(array(data.get("jobs"), "jobs")):
        row = score(job, f"jobs[{i}]", evidence, as_of, max_age_days)
        key = row["key"]
        if key in tracked:
            row["verdict"] = "tracked"
            row["reasons"].insert(0, "Already in tracker")
        # Join both sides when a later listing bridges two existing groups.
        ids = {key, row["url"]}
        members = [row]
        for group_id in {aliases[a] for a in ids if a in aliases}:
            old_ids, old_members = groups.pop(group_id)
            ids.update(old_ids)
            members.extend(old_members)
        groups[i] = ids, members
        aliases.update(dict.fromkeys(ids, i))

    rows = []
    for _, members in groups.values():
        # Keep the most restrictive decision. Never pool claims across duplicate ads.
        row = min(members, key=lambda r: (-ORDER[r["verdict"]], r["coverage"], r["key"], r["url"]))
        if len(members) > 1:
            row["reasons"].append(f"Combined {len(members)} duplicate listings")
        rows.append(row)
    rows.sort(key=lambda r: (ORDER[r["verdict"]], -r["coverage"], r["key"]))
    return {"rows": rows}


def unique_fields(pairs):
    result = {}
    for name, value in pairs:
        check(name not in result, f"Duplicate JSON property {name!r}")
        result[name] = value
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, metavar="FILE.json")
    parser.add_argument("--as-of", required=True, metavar="YYYY-MM-DD")
    parser.add_argument("--max-age-days", default=7, type=int)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    try:
        data = json.loads(args.file.read_text(encoding="utf-8"), object_pairs_hook=unique_fields)
        report = evaluate(data, day(args.as_of, "--as-of"), args.max_age_days)
    except (ValueError, OSError, RecursionError) as exc:
        parser.error(str(exc))
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return
    print("Coverage measures the share of weighted requirements backed by verified evidence.")
    for row in report["rows"]:
        print(f"\n{row['verdict'].upper()}  {row['coverage']}%  {row['company']} — {row['role']} [{row['key']}]")
        print(row["url"])
        print("  " + "\n  ".join(row["reasons"]))
        print("  Matched:", ", ".join(row["matched"]) or "none")
        print("  Gaps:", ", ".join(row["gaps"]) or "none")


if __name__ == "__main__":
    main()
