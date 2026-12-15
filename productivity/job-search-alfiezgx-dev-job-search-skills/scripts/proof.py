#!/usr/bin/env python3
"""Locate packet passages affected by a corrected claim. No source text in the index."""

import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import re

import packet
import shortlist


def digest(value):
    canonical = json.dumps(value, ensure_ascii=True, sort_keys=True, separators=(",", ":"))
    return sha256(canonical.encode("ascii")).hexdigest()


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=shortlist.unique_fields)


def sources(search):
    if not isinstance(search, dict):
        raise ValueError("Supply the current evidence file")
    data = search.get("evidence")
    status = shortlist.evidence_index(data)
    return {e["id"].strip(): digest(e) for e in data if status[e["id"].strip()] == "verified"}


def sections(draft):
    """Stable zero-based paths into all factual copy, including employers and dates."""
    packet.render(draft)
    output = {"summary": draft["summary"], "interview": draft["interview"]}
    for i, job in enumerate(draft["positions"]):
        output[f"job.{i}"] = [job[k] for k in ("title", "employer", "dates")]
        for j, bullet in enumerate(job["bullets"]):
            output[f"job.{i}.bullet.{j}"] = bullet
    for i, item in enumerate(draft["education"]):
        output[f"education.{i}"] = item
    for i, item in enumerate(draft.get("answers", [])):
        output[f"answer.{i}"] = [item["question"], item["answer"]]
    return output


def label(value):
    if not isinstance(value, str) or not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_.:-]{0,127}", value):
        raise ValueError("Use a short public job key, claim ID or neutral version tag")
    return value


def index(search, draft, mapping, version):
    """Save fingerprints of the content and the references reviewed by the candidate."""
    if not isinstance(draft, dict) or not isinstance(mapping, dict):
        raise ValueError("Expected a packet object and support map")
    key = shortlist.key_for(draft.get("key"), "packet key")
    claims = sources(search)
    parts = sections(draft)
    if set(parts) != set(mapping):
        raise ValueError("Support map must cover exactly these sections: " + ", ".join(parts))
    result = dict(schema=1, key=key, version=label(version), packet=digest(draft), fields={})
    for field, copy in parts.items():
        refs = shortlist.array(mapping[field], field)
        if (not refs and field != "interview") or not all(label(ref) in claims for ref in refs):
            raise ValueError(f"{field} needs verified, sourced claim IDs")
        if len(set(refs)) != len(refs):
            raise ValueError(f"Duplicate evidence ID in {field}")
        result["fields"][field] = dict(copy=digest(copy), claims={ref: claims[ref] for ref in refs})
    return result


def compare(search, record, draft=None):
    """Compare the original wording, source and status with the current claim bank."""
    current = sources(search)
    if (not isinstance(record, dict) or record.get("schema") != 1
            or not isinstance(record.get("fields"), dict) or not {"summary", "interview"} <= record["fields"].keys()):
        raise ValueError("Invalid packet index")
    key = label(record.get("key"))
    version = label(record.get("version"))
    checked = sections(draft) if draft is not None else None
    changed = {}
    for field, data in record["fields"].items():
        label(field)
        if not isinstance(data, dict) or not isinstance(data.get("claims"), dict) or (not data["claims"] and field != "interview"):
            raise ValueError("Malformed field index")
        refs = [label(i) for i, old in data["claims"].items() if i not in current or current[i] != old]
        if checked is not None and (field not in checked or digest(checked[field]) != data.get("copy")):
            refs.append("text-changed")
        if refs:
            changed[field] = sorted(refs)
    if checked is not None:
        for field in checked.keys() - record["fields"].keys():
            changed[field] = ["new-field"]
        if digest(draft) != record.get("packet"):
            changed["packet"] = ["file-changed"]
    return dict(key=key, version=version, review=bool(changed), changes=changed,
                checked_packet=draft is not None)


def preflight(search, record, draft, today):
    """Stop generation if the evidence, copy, job identity or eligibility has changed."""
    outcome = compare(search, record, draft)
    if outcome["review"]:
        raise ValueError("Review changed evidence or copy before generating this packet")
    rows = shortlist.evaluate(search, today)["rows"]
    row = next((r for r in rows if r["key"] == outcome["key"]), None)
    if not row or row["verdict"] != "shortlist":
        raise ValueError("Role missing, tracked or requires review. Check the current listing")
    if (row["key"] != shortlist.key_for(draft["key"], "key")
            or row["company"] != draft["company"] or row["role"] != draft["role"]
            or row["url"] != shortlist.clean_url(draft["url"], "url")):
        raise ValueError("Packet and listing refer to different roles")
    checked = shortlist.day(draft["checked"], "checked")
    if not 0 <= (today - checked).days <= 7:
        raise ValueError("Recheck this packet date and role before use")


def save(path, record):
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump(record, f, indent=2, sort_keys=True)
        f.write("\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="mode", required=True)
    create = modes.add_parser("index", help="index a reviewed packet against the current evidence")
    create.add_argument("search", type=Path)
    create.add_argument("packet", type=Path)
    create.add_argument("support", type=Path)
    create.add_argument("--version", required=True)
    create.add_argument("--out", type=Path, required=True)
    check = modes.add_parser("check", help="find affected packets and passages after a correction")
    check.add_argument("search", type=Path)
    check.add_argument("indexes", type=Path, nargs="+")
    check.add_argument("--packet", type=Path, help="also check a single packet against its index")
    check.add_argument("--json", action="store_true")
    args = parser.parse_args()
    try:
        search = read(args.search)
        if args.mode == "index":
            record = index(search, read(args.packet), read(args.support), args.version)
            save(args.out, record)
            print(f"Indexed {len(record['fields'])} fields. Keep this file private.")
            return 0
        if args.packet and len(args.indexes) != 1:
            raise ValueError("--packet checks one index at a time")
        draft = read(args.packet) if args.packet else None
        rows = [compare(search, read(path), draft) for path in args.indexes]
        if len({(row['key'], row['version']) for row in rows}) != len(rows):
            raise ValueError("Duplicate job and version in packet indexes")
    except (ValueError, OSError, RecursionError, TypeError) as exc:
        parser.error(str(exc))
    if args.json:
        print(json.dumps(rows, indent=2, sort_keys=True))
    else:
        for row in rows:
            print(row["key"], row["version"], "REVIEW" if row["review"] else "unchanged")
            for field, reasons in sorted(row["changes"].items()):
                print("  " + field + " · " + ", ".join(reasons))
        print("Checked evidence links" + (" and packet text." if draft is not None else " only."))
    return int(any(row["review"] for row in rows))


if __name__ == "__main__":
    raise SystemExit(main())
