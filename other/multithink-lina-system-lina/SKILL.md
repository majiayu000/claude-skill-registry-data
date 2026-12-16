---
name: multithink
disable-model-invocation: true
description: "Adjudicate already-collected independent reads of one artifact or question into findings classified by cited evidence alone, never by how many agreed, preserving every original, with one optional caller-run exchange that circulates only disputed citations and records each evidence-caused revision."
---
Receive independent reads, check their evidence, and preserve the audit trail behind each finding.

## Goal & Workflow
Return flat final finding records plus a full auditable report preserving every round-0 original byte-for-byte. Classes reflect cited evidence support, never votes or truth guarantees.
1. **Frame & collect.** Receive target version, coverage, exchange spend limit, and already-collected round-0 reads with provenance (never launch reviewers or invent reads).
2. **Preserve originals.** From this skill's folder run `node scripts/segments.mjs pack <report> <round0-file>...` (writes raw bytes into delimited segments + `<report>.index.json` with offset/length/sha256; exits 0 packed, 2 error). Write report commentary after the segments so offsets hold; never summarize/overwrite segments (missing raw bytes -> request originals and mark preservation unverified).
3. **Extract & check evidence.** Extract distinct assertions/abstentions into the 5-field record below (keep opposing views and origins; missing fields stay candidates). Inspect cited locations and safe read-only reproductions; reject non-supporting citations with reasons; classify each position by surviving cited evidence via the Assertion-then-evidence rule.
4. **Optional single exchange.** Within budget, circulate only disputed citation, location, and reproduction (never another reviewer's prose, confidence, positions, counts, or full output); caller obtains independent responses. Reclassify by the same rule (prose-only changes never change class), recording prior/final class, causing evidence, and verbatim payloads/responses. Stop when a round adds no new independent evidence (agreement or repeated assertions/citations are not new evidence), and always stop after at most 1 exchange round.
5. **Emit outputs.** Include flat records, candidates, evidence rationales, `panel-split` provenance, rejection reasons, exchange payloads/revisions (or state none occurred), stop reason, unresolved gaps, and verbatim round-0 segments.

### Finding record & Assertion-then-evidence rule
| Field | Contents |
|---|---|
| `source` | External doc or target citation (assertions aren't evidence; state if none survives). |
| `location` | Exact file/line, passage, or claim. |
| `reproduction` | Repeatable command, lookup, or query (record unsafe/unavailable as missing). |
| `counterevidence` | Defeating checks and surviving counter-support (distinguish checked-none vs unchecked). |
| `independence` | Origin (external, re-derivation, assertion only), shared origins, model/persona/lens spread as coverage only. |

Apply in order per position using surviving cited evidence only:
1. No position or only `cannot-determine` -> `insufficient` (abstention)
2. Asserted with cited support + cited counter-support -> `contested` (retains support)
3. Asserted with cited support + no cited counter-support -> `supported`
4. Asserted with no surviving cited support -> `unsupported`

## Rules & Verification
- Read-only (no target edits, mutating reproductions, or fixes); never commission wide runs or lens splits (no other skill needed). `panel-split` is provenance only; never use counts, majority, origin spread, or `panel-split` as class input, confidence, weight, rank, or tie-breaker. Sourced minority beats unsourced majority. Agreement never proves truth.
- Confirm: (1) all 5 fields present (incomplete stays candidate); (2) 4-step rule reapplied cleanly; (3) no count/majority/spread in class rationales; (4) `node scripts/segments.mjs verify <report> <report>.index.json <round0-file>...` exits 0 (exits 1 mismatch, 2 error; missing originals -> digest-only, report unverified); (5) at most 1 exchange circulating only disputed citation/location/reproduction (or state none occurred); (6) both outputs present, valid stop reason, unresolved gaps visible, target untouched.
