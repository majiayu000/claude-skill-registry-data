#!/usr/bin/env python3
"""Read-only GitHub Actions comparisons. Python 3.9+, no dependencies."""

import argparse
import difflib
import base64
import hashlib
from collections import Counter, defaultdict
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
from statistics import median
import subprocess
import sys
from urllib.parse import urlencode, quote

from insights import profile, validate_review, verify

RUN = "id event workflow_id path head_sha created_at run_attempt status conclusion".split()
JOB = "id run_id run_attempt name started_at completed_at status conclusion".split()

ACTIVE_STATES = {
    "queued": "排队中",
    "in_progress": "执行中",
    "waiting": "等待中",
    "pending": "待处理",
    "requested": "已请求",
}


def fields(row, keys):
    return {k: row.get(k) for k in keys}


def api(path, pages=False):
    cmd = ["gh", "api", "--hostname", "github.com", "--method", "GET", path]
    if pages:
        cmd += ["--paginate", "--slurp"]
    try:
        return json.loads(subprocess.check_output(cmd, timeout=120))
    except FileNotFoundError:
        raise ValueError(
            "Install GitHub CLI (gh) for --repo, or use --offline / --demo"
        ) from None
    except subprocess.CalledProcessError:
        raise ValueError(
            "GitHub read failed. Check gh authentication, Actions read access, workflow and rate limits."
        ) from None


def stamp(value):
    dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if not dt.tzinfo:
        raise ValueError("timestamps must include timezone")
    return dt.timestamp()


def single(r):
    return r["status"] == "completed" and r["run_attempt"] == 1


def failed(r):
    return single(r) and r["event"] == "pull_request" and r["conclusion"] == "failure"


def retried(r):
    return (
        r["event"] == "pull_request"
        and r["run_attempt"] > 1
        and r["status"] == "completed"
    )


def pairs(runs):
    groups = defaultdict(lambda: defaultdict(list))
    for r in runs:
        if r["head_sha"] and r["workflow_id"] and r["path"]:
            groups[(r["workflow_id"], r["path"], r["head_sha"])][r["event"]].append(r)
    for by in groups.values():
        if len(by["pull_request"]) == len(by["push"]) == 1:
            a, b = by["pull_request"][0], by["push"][0]
            if single(a) and single(b):
                yield a, b


def comparable(a, b):
    return all(r["conclusion"] in ("success", "failure") for r in (a, b))


def check_repo(repo):
    if not re.fullmatch(r"[\w.-]+/[\w.-]+", repo, re.ASCII) or any(
        s in (".", "..") for s in repo.split("/")
    ):
        raise ValueError("Use OWNER/REPO on github.com")


def check_runners(repo, run):
    """Only record a positive platform signal, never annotation text or log data."""
    if not failed(run) or any(j["conclusion"] == "failure" for j in run["jobs"]):
        return
    for job in run["jobs"]:
        if job["conclusion"] != "cancelled":
            continue
        ident = job["id"]
        if type(ident) is not int or ident <= 0:
            raise ValueError("Invalid check ID")
        pages = api(f"repos/{repo}/check-runs/{ident}/annotations?per_page=100", True)
        if any(
            item.get("path") == ".github"
            and item.get("message", "").startswith(
                "The job was not acquired by Runner of type "
            )
            for page in pages
            for item in page
        ):
            job["runner_unassigned"] = True


