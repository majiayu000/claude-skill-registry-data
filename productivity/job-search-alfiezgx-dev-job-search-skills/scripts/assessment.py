#!/usr/bin/env python3
"""Check one fixed job description against a private evidence map, offline."""

import argparse
import hashlib
import json
from pathlib import Path

from market import public as clean_url
from shortlist import array, check, evidence_index, key_for, record, text, unique_fields


KINDS = ("core", "important", "hard", "preference")
MATCHES = ("direct", "transfer", "missing")


def freeze(employer):
    """Fingerprint the employer's criteria before considering candidate claims."""
    record(employer, "employer", "key company role url requirements")
    key_for(employer.get("key"), "employer.key")
    clean_url(employer.get("url"), "employer.url")
    for field in ("company", "role"):
        text(employer.get(field), "employer." + field)
    ids, needs = set(), set()
    rows = array(employer.get("requirements"), "employer.requirements")
    for i, row in enumerate(rows):
        path = f"employer.requirements[{i}]"
        record(row, path, "id kind need basis")
        rid = text(row.get("id"), path + ".id")
        check(rid == row["id"] and rid.casefold() not in ids, f"{path} needs a unique, trimmed id")
        ids.add(rid.casefold())
        check(row.get("kind") in KINDS, f"{path}.kind must be one of {KINDS}")
        need = " ".join(text(row.get("need"), path + ".need").casefold().split())
        check(need not in needs, f"{path} repeats a requirement")
        needs.add(need)
        text(row.get("basis"), path + ".basis")
    check(any(row["kind"] == "core" for row in rows), "Identify at least one core outcome")
    payload = json.dumps(employer, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def match_index(rows, kinds, evidence):
    """Require one explicit, justified assessment per criterion, including gaps."""
    results = {}
    for i, row in enumerate(array(rows, "matches")):
        path = f"matches[{i}]"
        record(row, path, "id match evidence why")
        rid = text(row.get("id"), path + ".id")
        check(rid in kinds and rid not in results, f"{path} has unknown or repeated requirement id")
        label = row.get("match")
        check(label in MATCHES or (label == "conflict" and kinds[rid] == "hard"),
              f"{path} needs direct, transfer, missing or (hard only) conflict")
        text(row.get("why"), path + ".why")
        refs = array(row.get("evidence"), path + ".evidence")
        check(bool(refs) == (label != "missing"), f"{path} needs evidence unless missing")
        seen = set()
        for ref in refs:
            eid = text(ref, path + ".evidence ID")
            check(eid not in seen, f"{path} repeats an evidence ID")
            check(evidence.get(eid) == "verified", f"{path} needs verified, sourced evidence IDs")
            seen.add(eid)
        results[rid] = label
    check(results.keys() == kinds.keys(), "Match every requirement, including missing ones")
    return results


def secondary_case(data, kinds, core):
    """Check a deliberately limited case against the *current* direct work and gaps."""
    if "secondary" not in data:
        return False
    case = data["secondary"]
    record(case, "secondary", "anchor gaps reason revisit")
    anchor = text(case.get("anchor"), "secondary.anchor")
    text(case.get("reason"), "secondary.reason")
    text(case.get("revisit"), "secondary.revisit")
    gaps = [text(i, "secondary gap") for i in array(case.get("gaps"), "secondary.gaps")]
    check(len(gaps) == len(set(gaps)), "Repeated secondary gap")
    check(all(kinds.get(i) == "core" for i in [anchor, *gaps]),
          "Only core work can appear in the secondary case")
    # Revisit the decision if a correction changes its basis. Keep every gap visible.
    return anchor in core["direct"] and set(gaps) == set(core["missing"])


def assess(data):
    """Keep the original order and denominators independent of candidate and history."""
    record(data, "assessment", "employer sha256 goal relevance history gates evidence matches secondary")
    employer = data.get("employer")
    fingerprint = freeze(employer)
    check(data.get("sha256") == fingerprint, "Employer criteria differ from the frozen fingerprint")
    goal = text(data.get("goal"), "goal")
    relevance, history = data.get("relevance"), data.get("history")
    check(relevance in ("target", "adjacent", "outside", "unknown"), "Invalid relevance")
    check(history in ("new", "tracked", "unknown"), "Invalid history")
    gates = data.get("gates", {})
    check(isinstance(gates, dict), "gates must be an object")
    for name, value in gates.items():
        check(text(name, "gate") == name, "Use trimmed gate names")
        check(value in ("pass", "fail", "unknown"), "Each gate needs pass, fail or unknown")

    kinds = {row["id"]: row["kind"] for row in employer["requirements"]}
    matches = match_index(data.get("matches"), kinds, evidence_index(data.get("evidence")))
    groups = {kind: {label: [] for label in MATCHES} for kind in KINDS}
    hard = groups["hard"]
    hard["conflict"] = []
    gaps = []
    for rid, kind in kinds.items():
        label = matches[rid]
        groups[kind][label].append(rid)
        if kind in ("core", "important") and label != "direct":
            gaps.append(rid)

    if hard["conflict"]:
        eligibility = "fail"
    elif hard["missing"] or hard["transfer"]:
        eligibility = "unknown"
    else:
        eligibility = "pass" if hard["direct"] else "none"

    core = groups["core"]
    important = groups["important"]
    if not (core["direct"] or core["transfer"]):
        fit = "unsupported"
    elif core["missing"]:
        fit = "incomplete"
    elif core["transfer"]:
        fit = "transfer"
    else:
        fit = "direct"
    # Weak analogies warrant a check when no supporting duty has evidence.
    isolated = (not core["direct"] and bool(important["missing"])
                and not (important["direct"] or important["transfer"]))
    limited = secondary_case(data, kinds, core)
    needs_case = bool(core["missing"]) or "secondary" in data
    if eligibility == "fail" or "fail" in gates.values() or relevance == "outside":
        action = "skip"
    elif history == "tracked":
        action = "tracked"
    elif (eligibility == "unknown" or history == "unknown" or relevance == "unknown"
          or gates.get("listing") != "pass" or "unknown" in gates.values()
          or isolated or (needs_case and not limited)):
        action = "verify"
    else:
        action = "review"

    # Priority is about the value of preparing this application, never eligibility.
    priority = basis = None
    if action == "review":
        if limited:
            priority, basis = "secondary", "accepted-gaps" if core["missing"] else "candidate-choice"
        elif relevance == "adjacent":
            priority, basis = "secondary", "adjacent"
        elif not core["direct"]:
            priority, basis = "secondary", "transfer-only"
        else:
            priority, basis = "primary", "target"

    return dict(key=key_for(employer["key"], "key"), sha256=fingerprint,
                priority=priority, priority_basis=basis,
                goal=goal, relevance=relevance, history=history,
                work=dict(core=core, important=important), fit=fit, gaps=gaps,
                hard=hard, eligibility=eligibility, preference=groups["preference"],
                gates=gates, action=action)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("freeze", "assess"))
    parser.add_argument("file", type=Path, help="employer object for freeze, full assessment for assess")
    args = parser.parse_args()
    try:
        data = json.loads(args.file.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_fields)
        print(freeze(data) if args.mode == "freeze" else json.dumps(assess(data), indent=2, ensure_ascii=False))
    except (ValueError, OSError, RecursionError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
