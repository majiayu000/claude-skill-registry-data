#!/usr/bin/env python3
"""Append one saved public job board page to a search trace. Never fetch URLs."""

import argparse
import json
import re
import sys
from html import unescape
from pathlib import Path
from urllib.parse import parse_qsl, unquote, urlsplit

import market
from shortlist import array, check, key_for, text, unique_fields


# Only read public headings, primary locations and listing URLs. No applyUrl fallback.
FIELDS = {
    "ashby": ("title", "jobUrl", ("location",)),
    "greenhouse": ("title", "absolute_url", ("location", "name")),
    "lever": ("text", "hostedUrl", ("categories", "location")),
}


def listed(row):
    """Honor explicit visibility restrictions even on a public board."""
    for name, value in row.items():
        field = name.lower().replace("_", "").removeprefix("is")
        if field in ("listed", "published", "public", "external", "active", "open") and value is not True:
            return False
        if field in ("private", "internal", "hidden", "unlisted", "confidential", "internalonly",
                     "draft", "archived", "closed", "deleted", "expired") and value is not False:
            return False
        if field in ("visibility", "status", "state") and (
                not isinstance(value, str) or value.strip().lower() not in
                ("listed", "published", "public", "external", "live", "open", "active")):
            return False
    return True


def next_page(snapshot):
    if not isinstance(snapshot, dict):
        return False
    for obj in (snapshot, snapshot.get("meta"), snapshot.get("pagination")):
        if isinstance(obj, dict) and any(value for name, value in obj.items() if
                name.lower().replace("_", "") in ("hasmore", "hasnextpage", "nextcursor", "nextpage", "next")):
            return True
    return False


def page(provider, snapshot):
    """Return rows and the number missing from the source total, if supplied."""
    if provider == "lever":
        rows = array(snapshot, "Supply the ungrouped Lever JSON list. The response")
        check(not any(isinstance(row, dict) and "postings" in row for row in rows),
              "Supply Lever postings without a grouping filter")
        return rows, 0
    check(isinstance(snapshot, dict) and listed(snapshot)
          and not snapshot.get("error") and not snapshot.get("errors"),
          "Supply a public jobs response without errors")
    rows = array(snapshot.get("jobs"), "jobs")
    meta = snapshot.get("meta", {})
    check(isinstance(meta, dict), "Check the snapshot metadata")
    total = meta.get("total", len(rows))
    check(type(total) is int and total >= len(rows), "Check the reported board total")
    return rows, total - len(rows)


def heading(value):
    value = text(value, "heading")
    decoded = unescape(unquote(unquote(value)))
    check(decoded.isprintable() and not re.search(
        r"(?i)@|://|www\.|[<>]|(?:token|secret|password|signature|api.key|session|auth|email)\s*="
        r"|(?:\d[ .()+-]*){9,}", decoded), "Unsafe heading")
    return value


def listing(value):
    """Keep simple HTTPS detail links and public job IDs. Leave other routes for manual review."""
    url = market.public(value, "listing")
    parts = urlsplit(url)
    path = unquote(unquote(parts.path))
    check(not parts.hostname.endswith((".lan", ".corp", ".home", ".private", ".intranet", ".onion"))
          and not parts.fragment and not re.search(r"(?i)#apply$", value.strip())
          and re.fullmatch(r"[/\w.,~+-]+", path) and "//" not in path
          and not re.search(r"(?i)/(?:\.{1,2}|apply|applications?|login|private|internal|redirect|form)(?:/|$)", path),
          "Unsafe listing route")
    params = parse_qsl(parts.query, keep_blank_values=True)
    job_keys = ("gh_jid", "id", "jobid", "job_id", "postingid", "posting_id", "ref")
    check(path != "/" or any(k.lower() in job_keys for k, _ in params), "Missing job route")
    for name, val in params:
        check(name.lower() in (*job_keys, "locale", "lang") and re.fullmatch(r"[\w.~+-]+", val),
              "Unsupported listing parameters")
    return url


def hit_for(provider, row):
    title_key, link_key, location_keys = FIELDS[provider]
    title = heading(row.get(title_key))
    location = row
    for name in location_keys:
        location = location.get(name) if isinstance(location, dict) else None
    hit = dict(url=listing(row.get(link_key)), title=title, source="ats")
    if location:
        hit["location"] = heading(location)
    return hit


def external(snapshot):
    """Read an already filtered Career-Ops result. Never process notes, paths or applicant data."""
    check(isinstance(snapshot, dict) and listed(snapshot), "Supply a public scan export")
    stats = {}
    if "version" in snapshot:
        check(snapshot["version"] == "careerops.scan.receipt@1" and "offers" not in snapshot,
              "Unsupported or ambiguous scan receipt")
        urls = array(snapshot.get("added_urls"), "added_urls")
        for key in ("failed_boards", "partial", "unverified_zero", "errors", "ignored_settings"):
            stats[key] = len(array(snapshot.get(key, []), key))
        for key in ("scanned", "skipped", "filtered", "duplicates"):
            count = snapshot.get(key, 0)
            check(type(count) is int and count >= 0, "Invalid scan count")
            stats["upstream_" + key] = count
        check(snapshot.get("added", len(urls)) == len(urls), "Truncated scan receipt")
        return "watch", [dict(url=url) for url in urls], stats

    rows = array(snapshot.get("offers"), "offers")
    check("added_urls" not in snapshot and not snapshot.get("stoppedEarly") and
          snapshot.get("postingsKept", len(rows)) == len(rows), "Incomplete or ambiguous ATS export")
    for key in ("capHit", "stoppedByOutage", "resumed", "domainFilterActive"):
        stats[key] = bool(snapshot.get(key))
    for key in ("unreachableBoards", "rateLimitedBoards", "cappedBoards", "postingsDroppedNoDate",
                "postingsFilteredBlacklist", "companiesScanned", "companiesAvailable"):
        count = snapshot.get(key, 0)
        check(type(count) is int and count >= 0, "Invalid ATS count")
        stats[key] = count
    states = snapshot.get("datasetStatus", {})
    check(isinstance(states, dict), "Invalid dataset status")
    stats["unhealthy_sources"] = sum(state != "ok" for state in states.values())
    stats["parked"] = len(array(snapshot.get("parkedSources", []), "parkedSources"))
    return "full", rows, stats


