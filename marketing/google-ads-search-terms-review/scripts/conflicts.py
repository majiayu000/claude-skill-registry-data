"""Check proposed negatives and audit the assistant's row-by-row review."""

import argparse
from collections import defaultdict
from datetime import date
from decimal import Decimal
from functools import cached_property
from itertools import accumulate
import json
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET
from zipfile import BadZipFile

sys.dont_write_bytecode = True  # The import below would otherwise write a cache file beside the scripts.

from totals import (UNTRUSTED_NOTE, InputError, detail_dates, emit, exact_ratio, exact_sum, local_path, parse_date, read_export,
                    row_type_overrides, summary_rows, verified_records, window_conflicts)

BUCKETS = ("buyer", "off-target", "unsure")
MATCH_TYPES = ("exact", "phrase", "broad")
# The only fields a plan is read for. Any other is refused: a misspelled keep or keyword would be lost.
PLAN_FIELDS = {"export_fingerprint", "keyword_scope", "missing_all_conv", "rows", "negatives", "keywords",
               "kept_searches", "period"}
ROW_FIELDS = {"id", "bucket", "keep_reason", "exclude_reason", "check_reason"}
NEGATIVE_FIELDS = {"negative", "match_type"}
WORD_LIMIT = 16
LATE_MATCH_REASON = "The literal match depends on words after word 16."
KEYWORD_SCOPES = ("complete", "limited")
LIMITED_SCOPE = ("Scope-limited review: negatives were checked against only the keywords supplied. "
                 "Other keywords were not checked.")
NO_ALL_CONV = ("The export has no All conv. column, so conversions recorded only there were not seen. A negative "
               "may block a search that converted that way. The plan says the person was told this and accepted it.")
LIMITATIONS = (
    "This review uses the export, keyword and keep lists, and business details you supplied. "
    "It cannot identify individual customers or inspect live bids, budgets, change history or "
    "unreported searches. The assistant can misread intent. Check high-spend rows and the "
    "intended campaign or ad group before applying a negative. The review lists the checks "
    "completed and any unresolved gaps."
)
TOKEN = re.compile(r"[^\W_]+(?:['’][^\W_]+)*\+*|[&*]", re.UNICODE)
SEARCH_OPERATOR = re.compile(r"\bOR\b|(?<!\S)(?:-(?=\w)|site:)", re.IGNORECASE)
# What a person doesn't see in pasted text, besides Unicode's invisible format characters (category Cf).
UNSEEN = frozenset("\u034f\u115f\u1160\u17b4\u17b5\u180b\u180c\u180d\u180f\u3164\uffa0"
                   + "".join(map(chr, [*range(0xFE00, 0xFE10), *range(0xE0100, 0xE01F0)])))
# Marks a writer may leave out: the Arabic stretch character, and the Arabic and Hebrew combining marks (vowel
# marks, points and the like) from U+0591 to U+08FF.
OPTIONAL_MARKS = frozenset(
    char for char in map(chr, range(0x0591, 0x0900))
    if unicodedata.category(char) == "Mn" and unicodedata.name(char, "").startswith(("ARABIC", "HEBREW"))
) | {"\u0640"}
APOSTROPHES = str.maketrans(dict.fromkeys("\u2018\u2019\u201b\u02b9\u02bb\u02bc\u2032\u00b4\u0060\uff07", "'"))
PLUS_SIGNS = str.maketrans(dict.fromkeys("\uff0b\ufe62\u207a\u208a\ufb29", "+"))
SYMBOL_REVIEW = "Manual review required. Google can ignore plus signs or search operators. Audit any replacement text again."


def words(text):
    normalized = unicodedata.normalize("NFC", text.lower()).replace(".", "").replace("’", "'")
    return tuple(TOKEN.findall(normalized))


def folded(text):
    """words() with case variants made equal, such as STRASSE and its sharp s spelling, or a Turkish capital
    dotted I and i. For keeps, keywords and conflicts only, beside words(): it can only add protection."""
    same_case = unicodedata.normalize("NFC", text).casefold().replace("i\u0307", "i").replace("\u0131", "i")
    return words(same_case)


