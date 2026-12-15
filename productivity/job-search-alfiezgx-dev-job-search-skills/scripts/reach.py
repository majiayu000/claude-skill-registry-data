#!/usr/bin/env python3
"""Turn private route decisions and separate public vocabulary into a local search plan."""

import argparse
from collections import defaultdict
from datetime import date
import json
from pathlib import Path
import re

import interview
import market
from shortlist import array, check, day, key_for, record, unique_fields


def term(raw):
    value = " ".join(market.phrase(raw, "public term").split())
    check(len(value) <= 90 and not re.search(
        r'(?i)www\.|[<>":=/\\]|(?:\d[ ().+-]*){5}|\b\w+\.\w{2,}\b', value),
          "Use short generic public terms without operators, identifiers or links")
    return value


def terms(values, required=True):
    result = list(dict.fromkeys(term(x) for x in array(values, "terms")))
    check(result or not required, "Supply at least one public term")
    return result


def active_paths(spec, snapshot, today):
    record(spec, "map", "geographies hosts paths order")
    _, routes = interview.snapshot(snapshot)
    check(0 <= (today - day(snapshot["as_of"], "as_of")).days <= 7,
          "Review current constraints and date the snapshot before planning")
    # Age checks from their original observation date, even on a recent snapshot.
    _, current = interview.snapshot(dict(snapshot, as_of=today.isoformat()))
    for rid, state in routes.items():
        state["access"] = current[rid]["access"]
        state["future"] = current[rid]["future"]
    geos = terms(spec.get("geographies"))
    hosts = array(spec.get("hosts", []), "hosts")
    # Reuse the public host checks and forbid user-controlled search operators.
    market.plan(dict(capabilities=["work"], families=["work"], hosts=hosts), 1)
    paths, seen, held = [], set(), []
    for obj in array(spec.get("paths"), "paths"):
        record(obj, "path", "route families work adjacent context signals areas cautions")
        rid = key_for(obj.get("route"), "route")
        check(rid in routes and rid not in seen, "Unknown or duplicate route")
        seen.add(rid)
        state = routes[rid]
        if interview.disposition(state) == "set-aside":
            held.append(rid)
            continue
        areas = terms(obj.get("areas", geos))
        check(set(areas) <= set(geos), "Use only requested areas")
        signals = [terms(g) for g in array(obj.get("signals"), "signals")]
        check(len(signals) >= 2, "Use at least two distinct work concepts per route")
        concepts = [set(word.casefold() for word in group) for group in signals]
        check(sum(map(len, concepts)) == len(set().union(*concepts)),
              "Use one concept group per term")
        paths.append(dict(route=rid, areas=areas, families=terms(obj.get("families")),
                          work=terms(obj.get("work")), adjacent=terms(obj.get("adjacent", []), False),
                          context=term(obj["context"]) if "context" in obj else "",
                          signals=signals, cautions=terms(obj.get("cautions", []), False),
                          **{k: state[k] for k in interview.STATES}))
    check(seen == routes.keys(), "Map every route, even if set aside")
    paths.sort(key=lambda p: (p["want"] != "yes", p["can"] not in ("demonstrated", "transfer"),
                              p["future"] == "adverse"))
    families = list(market.rotate(path["families"] for path in paths))
    order = terms(spec.get("order", []), False)
    order = list(dict.fromkeys(order + families))
    for path in paths:
        path["families"].sort(key=order.index)
        path["order"] = order
    return geos, hosts, paths, held


def variants(p, area, hosts, offset):
    """Cover both conventional families and the underlying work, with and without site filters."""
    sites = hosts or [""]
    families = p["families"]

    for step in range(len(sites)):
        for family in families:
            index = p["order"].index(family)
            host = sites[(index + step) % len(sites)]
            parts = [("site:" + host) if host else "", '"' + family + '"', area, p["context"], "jobs"]
            yield "family", " ".join(filter(None, parts)), (step, index)
    # Scope the first work searches to hiring sites. Preserve a broader pass for other employers.
    for j, (lens, words) in enumerate(market.rotate([
            (("work", work) for work in p["work"]),
            (("adjacent", task + " " + p["context"]) for task in p["adjacent"])])):
        host = sites[(offset + j) % len(sites)]
        if host:
            yield lens, f"site:{host} {words.strip()} {area} jobs", (j, 0)
        yield "wide", f"{words.strip()} {area} jobs", (j, 1)
    for j, family in enumerate(families):
        yield "wide", f"{family} {area} jobs", (j, 2)


