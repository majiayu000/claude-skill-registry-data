---
name: cli-json-review
description: "On-demand audit of a command-line tool, or a family of tools, against the cli-arguments and json-documents rule sets: flag grammar, command shape, the shared vocabulary, deprecation, the flag, env and config seam, JSON document shape, key naming and encoding, schema_version and breaking changes, and JSON Schemas. Use when someone asks to review, audit or check a CLI's arguments, flags, subcommands, env vars or config keys, its JSON output, error documents or schemas, a release for breaking changes, or several tools for consistent spelling. Not for fixing findings unless asked, not for help text, error wording or colour, which is ux-review, and not for MCP tool design, which is ux-agent-interfaces."
license: Apache-2.0
metadata:
  summary: Runs the argument and JSON checks over one tool or a tool family, then one pass per dimension, refutes each finding, and reports findings by rule severity with what ran and what did not
  keywords: cli,arguments,flags,subcommands,env-vars,config-keys,json,json-schema,schema-version,breaking-change,deprecation,vocabulary,tool-family,consistency,review,audit,cli-json-review
  grim.requires.skills.cli-json-reference: "./cli-json-reference:0"
---

# cli-json-review

Contents: [Stop condition](#stop-condition) · [Before you start](#before-you-start) ·
[1 Scope](#1-scope-the-review) · [2 Checks](#2-run-the-deterministic-checks) ·
[3 Dimension passes](#3-one-pass-per-dimension) · [4 Family drift](#4-family-mode-cross-tool-drift) ·
[5 Refute](#5-try-to-refute-each-finding) · [6 Report](#6-report) ·
[MUST list](#the-must-list) · [Ask the owner](#ask-the-owner) ·
[What agents get wrong here](#what-agents-get-wrong-here) ·
[Dates and versions](#dates-and-versions) · [Siblings](#siblings)

The `cli-arguments` and `json-documents` skills load when an agent changes a flag or a document. This skill is the explicit trigger: audit a tool nobody is editing, a release before it ships, or several tools that should read as one family. It reports. It never fixes unless asked, never writes an exemption or a ledger row, and never reports a check that did not run as a pass.

## Stop condition

Stop when every dimension in scope has findings, `clean` or a `did not run:` entry with its reason, and the report has the five sections of [step 6](#6-report). A green script proves only the rules on its `ran:` line. Never write "consistent", "stable" or "no breaking changes" as a conclusion. Write what ran, on which tool and version, with which result, and what was not covered.

## Before you start

- `CHECKS` is `.claude/skills/cli-json-reference/checks` (`${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills/cli-json-reference/checks` when installed globally). Not installed: the `checks/` directory beside the `cli-json-reference` skill's `SKILL.md`. That skill is a requirement of this one and installs with it.
- Tools: `python3` 3.11 or newer, standard library only, run as `python3 -I`. Optional: `uvx` for the pinned validator, `jq`, `timeout` and `script` for the probe blocks. A missing tool puts its rows under `did not run:`.
- `BIN` is the binary under test at a version you name. An installed release and a dev build differ: say which one you ran. `TOOL` is its `[[tool]].name` in `vocabulary.toml`. `VERSION` is the X.Y.Z you ran.
- Probe environment, for every binary run: an empty scratch directory, `HOME` set to an empty directory, stdin from `/dev/null`, `NO_COLOR=1`, the tool's offline flag. Never run a probe that writes outside the scratch directory or reaches a registry you do not own.
- The project files the scripts read (**pinned** names, formats in `cli-json-reference/checks.md`): `vocabulary.toml`, `exemptions.toml`, `ledger.toml`, `retirements.toml`, `contract.toml`, `cases.toml`, `baseline/`. A project file the target does not have is an input gap, never a pass: leave its flag out, and the script lists the rows that need it under `did not run:` with the file name; passing a missing path exits 2. You may write `cases.toml`, `contract.toml` and a draft `vocabulary.toml` in the scratch directory to run the scripts, and list each under Needs the owner. Never write `exemptions.toml`, `ledger.toml` or `baseline/`.
- The house defaults this skill applies are the **pinned** rows of `cli-arguments` and `json-documents`. An adopter overrides each once, in the file those skills name. An override at one call site is a finding.

## 1. Scope the review

Input: the request. Output: a typed target list and a size verdict.

| Target | Input | Baseline |
|---|---|---|
| One tool | `BIN`, or its parser source | `baseline/surface.json` and `baseline/` schemas at the last release tag |
| A release | the tool at the release candidate | the last release tag, never `main` (FAM-GATE-12) |
| A branch | the diff of parser, emitter and schema files | the merge base |
| A family | every binary `vocabulary.toml` lists under `[[tool]]` | each tool's own baseline |

A tool not under `[[tool]]` is foreign: its hits are `info:` lines, never findings. A document whose format a third-party spec defines (SARIF, SPDX, CycloneDX, OCI) is exempt as a whole through `[json].mirrors` or a `borrowed` contract entry, never key by key.

Size, before any pass:

```sh
BASE=$(git merge-base HEAD origin/HEAD 2>/dev/null || git merge-base HEAD origin/main) || exit 2   # replace origin/main with your default branch
git diff --numstat "$BASE" | awk '{n+=$1+$2} END{print n+0}'
```

A target with no diff (an installed binary) writes `size: n/a` and takes the help walk's `capped` as its only limit.

**Refuse more than one pass can hold** and ask for a split. Scrutiny per line falls with size. The **pinned** limits: a diff over 2,000 changed lines; a help walk that exits 1 with `capped=true` in its fidelity line (more than `--max-nodes`, default 400 command nodes); more than one tool's schemas in one schema pass. Split a large tool by command group and a family by tool, and say which part this report covers. Done: every target has a type, a version and a baseline or `no baseline`.

## 2. Run the deterministic checks

Run the scripts first. They decide what a reader would argue about, and their `did not run:` lines say which passes must carry the load. Each script exits 0 clean, 1 on findings and 2 on bad usage, broken input or no rule able to run. Read the findings and the last two lines of every run, never only the exit code.

```sh
python3 -I "$CHECKS"/surface_dump.py --extractor help --tool "$TOOL" --tool-version "$VERSION" --vocabulary vocabulary.toml --retirements retirements.toml -o "$TOOL".json -- "$BIN"
python3 -I "$CHECKS"/surface_lint.py --vocabulary vocabulary.toml --exemptions exemptions.toml "$TOOL".json
python3 -I "$CHECKS"/surface_diff.py --baseline baseline/surface.json --ledger ledger.toml --vocabulary vocabulary.toml "$TOOL".json
python3 -I "$CHECKS"/schema_lint.py --contract contract.toml --vocabulary vocabulary.toml --exemptions exemptions.toml
python3 -I "$CHECKS"/schema_diff.py --contract contract.toml --baseline baseline --ledger ledger.toml
python3 -I "$CHECKS"/json_sample_lint.py --cases cases.toml --surface "$TOOL".json --vocabulary vocabulary.toml --exemptions exemptions.toml -- "$BIN"
uvx check-jsonschema==0.40.0 --check-metaschema "$SCHEMA"
```

- For an owned tool, dump from the parser model through the tool's own exporter, or `--extractor argparse-ast` on an argparse file. A help-walk dump loses `required`, `conflicts`, `hidden`, `arity`, `delimiter`, switch defaults and value types, and every row that reads them prints `did not run: ID (field NAME lost)` (FAM-GATE-01, 02).
- Never pass `--exemptions` to a diff script (FAM-GATE-05). Never edit `exemptions.toml`, `ledger.toml` or `baseline/` to turn a run green.
- Before trusting a green diff, run the red demo in `cli-json-reference/checks.md` once: a planted rename must exit 1 with a G02 line.
- Then run the shell probe block of every MUST row the scripts leave undecided. `cli-arguments` (Deterministic checks) and `json-documents` (Deterministic checks) list those rows. The blocks sit in the depth file of each row.

How to file each result:

| Output | Goes to | Evidence |
|---|---|---|
| A script finding line | Findings, at the rule's severity | `script` with its name |
| A probe block that printed a hit | Findings | `probe` with the exact command |
| A `did not run:` line | the `did not run:` section, reason copied | none |
| An `unverified:` line or a failed reading heuristic | Needs human review | `reading heuristic ID` |
| An `info:` line | dropped, or a family note in step 4 | none |

Done: each script and probe has an exit code under `ran:` or a reason under `did not run:`.

## 3. One pass per dimension

One dimension per pass, with only its depth file loaded. A single pass over everything finds spelling nits and misses the break. For each dimension: read the file in full, list the MUST rows the scripts left undecided or that need a reading, read the code or run the probe, and apply each named judgment test the file defines for a row you touched.

| Dimension | Load only | Rows | Look for |
|---|---|---|---|
| Grammar | `cli-json-reference/value-grammar.md` | ARGS-VAL | `--x false` running with `false` dropped, a list that eats the operand, comma-split free text, `--` taken as a value, a filter parsed after the work ran, a caller value reaching a child's argv |
| Command shape | `cli-json-reference/command-shape.md` | ARGS-CMD | two operand kinds on one command, surplus operands accepted, stdin state picking the request, a `--check` that exits 0 on an error, a PATH external shadowing a retired name |
| Vocabulary | `cli-json-reference/family-vocabulary.md` | FAM-VOC | one long name with two types or meanings, a registered forbidden synonym, `-v` for the version, a guessed short letter |
| Evolution | `cli-json-reference/surface-evolution.md` | ARGS-EVO | a spelling removed without a window, a changed default with no restoring switch, a warning without the replacement or the removal version, a tombstone that exits 0 |
| Seam | `cli-json-reference/flag-env-config.md` | SEAM | an env name not derived from the key, an invalid env value that falls through, a set-but-false env twin counted as the flag, `-o` picking a format, a secret in a config dump |
| Document shape | `cli-json-reference/document-shape.md` | JDOC-SHAPE | a root that changes with the match count, `[]` and exit 0 for a missing name, a stream with no `end`, an error document that is not the family envelope |
| Naming and encoding | `cli-json-reference/naming-and-encoding.md` | JDOC-NAME | camelCase keys, an untagged union, an id above 2^53 as a number, `NaN`, an instant not ending `Z`, a bare-hex digest |
| Versioning | `cli-json-reference/versioning.md` | JDOC-EVO | a missing or string marker, a bump on an addition, a break with no bump, a consumer that matches an enum exhaustively, a lenient project-config reader |
| Schemas | `cli-json-reference/json-schema.md` | JSCH | a draft-07 copy, a non-versioned `$id`, `additionalProperties: false` on an `allOf` branch, `null` in a TOML schema, a published schema handed to an LLM API |

Skip a dimension the target lacks (a tool with no JSON mode has no document passes) and say so under `did not run:` with `not in target`. Write a finding only with a concrete failure scenario: the invocation or the document, the state, and the wrong outcome. Done: every dimension in scope has findings, `clean` or a `did not run:` entry.

## 4. Family mode: cross-tool drift

Run this step when the target is more than one tool. The cross-tool rows (FAM-VOC-02, 07, 12 among them) compare only the dumps of one call, so one call it is.

1. **One registry.** Use the family's `vocabulary.toml`. None exists: build a draft from the template (`cp "$CHECKS"/vocabulary.toml vocabulary.toml`, set `family`, one `[[tool]]` row per binary with `name`, `runtime`, `owned`, `env_prefix`) and mark every row you could not confirm as a Needs the owner item. Never commit the draft as decided. Set `owned = true` for every tool the family builds, even with no exporter; the resulting FAM-GATE-01 SHOULD finding is reported, not worked around.
2. **One dump per tool, one lint over all.** Dump each tool, then `python3 -I "$CHECKS"/surface_lint.py --vocabulary vocabulary.toml --exemptions exemptions.toml "$TOOL_A".json "$TOOL_B".json`, one `"$TOOL".json` per tool, all in one call. Lint every tool's captured documents with its own `--tool`.
3. **The drift table.** For each concept two tools spell differently, write one row: concept, each tool's spelling with its command path or JSON pointer, the rule, and the spelling the registry pins. A concept the registry does not pin yet is a Needs the owner item, not a finding.

```
| Concept | tool-a | tool-b | Rule | Registry |
|---|---|---|---|---|
| parallelism | build --jobs <N> | test --threads <N> | FAM-VOC-03 | --jobs |
| instant key | /items/0/created_at | /items/0/createdAt | JDOC-NAME-01 | snake_case |
```

Done: every drifted concept is a finding with a rule, or a Needs the owner item.

## 5. Try to refute each finding

Before you report, try to disprove each finding. This is where false positives die.

1. **Reproduce.** Re-run the exact command or re-read the exact line. A finding you cannot reproduce is dropped.
2. **Scope.** The tool is under `[[tool]]`, the document is not a borrowed format, and the command is not a passthrough or a mirrored third-party surface. Out of scope: drop it.
3. **Exemption and pin.** An `exemptions.toml` row matching `(rule, tool, pointer)` with an existing decision file, or a `[[pin]]` row naming the rule, makes it `exempt:`, not a finding. A row with no decision file is itself a FAM-GATE-05 finding.
4. **Exception clause.** Read the row's own exceptions in the depth file (a fixed arity N>1 under ARGS-VAL-12, a registered `[[operand_pair]]` under ARGS-CMD-01, a `report_then_fail` command under JDOC-SHAPE-29). A matching clause kills the finding.
5. **Extractor limit.** A finding that rests on a field the fidelity line lists under `lost=` or `suspect` (a value type the registry guessed, an env name read from help prose, a leaf whose output mode is unknown) goes to Needs human review with that reason, never to Findings.
6. **One defect, one finding.** Deduplicate by path or command and rule. A second rule goes in `also:`.
7. **Scenario.** No concrete input, state and wrong outcome means a style opinion: drop it. Hedged wording ("may", "might", "could", "possibly") moves it to Needs human review.

## 6. Report

One document, five sections, in this order. Severity comes from the rule's row: MUST, SHOULD or CONSIDER. Never raise or lower it.

```
# CLI and JSON review: TARGET (tool versions, baseline tag)

## Findings
### MUST
- at: mytool package list --since
  rule: ARGS-VAL-33
  scenario: `mytool package list --since=banana` exits 0 with "items": [] instead of the usage code naming --since
  evidence: probe `mytool package list --since=banana --format json; echo $?`
  severity: MUST
  fix: parse --since before the query runs and reject an invalid instant naming the flag
### SHOULD
### CONSIDER

## Needs the owner
- decides: rename --threads to --jobs (FAM-VOC-03), proposed window: deprecate in 1.4, remove in 1.6 (ARGS-EVO-11)

## Needs human review
- rule: ARGS-CMD-01 (unverified: reading heuristic, named-role test)
  at: mytool release ./dist registry.example/app
  question: which input is the subject of release?
  observed: two operands; the second reads as a destination

ran: surface_dump.py (help, mytool 1.3.2), surface_lint.py, surface_diff.py (baseline v1.3.0), probes ARGS-VAL-01, 21, 33
did not run: schema_diff.py (no baseline/ schemas), ARGS-VAL-12 (field arity lost), JSCH dimension (no schemas in target)
```

Every finding carries `at:` (a `file:line`, a command path with its flag, or a JSON pointer), `rule:`, `scenario:`, `evidence:`, `severity:` and `fix:`. Order Findings by severity, then by path. List SHOULD and CONSIDER apart from MUST: they never block, and a declined one is never re-raised. Put the count per severity and per tool directly above `ran:`. The last two lines are `ran:` and `did not run:`. A Needs human review item never counts toward a pass.

## The MUST list

A hedge against the scoped skills not having fired: the merge-blocking rows in one line each. The depth files hold rationale and verification. Review a row only on targets it applies to.

- **Grammar** (ARGS-VAL-01, 10, 12, 14, 21, 22, 26, 29, 33): a boolean is a value-less switch; an optional value attaches with `=` only; one flag occurrence consumes one argv element; never comma-split a domain that can hold a comma; the first bare `--` ends options and is never a value; parse filters and instants before the work; a caller value reaching a child's argv is guarded and spawned without `sh -c`.
- **Command shape** (ARGS-CMD-01, 15, 17, 23, 24, 25): one operand kind per command; `--check` exits 0, the pending-work code or a third code for any error; externals never shadow a built-in or retired name and resolve only from absolute PATH entries; declared operand arity; stdin is data only on `-` or a documented filter.
- **Evolution** (ARGS-EVO-01 to 06, 08, 09): classify against the last release tag; remove or rename only through a window; a deprecated spelling works and warns `warning: OLD is deprecated and will be removed in X.Y.Z; use NEW`; a retired spelling prints its tombstone and exits the usage code, or 78 for an env or config spelling.
- **Seam** (SEAM-01, 05, 08, 15, 20, 22, 23, 26): env names derive from the key path; an invalid env or config value exits 78 naming it; env resolves before conflict checks; one `--format plain|json` at the root with `--json` as its alias; `-o` is a destination; the same JSON bytes on a pty and a pipe; secrets print `<redacted>`.
- **Vocabulary** (FAM-VOC-02, 03, 05): one long name, one type and one meaning across the family; no registered forbidden synonym; `-h`, `-V` and `-v` bound only to help, version and verbose.
- **Naming and encoding** (JDOC-NAME-01, 06, 12, 15, 17, 20, 22, 27, 31): snake_case keys and enum values; a string `type` tag on every union arm; RFC 3339 UTC instants ending `Z`; integer durations with a unit suffix; no number beyond 2^53 and no `NaN`; `sha256:` digests; no duplicate keys; one type per key.
- **Document shape** (JDOC-SHAPE-01, 06, 09, 12, 22, 23, 25, 29): an object root that does not depend on the match count; the declared presence policy; counts and booleans never `null`; empty match exits 0 with `"items": []`, a missing exact name is `not_found`; streams open with `start` and close with one `end`; the findings record; the family error envelope.
- **Versioning** (JDOC-EVO-01, 05, 06, 13, 14, 16, 17, 20): the marker is integer `schema_version`; bump by 1 on a break or a semantic change, never on an addition; new enum values are additive only where marked extensible; consumers check the marker first and keep unknown values; wire readers tolerate unknown members, project-config readers reject them with 78.
- **Schemas** (JSCH-01, 02, 03, 06, 08, 09, 10, 18, 22): 2020-12 and a versioned absolute `$id`; a break ships a new `$id`; closure per document class and `unevaluatedProperties` on a composition; no `null` in a TOML schema; byte-equal goldens; only the `llm-portable` profile goes to an LLM API.
- **Gates** (FAM-GATE-02, 05, 07, 10, 12, 14, 16, 23): `did not run` is never a pass; exemptions need a decision file and go stale when they match nothing; parse untrusted JSON with `strict_loads`; key case is decided on schemas only; the baseline is the last release tag; every schema is in `contract.toml` with its direction, and an open input root with its reader; every diff change has a ledger row; check scripts exit 0, 1 or 2 and set `allow_abbrev=False`.

Shipped rows on the same surface are cited, never restated, and `exemptions.toml` never suppresses them: UX-CLI-07, 11, 12, UX-ACT-13, 17 and UX-TEXT (the `ux-cli` skill), UX-AGENT-01 to 14 (the `ux-agent-interfaces` skill), and the language sets' exit-code and stream rows. A finding against one of those goes to that skill's owner, never into this report's exemption advice.

## Ask the owner

Do not decide these. Put each under Needs the owner with a proposed default.

- Any rename, removal or reassignment of a shipped spelling, and its window and removal release (ARGS-EVO-11).
- Any BREAKING or `semantic` change, the marker bump it needs, and rotating `baseline/` to a new tag.
- Every `[[exemption]]`, `[[pin]]` and `[[env_exception]]` row, and every override of a pinned default.
- In family mode: which tools are family and which foreign, each concept the registry does not pin yet, and a draft `vocabulary.toml`.
- Changing a shipped reader's strictness or a document's class, and opening an output enum with `x-extensible-enum`.

## What agents get wrong here

1. **Reading a skipped check as a pass.** A help-walk dump lost the field, the row printed `did not run`, and the report said clean (FAM-GATE-02).
2. **Self-approval.** The reviewer adds an exemption, a ledger row or a new baseline so the run goes green. A review never writes those files.
3. **Diffing against `main`.** The break is compared with itself and the diff passes (FAM-GATE-12).
4. **Severity by mood.** A naming nit raised to MUST, or a missing window lowered to SHOULD because the rename "looks harmless".
5. **Foreign tools as findings.** A third-party tool's `--json <fields>` or a SARIF key reported against family rules.
6. **Restating a sibling.** Help-text wording or a missing `--format json` filed under this skill's IDs instead of UX-CLI or UX-AGENT.
7. **One giant pass.** All nine dimensions read at once, a dozen spelling nits found, and the removed flag missed.

## Dates and versions

Checked 2026-12-11. Re-check a row on the event named.

| Fact | Value | Re-check when |
|---|---|---|
| Instance validator | `check-jsonschema==0.40.0` through `uvx`; exits 1 for invalid, unparseable and missing input alike, and 0 on a duplicate key and on `NaN` | each validator release |
| Check scripts | six Python 3.11 standard-library scripts, every one green on `--self-test` | every change to `checks/` |
| Help-walk cap | `surface_dump.py --max-nodes`, default 400 | a change to `surface_dump.py` |

## Siblings

- `cli-arguments` and `json-documents` own the rules this skill grades, their judgment tests and their pinned defaults. `cli-json-reference` holds the depth files and every script this skill runs.
- `ux-review` grades help text, error wording, colour, first run and destructive-command confirmation (`ux-cli`), and whether a CLI has a JSON mode at all (`ux-agent-interfaces`).
- The language rule sets own exit-code tables and stdout and stderr routing. A finding there goes to their review, not this one.
