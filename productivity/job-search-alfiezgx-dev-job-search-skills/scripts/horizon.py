"""Test future responsibilities against dated signals. A hypothesis never creates a vacancy."""

from datetime import date
from urllib.parse import urldefrag

import directions
import reach
from shortlist import array, check, clean_url, day, key_for, record, text

WINDOW = 180
FIELDS = "route shift buyer decision displaced_by probe review_on terms"
NEXT = {
    "exclude": "Respect the declined activity. Do not search this direction.",
    "check-preference": "Check whether the person wants to repeat this work.",
    "challenged": "Check who still owns the decision after the contrary evidence.",
    "review-due": "Compare the prediction against new observations before renewing it.",
    "identify-buyer": "Identify the team that would pay to own this decision.",
    "watch": "Seek evidence of use or spending from another independent organisation.",
    "check-use": "Look for a team already doing this work in practice.",
    "check-budget": "Find a documented commitment to fund this work.",
    "explore": "Test the hypothesis against public descriptions and check who decides.",
}


def evidence(signals, as_of, sources):
    """Keep the original source identity across routes and disregard expired observations."""
    result = directions.demand(signals, as_of, WINDOW)
    ignored = {item["index"] for item in result["excluded"]}
    result.update(use=[], budget=[])
    for i, item in enumerate(signals):
        origin = key_for(item["origin"], "origin")
        source = item["source"].strip()
        if "://" in source:
            source = urldefrag(clean_url(source, "source")).url
        canonical = " ".join(source.casefold().split())
        check(sources.setdefault(canonical, origin) == origin,
              "Reconcile a source attributed to different origins")
        if i not in ignored and item["kind"] in ("use", "budget"):
            result[item["kind"]].append(origin)
    for kind in ("use", "budget"):
        result[kind] = sorted(set(result[kind]))
    return result


def decide(preference, facts, buyer, due):
    if preference == "avoid":
        return "exclude"
    if preference == "unknown":
        return "check-preference"
    if facts["contrary"]:
        return "challenged"
    if due:
        return "review-due"
    if not buyer:
        return "identify-buyer"
    if facts["status"] != "multiple-origins":
        return "watch"
    if not facts["use"]:
        return "check-use"
    if not facts["budget"]:
        return "check-budget"
    return "explore"


def inspect(routes, hypotheses, as_of):
    """Return private research decisions keyed by route. Only terms may enter a public query."""
    check(type(as_of) is date, "Supply the observation date")
    index, result, sources = {}, {}, {}
    for route in array(routes, "routes"):
        record(route, "route", directions.ROUTE_FIELDS)
        rid = key_for(route.get("id"), "route.id")
        check(rid not in index, "Repeated route")
        check(route.get("preference") in ("seek", "open", "avoid", "unknown"), "Invalid preference")
        index[rid] = route
    for item in array(hypotheses, "hypotheses"):
        record(item, "hypothesis", FIELDS)
        rid = key_for(item.get("route"), "hypothesis.route")
        check(rid in index and rid not in result, "Unknown or repeated hypothesis route")
        route = index[rid]
        facts = evidence(route.get("signals"), as_of, sources)
        proposed = {field: text(item.get(field), field)
                    for field in ("shift", "decision", "displaced_by", "probe")}
        buyer = item.get("buyer")
        if isinstance(buyer, str) and buyer.strip().casefold() in ("", "?", "unknown", "n/a", "tbd"):
            buyer = None
        if buyer is not None:
            buyer = text(buyer, "buyer")
        review = day(item.get("review_on"), "review_on")
        terms = reach.terms(item.get("terms"))
        status = decide(route["preference"], facts, buyer, review <= as_of)
        result[rid] = dict(status=status, research_only=True, review_on=review.isoformat(),
                           terms=terms if status == "explore" else [], next_step=NEXT[status],
                           evidence=facts, hypothesis=dict(buyer=buyer, **proposed))
    return result