def plain_forms(text):
    """The text with look-alike forms, such as full-width letters and other apostrophes, made plain."""
    return unicodedata.normalize("NFKC", text.translate(APOSTROPHES)).translate(APOSTROPHES)


def unseen(char):
    """A character a person doesn't see inside pasted text. Tab, line feed, carriage return and the ordinary
    spaces are not counted: they separate words."""
    return char in UNSEEN or (unicodedata.category(char) in ("Cf", "Cc") and char not in "\t\n\r")


def as_read(text):
    """The text as a person reads it: without invisible characters or marks a writer may leave out, and with
    look-alike forms made plain."""
    return "".join(char for char in plain_forms(text) if not (unseen(char) or char in OPTIONAL_MARKS))


def readings(text):
    """The folded() words of a text, both as typed and as_read(). For keeps, keywords and conflicts only, beside
    words(): a match on any of them can only add protection."""
    return {reading for reading in (folded(text), folded(as_read(text))) if reading}


def same_letters(text):
    """Case made equal and full stops and apostrophes set aside, for loose(). An apostrophe beside a character
    that may stand for a space may or may not belong to a word, so loose() doesn't keep it."""
    return (text.casefold().replace("i\u0307", "i").replace("\u0131", "i").replace(".", "")
            .replace("'", "").replace("\u2019", ""))


def loose(text):
    """The letters of a text, where a word certainly ends and where one may end. An invisible character or a mark
    a writer may leave out may stand for a space or for nothing, and each one is free to differ from the next. So
    its place is a possible end of a word, not a certain one. Returns (letters, certain ends, possible ends)."""
    # Letters are taken apart first, so a mark that may be left out can't hide inside a joined letter.
    plain = unicodedata.normalize("NFD", plain_forms(text))
    # A short path. isprintable() is false for every format and control character, and the two sets hold the
    # other unseen characters and the optional marks. Without any of these, every word end is certain.
    if plain.isprintable() and UNSEEN.isdisjoint(plain) and OPTIONAL_MARKS.isdisjoint(plain):
        tokens = TOKEN.findall(same_letters(unicodedata.normalize("NFC", plain)))
        ends = frozenset(accumulate(map(len, tokens), initial=0))
        return "".join(tokens), ends, ends
    kept, places = [], []
    length = 0
    for char in plain:
        if unseen(char) or char in OPTIONAL_MARKS:
            places.append(length)
            continue
        same = same_letters(char)
        if same and kept and len(kept[-1]) < 30 and (
                unicodedata.category(same[0]).startswith("M") or "\u1160" <= same[0] <= "\u11ff"):
            # A mark or Korean vowel joins what comes before it, also across a character left out between them.
            before = kept.pop()
            length -= len(before)
            same = unicodedata.normalize("NFC", before + same).replace("i\u0307", "i")
        kept.append(same)
        length += len(same)
    clean = "".join(kept)
    letters, certain, possible = [], {0}, {0}
    size = 0
    for found in TOKEN.finditer(clean):
        possible.update(size + place - found.start() for place in places if found.start() < place < found.end())
        letters.append(found.group())
        size += len(found.group())
        certain.add(size)
    # None marks a text with something left out, even where that is at the edge of a word.
    return "".join(letters), frozenset(certain), frozenset(possible | certain | ({None} if places else set()))


def loose_contains(fragment, sequence, whole=False):
    """True when some reading of the invisible characters puts the fragment's words, together and in order, in the
    sequence. Both are loose() results. whole asks for the whole sequence."""
    wanted, wanted_certain, wanted_possible = fragment
    letters, certain, possible = sequence
    size = len(wanted)
    if not size or (whole and size != len(letters)):
        return False
    if wanted_possible == wanted_certain and possible == certain:
        return False  # Neither text has a doubtful place, and the readings compared beside this one cover them.
    start = letters.find(wanted)
    while start >= 0:
        end = start + size
        if (start in possible and end in possible
                and all(start + at in possible for at in wanted_certain if 0 < at < size)
                and all(at - start in wanted_possible for at in certain if start < at < end)):
            return True
        start = letters.find(wanted, start + 1)
    return False


