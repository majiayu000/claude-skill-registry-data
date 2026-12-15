#!/usr/bin/env python3
"""Identify the next review step. No document text, uploads or submission actions."""

import argparse
from datetime import date
import json
from pathlib import Path

import assessment as job_assessment
import proof
import shortlist


HOLDS = {"tracked": "check-history", "skip": "redirect", "verify": "verify-requirements"}
DIMENSIONS = {
    "want": ("yes", "maybe", "unknown", "no"),
    "access": ("unknown", "blocked", "clear"),
    "can": ("demonstrated", "transfer", "unknown", "gap"),
    "future": ("supported", "mixed", "unknown", "adverse"),
}


def brief_hold(brief, key, today):
    """Check all routes attached to this job. Outlook alone cannot clear or veto it."""
    shortlist.record(brief, "brief", "version routes as_of")
    shortlist.check(type(brief.get("version")) is int and brief["version"] == 1,
                    "Expected brief version 1")
    seen, matches = set(), []
    for i, route in enumerate(shortlist.array(brief.get("routes"), "brief.routes")):
        path = f"brief.routes[{i}]"
        shortlist.record(route, path, "id jobs want access can future access_checked")
        rid = shortlist.key_for(route.get("id"), path + ".id")
        shortlist.check(rid not in seen, f"{path} repeats a route")
        seen.add(rid)
        for field, values in DIMENSIONS.items():
            shortlist.check(route.get(field) in values, f"Invalid {path}.{field}")
        jobs = [shortlist.key_for(j, path + ".jobs")
                for j in shortlist.array(route.get("jobs"), path + ".jobs")]
        shortlist.check(len(set(jobs)) == len(jobs), f"{path} repeats a job")
        if key in jobs:
            matches.append(route)
    return route_hold(brief, matches, today)


def route_hold(brief, matches, today):
    """Apply the same checks to validated routes, including ones without a listing."""
    if not matches:
        return "reconcile-listing"
    if any(r["want"] == "no" or r["access"] == "blocked" for r in matches):
        return "redirect"
    if not brief.get("as_of"):
        return "refresh-brief"
    reviewed = shortlist.day(brief["as_of"], "brief.as_of")
    if not 0 <= (today - reviewed).days <= 7:
        return "refresh-brief"
    if any(r["want"] != "yes" for r in matches):
        return "check-preference"
    if any(r["access"] != "clear" or r["can"] in ("unknown", "gap") for r in matches):
        return "verify-requirements"
    for route in matches:
        if not route.get("access_checked"):
            return "verify-requirements"
        checked = shortlist.day(route["access_checked"], "route.access_checked")
        if checked > reviewed or (today - checked).days > 7:
            return "verify-requirements"
    return None


def assessment_hold(data, search, draft, row):
    """Recompute the decision and compare the cited facts with today's claim bank."""
    result = job_assessment.assess(data)
    employer = data["employer"]
    # Preserve vacancy IDs even when a site uses ?ref= for them.
    url = job_assessment.clean_url(employer["url"], "employer.url")
    if (result["key"] != row["key"] or any(employer[k] != row[k] for k in ("company", "role"))
            or job_assessment.clean_url(draft.get("url"), "packet.url") != url
            or any(job_assessment.clean_url(job["url"], "job.url") != url
                   for job in search["jobs"] if shortlist.key_for(job["key"], "key") == row["key"])):
        return "check-destination", None
    if result["action"] != "review":
        return HOLDS[result["action"]], result
    current, assessed = proof.sources(search), proof.sources(data)
    if any(current.get(ref.strip()) != assessed[ref.strip()]
           for match in data["matches"] for ref in match["evidence"]):
        return "refresh-assessment", None
    return None, result