def import_board(provider, snapshot, query_id, trace=None, *, coverage=None):
    """Return a new trace and aggregate diagnostics. Keep repeated paths for market.audit."""
    check(provider in (*FIELDS, "career-ops"), "Unknown board provider")
    check(coverage in (None, "complete", "partial"), "Invalid coverage")
    qid = key_for(query_id, "query ID")
    if trace is None:
        trace = {"queries": []}
    try:
        prior = market.audit(trace)
    except ValueError:
        raise ValueError("Check the existing market trace") from None
    check(all(q["id"] != qid for q in prior["queries"]), "Use a new query ID for each page")
    seen = {url for group in prior["groups"] for url in group["urls"]}

    lens, mode, diagnostics = provider, None, {}
    suppressed = set(trace.get("suppressed", []))
    if provider == "career-ops":
        check(coverage != "complete", "Filtered exports cannot establish full coverage")
        mode, rows, diagnostics = external(snapshot)
        lens += "-" + mode
        missing = 0
        # A conflicting copy must not restore a blocked listing.
        if mode == "full":
            for row in rows:
                if isinstance(row, dict) and (row.get("blacklisted") is not False or not listed(row)):
                    try:
                        suppressed.add(market.fingerprint(listing(row.get("url"))))
                    except ValueError:
                        pass
    else:
        rows, missing = page(provider, snapshot)
    # Propagate suppression across previously verified aliases. Redact only this
    # derived trace, leaving any frozen discovery trace and prior decisions intact.
    previous = []
    redacted = 0
    if suppressed:
        for group in prior["groups"]:
            keys = {market.fingerprint(url) for url in group["urls"]}
            if keys & suppressed:
                suppressed.update(keys)
    for old in trace["queries"]:
        if suppressed and "hits" in old:
            keep = [h for h in old["hits"]
                    if market.fingerprint(market.public(h["url"], "url")) not in suppressed]
            if len(keep) < len(old["hits"]):
                redacted += len(old["hits"]) - len(keep)
                old = dict(old, hits=keep, status="partial")
        previous.append(old)
    hits = []
    hidden = duplicates = 0
    for row in rows:
        if not isinstance(row, dict):
            continue
        if not listed(row) or (mode == "full" and row.get("blacklisted") is not False):
            hidden += 1
            continue
        try:
            if mode:
                url = listing(row.get("url"))
                hit = dict(url=url, source="other")
                if mode == "full":
                    hit["title"] = heading(row.get("title"))
                    if row.get("location"):
                        hit["location"] = heading(row["location"])
            else:
                hit = hit_for(provider, row)
            if suppressed and market.fingerprint(hit["url"]) in suppressed:
                hidden += 1
                continue
            market.parse_hit(hit, "hit", qid, len(hits) + 1)
        except ValueError:
            continue
        duplicates += hit["url"] in seen
        seen.add(hit["url"])
        hits.append(hit)

    skipped = len(rows) - len(hits)
    partial = (mode or next_page(snapshot) or coverage == "partial"
               or (provider == "lever" and coverage is None))
    status = "partial" if partial or missing or skipped else "complete"
    description = "filtered export" if mode else "public board"
    query = dict(id=qid, lens=lens, query=f"{lens} {description} {qid}",
                 status=status, hits=hits)
    stats = dict(rows=len(rows), imported=len(hits), skipped=skipped, nonpublic=hidden,
                 duplicates=duplicates, truncated=missing, status=status)
    if mode:
        query["scan"] = diagnostics
        stats.update(diagnostics)
    result = {"queries": [*previous, query]}
    if suppressed:
        result["suppressed"] = sorted(suppressed)
    if redacted:
        stats["redacted_prior"] = redacted
    return result, stats


def read(path):
    try:
        return json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_fields)
    except (OSError, ValueError, RecursionError):
        raise ValueError("Check local files for unreadable, truncated or duplicate JSON") from None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("provider", choices=(*FIELDS, "career-ops"))
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--id", required=True, help="Unique, nonpersonal page ID")
    parser.add_argument("--trace", type=Path, help="Earlier market trace to extend")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--partial", dest="coverage", action="store_const", const="partial",
                       help="Record a known coverage gap")
    group.add_argument("--complete", dest="coverage", action="store_const", const="complete",
                       help="Confirm pagination was checked (Lever defaults to partial)")
    args = parser.parse_args()
    try:
        trace = read(args.trace) if args.trace else {"queries": []}
        check(isinstance(trace, dict), "Supply a market trace object")
        result, stats = import_board(args.provider, read(args.snapshot), args.id, trace,
                                     coverage=args.coverage)
    except ValueError as exc:
        parser.error(str(exc))
    print(" ".join(f"{key}={value}" for key, value in stats.items()), file=sys.stderr)
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