def whole_words(text):
    """The words as a person sees them, for credit. Unlike words(), a vowel mark, accent mark or joiner stays
    inside its word, as in Hindi or Tamil; an unseen character never splits one; and neither does a run, between
    two letters, of apostrophes, look-alikes, marks, joiners and punctuation or symbols outside ASCII, such as the
    Catalan middle dot. Coverage needs this match as well as words(), so a negative is never credited with part of
    a word."""
    normalized = unicodedata.normalize("NFC", text.lower().translate(APOSTROPHES).translate(PLUS_SIGNS))
    normalized = normalized.replace(".", "")
    if normalized.isascii() and normalized.isprintable() and "''" not in normalized:
        return tuple(TOKEN.findall(normalized))
    normalized = unicodedata.normalize("NFC", "".join(
        char for char in normalized if char in "\u200c\u200d" or not unseen(char)))
    shape, glue = [], []
    for char in normalized:
        category = unicodedata.category(char)
        stays = category.startswith("M") or char in "\u200c\u200d"
        glue.append(stays or char == "'" or (category[0] in "PS" and not char.isascii()))
        shape.append("a" if stays and shape and shape[-1].isalnum() else char)
    at = 0
    while at < len(shape):
        if not glue[at] or shape[at].isalnum():
            at += 1
            continue
        end = at
        while end < len(shape) and glue[end] and not shape[end].isalnum():
            end += 1
        # A single plain apostrophe already stays inside a word.
        if at and end < len(shape) and shape[at - 1].isalnum() and shape[end].isalnum() and shape[at:end] != ["'"]:
            shape[at:end] = "a" * (end - at)
        at = end
    return tuple(normalized[found.start():found.end()] for found in TOKEN.finditer("".join(shape)))


def contains(sequence, fragment):
    return bool(fragment) and any(
        sequence[i:i + len(fragment)] == fragment
        for i in range(len(sequence) - len(fragment) + 1)
    )


def blocks(negative, match_type, query):
    if match_type == "exact":
        return query == negative
    if match_type == "phrase":
        return contains(query, negative)
    return set(negative).issubset(query)


def spaced(text):
    """as_read(), but with a space where as_read() leaves a character out."""
    plain = plain_forms(text)
    return "".join(" " if (unseen(char) or char in OPTIONAL_MARKS) else char for char in plain)


class Normal:
    """One text, normalised once. This is the only way the audit reads a search, keyword, kept search or negative:
    every compare goes through protects() or symbol_blocks(), and every credit through credit()."""

    def __init__(self, text):
        self.text = text
        self.typed = words(text)  # As typed.
        self.alike = readings(text)  # Case and look-alike forms made equal, as typed and as a person reads it.
        self.spread = loose(text)  # Each invisible character or optional mark as a space or as nothing.
        self.whole = whole_words(text)  # Whole words only, for credit.
        # For the collision check only: a plus sign or operator can be full-width or sit beside an unseen character.
        self.symbols = tuple({form for reading in (text, as_read(text), spaced(text)) for form in symbol_forms(reading)})

    @cached_property
    def bare(self):
        """This text, and this text with its plus signs and search operators taken out, each read like any other."""
        return (self, *(Normal(found) for found in without_symbols(self.text) if found != self.text))

    @cached_property
    def word_lists(self):
        """The words to look for one by one in a broad match: with each invisible character or optional mark read
        as nothing, and read as a space."""
        return {found for found in (folded(as_read(self.text)), folded(spaced(self.text))) if found}


def protects(negative, match_type, target):
    """The one test that a negative blocks a text: for a search that holds a keyword ("phrase"), for a kept search
    ("exact") and for every conflict. True when any way of reading the two matches, so it can only err towards
    protecting. Both are Normal."""
    if negative.typed and blocks(negative.typed, match_type, target.typed):
        return True
    if any(blocks(one, match_type, other) for one in negative.alike for other in target.alike):
        return True
    if match_type == "broad":
        # The words may stand anywhere in the other text, so each is looked for on its own.
        return any(all(loose_contains(loose(word), target.spread) for word in found) for found in negative.word_lists)
    return loose_contains(negative.spread, target.spread, whole=match_type == "exact")


