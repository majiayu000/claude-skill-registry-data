#!/usr/bin/env python3
"""Compare preparation plans under a time budget. Private inputs, no network or submissions."""

import argparse
from collections import Counter
from datetime import date
import json
from pathlib import Path

import assessment
import directions
import feedback
import horizon
import market
import next_move
import outcomes
import pay
import proof
import shortlist
import work_rights
from shortlist import array, check, day, key_for, record, text


def positive(n, name):
    check(type(n) is int and n > 0, f"{name} needs a positive whole number")
    return n


def priority_of(item):
    priority = item.get("priority", "primary")
    check(priority in ("primary", "secondary"), "Use primary or secondary for priority")
    return priority


def allocate(eligible, minutes, slots):
    """Keep the two best distinct subsets per exact (time, slots) state."""
    check(type(minutes) is int and minutes >= 0, "Invalid available minutes")
    check(type(slots) is int and slots >= 0, "Invalid slot limit")
    # Minimise negative points in each tier. No number of backup points can
    # compensate for a lost primary point. Keep the two distinct best prefixes.
    states = {(0, 0): [(0, 0, ())]}
    for key, task in sorted(eligible.items()):
        cost, points = positive(task["minutes"], "minutes"), positive(task["points"], "points")
        p, s = (points, 0) if priority_of(task) == "primary" else (0, points)
        for (used, count), options in list(states.items()):
            if used + cost > minutes or count >= slots:
                continue
            target = (used + cost, count + 1)
            candidates = [(a - p, b - s, keys + (key,)) for a, b, keys in options]
            states[target] = sorted(states.get(target, []) + candidates)[:2]

    best = sorted((a, b, cost, keys) for (cost, _), options in states.items()
                  for a, b, keys in options)[:2]

    def choice(item):
        a, b, cost, keys = item
        return dict(keys=list(keys), minutes=cost, points=-(a + b), spare=minutes-cost)

    result = dict(chosen=choice(best[0]), alternative=None, tradeoff=None)
    if len(best) > 1:
        chosen = result["chosen"]
        other = result["alternative"] = choice(best[1])
        result["tradeoff"] = dict(
            gain=sorted(set(chosen["keys"]) - set(other["keys"])),
            give_up=sorted(set(other["keys"]) - set(chosen["keys"])),
            extra_minutes=chosen["minutes"]-other["minutes"],
            extra_points=chosen["points"]-other["points"])
    return result


def checked_assessments(items, search):
    current = proof.sources(search)
    checked = {}
    for item in array(items, "assessments"):
        result = assessment.assess(item)
        key = result["key"]
        check(key not in checked, "One assessment per job")
        saved = proof.sources(item)
        stale = any(saved[ref.strip()] != current.get(ref.strip())
                    for m in item["matches"] for ref in m["evidence"])
        checked[key] = (item["employer"], result, stale)
    return checked


def checked_salaries(data, search, as_of):
    """Keep the original bands and floor gates. Recheck proof for placement advice."""
    salaries = {r["key"]: r for r in pay.assess(data, as_of)["roles"]}
    if not data.get("evidence"):
        return salaries
    current, saved = proof.sources(search), proof.sources(data)
    for raw in data["roles"]:
        # A responsibility may depend on several claims. Review the whole bundle
        # if even one has changed, disappeared or lost verification.
        if any(saved[ref.strip()] != current.get(ref.strip()) for ref in raw.get("scope_proof", [])):
            role = pay.parse(dict(raw, scope_proof=[]), "role", role=True)
            quote = salaries[role["key"]]
            quote["guidance"] = pay.guidance(role, quote["employer"], quote["benchmark"],
                                             quote.get("floor_gate"))
            quote["review"] = "refresh-pay-proof"
    return salaries


