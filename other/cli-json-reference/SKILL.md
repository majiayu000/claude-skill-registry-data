---
name: cli-json-reference
description: Depth files and check scripts behind the cli-arguments, json-documents and cli-json-review skills, loaded on demand. Use when one of those skills routes you to a depth file or a check script, or when a task cites an ARGS-VAL, ARGS-CMD, ARGS-EVO, JDOC-NAME, JDOC-SHAPE, JDOC-EVO, JSCH, SEAM, FAM-VOC or FAM-GATE rule ID the skill only summarises. Not for help text, error wording or colour, which is the ux-cli skill, and not for whether a CLI has a JSON mode or for MCP tools, which is the ux-agent-interfaces skill.
license: Apache-2.0
metadata:
  keywords: cli,arguments,flags,subcommands,env-vars,config-keys,vocabulary,deprecation,json,json-schema,jsonl,schema-version,breaking-change,surface-dump,lint,reference
  summary: Depth files and check scripts behind the cli-arguments, json-documents and cli-json-review skills
user-invocable: false
---

# cli-json-reference

Depth for the `cli-arguments` and `json-documents` skills and the `cli-json-review` procedure, installed with each of them. The skill that loaded you says which file fits the task. Read that one file; do not read the set.

| File | Holds |
|---|---|
| [value-grammar.md](value-grammar.md) | Switches and `--no-` negation, optional values, lists and `KEY=VALUE` maps, repeated scalars, enums, durations, instants, the `--` marker, hyphen-leading values, caller values passed to a child (ARGS-VAL-01 to 33) |
| [command-shape.md](command-shape.md) | Operand against flag, the verb registry, the command tree, mode flags, the `--check` contract, external subcommands, operand arity, stdin invariance (ARGS-CMD-01 to 25) |
| [surface-evolution.md](surface-evolution.md) | What breaks a command line, change classification against the release baseline, deprecation windows, the warning line and the tombstone (ARGS-EVO-01 to 23) |
| [flag-env-config.md](flag-env-config.md) | The env var and config key behind a flag, layer order, env value parsing, the `--format` selector, `-o`, document input, config dumps and redaction (SEAM-01 to 26) |
| [family-vocabulary.md](family-vocabulary.md) | The `vocabulary.toml` registry, one type and meaning per flag name, forbidden synonyms, short letters, `--config`, `--project`, `-C`, lock flags, the usage exit class, the JSON words `digest`, `kind` and `version` (FAM-VOC-01 to 26) |
| [naming-and-encoding.md](naming-and-encoding.md) | Key and enum case, the union discriminator, instants, durations, sizes, safe integers, non-finite numbers, digests, paths, duplicate keys, one type per key (JDOC-NAME-01 to 31) |
| [document-shape.md](document-shape.md) | The object root, `items` and paging, `null` against absent, empty against not-found, byte form and key order, JSON Lines framing, the findings record, the error document, hashing (JDOC-SHAPE-01 to 35) |
| [versioning.md](versioning.md) | The `schema_version` marker, which changes bump it, retiring a field, strict and tolerant readers, open output enums, `requires` gates, lossless rewrites (JDOC-EVO-01 to 31) |
| [json-schema.md](json-schema.md) | Dialect, `$id` grammar, closure per document class, the `allOf` trap, `null` in TOML schemas, generation and goldens, descriptions, the derived `llm-portable` profile (JSCH-01 to 25) |
| [checks.md](checks.md) | What each script decides, the fidelity line, `exemptions.toml` and `ledger.toml`, `contract.toml` and `cases.toml`, baseline rotation, CI wiring, reading a result (FAM-GATE-01 to 35) |

## checks/

The scripts the verification cells run. Set `CHECKS=.claude/skills/cli-json-reference/checks` (`${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills/cli-json-reference/checks` when installed globally). Each script is a Python 3.11 standard-library file (with `_common.py` beside it), runs as `python3 -I`, takes `--help`, exits 0 clean, 1 on findings and 2 on bad usage, broken input or no rule able to run, and carries `--self-test` over `checks/fixtures/`. The last two lines of a plain report are `ran:` and `did not run:`; a rule on the second line is unchecked, never passed.

| Script | Decides | Reads |
|---|---|---|
| `surface_dump.py` | No rule: it writes `surface.json` and one `fidelity:` line | a binary walked through `--help`, or an argparse file read as source and never run |
| `surface_lint.py` | The dump halves of the ARGS-VAL, ARGS-CMD, SEAM and FAM-VOC rows, and the registry rows | one or more dumps, `vocabulary.toml`, `exemptions.toml` |
| `surface_diff.py` | ARGS-EVO change classes G01 to G13, R01 to R03, D01 | a baseline dump, the current dump, `ledger.toml` |
| `json_sample_lint.py` | JDOC-NAME, JDOC-SHAPE and JDOC-EVO rows on emitted documents | captured `.json` and `.jsonl` files, or `cases.toml` and a binary |
| `schema_lint.py` | JSCH rows and the schema halves of the JDOC rows | `contract.toml` and the schemas it lists |
| `schema_diff.py` | JDOC-EVO and JSCH-03 change classes B01 to B12, IN-01 to IN-07, U01 to U07 | `contract.toml`, a `baseline/` directory, `ledger.toml` |

Templates and data the scripts read:

| File | Use |
|---|---|
| `_common.py` | The code the six scripts share: strict JSON and TOML readers, the report, the exemption and ledger gates, the command-line contract. Imported, never run on its own; `--self-test` runs its own cases |
| `vocabulary.toml` | The family registry template, commented line by line. Copy it to the repository root that owns the family, then edit the `[[tool]]` rows. Its end holds the commented formats of `exemptions.toml` and `ledger.toml` |
| `surface.schema.json` | The JSON Schema of `surface.json` v1. `surface_dump.py` validates every dump against it before writing; an owned tool's own exporter targets it |
| `fixtures/` | One `<script>.json` archive of planted inputs per script, unpacked to a temp dir by `--self-test`. Test data, never a template |

Run a script with `--help` for its flags. [checks.md](checks.md) has the CI block, the rotation step and the red demo.