def symbol_blocks(negative, match_type, target):
    """True when plus signs or search operators make a person check whether the negative blocks the text."""
    if not (negative.symbols or target.symbols):
        return False
    # The words as typed stay beside the readings without symbols, so one reading never takes another's place.
    if any(candidate and blocks(candidate, match_type, other)
           for candidate in {*negative.symbols, negative.typed}
           for other in {*target.symbols, target.typed}):
        return True
    return any(protects(one, match_type, other) for one in negative.bare for other in target.bare)


def credit(negative, match_type, search):
    """The one test for spend credit, the opposite way round: every way of cutting the words must agree, on whole
    words. Returns None for no credit, "late" when a match needs words after WORD_LIMIT, else "full"."""
    cuts = ((negative.typed, search.typed), (negative.whole, search.whole))
    if not all(wanted and blocks(wanted, match_type, found) for wanted, found in cuts):
        return None
    if any(len(found) > WORD_LIMIT and not blocks(wanted, match_type, found[:WORD_LIMIT]) for wanted, found in cuts):
        return "late"
    return "full"


def required_text(value, label):
    if not isinstance(value, str) or not value.strip():
        raise InputError(f"{label} must be nonempty text")
    return value.strip()


def keyword_text(keyword):
    if (keyword.startswith("[") and keyword.endswith("]")) or (
        keyword.startswith('"') and keyword.endswith('"')
    ):
        return keyword[1:-1]
    return keyword


def without_symbols(text):
    """The text with plus signs and search operators taken out, for the collision check only. Invisible characters
    stay in, so that every way of reading them is still tried afterwards. Beside an operator, such a character or
    a mark a writer may leave out may stand for a space."""
    found = set()
    for base in {text, plain_forms(text), as_read(text), spaced(text)}:
        gapped = "".join(" " if (unseen(char) or char in OPTIONAL_MARKS) else char for char in base)
        starts = [at for at in range(len(base)) if (at == 0 or gapped[at - 1] == " ")]
        kept = list(base)
        dropped = list(base)  # With the whole word after an operator left out too.
        for at in starts:
            rest = gapped[at:]
            operator = re.match(r" *(-(?= *\w)|site:)", rest, re.IGNORECASE)
            if not operator:
                continue
            first, end = at + operator.start(1), at + operator.end(1)
            kept[first:end] = " " * (end - first)
            word = re.match(r" *\S*", gapped[end:])
            dropped[first:end + word.end()] = " " * (end + word.end() - first)
        for reading in (base, "".join(kept), "".join(dropped)):
            for bare in {reading, SEARCH_OPERATOR.sub(" ", reading)}:
                found.update((bare.replace("+", " "), bare.replace("+", "")))
    return sorted(found)


def symbol_forms(text):
    """Possible readings for collision review only. Never use these to approve coverage."""
    if "+" not in text and not SEARCH_OPERATOR.search(text):
        return ()
    stripped = SEARCH_OPERATOR.sub(" ", text)
    omitted = re.sub(r"(?<!\S)(?:-\w|site:)\S*", " ", text, flags=re.IGNORECASE)
    readings = {words(text)}
    for reading in (stripped, SEARCH_OPERATOR.sub(" ", omitted)):
        readings.add(words(reading.replace("+", " ")))
        readings.add(words(reading.replace("+", "")))
    return tuple(form for form in readings if form)


def unique_fields(pairs):
    """Refuse an object that names a field twice. The JSON reader would keep only the last one."""
    seen = set()
    for name, _ in pairs:
        if name in seen:
            raise InputError(f"the file names {name[:40]!r} twice in one object, so one copy would be ignored. "
                             "Merge the two, and check that no decision, keyword or kept search is lost")
        seen.add(name)
    return dict(pairs)


def load_json(path):
    return json.loads(local_path(path).read_text(encoding="utf-8-sig"), object_pairs_hook=unique_fields)


def known_fields(value, allowed, where):
    unknown = sorted(set(value) - allowed)
    if unknown:
        names = ", ".join(repr(name[:40]) for name in unknown[:5])
        raise InputError(f"{where} has a field the checker does not read: {names}. Correct its spelling or "
                         "remove it, so that no keep or keyword is silently ignored")


