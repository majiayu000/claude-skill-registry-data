#!/usr/bin/env python3
"""Plan generic searches or audit recorded public results locally. Never fetch URLs."""

import argparse
import hashlib
import json
import re
from collections import Counter, defaultdict, deque
from itertools import product
from pathlib import Path
from urllib.parse import unquote, urlsplit

from shortlist import array, check, clean_url, key_for, record, text, unique_fields


SOURCES = ("employer", "ats", "board", "other", "unknown")
DECISIONS = ("shortlist", "verify", "skip", "tracked")
LABELS = ("positive", "control", "unknown")


def phrase(value, path):
    value = text(value, path)
    check("@" not in value and "://" not in value, f"{path} must omit links and contact details")
    return value


def rotate(lanes):
    """Round-robin, skipping exhausted streams without revisiting their contents."""
    active = deque(iter(lane) for lane in lanes)
    while active:
        lane = active.popleft()
        try:
            item = next(lane)
        except StopIteration:
            continue
        yield item
        active.append(lane)


def plan(data, budget=None):
    record(data, "input", "capabilities sectors geographies outcomes adjacent families hosts context")
    check(budget is None or type(budget) is int and budget > 0, "budget must be a positive integer")

    def terms(name):
        values = []
        seen = set()
        for i, raw in enumerate(array(data.get(name, []), name)):
            value = phrase(raw, f"{name}[{i}]")
            if value.casefold() not in seen:
                values.append(value)
                seen.add(value.casefold())
        return values

    capabilities = terms("capabilities")
    check(capabilities, "Supply at least one capability")
    areas = terms("geographies") or [""]
    sectors = [""] + terms("sectors")
    outcomes, adjacent = terms("outcomes"), terms("adjacent")
    families, hosts = terms("families"), terms("hosts")
    check(not hosts or families, "Supply job families with hosts")
    context = phrase(data["context"], "context") if "context" in data else ""
    check(not context or families, "Supply job families with context")
    for host in hosts:
        check(re.fullmatch(r"[a-z0-9.-]+", host, re.I) and
              urlsplit(public("https://" + host + "/", "host")).hostname == host.lower(),
              "Supply a public host name without a path")
    check(all('"' not in f and "site:" not in f.casefold() for f in families),
          "Supply plain job families without quotes or site filters")

    def work(area):
        for task, sector in product(capabilities, sectors):
            yield ("sector" if sector else "capability", [task, sector, area])

    def focused(area):
        # Shift hosts with each family so a small budget covers both dimensions.
        sites = hosts or [""]
        for offset in range(len(sites)):
            for i, family in enumerate(families):
                host = sites[(i + offset) % len(sites)]
                yield "family", [("site:" + host) if host else "", '"' + family + '"', area, context]

    def by_area(area):
        core = iter(focused(area))
        side = rotate([(("outcome", [term, area]) for term in outcomes),
                       (("adjacent", [term, area]) for term in adjacent), work(area)])
        # Two family searches per exploratory query. Every lane can run out.
        return rotate([core, core, side])

    def full():
        for area in areas:
            yield from work(area)
        for lens, values in (("outcome", outcomes), ("adjacent", adjacent)):
            for term, area in product(values, areas):
                yield lens, [term, area]
        for area in areas:
            yield from focused(area)

    queries, seen = [], set()
    stream = full() if budget is None else rotate(by_area(area) for area in areas)
    for lens, parts in stream:
        query = " ".join(filter(None, (*parts, "jobs")))
        if query.casefold() in seen:
            continue
        queries.append(dict(id=f"q{len(queries) + 1}", query=query, lens=lens))
        seen.add(query.casefold())
        if len(queries) == budget:
            break
    return {"queries": queries}


def public(value, path):
    url = clean_url(value, path)
    # Check fragments and encoded redirects too, even if a tracker would be removed.
    decoded = unquote(unquote(value))
    check(not re.search(r"(?i)(?:token|signature|secret|password|passwd|api.key|apikey|sessionid|"
                        r"[?&#;/](?:key|sig|auth|code|session|pwd|email))\s*=|://[^/\s]*@", decoded),
          f"{path} looks private. Supply a public listing URL")
    return url


def fingerprint(url):
    return hashlib.sha256(url.encode("utf-8")).hexdigest()


