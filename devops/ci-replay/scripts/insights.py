"""Decision support for CI Replay. Inputs are metadata, never commands."""

from collections import Counter, defaultdict
from statistics import median
import re


def names(values):
    if not isinstance(values, list) or not all(
        isinstance(v, str) and v for v in values
    ):
        raise ValueError("Expected a list of exact job names")
    if len(set(values)) != len(values):
        raise ValueError("Duplicate job name in review")
    return values


def validate_review(review, snap, workflow):
    """A review is a human/agent attestation for one workflow, not YAML inference."""
    if not isinstance(review, dict) or set(review) - {
        "repo",
        "workflow_id",
        "path",
        "revision",
        "reviewer",
        "gates",
        "needs",
        "unassigned_jobs",
    }:
        raise ValueError("Invalid review fields")
    if "reviewer" in review and review["reviewer"] not in ("human", "agent"):
        raise ValueError("Set reviewer to human or agent")
    wid, path = review["workflow_id"], review["path"]
    if (
        review["repo"] != snap["repo"]
        or type(wid) is not int
        or not re.fullmatch(r"[0-9a-f]{40}", review["revision"])
        or not re.fullmatch(r"\.github/workflows/[\w .-]+\.ya?ml", path)
        or workflow
        and workflow not in (str(wid), path, path.split("/")[-1])
    ):
        raise ValueError("Check the review repository, workflow and revision")
    scoped = [r for r in snap["runs"] if r["workflow_id"] == wid]
    if not scoped or any(r["path"] != path for r in scoped):
        raise ValueError("Review does not match the snapshot workflow")
    rows = [
        j for r in scoped if r["event"] == "pull_request" for j in r.get("jobs", [])
    ]
    seen = {j["name"] for j in rows}
    gates = names(review["gates"])
    needs = review.get("needs", {})
    if not isinstance(needs, dict):
        raise ValueError("Expected a mapping of jobs to prerequisites")
    for job, upstream in needs.items():
        if not names(upstream) or job in upstream or not {job, *upstream} <= seen:
            raise ValueError("Unknown or invalid prerequisite in review")
    ids = review.get("unassigned_jobs", [])
    eligible = {j["id"] for j in rows if j["conclusion"] == "cancelled"}
    if not isinstance(ids, list) or any(
        type(i) is not int or i not in eligible for i in ids
    ):
        raise ValueError(
            "Unassigned jobs must identify cancelled PR jobs in this workflow"
        )
    return str(wid), gates


def after_dependencies(job, rows, needs, stamp):
    deps = needs.get(job["name"])
    if not deps or not job.get("started_at"):
        return None
    ends = []
    for name in deps:
        matches = [j for j in rows if j["name"] == name]
        if (
            len(matches) != 1
            or matches[0]["conclusion"] != "success"
            or not matches[0].get("completed_at")
        ):
            return None
        ends.append(stamp(matches[0]["completed_at"]))
    delta = stamp(job["started_at"]) - max(ends)
    return delta if delta >= 0 else None


def profile(report, runs, review, stamp):
    """Only use unambiguous, independently failing jobs for the headline medians."""
    by_id = {r["id"]: r for r in runs}
    timing = defaultdict(list)
    for t in report["timelines"]:
        red = t["failures"]
        for j in red:
            valid = [s for s in j["failed_steps"] if s["at_s"] is not None]
            first = min(valid, key=lambda s: s["at_s"], default=None)
            j["step_tail_s"] = j["at_s"] - first["at_s"] if first else None
            rows = by_id[t["run"]]["jobs"]
            raw = next(row for row in rows if row["id"] == j["job"])
            j["after_needs_s"] = after_dependencies(
                raw, rows, review.get("needs", {}), stamp
            )
            j["setup_hint"] = any(
                re.match(
                    r"^(?:checkout\b|check out\b|set up job\b|run actions/checkout@)",
                    s["name"],
                    re.I,
                )
                for s in j["failed_steps"]
            )
        if len(red) == 1:
            timing[red[0]["name"]].append(red[0])
    stats = {}
    for name, ids in sorted(
        report["sole_failure_runs"].items(), key=lambda p: (-len(p[1]), p[0])
    ):
        stats[name] = {"count": len(ids), "example": ids[0]}
        for key in ("before_start_s", "step_tail_s", "after_needs_s"):
            values = [j[key] for j in timing[name] if j[key] is not None]
            stats[name][key] = {
                "median": median(values) if values else None,
                "n": len(values),
            }
    report["signals"] = stats
    report["priority"] = next(iter(stats), None)
    report["failure_total"] = report["pr_outcomes"].get("failure", 0)
    report["retry_failures"] = sum(x["final"] == "failure" for x in report["reruns"])
    report["push_outcomes"] = dict(
        Counter(r["conclusion"] or "unfinished" for r in runs if r["event"] == "push")
    )
    unassigned = set(review.get("unassigned_jobs", []))
    report["unassigned"] = {
        str(i): [
            j["id"]
            for j in by_id[i].get("jobs", [])
            if j["id"] in unassigned or j.get("runner_unassigned") is True
        ]
        for i in report["missing"]
        if any(
            j["id"] in unassigned or j.get("runner_unassigned") is True
            for j in by_id[i].get("jobs", [])
        )
    }