def proposal(value):
    if not isinstance(value, dict):
        raise InputError("each negative must give negative and match_type")
    known_fields(value, NEGATIVE_FIELDS, "a negative")
    text = value.get("negative")
    match_type = required_text(value.get("match_type"), "match_type").lower()
    if match_type not in MATCH_TYPES:
        raise InputError(f"unknown negative match type {match_type!r}")
    if isinstance(text, str):
        if re.search(r"[\r\n\v\f\x1c-\x1e\x85\u2028\u2029]", text):
            return text, match_type, "The proposal contains a line break."
        for size, limit, unit in ((len(text.split()), 10, "whitespace-separated words"),
                                  (len(text), 80, "characters"),
                                  (len(text.encode("utf-8")), 255, "UTF-8 bytes")):
            if size > limit:
                return text, match_type, f"Manual review required. The proposal exceeds Google's limit of {limit} {unit}."
        if "+" in text or SEARCH_OPERATOR.search(text):
            return text, match_type, SYMBOL_REVIEW
        if len(words(text)) > 10:
            return text, match_type, ("Manual review required. The local punctuation check counts more than "
                                      "10 word tokens.")
    text = required_text(text, "negative")
    # Reject syntax, operators and characters whose matching is outside this review.
    if not words(text) or re.search(r'[^\w\s.&*+\-\'’]|_', text):
        raise InputError(f"use plain keyword text without match wrappers or operators: {text!r}")
    # A plus sign or operator written another way, such as in full-width letters.
    if any("+" in reading or SEARCH_OPERATOR.search(reading)
           for reading in (plain_forms(text), as_read(text), spaced(text))):
        return text, match_type, SYMBOL_REVIEW
    if any(unseen(char) for char in text):
        return text, match_type, "Manual review required. The proposal holds a character a person doesn't see."
    if any(char.isspace() and char != " " for char in text):
        return text, match_type, "Manual review required. The proposal holds a tab or another unusual space."
    if match_type == "broad" and not OPTIONAL_MARKS.isdisjoint(text):
        return text, match_type, ("Manual review required. The proposal is broad and holds the Arabic stretch character "
                                  "or a mark a writer may leave out.")
    return text, match_type, None


def decision_map(plan, rows):
    if "rows" not in plan:
        return None
    decisions = {}
    if not isinstance(plan["rows"], list):
        raise InputError("rows must be a list")
    for item in plan["rows"]:
        if not isinstance(item, dict) or type(item.get("id")) is not int:
            raise InputError("every row decision must give its integer id")
        row_id = item["id"]
        known_fields(item, ROW_FIELDS, f"row {row_id}")
        if row_id in decisions:
            raise InputError(f"duplicate decision for row {row_id}")
        if item.get("bucket") not in BUCKETS:
            raise InputError(f"row {row_id} needs one valid bucket")
        for key in ("keep_reason", "exclude_reason", "check_reason"):
            if key in item:
                required_text(item[key], f"row {row_id} {key}")
        decisions[row_id] = item
    expected = {row["id"] for row in rows}
    if decisions.keys() != expected:
        raise InputError(f"decisions must cover every row id; missing {sorted(expected - decisions.keys())}, "
                         f"unknown {sorted(decisions.keys() - expected)}")
    return decisions


def spend(rows, summary):
    if summary["cost"] is None:
        return None
    return exact_sum(row["cost"] for row in rows)


