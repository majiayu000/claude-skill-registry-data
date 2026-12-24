---
name: json-documents
description: Design and review rules for JSON a program emits or reads - report and error documents, config, manifest, lock and state files, JSON Lines streams and their JSON Schemas - covering key and enum spelling, null versus absent, timestamps, durations, sizes, ids and large numbers, root shape, empty results, pagination and ordering, schema_version and breaking changes, reader strictness on unknown fields, schema dialect, $id, closure and generation, and the schema an LLM API consumes. Use when adding or renaming a JSON field, choosing null or omitting a key, adding an enum, timestamp, duration, size or id, deciding what an empty result or a missing item returns, paginating, bumping a version, deciding whether a reader rejects unknown fields, or writing, generating or diffing a JSON Schema, including one for an LLM tool or structured output. Not for MCP tool names, descriptions and approval, or whether a CLI has a JSON mode at all, which is ux-agent-interfaces, and not for flag grammar, which is cli-arguments.
license: Apache-2.0
metadata:
  summary: How JSON documents, streams and schemas are spelled, shaped, versioned and read across a tool family - 24 non-negotiables, named reading tests and stdlib scripts that lint schemas, samples and release diffs
  keywords: json,json-schema,jsonl,json-lines,schema-version,breaking-change,null,absent,snake-case,timestamp,duration,large-integer,digest,pagination,error-envelope,lockfile,config,unknown-fields,structured-output,llm,strict-mode,schemars,pydantic,serde
  grim.requires.skills.cli-json-reference: "./cli-json-reference:0"
---

# json-documents

A JSON document has three kinds of reader: a person who opens it once, a script that parses it on every run, and an agent that copies spellings from the last tool it read. The person forgives drift. The script breaks on it. The agent spreads it, because a key it saw elsewhere (`createdAt`, `not-found`, `version`) looks as plausible as the one this tool uses. This skill makes every document of a tool family predictable from the others, and proves it with scripts where a script can decide.

This skill owns how a document is spelled, shaped, versioned and read, and how its JSON Schema is written. `ux-agent-interfaces` owns whether a CLI has a JSON mode at all, the shipped machine-output rows UX-AGENT-01 to 14, and MCP tools. `cli-arguments` owns flag grammar. The rule rows, their rationale and their verification live in the `cli-json-reference` skill, which this skill requires.

