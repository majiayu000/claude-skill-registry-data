---
name: sourcechk
disable-model-invocation: true
description: "The research kit's mechanical check: from a report's sources file, each source opens, each quoted value is found in its source, and each computed value matches its recomputation. A claim with no evidence is unverified."
---
Check a research report against its sources without judging it: the same file gives the same result, so the core can rerun it.

## Sources file

One JSON object with two lists.

- `sources`: each has `id`; `title`, the name of the document (never the site address); `url` (http or https); `published_on`, a date `YYYY-MM-DD` as the document gives it, or `null` when unknown (never the day it was read); `period_start` and `period_end`, the dates the figures cover with both ends included, or both `null`; `read_at`, the time it was read with its offset; and `capture`, the path in the result folder of the copy kept when it was read (`.html`, `.htm`, `.txt`, `.md`, `.csv` or `.json`).
- `claims`: each has `id` and `evidence`, a list of `{source, quote, value}`: the passage as the source has it and the part of it the claim rests on. A computed claim adds `value`, the number it states, and `calc: {expr, digits}`: arithmetic (`+ - * /` and parentheses) over the evidence values it names with `name`, matched to `digits` decimal places.

## Workflow

1. Write `sources.json` in the run's result folder, one claim per fact the report states.
2. From the result folder, run `node <skills>/sourcechk/scripts/check.mjs`. It takes no arguments, reads `sources.json` there and prints one JSON result.
3. Exit `0`: every claim is `verified`. Exit `1`: a claim is `failed` (its source did not open, its quote is not in the source, or its computed value differs) or `unverified` (no evidence). Exit `2`: the file cannot be checked as written; fix each listed problem and rerun.

## Rules

- The sources file grants no read, and the script opens no address. It hands each source's address to the core's approved read path, which judges the first address and each redirect and returns the final original, or a refusal, no answer, or a failed read. Only a final original is evidence. Run inside a run there is no such path, so every source is refused and only exit `2` tells you something about the file.
- The core reruns the check on the run's uploads with a read path of its own: the copy each source names under `capture`, a file inside the result folder. A source with no such copy does not open there, so keep every source you rely on and list each copy under `artifacts`.
- Read the exit and the output's `result` together: `0` with `passed`, `1` with `failed`, `2` with `invalid`. Any other pair, such as a crash that exits `1` with no JSON, means the check did not run, and that is never a pass.
- A source opens when its final original is HTML or text. Quotes are matched against the page text: inline formatting tags (such as `b`, `strong`, `em`, `span` and `a`) and comments are dropped with no gap, every other tag, `sub` and `sup` included, becomes a space, and the text inside scripts and styles is not the page. Numeric character references and the HTML 4 named entities are decoded, with case kept (`&Delta;` is not `&delta;`); any other name stays as written. Text is put in canonical form (NFC), so one letter written in two ways matches, while superscripts, subscripts and other look-alike characters stay distinct (a superscript 6 is not the digit 6). Spaces are collapsed.
- Say in the report that a fact is unconfirmed instead of listing it as a claim without evidence.