def report_period(plan, summary, rows):
    # Dates on a line above the header that were not taken as the window. They still limit the headline: the
    # confirmed window must equal them, and without one the row dates must fall inside them.
    unused = summary["first_header_dates"] if summary["date_range_source"] != "report header" else None
    dated = [*rows, *summary_rows(summary["protected_skipped_terms"])]
    if "period" in plan:
        period = plan["period"]
        if not isinstance(period, list) or len(period) != 2 or not all(isinstance(day, str) for day in period):
            raise InputError("period must be [start, end] for the dates the person confirmed")
        start, end = map(parse_date, period)
    elif summary["date_range_source"] == "report header":
        start, end = map(date.fromisoformat, summary["date_range"])
    else:
        conflicts = []
        if unused:
            dates = detail_dates(dated, conflicts)
            conflicts.extend(window_conflicts(dates, *map(date.fromisoformat, unused)))
        return None, conflicts
    if end < start:
        raise InputError("review period ends before it starts")
    conflicts = []
    dates = detail_dates(dated, conflicts)
    conflicts.extend(window_conflicts(dates, start, end))
    if summary["date_range_source"] == "report header" and [start.isoformat(), end.isoformat()] != summary["date_range"]:
        first, last = summary["date_range"]
        conflicts.append(f"Confirmed window {start} to {end} differs from report header {first} to {last}.")
    if unused and [start.isoformat(), end.isoformat()] != unused:
        conflicts.append(f"Confirmed window {start} to {end} differs from the first dates read above the header, "
                         f"{unused[0]} to {unused[1]}.")
    if conflicts:
        return None, conflicts
    return (start.isoformat(), end.isoformat(), (end - start).days + 1), []