def reconcile(brief, routes, future, as_of):
    """Match both route and job IDs. A changed mapping needs a new review."""
    # Validate the whole snapshot once, including directions with no vacancies.
    next_move.brief_hold(brief, None, as_of)
    index = {key_for(r["id"], "brief.id"): r for r in brief["routes"]}
    pending = {}
    for rid, route in routes.items():
        current = index.get(rid)
        keys = set(route["jobs"])
        previous = {key_for(k, "job") for k in current["jobs"]} if current else set()
        mismatch = current is None or keys != previous
        if mismatch:
            for key in keys ^ previous:
                pending[key] = "reconcile-listing"
        if rid not in future or future[rid]["status"] == "exclude":
            continue
        if current and (current["want"] == "no" or current["access"] == "blocked"):
            status, step = "exclude", "Respect a declined or blocked route."
        elif (mismatch or next_move.route_hold(brief, [current], as_of)
              or any(next_move.brief_hold(brief, k, as_of) for k in keys)):
            status, step = "check-brief", "Reconcile the current brief with the search plan."
        else:
            continue
        future[rid].update(status=status, terms=[], next_step=step)
    return pending


def decide(data, as_of, minutes=None, slots=None):
    """Earlier constraints can remove work from the queue. No evidence channel can waive a hold."""
    record(data, "session", "search plan actions minutes slots brief assessments pay history notes hypotheses work_rights")
    check(type(as_of) is date and as_of <= date.today(), "Use a real review date through today")
    search, plan = data.get("search"), data.get("plan")
    rows = {r["key"]: r for r in shortlist.evaluate(search, as_of)["rows"]}
    routes = directions.compare(search, plan, as_of)["routes"]
    future = horizon.inspect(plan["routes"], data.get("hypotheses", []), as_of)
    mapping = reconcile(data["brief"], routes, future, as_of) if "brief" in data else {}
    rights = {}
    for form in array(data.get("work_rights", []), "work_rights"):
        result = work_rights.check_form(form, as_of)
        key = result["key"]
        check(key in rows and key not in rights, "Reconcile work rights with this search")
        rights[key] = result
    history = data.get("history", {"applications": []})
    learning = feedback.learn(history, data.get("notes", []), as_of)
    prior = {r["key"].lower(): set(outcomes.milestones(r["events"], as_of))
             for r in history["applications"]}
    assessments = checked_assessments(data.get("assessments", []), search)
    check(assessments.keys() <= rows.keys(), "Reconcile assessments with this search")
    salaries = {}
    if "pay" in data:
        salaries = checked_salaries(data["pay"], search, as_of)
        check(salaries.keys() <= rows.keys(), "Reconcile salary records with this search")

    jobs, urls = {}, Counter()
    for original in search["jobs"]:
        urls[shortlist.clean_url(original["url"], "url")] += 1
        jobs.setdefault(key_for(original["key"], "job key"), []).append(original)
    tasks, eligible = {}, {}
    for raw in array(data.get("actions"), "actions"):
        record(raw, "action", "key minutes points reason deadline priority")
        priority = priority_of(raw)
        basis = "candidate-choice" if priority == "secondary" else "default"
        core_gaps = None
        key = key_for(raw.get("key"), "action.key")
        check(key in rows and key not in tasks, "Use a distinct, deduplicated job for each action")
        row = rows[key]
        cost = positive(raw.get("minutes"), "minutes")
        points = positive(raw.get("points"), "points")
        reason = text(raw.get("reason"), "reason")
        related = [r for r in routes if key in routes[r]["jobs"]]
        holds = []
        if not related:
            holds.append("unmapped")
        if any(routes[r]["preference"] == "avoid" for r in related):
            holds.append("excluded")
        if any(routes[r]["preference"] == "unknown" for r in related):
            holds.append("preference")
        linked = {r: routes[r]["jobs"][key]["overlap"] for r in related}
        if not any(linked.values()):
            holds.append("proof")
        elif priority == "primary" and not any(
                overlap and routes[r]["preference"] == "seek" for r, overlap in linked.items()):
            # A desired route without supporting evidence cannot promote an open one.
            priority, basis = "secondary", "open-route"
        if row["verdict"] != "shortlist":
            holds.append(row["verdict"])
        if len(jobs[key]) != 1 or urls[row["url"]] > 1:
            holds.append("reconcile-copies")
        if prior.get(key, set()) - {"prepared"}:
            holds.append("history")
        elif prior.get(key):
            holds.append("already-prepared")
        if "work_rights" in data:
            if key not in rights:
                holds.append("missing-work-rights")
            elif rights[key]["status"] != "clear":
                holds.append("work-rights")
        if "deadline" in raw and day(raw["deadline"], "deadline") < as_of:
            holds.append("closed")
        if "brief" in data:
            issue = next_move.brief_hold(data["brief"], key, as_of)
            if issue:
                holds.append(issue)
            if key in mapping and mapping[key] not in holds:
                holds.append(mapping[key])

        job = jobs[key][0]
        url = market.public(job["url"], "url")
        if "assessments" in data:
            if key not in assessments:
                holds.append("missing-assessment")
            else:
                employer, result, stale = assessments[key]
                action = result["action"]
                core_gaps = result["work"]["core"]["missing"]
                if result["priority"] == "secondary" or priority == "primary":
                    priority, basis = result["priority"], result["priority_basis"]
                if (any(employer[k] != job[k] for k in ("company", "role"))
                        or market.public(employer["url"], "url") != url):
                    holds.append("identity")
                if action != "review":
                    holds.append("assessment-" + action)
                if stale:
                    holds.append("refresh-assessment")
        advice = None
        if "pay" in data:
            quote = salaries.get(key)
            if not quote:
                holds.append("missing-pay-record")
            elif (quote["company"].casefold().split() != row["company"].casefold().split()
                  or any(src["source"] != url for src in quote["employer"]["sources"])):
                holds.append("pay-identity")
            else:
                advice = dict(target_position=quote["employer"]["target_position"],
                              guidance=quote["guidance"])
                if "review" in quote:
                    advice["review"] = quote["review"]
                if quote.get("floor_gate", "pass") != "pass":
                    holds.append("pay-" + quote["floor_gate"])
        task = dict(minutes=cost, points=points, reason=reason, evidence=linked,
                    holds=holds, screen=row["verdict"], core_gaps=core_gaps,
                    priority=None if holds else priority, priority_basis=None if holds else basis)
        if advice:
            task["quote_check"] = advice
        if key in rights:
            task["work_rights"] = rights[key]["issues"]
        tasks[key] = task
        if not holds:
            eligible[key] = task

    budget = data.get("minutes") if minutes is None else minutes
    limit = data.get("slots", len(tasks)) if slots is None else slots
    choice = allocate(eligible, budget, limit)
    # Give a readable comparison even when the winning plan has fewer total points.
    queues = {level: sorted(k for k, task in eligible.items() if task["priority"] == level)
              for level in ("primary", "secondary")}
    if queues["secondary"]:
        for option in (choice["chosen"], choice["alternative"]):
            if option is not None:
                option["points_by_priority"] = {
                    level: sum(eligible[k]["points"] for k in option["keys"]
                               if eligible[k]["priority"] == level)
                    for level in queues}
    choice["queues"] = queues

    def order(key):
        task = eligible[key]
        return task["priority"] == "secondary", -task["points"], task["minutes"], key

    choice["preparation_order"] = sorted(choice["chosen"]["keys"], key=order)
    return dict(as_of=as_of.isoformat(), minutes=budget, slots=limit, review_only=True,
                tasks=tasks, uncosted=sorted(rows.keys() - tasks.keys()), **choice,
                horizon=future, feedback=learning,
                next_step="prepare-for-review" if choice["chosen"]["keys"] else
                          "revisit-budget" if eligible else "resolve-holds")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("session", type=Path)
    parser.add_argument("--as-of", required=True)
    parser.add_argument("--minutes", type=int)
    parser.add_argument("--slots", type=int)
    args = parser.parse_args()
    try:
        result = decide(proof.read(args.session), day(args.as_of, "as_of"), args.minutes, args.slots)
        print(json.dumps(result, indent=2, ensure_ascii=False))
    except (ValueError, OSError, RecursionError, OverflowError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