def collect(repo, workflow, branch, sample, inspect_runners=False):
    check_repo(repo)
    base = "repos/" + repo
    branch = branch or api(base)["default_branch"]
    route = base + "/actions/"
    if workflow:
        if "/" in workflow or workflow in (".", ".."):
            raise ValueError("Use a workflow file name or ID")
        route += "workflows/" + quote(workflow, safe="") + "/"
    runs = []
    for event in ("pull_request", "push"):
        page_size = min(100, sample)
        for page in range(1, (sample + page_size - 1) // page_size + 1):
            q = dict(event=event, per_page=page_size, page=page)
            if event == "push":
                q["branch"] = branch
            batch = api(route + "runs?" + urlencode(q))["workflow_runs"]
            for r in batch[: sample - (page - 1) * page_size]:
                if (
                    r["repository"]["full_name"].lower() != repo.lower()
                    or r["event"] != event
                    or (event == "push" and r["head_branch"] != branch)
                ):
                    raise ValueError("Unexpected run scope")
                runs.append(fields(r, RUN))
            if len(batch) < page_size:
                break
    wanted = {r["id"] for r in runs if failed(r) or retried(r)}
    for a, b in pairs(runs):
        if comparable(a, b):
            wanted.update([a["id"], b["id"]])
    print(
        f"Reading job metadata for {len(wanted)} runs, sequentially.", file=sys.stderr
    )
    for r in runs:
        rid = r["id"]
        if rid not in wanted:
            continue
        r["jobs"] = read_jobs(repo, rid)
        if inspect_runners:
            check_runners(repo, r)
    return dict(
        schema=1,
        repo=repo,
        branch=branch,
        runs=runs,
        fetched=datetime.now(timezone.utc).isoformat(),
    )


def capture_run(repo, rid, branch):
    """Read exactly one post-change PR with the successful step names needed for comparison."""
    check_repo(repo)
    if type(rid) is not int or rid <= 0:
        raise ValueError("Invalid run ID")
    row = api(f"repos/{repo}/actions/runs/{rid}")
    if (
        row["repository"]["full_name"].lower() != repo.lower()
        or row["id"] != rid
        or row["event"] != "pull_request"
        or not single(row)
        or row["conclusion"] not in ("failure", "success")
    ):
        raise ValueError("Choose a completed PR run without reruns in this repository")
    run = fields(row, RUN)
    run["jobs"] = read_jobs(repo, rid, passed=True)
    return dict(
        schema=1,
        repo=repo,
        branch=branch or api("repos/" + repo)["default_branch"],
        runs=[run],
        fetched=datetime.now(timezone.utc).isoformat(),
    )


def current_repo():
    try:
        repo = subprocess.check_output(
            ["gh", "repo", "view", "--json", "nameWithOwner", "--jq", ".nameWithOwner"],
            text=True,
            timeout=30,
        ).strip()
    except (OSError, subprocess.SubprocessError):
        raise ValueError("Cannot resolve the project. Use --repo OWNER/REPO.") from None
    check_repo(repo)
    return repo


def read_jobs(repo, rid, passed=False):
    check_repo(repo)
    if type(rid) is not int or rid <= 0:
        raise ValueError("Invalid run ID")
    parts = api(f"repos/{repo}/actions/runs/{rid}/attempts/1/jobs?per_page=100", True)
    rows = []
    for page in parts:
        for j in page["jobs"]:
            record = fields(j, JOB)
            steps = j.get("steps", []) if passed or j["conclusion"] == "failure" else []
            counts = Counter(step["name"] for step in steps)
            if j["conclusion"] == "failure":
                record["failed_steps"] = [
                    dict(
                        fields(step, ("number", "name", "completed_at")),
                        unique_name=counts[step["name"]] == 1,
                    )
                    for step in steps
                    if step.get("conclusion") == "failure"
                ]
            if passed:
                record["passed_steps"] = [
                    step["name"]
                    for step in steps
                    if step.get("conclusion") == "success" and counts[step["name"]] == 1
                ]
            rows.append(record)
    if len(rows) != parts[0]["total_count"]:
        raise ValueError(f"Incomplete job list for {rid}")
    return rows


def jobs(r):
    data = r.get("jobs", [])
    if len({j["id"] for j in data}) != len(data) or any(
        j["run_id"] != r["id"] or j["run_attempt"] != 1 or j["status"] != "completed"
        for j in data
    ):
        raise ValueError(f"Ambiguous job identity in run {r['id']}")
    return data


def timeline(r, gates=()):
    data = [j for j in jobs(r) if j["conclusion"] != "skipped"]
    if not data or not all(j["completed_at"] for j in data):
        return None

    def end(j):
        return stamp(j["completed_at"])

    red = sorted(
        (j for j in data if j["conclusion"] == "failure" and j["name"] not in gates),
        key=end,
    )
    start = stamp(r["created_at"])
    if not red or any(end(j) < start for j in data):
        return None

    def failure(j):
        started = stamp(j["started_at"]) if j.get("started_at") else None
        valid = started is not None and start <= started <= end(j)
        failed_steps = []
        for step in j.get("failed_steps", []):
            done = stamp(step["completed_at"]) if step.get("completed_at") else None
            usable = done is not None and (started if valid else start) <= done <= end(
                j
            )
            failed_steps.append(
                dict(
                    name=step["name"],
                    number=step["number"],
                    at_s=done - start if usable else None,
                )
            )
        return dict(
            failed_steps=failed_steps,
            name=j["name"],
            job=j["id"],
            at_s=end(j) - start,
            before_start_s=started - start if valid else None,
            elapsed_s=end(j) - started if valid else None,
        )

    first, last = end(red[0]), max(map(end, data))
    return dict(
        run=r["id"],
        first_s=first - start,
        last_s=last - start,
        gap_s=last - first,
        first_jobs=[j["name"] for j in red if end(j) == first],
        later_red=any(end(j) > first for j in red),
        failures=[failure(j) for j in red],
    )


def matched(a, b, gates=()):
    """Partition observed names before comparing results. Absent is not skipped."""

    def index(run):
        groups = defaultdict(list)
        for job in jobs(run):
            groups[job["name"]].append(job)
        return groups

    def outcome(rows):
        if not rows:
            return None
        if len(rows) > 1:
            return "ambiguous"
        value = rows[0]["conclusion"]
        return value if isinstance(value, str) and value else "unknown"

    missing = [side for side, run in (("pr", a), ("push", b)) if "jobs" not in run]
    result = dict(
        pr=a["id"],
        push=b["id"],
        sha=a["head_sha"],
        compared=0,
        differences=[],
        uncompared=[],
        excluded_gates=[],
        missing_job_lists=missing,
    )
    if missing:
        return result

    left, right = index(a), index(b)
    for name in sorted(left.keys() | right.keys()):
        pr, push = left.get(name), right.get(name)
        x, y = outcome(pr), outcome(push)
        row = dict(name=name, pr_result=x, push_result=y)
        if name in gates:
            result["excluded_gates"].append(row)
        elif "ambiguous" in (x, y):
            result["uncompared"].append(dict(row, reason="ambiguous"))
        elif not pr or not push:
            result["uncompared"].append(dict(row, reason="pr_only" if pr else "push_only"))
        elif any(value not in ("success", "failure") for value in (x, y)):
            result["uncompared"].append(dict(row, reason="outcome"))
        else:
            result["compared"] += 1
            if x != y:
                result["differences"].append(
                    dict(row, pr_job=pr[0]["id"], push_job=push[0]["id"])
                )
    return result


def retry_record(r, gates):
    """Keep first-attempt observations separate from the final run status."""
    data = jobs(r)
    red = [
        j["name"]
        for j in data
        if j["conclusion"] == "failure" and j["name"] not in gates
    ]
    if not data:
        state = "unavailable"
    elif red:
        state = "failure_observed"
    elif any(j["conclusion"] == "failure" for j in data):
        state = "gate_only"
    elif any(j["conclusion"] == "cancelled" for j in data):
        state = "cancellation_observed"
    else:
        state = "no_failure_observed"
    return dict(
        run=r["id"],
        attempts=r["run_attempt"],
        final=r["conclusion"],
        first_attempt=state,
        first_failed_jobs=red,
    )


def isolated_gate_failures(runs, gates):
    """Report evidence for review without changing timing or policy denominators."""
    if not gates:
        return []
    evidence = []
    for run in runs:
        red = [j for j in jobs(run) if j["conclusion"] == "failure"]
        if any(j["name"] not in gates for j in red):
            continue
        for job in red:
            evidence.append(dict(
                run=run["id"],
                job=job["id"],
                name=job["name"],
                steps=[s["name"] for s in job.get("failed_steps", [])
                       if isinstance(s.get("name"), str) and s["name"]],
            ))
    return evidence


def summary(runs, keep=(), drop=(), gates=()):
    prs = [r for r in runs if r["event"] == "pull_request"]
    bad = [r for r in prs if failed(r)]
    times, missing, gate_only = [], [], []
    incomplete = {}
    for r in bad:
        t = timeline(r, gates)
        if t:
            times.append(t)
        elif gates and timeline(r):
            gate_only.append(r["id"])
        else:
            missing.append(r["id"])
            rows = jobs(r)
            if not rows:
                reason = "no_jobs"
            elif not any(j["conclusion"] == "failure" for j in rows):
                reason = (
                    "cancelled_without_failed_job"
                    if any(j["conclusion"] == "cancelled" for j in rows)
                    else "no_failed_job"
                )
            else:
                reason = "incomplete_timing"
            incomplete[str(r["id"])] = reason
    retries = [retry_record(r, gates) for r in prs if retried(r)]
    links = list(pairs(runs))
    checked = [matched(a, b, gates) for a, b in links if comparable(a, b)]
    unique = defaultdict(list)
    for t in times:
        names = {j["name"] for j in t["failures"]}
        if len(names) == 1:
            unique[next(iter(names))].append(t["run"])
    result = dict(
        pr=len(prs),
        push=len(runs) - len(prs),
        pr_outcomes=dict(Counter(str(r["conclusion"] or "unfinished") for r in prs)),
        unfinished_runs=[
            dict(
                run=r["id"], event=r["event"], attempt=r["run_attempt"],
                status=r["status"] if r["status"] in ACTIVE_STATES else "unknown",
            )
            for r in runs if r["status"] != "completed"
        ],
        failed_once=len(bad),
        missing=missing,
        missing_reasons=incomplete,
        observed_pr_jobs=sorted({j["name"] for r in prs for j in jobs(r)}),
        gate_only=gate_only,
        isolated_gate_failures=isolated_gate_failures(bad, gates),
        measurable=len(times),
        later_red=sum(t["later_red"] for t in times),
        sole_failure_runs=dict(unique),
        reruns=retries,
        extra_attempts=sum(t["attempts"] - 1 for t in retries),
        first_attempt_observations=dict(Counter(t["first_attempt"] for t in retries)),
        medians={
            k: median(t[k] for t in times) if times else None
            for k in ("first_s", "last_s", "gap_s")
        },
        paired=len(links),
        comparable_pairs=sum(bool(c["compared"]) for c in checked),
        incomplete_pairs=sum(
            bool(c["uncompared"] or c["missing_job_lists"]) for c in checked
        ),
        discordant_pairs=sum(bool(c["differences"]) for c in checked),
        compared_jobs=sum(c["compared"] for c in checked),
        discordant_jobs=sum(len(c["differences"]) for c in checked),
        pairs=checked,
        timelines=times,
    )
    if keep or drop:

        def visible(t):
            return any(
                (j["name"] in keep if keep else j["name"] not in drop)
                for j in t["failures"]
            )

        lost = [t["run"] for t in times if not visible(t)]
        result["what_if"] = dict(
            mode="keep" if keep else "drop",
            names=sorted(keep or drop),
            retained=len(times) - len(lost),
            lost_runs=lost,
            verdict=(
                "counterexample"
                if lost
                else "no_counterexample_observed" if times else "insufficient_data"
            ),
        )
    return result


def analyze(snap, keep=(), drop=(), gates=(), workflow=None, review=None):
    if snap.get("schema", 1) != 1:
        raise ValueError("Unsupported snapshot format")
    if review is not None:
        if gates:
            raise ValueError("Use either a review or explicit gates")
        workflow, gates = validate_review(review, snap, workflow)
    runs = snap["runs"]
    if not isinstance(runs, list) or len({r["id"] for r in runs}) != len(runs):
        raise ValueError("Invalid or duplicate run IDs, refresh snapshot")
    by = defaultdict(list)
    for r in runs:
        if r["event"] not in ("push", "pull_request"):
            raise ValueError("Unexpected event")
        for key in ("id", "workflow_id", "run_attempt"):
            if type(r[key]) is not int or r[key] < 1:
                raise ValueError("Invalid numeric identifier")
        if workflow and workflow not in (
            str(r["workflow_id"]),
            r["path"],
            r["path"].split("/")[-1],
        ):
            continue
        if "jobs" in r:
            for j in jobs(r):
                if (
                    not isinstance(j["name"], str)
                    or not j["name"]
                    or type(j["id"]) is not int
                    or j["id"] <= 0
                ):
                    raise ValueError("Invalid job name or ID")
        by[str(r["workflow_id"]) + " " + r["path"]].append(r)
    if workflow and runs and not by:
        raise ValueError("No such workflow in this snapshot")
    if keep and drop:
        raise ValueError("Choose keep or drop")
    selected = set(keep or drop)
    if selected.intersection(gates):
        raise ValueError("A summary gate cannot be selected as evidence")
    if (selected or gates) and len(by) > 1:
        raise ValueError("Choose --workflow before comparing names across workflows")
    if selected or gates:
        seen = {
            j["name"]
            for group in by.values()
            for r in group
            if r["event"] == "pull_request"
            for j in jobs(r)
        }
        unknown = (selected | set(gates)) - seen
        if unknown:
            choices = sorted(seen)
            close = difflib.get_close_matches(
                sorted(unknown)[0], choices, n=5, cutoff=0.45
            )
            raise ValueError(
                "No exact job match / 找不到该任务 "
                + json.dumps(sorted(unknown), ensure_ascii=False)
                + ". Use a displayed name / 请使用实际任务名 "
                + json.dumps(close or choices[:10], ensure_ascii=False)
            )
    reports = {}
    for key, group in sorted(by.items()):
        result = summary(group, keep, drop, gates)
        profile(result, group, review or {}, stamp)
        reports[key] = result
    return reports


def render_unfinished(snap, report, chinese=False):
    if not report["unfinished_runs"]:
        return
    print(
        "采集时尚未结束。请打开运行核对当前任务，单凭状态无法判断排队时长或原因。"
        if chinese else
        "Unfinished at capture. Check current jobs on GitHub. Status alone gives no queue duration or cause."
    )
    for item in report["unfinished_runs"]:
        rid, attempt, state = item["run"], item["attempt"], item["status"]
        source = (
            f"#{rid}" if snap.get("synthetic")
            else f"https://github.com/{snap['repo']}/actions/runs/{rid}"
        )
        event = "PR" if item["event"] == "pull_request" else ("推送" if chinese else "Push")
        print(" ", source, event,
              f"第 {attempt} 次尝试" if chinese else f"attempt {attempt}",
              ACTIVE_STATES.get(state, "未知") + f" ({state})" if chinese else state)


def render_gate_review(snap, report, chinese=False):
    failures = report["isolated_gate_failures"]
    if not failures:
        return
    print(
        "仅已排除的汇总任务报错。请复查失败步骤、依赖和脚本，再决定是否继续排除。"
        if chinese else
        "Only excluded summaries failed in these runs. Recheck steps, dependencies and scripts."
    )
    for item in failures:
        rid, jid = item["run"], item["job"]
        source = (
            f"#{rid} / #{jid}" if snap.get("synthetic")
            else f"https://github.com/{snap['repo']}/actions/runs/{rid}/job/{jid}"
        )
        steps = item["steps"] or ["缺少失败步骤" if chinese else "Failed step unavailable"]
        print(" ", source, json.dumps(item["name"], ensure_ascii=False),
              json.dumps(steps, ensure_ascii=False))


def render(snap, reports):
    def evidence(rid):
        if snap.get("synthetic"):
            return f"demo run {rid}"
        return f"https://github.com/{snap['repo']}/actions/runs/{rid}"

    print(
        "CI Replay",
        json.dumps(snap["repo"]),
        "PR vs push to",
        json.dumps(snap["branch"]),
    )
    if snap.get("synthetic"):
        print("Synthetic example. No requests made.")
    if not reports:
        print("No matching runs. Insufficient data. Keep the current checks.")
    for key, z in reports.items():
        print("\n" + json.dumps(key), f"PR {z['pr']}, push {z['push']}")
        print("PR outcomes:", json.dumps(z["pr_outcomes"], sort_keys=True))
        if z["reruns"]:
            print(
                f"Retried PR runs: {len(z['reruns'])}, extra attempts: {z['extra_attempts']}.",
                "First attempt:",
                json.dumps(z["first_attempt_observations"], sort_keys=True),
            )
        render_unfinished(snap, z)
        render_gate_review(snap, z)
        n = z["measurable"]
        print(
            f"Single-attempt PR failures: {z['failed_once']}. Measured: {n}. "
            f"Missing: {len(z['missing'])}. Gate-only: {len(z['gate_only'])}. Later red: {z['later_red']}."
        )
        if z["missing_reasons"]:
            print(
                "Unmeasured:", json.dumps(dict(Counter(z["missing_reasons"].values())))
            )
        if n:
            m = z["medians"]
            print(
                f"Medians: first failure {m['first_s']:g}s, last completion {m['last_s']:g}s, "
                f"per-run gap {m['gap_s']:g}s."
            )
            t = max(z["timelines"], key=lambda t: t["gap_s"])
            print(
                f"Largest gap {t['gap_s']:g}s",
                evidence(t["run"]),
                "first",
                json.dumps(t["first_jobs"]),
            )
            signal = t["failures"][0]
            if signal["before_start_s"] is not None:
                print(
                    f"  First failing job: {signal['before_start_s']:g}s before start, "
                    f"{signal['elapsed_s']:g}s elapsed. Before-start includes dependencies."
                )
            for step in signal["failed_steps"]:
                when = f" at +{step['at_s']:g}s" if step["at_s"] is not None else ""
                print("  Failed step" + when + ":", json.dumps(step["name"]))
            for name, ids in sorted(
                z["sole_failure_runs"].items(), key=lambda it: -len(it[1])
            ):
                print(
                    "Only observed failing name:",
                    json.dumps(name),
                    f"in {len(ids)} run(s). Example:",
                    evidence(ids[0]),
                )
        else:
            print("Insufficient failure history for a timing or selection estimate.")
        if z["paired"]:
            print(
                f"Same-head pairs: {z['paired']}. With comparable jobs: {z['comparable_pairs']}. "
                f"With comparison gaps: {z['incomplete_pairs']}. "
                f"With disagreement: {z['discordant_pairs']}."
            )
            labels = {
                "pr_only": "PR only",
                "push_only": "Push only",
                "ambiguous": "Duplicate name",
                "outcome": "Other outcome",
            }
            for c in z["pairs"]:
                if not (c["uncompared"] or c["missing_job_lists"] or c["excluded_gates"]):
                    continue
                print("PR", evidence(c["pr"]), "vs push", evidence(c["push"]))
                for side in c["missing_job_lists"]:
                    print("  Job list unavailable:", side)
                for job in c["uncompared"] + c["excluded_gates"]:
                    label = labels.get(job.get("reason"), "Excluded summary")
                    print(
                        f"  {label}:", json.dumps(job["name"]),
                        json.dumps(job["pr_result"] or "absent"), "vs",
                        json.dumps(job["push_result"] or "absent"),
                    )
            for c in z["pairs"]:
                if c["differences"]:
                    print(
                        "Example pair with different results:",
                        evidence(c["pr"]),
                        evidence(c["push"]),
                    )
                    for diff in c["differences"]:
                        print(
                            " ",
                            json.dumps(diff["name"]),
                            diff["pr_result"],
                            "vs",
                            diff["push_result"],
                        )
                    break
        if "verification" in z:
            v = z["verification"]
            print("Follow-up:", evidence(v["run"]), v["sha"], v["conclusion"])
            for check in v["checks"]:
                print(" ", json.dumps(check["name"]), check["status"])
            print(
                "Historical failure checks confirmed."
                if v["confirmed"]
                else "Verification requires review."
            )
        if "what_if" in z:
            w = z["what_if"]
            if n:
                print(
                    f"{w['mode'].upper()} {json.dumps(w['names'])}: retained a failure in {w['retained']}/{n}. "
                    f"Lost signal in {len(w['lost_runs'])}/{n}."
                )
                for rid in w["lost_runs"]:
                    print("  Lost:", evidence(rid))
                if not w["lost_runs"]:
                    print(
                        "No counterexample in this sample. This does not establish coverage."
                    )
    print(
        "\nJob outcomes only. Check summary gates, dependencies and setup errors. "
        "No savings, cause or safe skips inferred."
    )


def write_new(path, content):
    fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(content)


def html_report(payload, language):
    """Keep all snapshot text in a non-executable JSON data block."""
    template = Path(__file__).resolve().parents[1] / "assets" / "report.html"
    data = json.dumps(payload, allow_nan=False, ensure_ascii=True).replace(
        "<", r"\u003c"
    )
    document = template.read_text(encoding="utf-8")
    decisions = template.with_name("decision.js").read_text(encoding="utf-8")
    document = document.replace("/* DECISIONS */", decisions)
    script = document.split("<script>", 1)[1].split("</script>", 1)[0]
    digest = base64.b64encode(hashlib.sha256(script.encode()).digest()).decode()
    return (
        document.replace("__SCRIPT_HASH__", digest)
        .replace('lang="en"', f'lang="{language}"', 1)
        .replace("<!--REPORT_DATA-->", data, 1)
    )


def render_chinese(snap, reports):
    print("CI Replay · " + json.dumps(snap["repo"], ensure_ascii=False))
    if not reports:
        print("没有匹配的运行记录。请核对仓库和工作流。")
    for key, z in reports.items():
        print(json.dumps(key, ensure_ascii=False))
        print(
            f"PR 运行 {z['pr']} 次，失败 {z['failure_total']} 次，可回放 {z['measurable']} 次。"
            f"已结束的重跑 {len(z['reruns'])} 次。"
        )
        render_unfinished(snap, z, chinese=True)
        render_gate_review(snap, z, chinese=True)
        if z["priority"]:
            item = z["signals"][z["priority"]]
            print(
                "建议保留",
                json.dumps(z["priority"], ensure_ascii=False),
                f"。{item['count']} 次只有这个任务名报告失败。",
            )
            if not snap.get("synthetic"):
                print(
                    f"https://github.com/{snap['repo']}/actions/runs/{item['example']}"
                )
            tail = item["step_tail_s"]
            if tail["n"]:
                print(
                    f"失败步骤结束到任务结束的中位间隔为 {tail['median']:g} 秒，共 {tail['n']} 条。"
                )
        elif not z["measurable"]:
            print("缺少可回放的失败记录，保留现有检查并核对缺失原因。")
        if "what_if" in z and z["measurable"]:
            print(f"模拟漏报 {len(z['what_if']['lost_runs'])} / {z['measurable']} 次。")
        if "verification" in z:
            print(
                "已核对历史失败项。"
                if z["verification"]["confirmed"]
                else "复验仍有待核对项。"
            )


def main():
    p = argparse.ArgumentParser(description=__doc__)
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument(
        "--here", action="store_true", help="Use the current GitHub project via gh"
    )
    g.add_argument("--repo", help="OWNER/REPO on GitHub.com (requires gh)")
    g.add_argument(
        "--offline", type=Path, help="Replay a saved snapshot without network access"
    )
    g.add_argument(
        "--demo",
        action="store_true",
        help="Use bundled synthetic data without network access",
    )
    p.add_argument(
        "--workflow", help="Workflow filename or ID, also filters offline data"
    )
    p.add_argument(
        "--branch", help="Push comparison branch (default: repository default)"
    )
    p.add_argument(
        "--sample", type=int, help="Runs per event, newest first (default 20)"
    )
    p.add_argument(
        "--save", type=Path, help="Write metadata snapshot to a NEW local file"
    )
    p.add_argument(
        "--check-runners",
        action="store_true",
        help="Read annotations for failed PRs with only cancelled signals",
    )
    p.add_argument(
        "--review",
        type=Path,
        help="Checked dependencies and summaries for one workflow (JSON)",
    )
    p.add_argument(
        "--run",
        type=int,
        help="Capture one completed PR run for later verification (use --save)",
    )
    p.add_argument(
        "--verify",
        type=Path,
        help="Compare an offline baseline with a newer single-run snapshot",
    )
    p.add_argument("--expect-sha", help="Pin verification to this full PR head SHA")
    selection = p.add_mutually_exclusive_group()
    selection.add_argument(
        "--keep", action="append", help="Only keep this exact job name (repeatable)"
    )
    selection.add_argument(
        "--drop", action="append", help="Exclude this exact job name (repeatable)"
    )
    p.add_argument(
        "--gate",
        action="append",
        help="Ignore a verified summary job as independent evidence (repeatable)",
    )
    p.add_argument(
        "--json", action="store_true", help="Include full comparisons and timelines"
    )
    p.add_argument(
        "--html", type=Path, help="Write an interactive report to a NEW local HTML file"
    )
    p.add_argument(
        "--lang",
        choices=("en", "zh-CN"),
        help="Initial language for --html (default en)",
    )
    a = p.parse_args()
    if a.lang and not a.html:
        p.error("--lang requires --html")
    if a.html and a.html.exists():
        p.error("Refusing to overwrite a report")
    if a.html and a.save and a.html.resolve() == a.save.resolve():
        p.error("Choose separate report and snapshot paths")
    if a.check_runners and (a.run is not None or not (a.repo or a.here)):
        p.error("--check-runners requires a live history via --repo or --here")
    if a.run is not None and (
        a.run <= 0
        or not a.save
        or not (a.repo or a.here)
        or a.sample
        or a.workflow
        or a.review
        or a.gate
        or a.keep
        or a.drop
    ):
        p.error(
            "Use --run with --repo or --here and --save, without filters or policies"
        )
    if a.review and (a.gate or a.repo or a.here):
        p.error("Apply --review to an offline snapshot without --gate")
    if a.verify and not a.offline:
        p.error("Use --verify with --offline")
    if a.expect_sha is not None and (
        not a.verify or not re.fullmatch("[a-f0-9]{40}", a.expect_sha)
    ):
        p.error("Use --expect-sha with --verify and a full lowercase commit SHA")
    if not (a.repo or a.here) and (a.branch or a.sample is not None or a.save):
        p.error("Branch, sample and save require --repo")
    if a.sample is not None and a.sample < 1:
        p.error("Choose a positive sample size")
    if a.save and a.save.exists():
        p.error("Refusing to overwrite a snapshot")
    if a.here:
        a.repo = current_repo()
    if a.run is not None:
        snap = capture_run(a.repo, a.run, a.branch)
    elif a.repo:
        snap = collect(a.repo, a.workflow, a.branch, a.sample or 20, a.check_runners)
    else:
        source = (
            Path(__file__).resolve().parents[1] / "assets" / "demo.json"
            if a.demo
            else a.offline
        )
        snap = json.loads(source.read_text(encoding="utf-8"))
    check_repo(snap["repo"])
    if not isinstance(snap["branch"], str) or not snap["branch"]:
        raise ValueError("Missing branch")
    review = json.loads(a.review.read_text(encoding="utf-8")) if a.review else None
    if a.review and not isinstance(review, dict):
        raise ValueError("Expected a workflow review object")
    reports = analyze(
        snap,
        a.keep or (),
        a.drop or (),
        a.gate or (),
        a.workflow if not a.repo else None,
        review,
    )
    if a.verify:
        later = json.loads(a.verify.read_text(encoding="utf-8"))
        verify(snap, later, reports, a.expect_sha, stamp, jobs, review, a.gate or ())
    payload = dict(
        schema=1,
        repo=snap["repo"],
        branch=snap["branch"],
        synthetic=bool(snap.get("synthetic")),
        fetched=snap.get("fetched"),
        gates=review["gates"] if review else a.gate or [],
        review=review,
        workflows=reports,
    )
    if a.html:
        page = html_report(payload, a.lang or "en")
    if a.save:
        write_new(a.save, json.dumps(snap, allow_nan=False))
    if a.html:
        write_new(a.html, page)
        print("Local HTML report:", ascii(str(a.html.resolve())), file=sys.stderr)
    if (a.drop or a.keep) and not (a.gate or review or a.json):
        print(
            "汇总任务尚未核实，请先检查工作流依赖。"
            if a.lang == "zh-CN"
            else "No summary jobs excluded. Verify dependencies before trusting retained signals."
        )
    if a.json:
        print(json.dumps(payload, allow_nan=False))
    else:
        (render_chinese if a.lang == "zh-CN" else render)(snap, reports)


if __name__ == "__main__":
    try:
        main()
    except (
        OSError,
        subprocess.SubprocessError,
        ValueError,
        KeyError,
        TypeError,
        AttributeError,
        IndexError,
    ) as exc:
        message = "".join(c if c.isprintable() else " " for c in str(exc))
        prefix = "未生成结论，请核对输入。 " if "zh-CN" in sys.argv else "No verdict: "
        sys.exit(prefix + message)