def links(item, path):
    url = public(item.get("url"), path + ".url")
    urls = {url}
    for i, value in enumerate(array(item.get("aliases", []), path + ".aliases")):
        urls.add(public(value, f"{path}.aliases[{i}]"))
    return url, urls


def parse_hit(hit, path, query_id, rank):
    record(hit, path, "url source aliases candidate employer_url disposition title duties location")
    source = hit.get("source", "unknown")
    check(source in SOURCES, f"{path}.source must be one of {SOURCES}")
    url, urls = links(hit, path)
    employer = None
    if "employer_url" in hit:
        employer = public(hit["employer_url"], path + ".employer_url")
        urls.add(employer)
    decision = hit.get("disposition", "not_assessed")
    check(decision in (*DECISIONS, "not_assessed"), f"{path}.disposition is invalid")
    candidate = hit.get("candidate")
    check(candidate is None or type(candidate) is bool, f"{path}.candidate must be boolean or null")
    extra = {}
    if "title" in hit:
        title = text(hit["title"], path + ".title")
        check(not re.search(r"(?i)://|\S@\S|(?:token|secret|password|signature)\s*=", title),
              f"{path}.title must be a public heading without contact details or links")
        extra["title"] = title
    if "location" in hit:
        value = text(hit["location"], path + ".location")
        check(len(value) <= 250 and not re.search(r"(?i)://|www\.|@|[=<>]|(?:\d[ ().+-]*){8}", value),
              f"{path}.location needs a public hiring area")
        extra["location"] = value
    if "duties" in hit:
        value = text(hit["duties"], path + ".duties")
        check(len(value) <= 700 and not re.search(
            r"(?i)://|www\.|@|(?:token|secret|password|signature)\s*=|(?:\d[ ().+-]*){8}", value),
              f"{path}.duties needs a short public work description without contact details")
        extra["duties"] = value
    return urls, dict(**extra, query_id=query_id, rank=rank, url=url,
                      source=source, candidate=candidate, employer_url=employer, disposition=decision)


def group_rows(hits):
    # Connect alternate links transitively before interpreting any decisions.
    parent = {}

    def root(link):
        while parent[link] != link:
            parent[link] = parent[parent[link]]
            link = parent[link]
        return link

    for urls, hit in hits:
        for url in urls:
            parent.setdefault(url, url)
        first = root(hit["url"])
        for url in urls:
            parent[root(url)] = first

    groups = {}
    for urls, hit in hits:
        key = root(hit["url"])
        if key not in groups:
            groups[key] = dict(id=f"g{len(groups) + 1}", urls=set(), paths=[])
        groups[key]["urls"].update(urls)
        groups[key]["paths"].append(hit)
    for group in groups.values():
        paths = group["paths"]
        decisions = {p["disposition"] for p in paths} - {"not_assessed"}
        candidates = {p["candidate"] for p in paths} - {None}
        employers = {p["employer_url"] for p in paths} - {None}
        if employers or decisions.intersection(("shortlist", "verify", "tracked")):
            candidates.add(True)
        check(len(candidates) <= 1 and len(decisions) <= 1,
              f"{group['id']} has conflicting assessments. Reconcile duplicate hits")
        check("shortlist" not in decisions or employers,
              f"{group['id']} needs a confirmed employer_url to shortlist")
        group.update(urls=sorted(group["urls"]), employer_urls=sorted(employers),
                     candidate=next(iter(candidates), None),
                     disposition=next(iter(decisions), "not_assessed"))
    return list(groups.values())