def schedule(geos, hosts, paths, prior, budget):
    seen = {q["query"].casefold(): q for q in prior["queries"]}
    serials = {q["id"] for q in prior["queries"]}
    issued, cells, lanes = [], [], defaultdict(list)
    for area in geos:
        for j, path in enumerate(paths):
            if area not in path["areas"]:
                continue
            pool = {}
            for lens, query, order in variants(path, area, hosts, j):
                pool.setdefault(query.casefold(), (lens, query, order))
            done = [seen[k] for k in pool if k in seen]
            cell = dict(route=path["route"], area=area,
                        completed=sum(q["status"] == "complete" for q in done), planned=[])
            cells.append(cell)
            cold = {q["lens"] for q in done if q["status"] == "complete" and not q["hits"]} - {
                q["lens"] for q in done if q["hits"]}
            for k, (lens, query, order) in pool.items():
                if k not in seen:
                    # Preserve a good title search across regions. Within each lane,
                    # explore missing routes before repeating an unproductive lens.
                    priority = (cell["completed"] > 0, lens in cold, *order, j)
                    lanes[area, lens == "family"].append((priority, lens, query, cell))

    def local(area):
        def lane(titles):
            return iter(sorted(lanes[area, titles], key=lambda row: row[0]))
        titles = lane(True)
        return market.rotate([titles, titles, lane(False)])

    number = 1
    # Resume in the least-served area, including with a one-query budget.
    counts = {a: sum(c["completed"] for c in cells if c["area"] == a) for a in geos}
    for _, lens, query, cell in market.rotate(local(a) for a in sorted(geos, key=counts.get)):
        if query.casefold() in seen:
            continue
        while "r" + str(number) in serials:
            number += 1
        qid = "r" + str(number)
        serials.add(qid)
        seen[query.casefold()] = None
        cell["planned"].append(qid)
        issued.append(dict(id=qid, lens=lens, query=query))
        if len(issued) == budget:
            break
    return issued, cells


def matches(line, signals):
    """Match distinct, non-overlapping concepts within one public excerpt."""
    used, found = set(), []
    for n, words in enumerate(signals, 1):
        for word in sorted(words, key=len, reverse=True):
            phrase = re.escape(word)
            if word.isascii():
                phrase = r"(?<!\w)" + phrase + r"(?!\w)"
            match = next((m for m in re.finditer(phrase, line, re.I)
                          if used.isdisjoint(range(*m.span()))), None)
            if match:
                used.update(range(*match.span()))
                found.append(n)
                break
    return found


def inspect(groups, paths, limit):
    queues = defaultdict(list)
    for group in groups:
        if group["candidate"] is False or group["disposition"] != "not_assessed":
            continue
        for path in paths:
            hits, cautions = [], set()
            locations = {item["location"].casefold() for item in group["paths"] if "location" in item}
            allowed = {area.casefold() for area in path["areas"]}
            # An exact, single primary location is a useful prioritisation hint.
            # Unknown or complex geography still needs the original employer page.
            area = "unknown"
            if len(locations) == 1:
                area = "listed" if locations & allowed else "other"
            for item in group["paths"]:
                for field in ("duties", "title"):
                    if field not in item:
                        continue
                    cautions.update(matches(item[field], [[term] for term in path["cautions"]]))
                    found = matches(item[field], path["signals"])
                    if len(found) >= 2:
                        hits.append(dict(group=group["id"], route=path["route"], concepts=found,
                                         field=field, source=item["source"], url=item["url"]))
            if hits:
                best = max(hits, key=lambda h: (
                    h["field"] == "duties", h["source"] in ("ats", "employer"), len(h["concepts"])))
                best.update(cautions=sorted(cautions), evidence=path["can"], interest=path["want"],
                            area_check=area)
                queues[path["route"]].append(best)
    for queue in queues.values():
        queue.sort(key=lambda hit: (hit["area_check"] == "other", bool(hit["cautions"]),
                                    hit["area_check"] != "listed", hit["field"] != "duties",
                                    hit["source"] not in ("ats", "employer"), -len(hit["concepts"])))
    picks = {}
    for hit in market.rotate(queues[path["route"]] for path in paths):
        picks.setdefault(hit["group"], []).append(hit)
    return dict(total=len(picks), review=list(picks.values())[:limit])


def run(spec, snapshot, today, trace=None, budget=12, limit=12):
    check(all(type(n) is int and n > 0 for n in (budget, limit)), "Use positive limits")
    geos, hosts, paths, held = active_paths(spec, snapshot, today)
    prior = market.audit({"queries": []} if trace is None else trace)
    queries, coverage = schedule(geos, hosts, paths, prior, budget)
    return dict(queries=queries, coverage=coverage, set_aside=held,
                checks={p["route"]: interview.disposition(p) for p in paths},
                unfinished=prior["unfinished"], **inspect(prior["groups"], paths, limit))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("map", type=Path)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--as-of", default=date.today().isoformat())
    parser.add_argument("--budget", type=int, default=12)
    parser.add_argument("--limit", type=int, default=12)
    parser.add_argument("--trace", type=Path)
    parser.add_argument("--report", action="store_true", help="Include private checks and reading queue")
    args = parser.parse_args()

    def read(path):
        return json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_fields)

    try:
        result = run(read(args.map), read(args.snapshot), day(args.as_of, "as-of"),
                     read(args.trace) if args.trace else None, args.budget, args.limit)
        print(json.dumps(result if args.report else {"queries": result["queries"]},
                         ensure_ascii=False, indent=2))
    except (ValueError, TypeError, OSError, RecursionError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