Contents: [Procedure](#procedure) · [Before you start](#before-you-start) ·
[Non-negotiables](#non-negotiables) · [Deterministic checks](#deterministic-checks) ·
[Judgment rules](#judgment-rules) · [Where the depth is](#where-the-depth-is) ·
[Pinned defaults](#pinned-defaults) · [Ask the owner](#ask-the-owner) ·
[What agents get wrong here](#what-agents-get-wrong-here) · [Siblings](#siblings)

## Procedure

Run the steps in order. Stop when every row you touched has a pass, a finding or a named `did not run`.

1. **Classify the change.** Input: the diff or the request. Output: the list of things it touches (a key or enum value, a scalar encoding, the root or list shape, an empty or error result, a stream, a version marker, a reader, a schema or its generator, a schema for an LLM, the output-selection flags). Done when each item maps to one row of [Where the depth is](#where-the-depth-is). A whole-tool audit with no change is the `cli-json-review` skill's job: load it instead.
2. **Read only the routed depth files.** Done when every ID you touched resolves to a row you have read, with its rationale and verification.
3. **Apply the judgment tests.** For each touched key, reader or schema that a test in [Judgment rules](#judgment-rules) names, write down the answer to its question. Done when each test has an answer. A failed test is a finding marked `unverified: reading heuristic ID`.
4. **Run the deterministic checks.** Commands in [Deterministic checks](#deterministic-checks). Done when each script exits 0, or you hold its findings and its `did not run:` line, and every MUST row no script decides has the result of its shell block or reader fixture from the routed file.
5. **Report.** One line per finding as `path: ID SEVERITY: message`, then a `ran:` line and a `did not run:` line. Done when every touched MUST row appears in one of the three. Never report a missing input as a pass.

## Before you start

- `CHECKS` is `.claude/skills/cli-json-reference/checks` (`${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills/cli-json-reference/checks` when installed globally). Not installed: `CHECKS=<dir of the cli-json-reference skill>/checks`.
- `BIN` is the absolute path of the binary under test (cases run in an empty temporary directory): `BIN=$(command -v mytool)` or `BIN=$PWD/target/release/mytool`. `TOOL` is its `[[tool]].name` in `vocabulary.toml`, and `SCHEMA` one schema file.
- `TOOL` must equal the `[[tool]] name` and every `--tool` value; a mismatch makes the tool foreign and its hits notes.
- Before you lint samples, declare the tool's presence policy: open one captured document; if the tool writes `null` for an absent optional value, set `presence = "null"` in its `[[tool]]` row, otherwise keep the pinned `omit`. A wrong policy floods JDOC-SHAPE-06.
- A document with no schema: lint its captured samples in cases or file mode, report the schema rows and JDOC-EVO-16 as `did not run: (no schema)`, and propose the schema under Ask the owner with each output enum marked open or closed. A project file you do not have: leave its flag out, so its rows print under `did not run:`; passing a missing path exits 2. Run `schema_lint.py` and `schema_diff.py` only when `contract.toml` exists.
- Tools: `python3` 3.11 or newer (standard library only). Optional: `uvx` for the pinned instance validator `check-jsonschema==0.40.0` (checked 2026-12-11), `jq` and `script` for the shell blocks.
- Files the project keeps beside its sources (**pinned** names; formats in `cli-json-reference/checks.md`):

| File | Holds | Start it from |
|---|---|---|
| `vocabulary.toml` | the family registry: `[[tool]]`, `[[term]]`, `[kind]`, `[error_kinds]`, `[exit.usage]`, `[json]`, `[json.presence]` | `cp "$CHECKS"/vocabulary.toml vocabulary.toml`, then edit the `[[tool]]` rows and keep every **pinned** value you do not override |
| `exemptions.toml` | `[[exemption]]` rows (rule, tool, pointer, reason, decision) and `[[pin]]` rows (a tool-wide override) | the commented format at the end of the template; first line `schema_version = 1` |
| `ledger.toml` | `[[break]]` rows that acknowledge a change the diff reports | the same template section; first line `schema_version = 1` |
| `contract.toml` | one `[[schema]]` entry per schema: `path`, `document`, `tool`, `direction`, `class`, `role` | write it by hand; list every schema the repository commits. Set `published = true` on a schema served at its `$id` (without it JSCH-02 and 03 print `did not run`), and `source_format = "toml"` on the schema of a TOML file |
| `cases.toml` | per JSON-emitting command: `success` and `usage` always, `not_found` when it takes a required operand, `empty` when it takes none | write it by hand; `argv` is the list after the binary, `cwd` a prepared fixture directory relative to `cases.toml` |
| `baseline/` | the release tag's `contract.toml` and the schemas at the paths it lists, unchanged, plus `RELEASE` (block Rotation in `cli-json-reference/checks.md`); a schema added since that tag has no baseline entry and prints `info: ... new since the baseline` | copy them from the tag; never from `main` |

## Non-negotiables

Every row blocks a merge within its scope: the tools `vocabulary.toml` lists under `[[tool]]`. A document whose format a third-party spec defines (SARIF, SPDX, CycloneDX, OCI) is exempt as a whole through one `[json].mirrors` line or a `borrowed` contract entry. Each ID resolves to a row with rationale and verification in the file named under [Where the depth is](#where-the-depth-is).

| # | Rule | ID |
|---|---|---|
| 1 | Spell every key, enum value, `const` and discriminator value in snake_case, tag every union arm and JSON Lines record with a string `type`, ship no shape-inferred (`untagged`) output type, and never use a key `vocabulary.toml` forbids. | JDOC-NAME-01, 06, FAM-VOC-03 |
| 2 | Emit every instant as RFC 3339 UTC ending `Z`, whole seconds unless the family opts into 3, 6 or 9 fraction digits, and every duration as a non-negative integer under a key ending `_ms`, `_seconds` or `_days`. | JDOC-NAME-12, 15 |
| 3 | Never emit a number beyond ±9007199254740991: a 64-bit id, hash, inode or nanosecond epoch is a decimal string. Never emit `NaN` or `Infinity`. | JDOC-NAME-17, 20 |
| 4 | Spell every digest as one lowercase string `sha256:` (or `sha384:`, `sha512:`) plus hex, never bare hex, `sha256=` or an object. | JDOC-NAME-22 |
| 5 | Emit each key once per object, and parse authored or untrusted JSON in a gate script with `strict_loads` (FAM-GATE-07). | JDOC-NAME-27, FAM-GATE-07 |
| 6 | Give each key one JSON type and one value grammar across every document of the tool. Booleans are `true` or `false` and counts are integers, never `null`, omitted or a string; a third state is an enum with `unknown`. | JDOC-NAME-31, JDOC-SHAPE-09 |
| 7 | Emit every machine document as one JSON object whose root type and top-level keys depend on the command and its flags, never on how many entities matched. | JDOC-SHAPE-01 |
| 8 | Follow the declared presence policy: under `omit` no `null` outside `opaque_paths`, under `null` every optional key in every document. | JDOC-SHAPE-06 |
| 9 | A range, glob or filter with no match exits 0 with `"items": []`. A missing exact name, version or path exits non-zero with a `not_found` error document. | JDOC-SHAPE-12 |
| 10 | Emit every machine-mode error as `{schema_version, command, exit_code, error: {kind, message, retryable, context}}` with `exit_code` equal to the process exit and no `null`. A non-zero exit prints exactly that document, or the report of a command in `report_then_fail`; no report root has a member `error`. | JDOC-SHAPE-25, 29 |
| 11 | Open a family stream with a `start` record carrying `schema_version` and close it with exactly one `end` record with a boolean `ok`. A consumer that reaches EOF without `end` reports truncation and exits non-zero. | JDOC-SHAPE-22 |
| 12 | A check script's JSON is `{"schema_version": 1, "findings": [...]}` with `path`, `rule`, `severity` and `message`, `path` relative and `/`-separated; the exit code, not a field, signals findings. | JDOC-SHAPE-23 |
| 13 | Name the shape marker `schema_version` in every machine-written document, lock and state files included, never `version`, `schemaVersion` or a string. UX-AGENT-04 covers its presence in reports. | JDOC-EVO-01 |
| 14 | Bump a root's marker by exactly 1 when the diff against the last release shows a BREAKING change or the ledger holds a `semantic` row, and never on an additive change. A changed meaning, unit or id format at the same key is a `semantic` row. | JDOC-EVO-05, 06 |
| 15 | A new output enum value or union tag is additive only when the baseline schema marked that enum `x-extensible-enum: true`. Otherwise it bumps. | JDOC-EVO-16 |
| 16 | A consumer checks `schema_version` before any other key and refuses an unsupported value naming the value, the supported set and an upgrade step. It decodes an unknown enum value or record `type` into an unknown arm that keeps the raw string, never into success. | JDOC-EVO-13, 17 |
| 17 | A reader of a wire file that many tool versions read ignores unknown members unless a `requires` gate says otherwise. A reader of a project config rejects them with exit 78 naming the key, the file and the line. | JDOC-EVO-14, 20 |
| 18 | Declare `$schema` 2020-12 and an absolute `$id` `https://<host>/schemas/<kind>/v<N>.json`. A breaking change ships at `v<N+1>.json` and earlier majors stay served; an editor schema (`input-strict`, `input-fleet`) keeps its URL and records `tool-releases:` in `$comment`. | JSCH-01, 02, 03 |
| 19 | Close each object node by the class its `contract.toml` entry records, and close a composition with `unevaluatedProperties: false` on the composing node, never `additionalProperties: false` on an `allOf` branch. | JSCH-08, 09 |
| 20 | Keep `null` out of every schema of a TOML file: no `"null"` type, no null arm, no `default: null`. Strip it inside the generator. | JSCH-10 |
| 21 | Gate every generated schema with a byte-equal golden per kind, and change a golden only in a commit that names the schema change. Every published root constrains the instance. | JSCH-06, 22 |
| 22 | Hand an LLM structured-output API or strict tool only the derived `llm-portable` profile, never the published schema, however many vendors answer 200. | JSCH-18 |
| 23 | Declare `--format plain\|json` once at the root with `--json` as its exact alias, keep `-o` a destination path, and write the same JSON bytes to a pty and a pipe. | SEAM-20, 22, 23 |
| 24 | Silence a finding only through an `exemptions.toml` row with a decision file, and acknowledge a change only through a `ledger.toml` row. A row that matches nothing fails the run. | FAM-GATE-05, 16 |

SHOULD and CONSIDER rows (JDOC-NAME-02, 08 to 11, 13, 14, 16, 18, 19, 21, 23, 25, 26; JDOC-SHAPE-02, 05, 08, 10, 11, 13, 15, 17, 18, 20, 26, 27, 30, 35; JDOC-EVO-02, 03, 07 to 09, 19, 21 to 24, 28 to 31; JSCH-04, 05, 07, 11 to 14, 16, 17, 19, 23 to 25; SEAM-21, 24; FAM-VOC-13, 15, 16, 18, 20) live in the routed files. They never block, and a decline is not re-raised.

## Deterministic checks

```sh
CHECKS=.claude/skills/cli-json-reference/checks
python3 -I "$CHECKS"/schema_lint.py --contract contract.toml --vocabulary vocabulary.toml --exemptions exemptions.toml  # only when contract.toml exists
python3 -I "$CHECKS"/schema_diff.py --contract contract.toml --baseline baseline --ledger ledger.toml  # only when contract.toml exists
python3 -I "$CHECKS"/json_sample_lint.py --cases cases.toml --vocabulary vocabulary.toml --exemptions exemptions.toml -- "$BIN"
python3 -I "$CHECKS"/json_sample_lint.py --tool "$TOOL" --vocabulary vocabulary.toml --exemptions exemptions.toml out.json stream.jsonl
python3 -I "$CHECKS"/surface_dump.py --extractor help --tool "$TOOL" --vocabulary vocabulary.toml -o surface.json -- "$BIN"
python3 -I "$CHECKS"/surface_lint.py --vocabulary vocabulary.toml --exemptions exemptions.toml surface.json
uvx check-jsonschema==0.40.0 --check-metaschema "$SCHEMA"
python3 -I "$CHECKS"/schema_lint.py --self-test
```

| Script | Decides | Needs |
|---|---|---|
| `schema_lint.py` | JSCH-01, 02, 08 to 12, 14, 18, 22 to 24; JDOC-NAME-01, 06, 08, 10, 13 to 16, 18, 23; the schema halves of JDOC-SHAPE-02, 08, 09, 15, 25, 29; JDOC-EVO-02, 08, 28; FAM-VOC-03, 20 | `contract.toml`; `vocabulary.toml` for `[[term]]` and `[json]` rows |
| `schema_diff.py` | JDOC-EVO-05, 07 to 09, 16, 29; JDOC-SHAPE-11, 26 (removals); JSCH-03 | `contract.toml`, `baseline/` from the last release tag, `ledger.toml` |
| `json_sample_lint.py` | JDOC-SHAPE-01, 06, 08, 12, 17, 18, 22 to 27, 29, 30; JDOC-NAME-12, 15, 17, 20 to 22, 25, 27, 31; JDOC-EVO-01, 29; FAM-VOC-03, 15, 16 | cases mode: `cases.toml` and the binary after `--`; file mode: saved `.json` and `.jsonl` files and `--tool`, with the exit-dependent halves as `did not run` |
| `surface_lint.py` | JDOC-NAME-02 and JDOC-SHAPE-05 (registry); SEAM-20 to 22, 24 (surface) | `vocabulary.toml`; a `surface.json` written by `surface_dump.py`, which decides nothing |
| `check-jsonschema==0.40.0` | metaschema validity; instance halves of JSCH-07, 17 | `uvx`; the pinned version only |

Exit 0 is clean, 1 means findings (MUST or SHOULD; `--must-only` fails on MUST only), and 2 means a usage error, a broken input file, no rule able to run, or a crash. The last two lines of a plain report are always `ran:` and `did not run:`. A `did not run: ID (input)` line is a missing input and never a pass (FAM-GATE-02). `--help` lists each script's flags, and `--self-test` runs it over planted fixtures.

No script decides key case on samples (schemas decide it), reruns and machine-local paths (JDOC-SHAPE-18, 20), golden equality (JSCH-06), LLM profile derivation (JSCH-18), pty bytes (SEAM-23), or reader behaviour (JDOC-EVO-13, 14, 17, 20 to 24, 31). Run those from the shell blocks and reader fixtures in the routed files.

## Judgment rules

No script decides these. Report a failed test as `unverified: reading heuristic ID`, and never count it toward a pass.

| Test | Question | IDs | File |
|---|---|---|---|
| Dictionary-or-record | Who chooses this object's key strings, and can one contain `/ . @ ~`? | JDOC-NAME-09 | naming-and-encoding.md |
| Third-state | Does `false` carry exactly one meaning, forever? | JDOC-NAME-11 | naming-and-encoding.md |
| Identifier | What does a caller do with this value besides print it or look it up? | JDOC-NAME-19 | naming-and-encoding.md |
| Portability | Can another machine, a CI runner or a cache read this document? | JDOC-NAME-25 | naming-and-encoding.md |
| Homogeneous-sequence | Is the result one list of records of one kind? | JDOC-SHAPE-02 | document-shape.md |
| Not-computed | Does this boolean or count have a state beyond its values? | JDOC-SHAPE-09 | document-shape.md |
| Stand-in | Does the consumer treat this value and absence as the same state? | JDOC-SHAPE-10 | document-shape.md |
| Entity-or-set | Does the operand name a thing or describe a set? | JDOC-SHAPE-12 | document-shape.md |
| Empty-versus-failed | Can the caller tell "nothing matched" from "a source failed" on stdout alone? | JDOC-SHAPE-13 | document-shape.md |
| Single-source | Is `retryable` decided in exactly one function of kind and detail? | JDOC-SHAPE-27 | document-shape.md |
| Who-re-serializes | Does a program other than the producer rebuild the hashed bytes? | JDOC-SHAPE-35 | document-shape.md |
| Version-sniffing | Does this consumer pick a shape by release number instead of the marker, a field or a capability? | JDOC-EVO-03 | versioning.md |
| Same-key-same-meaning | Could a consumer of the previous release compute a wrong answer, not an error, from this output? | JDOC-EVO-06 | versioning.md |
| Document-class | Who writes this document, who reads it, and how far apart can their versions be? | JDOC-EVO-19 | versioning.md |
| Skip | If an old reader skips this member and carries on, what goes wrong? | JDOC-EVO-30 | versioning.md |
| Closure-class | Who writes this file, and how many reader versions read it? | JSCH-08 | json-schema.md |
| Default-and-unit | From the description and the node's `default`, `minimum`, `maximum`, `format` and `enum`, can a caller decide to omit this property and name its unit? | JSCH-16 | json-schema.md |
| Consumer | Is this schema read by a validator, or compiled into a grammar by a model API? | JSCH-18, 25 | json-schema.md |
| Expression | Does this `--filter` or `--select` take a language, or a closed set? | SEAM-24 | flag-env-config.md |
| Same-concept | Does an existing key or term already carry this concept? | FAM-VOC-13 | family-vocabulary.md |
| Which-version | Which thing does this bare `version` key version? | FAM-VOC-18 | family-vocabulary.md |

## Where the depth is

Read the one file that fits the task. Each opens with its dates and versions. They sit in the `cli-json-reference` skill, installed at `.claude/skills/cli-json-reference/` (for example `.claude/skills/cli-json-reference/versioning.md`).

| You are doing this | Read |
|---|---|
| Naming a key or an enum value, or adding a timestamp, duration, size, digest, path, id, a number that can pass 2^53, a boolean that can be unknown, or a map keyed by data | [cli-json-reference/naming-and-encoding.md](../cli-json-reference/naming-and-encoding.md) (JDOC-NAME-01 to 31) |
| Choosing the root shape, `items`, an empty result against not-found, `null` against absent, paging, key order and bytes, a JSON Lines stream, a check script's findings, the error document, or a hash over JSON | [cli-json-reference/document-shape.md](../cli-json-reference/document-shape.md) (JDOC-SHAPE-01 to 35) |
| Adding `schema_version`, deciding whether a change breaks, retiring a field, writing a reader that tolerates or rejects unknown fields, matching an output enum, or rewriting a lock or state file | [cli-json-reference/versioning.md](../cli-json-reference/versioning.md) (JDOC-EVO-01 to 31) |
| Writing, generating, publishing or diffing a JSON Schema, binding a config file to one, or building one for an LLM structured-output API, a strict tool or an MCP tool | [cli-json-reference/json-schema.md](../cli-json-reference/json-schema.md) (JSCH-01 to 25) |
| Adding `--format`, `--json`, `-o`, `--fields` or a query flag, or JSON that differs on a terminal | [cli-json-reference/flag-env-config.md](../cli-json-reference/flag-env-config.md) (SEAM-20 to 24 only) |
| Choosing between `digest`, `kind`, `type`, `status` and `version`, a key suffix (`_id`, `_name`, `_ref`, `_url`, `_path`), or registering a new key | [cli-json-reference/family-vocabulary.md](../cli-json-reference/family-vocabulary.md) (FAM-VOC-03, 13, 15, 16, 18, 20 only) |
| Running a script, writing `vocabulary.toml`, `contract.toml`, `cases.toml`, `exemptions.toml` or `ledger.toml`, rotating the baseline, or pinning the validator | `.claude/skills/cli-json-reference/checks.md` (FAM-GATE) |

## Pinned defaults

House decisions. An adopter overrides each once, in `vocabulary.toml` where the template has a value, else as one `[[pin]]` row in `exemptions.toml` naming the rule and its decision file. Never per call site, never per key. JDOC-NAME-17, 20 and 27 are not exemptible, and the marker's name and integer type are MUST, not pinned. A grandfathered marker spelling is recorded as versioning.md's JDOC-EVO-01 note says, never as a `[[pin]]`.

- snake_case keys and enum values; the discriminator `type` (JDOC-NAME-01, 06).
- Whole-second instants (`[json].timestamp_digits = 0`); the suffixes `_at` and `_date`, not `_time` (JDOC-NAME-12, 13).
- The quantity suffixes `_ms`, `_seconds`, `_days` and `_bytes`, never `size` (JDOC-NAME-15, 16).
- The presence policy `omit`; the collection name `items`; `next_cursor` absent on the last page (JDOC-SHAPE-05, 02, 15).
- The byte form: UTF-8, no BOM, literal non-ASCII, one trailing `\n`, 2-space indent up to 64 KiB and compact above; `key_order = "declaration"` with `schema_version` first (JDOC-SHAPE-17, 18, JDOC-EVO-01).
- The stream records `start` and `end` with `ok`; the error envelope of JDOC-SHAPE-25 and its `[error_kinds]` map.
- New roots start at 1; the gate list is spelled `requires` (JDOC-EVO-09, 29).
- The 2020-12 dialect, the `$id` grammar, `tool-releases:` in an editor schema's `$comment`, closure per class, 100% description coverage, and the `llm-portable` shape (JSCH-01, 02, 03, 08, 14, 18).
- The human `--format` value `plain` (SEAM-21).

## Ask the owner

Do not decide these. Propose a default and ask.

- Renaming or removing a shipped key, enum value, error kind, `$id` or marker spelling. Propose the deprecation path: mark it, keep it to the next bump.
- Any BREAKING change, its marker bump, and every `semantic` ledger row.
- Every `[[exemption]]` or `[[pin]]` row, every pinned default you override, and the decision file each cites.
- Marking an output enum open with `x-extensible-enum`, adding a `requires` gate, or adding a kind to the closed `[error_kinds]` list.
- Changing the document class, and with it the strictness, of a shipped reader.
- Rotating `baseline/` to a new release tag, and the host a schema is published at.

## What agents get wrong here

Ranked by how often each class showed up in measured family and held-out tools.

1. **Cross-tool copy.** The spelling of the last tool read: `createdAt`, `not-found`, an `event` tag, a `version` marker, `error.code`, `-o json`, `--format text` (JDOC-NAME-01, 06, JDOC-EVO-01, JDOC-SHAPE-25, SEAM-21, 22, FAM-VOC-03).
2. **Language and generator defaults shipped unread.** serde `None` as `null`, no `rename_all`, `untagged`, Python `allow_nan` and `ensure_ascii`, Go's nil slice as `null`, schemars null unions in a TOML schema, `format: uint32` (JDOC-NAME-20, JDOC-SHAPE-06, 08, 17, JSCH-10, 11).
3. **Strictness by reflex.** `deny_unknown_fields` on every type, `additionalProperties: false` on every output object or on an `allOf` branch, a lenient project-config reader (JDOC-EVO-14, 19, 20, JSCH-08, 09).
4. **Graceful emptiness.** `[]` and exit 0 for a missing name, a warning on stderr only, a bare array root, a stream with no `end` (JDOC-SHAPE-01, 12, 13, 22).
5. **Silent numeric loss.** A `u64` id as a number, `NaN` from Python, `null` from serde for a non-finite float (JDOC-NAME-17, 18, 20).
6. **Bump miscalibration and unchecked consumers.** A bump on every addition, an in-place rename, a unit changed under one key, an exhaustive match over a status (JDOC-EVO-05, 06, 13, 16, 17).
7. **Published schema handed to a model, golden regenerated to go green.** The vendor that answered 200 is not the one that fails (JSCH-18, 25, 06, 03).

## Siblings

- `cli-arguments` owns flag grammar, command shape, surface evolution and env and config names. `cli-json-review` audits a tool or a family against both sets. `cli-json-reference` holds the depth files and the scripts.
- `ux-agent-interfaces` owns whether a CLI has a JSON mode, the machine-output rows UX-AGENT-01 to 14 (flag position, one document per exit path, the marker, consumers ignoring unknown fields, bounded lists, error classes and the retry verdict), and MCP tool names, descriptions, schemas basics and approval (UX-AGENT-15 to 26). This skill narrows its open choices; it never restates them.
- `ux-cli` owns human-readable help and error text, and UX-TEXT-12 for error codes.
- The Rust rule set owns on-disk format mechanics (DATA-FMT-01 to 04), and the Python rule set keeps argparse's exit 2 (PY-CLI-05). `code-docs` SRF-03 limits what a doc comment may put into a schema `description`.
