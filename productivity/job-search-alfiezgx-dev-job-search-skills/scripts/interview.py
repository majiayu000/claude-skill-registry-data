#!/usr/bin/env python3
"""Check a private interview snapshot and choose at most one useful question, offline."""

import argparse
from datetime import date
from fractions import Fraction
import json
from pathlib import Path
import re


STATES = {
    "can": ("unknown", "gap", "transfer", "demonstrated"),
    "want": ("unknown", "maybe", "yes", "no"),
    "future": ("unknown", "supported", "mixed", "adverse"),
    "access": ("unknown", "blocked", "clear"),
}
EVIDENCE = {"can": "incident", "want": "preference", "access": "check", "future": "market"}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def fields(obj, keys, optional=""):
    allowed = set(keys.split())
    require(isinstance(obj, dict) and allowed <= obj.keys() <= allowed.union(optional.split()),
            f"Expected fields {keys} (optional: {optional})")


def word(s):
    require(isinstance(s, str) and s.strip() and s == s.strip(), "Expected nonempty, trimmed text")
    return s


def key(s):
    require(re.fullmatch(r"[a-z0-9][a-z0-9_.:-]{0,127}", word(s)), "Expected a short lowercase ID")
    return s


def items(value):
    require(isinstance(value, list), "Expected a list")
    return value


def ids(value):
    result = [key(v) for v in items(value)]
    require(len(result) == len(set(result)), "Repeated ID")
    return result


def unique(pairs):
    require(len(dict(pairs)) == len(pairs), "Duplicate JSON property")
    return dict(pairs)


def sources_of(data):
    when = date.fromisoformat(word(data["as_of"]))
    sources = {}
    for item in items(data["sources"]):
        fields(item, "id kind note", "dated")
        sid, kind = key(item["id"]), word(item["kind"])
        require(sid not in sources and kind in (*EVIDENCE.values(), "role"), "Invalid source ID or kind")
        word(item["note"])
        if kind in ("role", "market", "check"):
            require("dated" in item, "Date each external source and access check")
        if "dated" in item:
            age = (when - date.fromisoformat(word(item["dated"]))).days
            require(age >= 0, "A future observation cannot be evidence")
            if (kind == "market" and age > 180) or (kind == "check" and age > 7):
                kind += "-stale"
        sources[sid] = kind
    return sources


def snapshot(data):
    """Only explicit sourced observations enter the handoff. No free text travels."""
    fields(data, "as_of sources routes questions", "mode budget history")
    sources = sources_of(data)
    checks = {s["id"]: s["dated"] for s in data["sources"] if s["kind"] == "check"}
    routes = {}
    for route in items(data["routes"]):
        fields(route, "id jobs", " ".join(STATES))
        rid = key(route["id"])
        require(rid not in routes, "Repeated route")
        result = dict(id=rid, jobs=ids(route["jobs"]))
        for dim, options in STATES.items():
            state, ref = "unknown", None
            if dim in route:
                fact = route[dim]
                fields(fact, "state ref")
                state, ref = word(fact["state"]), key(fact["ref"])
                require(state in options[1:], "Omit unknown dimensions")
                kind = sources.get(ref)
                if kind == EVIDENCE[dim] + "-stale":
                    state = "unknown"
                else:
                    require(kind == EVIDENCE[dim], f"{dim} needs {EVIDENCE[dim]} evidence")
            if dim == "access" and state == "clear":
                result["access_checked"] = checks[ref]
            result[dim] = state
        routes[rid] = result
    require(routes, "Provide one or more possible directions")
    return sources, routes


def disposition(route):
    if route["want"] == "no" or route["access"] == "blocked":
        return "set-aside"
    if route["can"] in ("unknown", "gap"):
        return "find-evidence"
    if route["want"] != "yes":
        return "test-interest"
    return "check-access" if route["access"] != "clear" else "compare"


def plan(data):
    sources, routes = snapshot(data)
    mode, budget = data.get("mode", "ask"), data.get("budget", 3)
    require(mode in ("ask", "skip", "finish"), "Unknown interaction mode")
    require(type(budget) is int and 0 <= budget <= 6, "Use a budget from zero to six")
    done = set()
    for entry in items(data.get("history", [])):
        fields(entry, "id outcome")
        qid = key(entry["id"])
        require(qid not in done and entry["outcome"] in ("answered", "skipped", "unsure", "other"),
                "Expected one disposition per topic")
        done.add(qid)

    seen, pending = set(), []
    for q in items(data["questions"]):
        fields(q, "id refs observation rival prompt effort effects")
        qid = key(q["id"])
        require(qid not in seen, "Repeated question")
        seen.add(qid)
        if qid in done or mode != "ask" or len(done) >= budget:
            continue
        for field in ("observation", "rival", "prompt"):
            word(q[field])
        require(q["rival"].casefold() != q["observation"].casefold(), "Supply an alternative")
        effort = q["effort"]
        require(type(effort) is int and 1 <= effort <= 3, "Effort must be 1, 2 or 3")
        refs = ids(q["refs"])
        require(set(refs) <= sources.keys(), "Unknown source")
        kinds = {sources[r] for r in refs}
        require(not ({"role", "market"} & set(sources.values())) or kinds & {"role", "market", "market-stale"},
                "Use the relevant work context when supplied")
        require("incident" in kinds, "Start with an incident, not an industry generalization")
        require(items(q["effects"]), "Supply at least one decision that could change")
        affected = set()
        touched = set()
        decisive = set()
        # One route earns at most one vote, regardless of vacancy or bullet count.
        for change in q["effects"]:
            fields(change, "route dimension a b")
            rid, dim = key(change["route"]), word(change["dimension"])
            require(rid in routes and dim in ("can", "want", "access"), "Invalid personal decision")
            require((rid, dim) not in touched, "Repeated decision")
            touched.add((rid, dim))
            a, b = change["a"], change["b"]
            require(a in STATES[dim] and b in STATES[dim], "Invalid hypothetical states")
            current = routes[rid]
            if disposition(current) == "set-aside" or current[dim] not in ("unknown", "maybe"):
                continue
            if a != b:
                affected.add(rid)
                if disposition({**current, dim: a}) != disposition({**current, dim: b}):
                    decisive.add(rid)
        if affected and not any(sources[r].endswith("-stale") for r in refs):
            # Consequence, then breadth per unit of effort and independent context.
            rank = (bool(decisive), Fraction(len(decisive), effort), Fraction(len(affected), effort),
                    bool(kinds & {"role", "market"}), -effort)
            pending.append((rank, qid, q))
    reason = mode if mode != "ask" else "budget" if len(done) >= budget else (
        "ask" if pending else "no-material-question")
    question = None
    if reason == "ask":
        _, _, q = min(pending, key=lambda x: (tuple(-n for n in x[0]), x[1]))
        question = {k: q[k] for k in ("id", "observation", "rival", "prompt", "refs")}
    return dict(reason=reason, question=question,
                next_steps={k: disposition(v) for k, v in routes.items()},
                brief=dict(version=1, as_of=data["as_of"], routes=list(routes.values())))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--brief", action="store_true", help="print the minimal route handoff only")
    args = parser.parse_args()
    try:
        data = json.loads(args.snapshot.read_text(encoding="utf-8-sig"), object_pairs_hook=unique)
        result = plan(data)
        print(json.dumps(result["brief"] if args.brief else result, ensure_ascii=False, indent=2))
    except (OSError, ValueError, RecursionError, TypeError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
