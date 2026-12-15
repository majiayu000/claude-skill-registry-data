"""Review matched interview windows, flag eligibility concerns and propose one experiment."""

from collections import Counter, defaultdict
from itertools import combinations

import outcomes

ACTIONS = {
    "ownership": "Try one verified decision in the opening bullet. Name who approved it.",
    "scope": "Test a verified measure of scope. Separate the pilot from the rollout.",
    "technical": "Lead with a reproducible work sample and identify which steps were yours.",
    "eligibility": "Recheck the original wording, timeframe and recorded choice before reuse.",
    "credential": "Check the exact prerequisite against current proof before spending time on a draft.",
    "compensation": "Check the published base range and level first. Keep the private minimum unchanged.",
    "location": "Check the actual employing location before tailoring the next draft.",
}


def comparisons(groups21, groups28):
    """Compare only family pairs observed in the same geography and level on both dates."""
    earlier = {(g["geography"], g["level"], r["family"]): r
               for g in groups21 for r in g["families"]}
    for group in groups28:
        area, level = group["geography"], group["level"]
        mature = [row for row in group["families"] if row["mature"]]
        for pair in combinations(mature, 2):
            families = [r["family"] for r in pair]
            initial = [earlier[area, level, family] for family in families]
            a, b = [r["mature"] for r in pair]
            x, y = [r["interview"] for r in initial]
            u, v = [r["interview"] for r in pair]
            d21, d28 = x * b - y * a, u * b - v * a
            if d21 * d28 < 0:
                status = "reversed"
            elif bool(d21) != bool(d28):
                status = "tie-change"
            else:
                status = "unchanged" if d21 else "tied"
            yield dict(geography=area, level=level, families=families, mature=[a, b],
                       interviews_21=[x, y], interviews_28=[u, v], status=status,
                       small_sample=min(a, b) < outcomes.SMALL)


def learn(history, notes, as_of):
    """Use private, redacted category codes. Never rewrite a score, constraint or history."""
    full = outcomes.report(history, as_of, 28)
    panel = []
    timeline = {}
    for row in history["applications"]:
        first = outcomes.milestones(row["events"], as_of)
        start = first.get("sent") or first.get("confirmed")
        if start and (as_of - start).days >= 28:
            panel.append(row)
        timeline[row["key"].lower()] = (row, start, first)
    # A shorter cutoff on the full history would accidentally admit a younger cohort.
    early = outcomes.report({"applications": panel}, as_of, 21)
    matched = list(comparisons(early["groups"], full["groups"]))

    if not isinstance(notes, list):
        raise ValueError("Supply a list of coded observations")
    ignored = Counter()
    evidence = defaultdict(dict)
    for i, note in enumerate(notes):
        if not isinstance(note, dict) or set(note) != {"key", "at", "source", "reason"}:
            raise ValueError("Use only key, at, source and reason in each observation")
        source, reason = note["source"], note["reason"]
        if source not in ("employer", "guess", "generic") or reason not in (*ACTIONS, "other"):
            raise ValueError("Use a known source and reason code")
        if not isinstance(note["key"], str) or note["key"].lower() not in timeline:
            raise ValueError("Match each observation to a recorded application")
        key = note["key"].lower()
        at = outcomes.day(note["at"])
        row, start, first = timeline[key]
        if at > as_of:
            ignored["future"] += 1
        elif source != "employer" or reason == "other":
            ignored["unattributed"] += 1
        elif not start or not any(name in first and start <= first[name] <= at
                                  for name in ("interview", "offer", "rejected")):
            ignored["unanchored"] += 1
        else:
            group = tuple(outcomes.tag(row[tag]) for tag in outcomes.TAGS) + (reason,)
            # A second copy or reminder cannot make one piece of feedback more influential.
            seen = evidence[group]
            if key in seen:
                ignored["duplicate"] += 1
            seen[key] = min((at, i), seen.get(key, (at, i)))

    # A rare eligibility concern still needs a check before any answer is reused.
    # Retain the existing experiment ranking and cite only deduplicated note positions.
    process_checks = []
    indices = sorted(i for group, refs in evidence.items() if group[-1] == "eligibility"
                     for _, i in refs.values())
    if indices:
        process_checks.append(dict(reason="eligibility", note_indices=indices,
                                   action=ACTIONS["eligibility"]))
    experiments = []
    if evidence:
        # Prefer an issue raised in more distinct applications. Break ties by recency.
        def order(group):
            refs = evidence[group]
            return -len(refs), -max(at for at, _ in refs.values()).toordinal(), group

        chosen = min(evidence, key=order)
        area, level, family, reason = chosen
        experiments.append(dict(geography=area, level=level, family=family, reason=reason,
                                note_indices=sorted(i for _, i in evidence[chosen].values()),
                                action=ACTIONS[reason],
                                measure="Log one change on comparable new roles and recheck after 28 days."))
    return dict(as_of=as_of.isoformat(), stats=full["stats"], ignored=dict(ignored),
                comparisons=matched, process_checks=process_checks, experiments=experiments, review_only=True,
                caution="Use the same 28-day cohort at both cutoffs. No causal inference or automatic ranking.")