def sweep(trace, limit=20, focus=None):
    """Offer untouched links for review. No history, fit scores or inferred vacancies."""
    check(type(limit) is int and limit > 0, "limit must be a positive integer")
    terms = [phrase(t, "focus term").casefold() for t in array([] if focus is None else focus, "focus")]
    report = audit(trace)
    lenses = {q["id"]: q["lens"] for q in report["queries"]}
    bins = {name: [] for name in dict.fromkeys(lenses.values())}
    counts = {name: Counter() for name in bins}
    pending = 0
    skim = []
    untitled = 0
    for q in report["queries"]:
        key = q["status"] if q["status"] != "complete" else ("with_hits" if q["hits"] else "empty")
        counts[q["lens"]][key] += 1
    for g in report["groups"]:
        paths = defaultdict(list)
        for hit in g["paths"]:
            paths[lenses[hit["query_id"]]].append(hit)
        for lens in paths:
            counts[lens]["groups"] += 1
            if g["candidate"] is True:
                counts[lens]["candidates"] += 1
        if g["candidate"] is False or g["disposition"] != "not_assessed":
            continue
        pending += 1
        headings = list(dict.fromkeys(hit["title"] for hit in g["paths"] if "title" in hit))
        matched = sorted({term for term in terms if any(term in h.casefold() for h in headings)})
        untitled += not headings
        if matched:
            preferred = min(g["paths"], key=lambda hit: (
                hit["source"] not in ("employer", "ats"), hit["rank"]))
            skim.append(dict(group=g["id"], headings=headings, matched=matched,
                             url=preferred["url"], source=preferred["source"]))
        for lens, hits in paths.items():
            counts[lens]["pending"] += 1

            def order(hit):
                return (hit["source"] not in ("employer", "ats"), hit["rank"])
            best = min(hits, key=order)
            # Favor unassessed candidates, first-party leads and independent routes.
            rank = (g["candidate"] is not True, order(best)[0], -len(paths), best["rank"])
            row = dict(group=g["id"], lens=lens, routes=list(paths), url=best["url"],
                       source=best["source"], rank=best["rank"], query_id=best["query_id"],
                       headings=headings, matched=matched)
            bins[lens].append((rank, row))
    queues = {}
    for lens, items in bins.items():
        # Alternate topical leads and open exploration, including links with no title.
        ordered = [row for _, row in sorted(items, key=lambda x: x[0])]
        topical = deque(row for row in ordered if row["matched"])
        other = deque(row for row in ordered if not row["matched"])
        queue = deque()
        while topical or other:
            for lane in (topical, other):
                if lane:
                    queue.append(lane.popleft())
        if queue:
            queues[lens] = queue
    seen, review = set(), []
    while queues and len(review) < limit:
        for lens, queue in list(queues.items()):
            while queue and queue[0]["group"] in seen:
                queue.popleft()
            if not queue:
                del queues[lens]
                continue
            row = queue.popleft()
            review.append(row)
            seen.add(row["group"])
            if len(review) == limit:
                break
    fields = ("unrun", "failed", "partial", "empty", "with_hits", "groups", "candidates", "pending")
    coverage = {k: {field: c[field] for field in fields} for k, c in counts.items()}
    return dict(pending=pending, remaining=pending - len(review), coverage=coverage,
                untitled=untitled, skim=skim, review=review)


def checkpoint(group):
    """Explain where a held-out posting last appeared, even when never shortlisted."""
    if group is None:
        return "not-found"
    if group["candidate"] is False:
        return "screened-out"
    if group["disposition"] in ("tracked", "skip", "shortlist"):
        return group["disposition"]
    if group["candidate"] is None:
        return "not-reviewed"
    if not group["employer_urls"]:
        return "unconfirmed"
    return "review"


def evaluate(groups, labels):
    """Match only after grouping. Held-out aliases cannot join or relabel results."""
    record(labels, "labels", "roles")
    index = {url: g["id"] for g in groups for url in g["urls"]}
    by_id = {g["id"]: g for g in groups}
    totals = {label: dict(total=0, hits=0, candidates=0, confirmed=0, shortlisted=0)
              for label in LABELS}
    rows, seen, ids, used = [], set(), set(), set()
    for i, role in enumerate(array(labels.get("roles"), "roles")):
        path = f"roles[{i}]"
        record(role, path, "id label url aliases")
        rid = key_for(role.get("id"), path + ".id")
        label = role.get("label")
        check(label in (*LABELS, "submitted"), f"{path}.label is invalid")
        if label == "submitted":
            label = "unknown"
        _, urls = links(role, path)
        matches = {index[url] for url in urls if url in index}
        check(len(matches) <= 1, f"{path} matches multiple groups. Check identities")
        check(rid not in ids and not seen.intersection(urls) and not used.intersection(matches),
              f"{path} repeats a role")
        seen.update(urls)
        ids.add(rid)
        used.update(matches)
        group = by_id.get(next(iter(matches), None))
        count = totals[label]
        count["total"] += 1
        if group:
            count["hits"] += 1
            count["candidates"] += group["candidate"] is True
            count["confirmed"] += bool(group["employer_urls"])
            count["shortlisted"] += group["disposition"] == "shortlist"
        rows.append(dict(id=rid, label=label, group=group and group["id"],
                         checkpoint=checkpoint(group)))
    return dict(**totals, roles=rows)