def audit(summary, rows, plan):
    if isinstance(plan, list):
        plan = {"negatives": plan}
    if not isinstance(plan, dict) or not isinstance(plan.get("negatives"), list):
        raise InputError("supply a list of negatives, or an object with a negatives list")
    known_fields(plan, PLAN_FIELDS, "the plan")
    # Row IDs are positions. Without this check, decisions could land on other searches.
    if "rows" in plan and plan.get("export_fingerprint") != summary["export_fingerprint"]:
        raise InputError("the plan's export_fingerprint is missing or does not match this export and these "
                         "--row-type choices. Run totals.py --rows again with them, make the row "
                         "decisions from that output and copy its export_fingerprint into the plan")
    scope = plan.get("keyword_scope")
    if scope is not None and scope not in KEYWORD_SCOPES:
        raise InputError('keyword_scope must be "complete" or "limited"')
    acceptance = plan.get("missing_all_conv")
    if acceptance is not None and acceptance != "accepted":
        raise InputError('missing_all_conv must be "accepted" or left out')
    no_all_conv = "all_conversions" in summary["missing"]
    decisions = decision_map(plan, rows)
    negatives = [proposal(value) for value in plan["negatives"]]
    supplied = plan.get("keywords", [])
    kept = plan.get("kept_searches", [])
    if not isinstance(supplied, list) or not isinstance(kept, list):
        raise InputError("keywords and kept_searches must be lists of text")
    keyword_values = defaultdict(list)
    # Every search row, and every confirmed summary that the earlier version counted as one.
    checked_rows = [*rows, *summary_rows(summary["protected_skipped_terms"])]
    for row in checked_rows:
        if row.get("keyword"):
            ids = keyword_values[row["keyword"]]
            if "id" in row:
                ids.append(row["id"])
    for item in summary["protected_skipped_terms"]:
        if "keyword" in item:
            keyword_values.setdefault(item["keyword"], [])
    for value in supplied:
        keyword_values.setdefault(required_text(value, "keyword"), [])
    keywords = [(value, Normal(keyword_text(value)), ids) for value, ids in keyword_values.items()]
    if any(not keyword.typed for _, keyword, _ in keywords):
        on_summaries = [str(row["record"]) for row in checked_rows
                        if "id" not in row and row.get("keyword") and not Normal(keyword_text(row["keyword"])).typed]
        where = (f". It is on confirmed summary record {', '.join(on_summaries[:10])}: if that line is a total or "
                 "note, supply a copy of the export without it" if on_summaries else "")
        raise InputError(f"a keyword has no readable words; verify the keyword list{where}")
    kept = [Normal(required_text(value, "kept search")) for value in kept]
    sources = [name for name, present in (
        ("Keyword column", any(keyword_values.values())), ("supplied keyword list", bool(supplied))
    ) if present]
    blockers = []
    if summary["ambiguous_records"]:
        blockers.append("Verify ambiguous summary records against the source before using totals or a paste list.")
    if not sources:
        blockers.append("No keyword inventory is available. Supply the Keyword column or a keyword list.")
    if scope is None:
        blockers.append('The plan has no keyword_scope. Set it to "complete" after the person confirms the keywords '
                        'cover the campaigns or ad groups concerned, or to "limited" if they accept a check against '
                        'only the keywords supplied. A Keyword column alone does not show the full list.')
    if "conversions" in summary["missing"] or any(
        row.get("conversions") is None for row in checked_rows
    ):
        blockers.append("Conversion data is missing or unreadable in at least one row.")
    if no_all_conv and acceptance is None:
        blockers.append("The export has no All conv. column, so conversions recorded only there are not seen. Add "
                        "the column and export again (preferred). Or tell the person this and, only if they accept "
                        'it, set missing_all_conv to "accepted" in the plan.')
    prepared = []
    # Each target keeps the source text beside its normalised form.
    targets = [(form, {"kind": "keyword", "text": value, "row_ids": ids}) for value, form, ids in keywords]
    for row in rows:
        form = Normal(row["search_term"])
        decision = decisions[row["id"]] if decisions is not None else {}
        protected = []
        if row.get("conversions") and row["conversions"] > 0:
            protected.append("Search recorded a conversion.")
        if "all_conversions" in row:
            if row["all_conversions"] is None:
                protected.append("All conv. is blank or unreadable for this search.")
            elif row["all_conversions"] > 0:
                protected.append("Search recorded a conversion in All conv.")
        for keyword, wanted, _ in keywords:
            if protects(wanted, "phrase", form):
                protected.append(f"Search contains keyword {keyword!r}.")
        if decision.get("bucket") == "buyer":
            protected.append("The assistant marked this as a buyer search.")
        if decision.get("keep_reason"):
            protected.append(decision["keep_reason"])
        if any(protects(wanted, "exact", form) for wanted in kept):
            protected.append("Search is on the supplied keep list.")
        if decisions is not None and not form.typed:
            protected.append("The script found no readable words in this search.")
        reason = decision.get("exclude_reason")
        eligible = (decision.get("bucket") == "off-target" and bool(reason)
                    and not decision.get("check_reason") and not protected)
        prepared.append((row, form, decision, protected, eligible))
        if row.get("conversions") and row["conversions"] > 0:
            kind = "converting search"
        elif protected:
            kind = "kept search"
        elif decisions is not None and not eligible:
            kind = "unapproved search"
        else:
            continue
        targets.append((form, {
            "kind": kind, "text": row["search_term"], "row_id": row["id"],
            "reasons": protected or [decision.get("check_reason") or "No eligible exclusion with a reason."],
        }))
    targets.extend((form, {"kind": "kept search", "text": form.text}) for form in kept)
    targets.extend((Normal(item["search_term"]), {
        "kind": "skipped record", "text": item["search_term"], "record": item["record"],
        "reasons": ["Confirmed as a summary. The conflict check still protects its Search term text."],
    }) for item in summary["protected_skipped_terms"])

    checked = []
    covered = set()
    eligible_ids = {row["id"] for row, _, _, _, eligible in prepared if eligible}
    late_match_ids = set()
    rejection_by_row = {}
    for text, match_type, rejection in negatives:
        proposed = Normal(text)
        collisions = []
        for target, source in targets:
            if symbol_blocks(proposed, match_type, target):
                collisions.append(dict(source, reason=SYMBOL_REVIEW))
                rejection = rejection or SYMBOL_REVIEW
            elif protects(proposed, match_type, target):
                collisions.append(source)
        if rejection:
            for row, form, _, _, eligible in prepared:
                if eligible and proposed.typed and blocks(proposed.typed, match_type, form.typed):
                    rejection_by_row[row["id"]] = rejection
            checked.append({
                "negative": text, "match_type": match_type, "approved": False, "reason": rejection,
                "covers": [], "spend": None, "eligible_spend": None, "collisions": collisions,
                "uncertain_matches": [],
            })
            continue
        matching = []
        uncertain_matches = []
        for row, form, _, _, _ in prepared:
            earned = credit(proposed, match_type, form)
            if earned == "late":
                late_match_ids.add(row["id"])
                uncertain_matches.append({"id": row["id"], "search_term": row["search_term"],
                                          "reason": LATE_MATCH_REASON})
            elif earned:
                matching.append(row)
        approved = decisions is not None and bool(matching) and not collisions and not blockers
        if approved:
            covered.update(row["id"] for row in matching)
        checked.append({
            "negative": text, "match_type": match_type, "collisions": collisions,
            "uncertain_matches": uncertain_matches,
            "covers": [{"id": row["id"], "search_term": row["search_term"]} for row in matching],
            # covers lists every literal match. spend is filled only for an approved negative.
            "spend": spend(matching, summary) if approved else None,
            "eligible_spend": None if decisions is None else spend(
                [row for row in matching if row["id"] in eligible_ids], summary),
            "approved": approved,
        })

    period, conflicts = report_period(plan, summary, rows)
    accepted = "accepted" if no_all_conv and acceptance else None
    notes = ([LIMITED_SCOPE] if scope == "limited" else []) + ([NO_ALL_CONV] if accepted else [])
    warnings = list(dict.fromkeys(notes + summary["warnings"] + conflicts))
    result = {"keyword_sources": sources, "keyword_scope": scope, "missing_all_conv": accepted, "blockers": blockers,
              "negatives": checked, "warnings": warnings, "cannot_tell": LIMITATIONS}
    if decisions is None:
        return result
    exclusions = [dict(row, reason=decision["exclude_reason"])
                  for row, _, decision, _, _ in prepared if row["id"] in covered]
    manual = []
    for row, _, decision, protected, _ in prepared:
        if row["id"] in covered:
            continue
        # The script cannot tell whether this off-target search converted, so a person must.
        unknown = decision["bucket"] == "off-target" and "all_conversions" in row and row["all_conversions"] is None
        if decision["bucket"] == "unsure" or decision.get("check_reason") or unknown or (
            decision["bucket"] == "off-target" and not protected
        ):
            reason = decision.get("check_reason") or rejection_by_row.get(row["id"])
            if not reason and unknown:
                reason = "All conv. is blank or unreadable for this search."
            if not reason and row["id"] in late_match_ids:
                reason = LATE_MATCH_REASON
            if not reason:
                reason = "Intent is unclear." if decision["bucket"] == "unsure" else (
                    "No approved negative covers this row." if decision.get("exclude_reason")
                    else "No exclusion reason was recorded."
                )
            manual.append(dict(row, reason=reason))
    cost = spend(exclusions, summary) if not blockers and not conflicts else None
    total_cost = summary["cost"]
    groups = {bucket: [] for bucket in BUCKETS}
    for row, _, decision, _, _ in prepared:
        groups[decision["bucket"]].append(row)
    result.update({
        "buckets": {
            bucket: {"rows": len(group), "spend": spend(group, summary)}
            for bucket, group in groups.items()
        },
        "protected": [{"id": row["id"], "search_term": row["search_term"], "reasons": reasons}
                      for row, _, _, reasons, _ in prepared if reasons],
        "manual_check": manual,
        "exclusions": exclusions,
        "headline": {
            "row_count": len(exclusions), "spend": cost, "period": list(period[:2]) if period else None,
            "share_percent": exact_ratio(cost, 100, total_cost) if cost is not None and total_cost else None,
            "monthly_30_day_estimate": exact_ratio(cost, 30, period[2]) if cost is not None and period else None,
        },
        "paste_list": [
            {"exact": f"[{item['negative']}]", "phrase": f"\"{item['negative']}\"",
             "broad": item["negative"]}[item["match_type"]]
            for item in checked if item["approved"]
        ],
    })
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("export", help="the same export used for totals.py")
    parser.add_argument("proposals", help="JSON file with negatives and optional row decisions")
    row_type_overrides(parser)
    args = parser.parse_args()
    try:
        summary, rows = read_export(args.export, row_types=verified_records(args.row_type))
        plan = load_json(args.proposals)
        result = audit(summary, rows, plan)
    except (OSError, ValueError, KeyError, OverflowError, IndexError, ArithmeticError, RecursionError, BadZipFile,
            ET.ParseError) as error:
        parser.exit(2, f"{error}\n{UNTRUSTED_NOTE}\n{LIMITATIONS}\n")
    emit(dict(result, untrusted_text=UNTRUSTED_NOTE))


if __name__ == "__main__":
    main()