def assess(search, draft, index, today, brief=None, assessment=None):
    """Use verified claim coverage in the CV separately from notes and answers."""
    shortlist.check(isinstance(draft, dict), "Expected an application packet")
    key = shortlist.key_for(draft.get("key"), "packet key")
    rows = shortlist.evaluate(search, today)["rows"]
    row = next((r for r in rows if r["key"] == key), None)

    def report(step, **details):
        return dict(key=key, step=step, practice=draft.get("fictional") is True, **details)

    if not row:
        return report("reconcile-listing")
    holds = {HOLDS.get(row["verdict"])}
    history = decision = None
    if brief is not None:
        holds.add(brief_hold(brief, key, today))
    if assessment is not None:
        step, decision = assessment_hold(assessment, search, draft, row)
        if decision:
            history = decision["history"]
        holds.add(step)
    if row["verdict"] == "tracked":
        history = "tracked"
    for step in ("redirect", "check-history", "check-destination", "verify-requirements",
                 "reconcile-listing", "refresh-assessment", "refresh-brief", "check-preference"):
        if step in holds:
            if history == "unknown" or (history == "tracked" and step != "check-history"):
                return report(step, history=history)
            return report(step)
    if not isinstance(index, dict) or index.get("key") != key:
        return report("check-destination")
    if any(draft.get(k) != row[k] for k in ("company", "role")) or (
            shortlist.clean_url(draft.get("url"), "url") != row["url"]):
        return report("check-destination")
    checked = shortlist.day(draft.get("checked"), "packet.checked")
    if not 0 <= (today - checked).days <= 7:
        return report("recheck-date")
    review = proof.compare(search, index, draft)
    if review["review"]:
        return report("audit-changes", fields=sorted(review["changes"]))
    # Verify that this index can be recreated, including the original field hashes.
    mapping = {k: list(v["claims"]) for k, v in index["fields"].items()}
    rebuilt = proof.index(search, draft, mapping, index["version"])
    shortlist.check(proof.digest(index) == proof.digest(rebuilt), "Rebuild the proof index after a manual review")
    proof.preflight(search, index, draft, today)
    cv_claims = {ref for part, refs in mapping.items()
                 if part == "summary" or ".bullet." in part or part.startswith("education.")
                 for ref in refs}
    # Avoid silently choosing a convenient copy among conflicting job descriptions.
    copies = [j for j in search["jobs"] if shortlist.key_for(j["key"], "key") == key
              or shortlist.clean_url(j["url"], "url") == row["url"]]
    if len(copies) != 1:
        return report("reconcile-listing")
    job = copies[0]
    if shortlist.day(job.get("checked"), "job.checked") != checked:
        return report("recheck-date")
    missing = [i for i, req in enumerate(job["requirements"])
               if req.get("must") and not cv_claims.intersection(
                   ref.strip() for ref in req.get("evidence", []))]
    gaps = {"requirement_indices": missing} if missing else {}
    if assessment is not None:
        hard = {r["id"] for r in assessment["employer"]["requirements"] if r["kind"] == "hard"}
        anchor = assessment.get("secondary", {}).get("anchor", "").strip()
        absent = []
        for match in assessment["matches"]:
            rid = match["id"].strip()
            claims = {ref.strip() for ref in match["evidence"]}
            # An accepted gap depends on the entire supporting example in the CV.
            if (rid == anchor and not claims <= cv_claims) or (rid in hard and claims.isdisjoint(cv_claims)):
                absent.append(rid)
        if absent:
            gaps["assessment_ids"] = sorted(absent)
    if gaps:
        return report("review-cv-evidence", **gaps)
    details = {}
    if decision and decision["priority"] == "secondary":
        details.update(priority="secondary", priority_basis=decision["priority_basis"],
                       core_gaps=decision["work"]["core"]["missing"])
    return report("practice-review" if draft.get("fictional") else "personal-review", **details)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("search", "packet", "index"):
        parser.add_argument(name, type=Path)
    parser.add_argument("--brief", type=Path, help="current version 1 interview route brief")
    parser.add_argument("--assessment", type=Path, help="full frozen assessment input for this job")
    parser.add_argument("--rehearse-on", metavar="YYYY-MM-DD",
                        help="past date for an indexed fictional example.org packet only")
    args = parser.parse_args()
    try:
        search, draft, index = (proof.read(p) for p in (args.search, args.packet, args.index))
        today = date.today()
        if args.rehearse_on is not None:
            today = shortlist.day(args.rehearse_on, "--rehearse-on")
            proof.packet.render(draft, rehearsal=today)
        options = {}
        for name in ("brief", "assessment"):
            path = getattr(args, name)
            if path is not None:
                options[name] = proof.read(path)
                shortlist.check(isinstance(options[name], dict), f"--{name} requires an object")
        result = assess(search, draft, index, today, **options)
    except (ValueError, KeyError, TypeError, OSError, RecursionError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