def audit(trace, labels=None):
    record(trace, "input", "queries suppressed")
    blocked = array(trace.get("suppressed", []), "suppressed")
    check(all(isinstance(x, str) and re.fullmatch("[0-9a-f]{64}", x) for x in blocked),
          "Expected private listing fingerprints")
    blocked = set(blocked)
    queries, hits, ids = [], [], set()
    for i, query in enumerate(array(trace.get("queries"), "queries")):
        path = f"queries[{i}]"
        record(query, path, "id lens query hits status scan")
        qid = key_for(query.get("id"), path + ".id")
        check(qid not in ids, f"{path}.id repeats a query ID")
        ids.add(qid)
        results = array(query.get("hits", []), path + ".hits")
        status = query.get("status", "complete" if "hits" in query else "unrun")
        check(status in ("failed", "partial", "complete", "unrun") and
              (status in ("complete", "partial")) == ("hits" in query),
              f"{path} requires hits only for complete or partial searches")
        queries.append(dict(id=qid, status=status, lens=phrase(query.get("lens"), path + ".lens"),
                            query=phrase(query.get("query"), path + ".query"),
                            hits=len(results) if "hits" in query else None))
        if "scan" in query:
            scan = query["scan"]
            record(scan, path + ".scan",
                   "failed_boards partial unverified_zero errors ignored_settings upstream_scanned "
                   "upstream_skipped upstream_filtered upstream_duplicates capHit stoppedByOutage "
                   "resumed domainFilterActive unreachableBoards rateLimitedBoards cappedBoards "
                   "postingsDroppedNoDate postingsFilteredBlacklist companiesScanned "
                   "companiesAvailable unhealthy_sources parked")
            check(status == "partial" and all(type(v) in (int, bool) and v >= 0 for v in scan.values()),
                  "Keep filtered scan counts separate from complete searches")
            queries[-1]["scan"] = scan
        for j, hit in enumerate(results):
            hits.append(parse_hit(hit, f"{path}.hits[{j}]", qid, j + 1))
    groups = group_rows(hits)
    check(not blocked or not any(fingerprint(url) in blocked for g in groups for url in g["urls"]),
          "Reconcile a suppressed listing before combining traces")
    counts = dict(queries=len(queries), run=sum(q["hits"] is not None for q in queries),
                  zero=sum(q["status"] == "complete" and q["hits"] == 0 for q in queries), raw=len(hits), unique=len(groups),
                  candidates=sum(g["candidate"] is True for g in groups),
                  confirmed=sum(bool(g["employer_urls"]) for g in groups),
                  dispositions=dict(Counter(g["disposition"] for g in groups)))
    report = dict(counts=counts, queries=queries, groups=groups,
                  completion=dict(Counter(q["status"] for q in queries)),
                  unfinished=[q["id"] for q in queries if q["status"] != "complete"])
    if labels is not None:
        report["evaluation"] = evaluate(groups, labels)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("plan", "audit", "sweep"))
    parser.add_argument("file", type=Path)
    parser.add_argument("--budget", type=int, help="Rotate planned queries within this total")
    parser.add_argument("--focus", action="append", help="Generic work term for sweep (repeatable)")
    parser.add_argument("--limit", type=int, help="Maximum unreviewed links for sweep (default 20)")
    parser.add_argument("--labels", type=Path, help="Held-out labels for audit only")
    parser.add_argument("--json", action="store_true", help="JSON is the default")

    def read(path):
        data = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_fields)
        check(isinstance(data, dict), "Supply a JSON object")
        return data

    args = parser.parse_args()
    if args.budget is not None and args.action != "plan":
        parser.error("--budget is available only for plan")
    if (args.limit is not None or args.focus) and args.action != "sweep":
        parser.error("--limit and --focus are available only for sweep")
    if args.action != "audit" and args.labels:
        parser.error("--labels is available only after discovery")
    try:
        data = read(args.file)
        if args.action == "sweep":
            report = sweep(data, 20 if args.limit is None else args.limit, args.focus)
        else:
            report = plan(data, args.budget) if args.action == "plan" else audit(data)
        if args.labels:
            report["evaluation"] = evaluate(report["groups"], read(args.labels))
    except (ValueError, OSError, RecursionError) as exc:
        parser.error(str(exc))
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