def verify(baseline, later, reports, expected, stamp, jobs, review=None, gates=()):
    """Check one subsequent, completed PR run. Never pool it into the sample."""
    if (
        later.get("schema") != 1
        or later["repo"] != baseline["repo"]
        or later["branch"] != baseline["branch"]
        or bool(later.get("synthetic")) != bool(baseline.get("synthetic"))
        or len(later["runs"]) != 1
    ):
        raise ValueError(
            "Use one verification run from the same repository and branch scope"
        )
    run = later["runs"][0]
    key = str(run["workflow_id"]) + " " + run["path"]
    if (
        key not in reports
        or type(run["workflow_id"]) is not int
        or type(run["id"]) is not int
        or run["id"] <= 0
        or type(run["run_attempt"]) is not int
        or run["run_attempt"] != 1
        or run["event"] != "pull_request"
        or run["status"] != "completed"
        or run["conclusion"] not in ("success", "failure")
        or not re.fullmatch("[0-9a-f]{40}", run["head_sha"])
    ):
        raise ValueError(
            "Verification requires a completed, first-attempt PR in the same workflow"
        )
    if expected and run["head_sha"] != expected:
        raise ValueError("Verification head does not match --expect-sha")
    if (
        any(
            r["id"] == run["id"] or stamp(r["created_at"]) >= stamp(run["created_at"])
            for r in baseline["runs"]
        )
        or baseline.get("fetched")
        and stamp(baseline["fetched"]) >= stamp(run["created_at"])
    ):
        raise ValueError("Verification must be a new run created after the baseline")
    rows = jobs(run)
    if not rows or any(
        type(j["id"]) is not int
        or j["id"] <= 0
        or not isinstance(j["name"], str)
        or not j["name"]
        for j in rows
    ):
        raise ValueError(
            "Verification requires job details. Capture with --run and --save."
        )
    for j in rows:
        names_list = j.get("passed_steps", [])
        if not isinstance(names_list, list) or not all(
            isinstance(x, str) for x in names_list
        ):
            raise ValueError("Expected a list of successful step names")
    z = reports[key]
    # A green workflow alone says nothing about a missing, skipped or renamed check.
    # A job may lack timestamps and still need verification. Check uniqueness
    # against every sibling, including successful and skipped siblings.
    source_ids = {t["run"] for t in z["timelines"]} | set(z["missing"])
    excluded = set(review["gates"] if review else gates)
    targets = defaultdict(set)
    ambiguous = defaultdict(set)
    incomplete = set()
    required = Counter()
    for original in baseline["runs"]:
        if original["id"] not in source_ids:
            continue
        siblings = jobs(original)
        counts = Counter(j["name"] for j in siblings)
        for j in siblings:
            name = j["name"]
            if j["conclusion"] != "failure" or name in excluded:
                continue
            required[name] = max(required[name], counts[name])
            steps = j.get("failed_steps", [])
            targets[name].update(s["name"] for s in steps)
            if not steps:
                incomplete.add(name)
            duplicates = Counter(s["name"] for s in steps)
            for step in steps:
                if step.get("unique_name") is not True or duplicates[step["name"]] > 1:
                    ambiguous[name].add(step["name"])
    checks = []
    for name, steps in sorted(targets.items()):
        found = [j for j in rows if j["name"] == name]
        status = "success"
        if len(found) < required[name]:
            status = "missing"
        elif any(j["conclusion"] == "failure" for j in found):
            status = "failure"
        elif any(j["conclusion"] != "success" for j in found):
            status = "not_passed"
        elif len(found) != 1 or required[name] != 1:
            status = "ambiguous"
        unseen = []
        for step in sorted(steps):
            if (
                step in ambiguous[name]
                or not all(j.get("passed_steps", []).count(step) == 1 for j in found)
                or not found
            ):
                unseen.append(step)
        if status == "success" and (unseen or name in incomplete):
            status = "unconfirmed"
        after = None
        if status == "success" and review:
            after = after_dependencies(found[0], rows, review.get("needs", {}), stamp)
        checks.append(
            dict(
                name=name,
                status=status,
                jobs=[j["id"] for j in found],
                after_needs_s=after,
                steps=sorted(steps),
                unconfirmed=unseen,
            )
        )
    z["verification"] = dict(
        run=run["id"],
        sha=run["head_sha"],
        pinned=bool(expected),
        conclusion=run["conclusion"],
        checks=checks,
        confirmed=bool(checks)
        and bool(expected)
        and run["conclusion"] == "success"
        and all(item["status"] == "success" for item in checks),
    )
