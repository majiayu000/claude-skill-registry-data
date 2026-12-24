---
name: cli-arguments
description: Argument-surface design for command-line tools and tool families - flags, operands and subcommands, flag value grammar (switches and --no- negation, optional values, lists, KEY=VALUE maps, durations, the -- marker and passthrough), env var and config key binding and precedence, one vocabulary of flag names, short letters and verbs across tools, and compatible evolution through deprecation windows and tombstones. Use when adding, renaming or removing a flag, subcommand, operand, environment variable or config key; choosing a flag name, short letter or verb; designing a boolean, list or optional-value flag; handling -- or passing arguments through to a child process; deciding flag, env and config precedence; deprecating a spelling; or reviewing a CLI's arguments for consistency. Not for help text, --version, error wording, colour or destructive-command UX (ux-cli), not for the shape of JSON output (json-documents), and not for exit-code tables or stdout and stderr routing (the language rule sets).
license: Apache-2.0
metadata:
  summary: What a command line accepts and how it may change - value grammar, command shape, the flag, env and config seam, one vocabulary across a tool family, and deprecation - with lint scripts over a dumped argument surface
  keywords: cli,arguments,argv,flags,options,operands,subcommands,verbs,switches,negation,optional-value,lists,double-dash,passthrough,env-vars,config-keys,precedence,short-flags,vocabulary,deprecation,tombstone,breaking-change,clap,argparse,cobra,commander,click
  grim.requires.skills.cli-json-reference: "./cli-json-reference:0"
---

# cli-arguments

A command line has three readers: a person typing it, a script that runs it unchanged for years, and an agent that copies spellings from every other tool it has seen. The agent is the hard one. It types `--x false` because Go does, `-v` for the version because git does, and `--threads` because some tool somewhere does, and a lenient parser turns each guess into a wrong result at exit 0. This skill makes the surface reject the wrong guess loudly, keeps one spelling per concept across a tool family, and changes spellings only through a window an agent can see.

It owns flags, operands, subcommands, value grammar, the binding of a setting to its env var and config key, the family vocabulary, and change over time. The rows and their verification live in the `cli-json-reference` skill, which this skill requires.

Contents: [Procedure](#procedure) · [Before you start](#before-you-start) ·
[Non-negotiables](#non-negotiables) · [Deterministic checks](#deterministic-checks) ·
[Judgment rules](#judgment-rules) · [Where the depth is](#where-the-depth-is) ·
[Pinned defaults](#pinned-defaults) · [Ask the owner](#ask-the-owner) ·
[What agents get wrong here](#what-agents-get-wrong-here) · [Siblings](#siblings)

## Procedure

Run the steps in order. Stop when every row you touched has a pass, a finding or a named `did not run`.

1. **Classify the change.** Input: the diff or the request. Output: the list of surfaces it touches (a flag's value, an operand or verb, a rename or removal, an env var or config key or output flag, a name or letter). First run `"$BIN" SUB --help` for every spelling the request names: a spelling that does not exist where the request puts it, or that carries another meaning elsewhere, goes back to the requester before any design. A whole-tool or whole-family audit with no change is the `cli-json-review` skill's job: load it instead. Done when each surface maps to one row of [Where the depth is](#where-the-depth-is).
2. **Read only the routed files.** Read each file the classification named, in full, and no other. Done when you hold the row IDs and the block names your change touches.
3. **Apply the judgment tests.** Run each named test of [Judgment rules](#judgment-rules) whose rows you touched, and look every new name up in `vocabulary.toml` and the sibling tools' help first (FAM-VOC-13). Done when each test has a written answer: pass, or a finding marked `unverified: reading heuristic ID`. List the commands that already carry a long name with `jq -r --arg F --url '.. | objects | select(has("path") and has("args")) | select(any(.args[]?; .long == $F)) | .path | join(" ")' a.json`.
4. **Run the deterministic checks.** Dump the surface, lint it with the family's other dumps, and diff it against the last release when `baseline/surface.json` exists (commands below). For a change not built yet, copy the dump, add the planned commands and flags in the shape `checks/surface.schema.json` defines, and lint and diff the copy; label those results `planned`. Then run the depth file's shell block for every touched MUST row that no script decides. Watch each probe fail once on an argv it must reject (for ARGS-VAL-01, `--SW=maybe`) before you trust its pass. Done when every touched MUST row has a pass, a finding, or a `did not run:` entry with its reason.
5. **Report.** One line per finding as `path: ID SEVERITY: message` (a surface finding's path is `tool command path --flag`; an exemption `pointer` may copy it as printed), then a `ran:` line and a `did not run:` line. A reading-heuristic finding says `unverified: reading heuristic ID`. Never report a skipped row as a pass, and never report a Linux pass for macOS or Windows. Each script prints its own `ran:` and `did not run:` lines: merge them into one pair, naming the script before each entry. Done when that pair is the last two lines.

## Before you start

- `CHECKS` is `.claude/skills/cli-json-reference/checks`, or `${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills/cli-json-reference/checks` when installed globally. Not installed: the `checks/` directory beside the `cli-json-reference` skill's `SKILL.md`.
- `BIN` is the absolute path of the binary under test, at a version you name (an installed release and a dev build differ); pass that version to `surface_dump.py` as `--tool-version "$VERSION"`. `TOOL` is its `[[tool]] name` in `vocabulary.toml`, `SUB` one command path word, `SCRIPT` a Python argparse source file. Each depth file defines the rest of its variables.
- Tools: `python3` 3.11 or newer, standard library only, run as `python3 -I`. The shell blocks also use `git`, `jq`, `timeout` and `script` (util-linux; `script -q` on macOS).
- Probe environment: an empty scratch directory, `HOME` set to an empty directory, stdin from `/dev/null`, `NO_COLOR=1`, the tool's offline flag, and required operands stubbed. An env probe starts with `env -i PATH="$PATH" HOME="$T"`. A usage exit with another cause (no project file found) is not a rejection.
- When `python3` on `PATH` is a version-manager shim, the empty `HOME` of a probe breaks it: resolve a real interpreter first (`command -v python3`, or `/usr/bin/python3`) and use that path.
- A project file you do not have yet: leave its flag out, and the rows that need it print under `did not run:`; passing a missing path exits 2. A file holding only `schema_version = 1` is valid, so start `ledger.toml`, `retirements.toml` and `exemptions.toml` that way. Run `schema_lint.py` only when the change touches a config schema listed in `contract.toml`; otherwise report `did not run: schema_lint.py (no config schema)`.

The files the project keeps (**pinned** names), each at the root of the repository that owns the family:

| File | Holds | Start it from |
|---|---|---|
| `vocabulary.toml` | The registry: `[[tool]]`, `[[flag]]`, `[[short]]`, `[[term]]`, `[verbs]`, `[exit.usage]`, `[[env_exception]]`, `[[operand_pair]]` | `cp "$CHECKS"/vocabulary.toml vocabulary.toml`, then set `family` and one `[[tool]]` row per binary (`name`, `runtime`, `owned`, `env_prefix`); set `owned = true` for every tool your repository builds, even before it has a parser-model exporter (the help walk then draws one FAM-GATE-01 SHOULD finding, the honest record), and `owned = false` only for a tool you do not build |
| `exemptions.toml` | `[[exemption]]` and `[[pin]]` rows, each with a `reason` and a `decision` file that exists | The commented format at the end of the template |
| `ledger.toml` | `[[break]]` rows that acknowledge a classified change | The commented format at the end of the template |
| `retirements.toml` | Every deprecated, retired and hidden spelling (`old`, `new`, `status`, `since`, `removal`) | `schema_version = 1` and one `[[retirement]]` row per spelling; `old` and `new` are the spelling after the tool name (`package upload`, or `config registry add --url` for a flag) |
| `baseline/surface.json` | The dump taken at the last release tag | `surface_dump.py` against the tagged release binary, never against `main` |
| `stability.md` | The version policy, the deprecation switch, the experimental list | The policy text of ARGS-EVO-10 |

A tool not listed under `[[tool]]` is foreign: the scripts print its hits as `info:` lines, never findings.

## Non-negotiables

Every row blocks a merge within its scope. Each ID resolves to a row with rationale and verification in the file named under [Where the depth is](#where-the-depth-is).

| # | Rule | ID |
|---|---|---|
| 1 | Declare a boolean as a value-less switch, so `--x=true` and `--x=false` are rejected and `--x false` never runs with `false` dropped. Attach an optional value with `=` only, and declare none under argparse or commander. | ARGS-VAL-01, ARGS-VAL-10 |
| 2 | A flag occurrence consumes exactly one argv element, except a fixed arity N>1 whose help names every element. A list that can reach thousands of items comes from `--<noun>-from PATH`. | ARGS-VAL-12 |
| 3 | Never comma-split a flag whose domain can hold a comma (globs, regexes, paths, URLs, free text, commands, `KEY=VALUE`), and say `commas are literal` in its help. No exemption exists. | ARGS-VAL-14 |
| 4 | The first bare `--` ends option parsing on every command with an operand. `--` after a valued flag is a missing value, never the value. A passthrough command makes `--` mandatory and shows it in Usage. | ARGS-VAL-21, ARGS-VAL-22, ARGS-VAL-29 |
| 5 | Parse every filter, instant and pattern value before the work runs. An invalid value is rejected naming the flag; a valid filter that matches nothing exits 0 with an empty result. | ARGS-VAL-33 |
| 6 | Before a caller-supplied value enters a child's argv, put `--` ahead of it, reject a leading `-`, or allowlist its shape, and spawn through an argv array, never `sh -c`. | ARGS-VAL-26 |
| 7 | A command takes at most one operand kind, the subject of its verb. Destination, context, role, mode and filter inputs are named flags unless the pair is a registered `[[operand_pair]]` category. | ARGS-CMD-01 |
| 8 | Declare every command's operand arity, so a surplus operand exits the usage code with a message naming the token. | ARGS-CMD-24 |
| 9 | Argv, env and config decide the verb, the target set and the accepted operands. Stdin is data only on `-` or in a documented filter, and its terminal state gates a prompt and nothing else. | ARGS-CMD-25 |
| 10 | Every `--check` flag and `check` command exits 0 when nothing would change, the declared pending-work code when something would, and a third code for every error, a missing input included. | ARGS-CMD-15 |
| 11 | Dispatch to an external `BIN-NAME` only for a name that is not a built-in, alias, hidden deprecated or retired name, and resolve it only from absolute PATH entries. | ARGS-CMD-17, ARGS-CMD-23 |
| 12 | Classify every change against the dump of the last release tag, never `main`, and resolve each non-INFO change with a `ledger.toml` row, and each breaking change with a breaking marker commit. | ARGS-EVO-01, FAM-GATE-12, FAM-GATE-16 |
| 13 | Remove or rename a command, alias, long flag, short letter, choice or env var only through a deprecation window, or before 1.0 through a hard break that meets all five ARGS-EVO-09 conditions. Never give a retired name or a short letter a new meaning within a major line. | ARGS-EVO-02, ARGS-EVO-05, ARGS-EVO-09 |
| 14 | Change a default only in a breaking release that ships a switch restoring the old value. Add new input as optional; never make an argument required, insert an operand, or narrow an arity or a type. | ARGS-EVO-03, ARGS-EVO-04 |
| 15 | A deprecated spelling behaves exactly like its replacement and prints one stderr line `warning: OLD is deprecated and will be removed in X.Y.Z; use NEW` in every output mode, JSON included. | ARGS-EVO-06 |
| 16 | A retired spelling prints `error: OLD was removed in X.Y.Z` and a last `help:` line on stderr with empty stdout, exits the usage code (78 for an env or config spelling), and resolves before typo suggestion and plugin dispatch. | ARGS-EVO-08 |
| 17 | Name every env var that backs a setting `PREFIX_` plus the config key path (the long flag when config is not sectioned), upper-cased with `-` and `.` as `_`. List every other spelling as an `[[env_exception]]` row; foreign standards (`NO_COLOR`, `CI`, `OTEL_*`) go in the `foreign_env` list instead. | SEAM-01 |
| 18 | An invalid env or config value exits 78 naming the variable (or the file and key) and never falls through to a lower layer. Resolve env before any conflict check, so a set-but-false env twin never counts as the flag. | SEAM-05, SEAM-08 |
| 19 | Declare `--format plain\|json` once at the root with `--json` as its exact alias, and recover the mode after a failed parse. `-o/--output` is a destination, never a format. `--format json` writes the same bytes to a pty and a pipe. | SEAM-20, SEAM-22, SEAM-23 |
| 20 | Print `<redacted>` for secret keys and URL userinfo in every config dump, and hash or sign exactly the bytes a document flag read. | SEAM-15, SEAM-26 |
| 21 | One long flag name has one value type and one meaning on every command of every family tool, and no registered forbidden synonym appears as a flag, an alias or a JSON key. | FAM-VOC-02, FAM-VOC-03 |
| 22 | Bind `-h` only to `--help`, `-V` only to `--version` and `-v` only to a countable `--verbose`. A tool with no `-v` rejects it with the usage code. | FAM-VOC-05 |
| 23 | Suppress a finding only through an `exemptions.toml` `[[exemption]]` row that matches `(rule, tool, pointer)`, or a `[[pin]]` row for a pinned default, each citing a decision file that exists. A `did not run` line is never a pass. | FAM-GATE-05, FAM-GATE-02 |

Shipped rows on the same surface are cited, never restated: UX-CLI-07 (one verb per meaning per level), UX-CLI-11 (no prefix abbreviation), UX-CLI-12 (global flag position, one letter per long name), UX-ACT-13 (`--dry-run`), UX-ACT-17 (`--force` against consent), UX-AGENT-01 and UX-AGENT-02 (the machine-output flag) and UX-AGENT-03 (one JSON document on every exit). `exemptions.toml` never suppresses a UX or language-set finding.

SHOULD and CONSIDER rows (ARGS-VAL-03 to 07, 11, 13, 15 to 18, 23, 28; ARGS-CMD-02 to 10, 12, 14, 18 to 20, 22; ARGS-EVO-07, 10 to 18, 20, 22, 23; SEAM-02 to 04, 06, 07, 09 to 11, 13, 16, 17, 21, 24, 25; FAM-VOC-01, 04b, 06, 07, 09, 10, 12, 13, 15, 16, 18, 20, 22 to 26) are in the routed files. They never block, and a decline is not re-raised.

## Deterministic checks

Dump each tool once, lint the family's dumps in one run (the cross-tool rows need them together), and diff against the release baseline.

```sh
# one dump per tool: help for a binary, argparse-ast for a script
python3 -I "$CHECKS"/surface_dump.py --extractor help --tool "$TOOL" --tool-version "$VERSION" --vocabulary vocabulary.toml --retirements retirements.toml -o a.json -- "$BIN"
python3 -I "$CHECKS"/surface_dump.py --extractor argparse-ast --tool "$TOOL" --retirements retirements.toml -o b.json "$SCRIPT"
python3 -I "$CHECKS"/surface_lint.py --vocabulary vocabulary.toml --exemptions exemptions.toml a.json b.json
python3 -I "$CHECKS"/surface_diff.py --baseline baseline/surface.json --ledger ledger.toml --vocabulary vocabulary.toml a.json
python3 -I "$CHECKS"/schema_lint.py --contract contract.toml --vocabulary vocabulary.toml --exemptions exemptions.toml  # only when contract.toml lists a config schema
python3 -I "$CHECKS"/surface_lint.py --self-test
```

| Script | Decides | Needs |
|---|---|---|
| `surface_dump.py` | Nothing: it writes `surface.json` and one `fidelity:` line on stderr | The binary after `--` (help walk) or an argparse file (AST, never executed); `--retirements` for ARGS-EVO-07 |
| `surface_lint.py` | The dump halves of ARGS-VAL-01, 03 to 06, 10, 12 to 14, 17, 18, 23; ARGS-CMD-01 to 06, 09, 10, 12, 20; ARGS-EVO-07, 13, 15; SEAM-01, 02, 16, 20 to 22, 24; FAM-VOC-01 to 07, 09, 12, 22 to 26; FAM-GATE-05, 06; ARGS-VAL-02 and 19 (SHOULD, no shipped row), 08 and 20 (notes), all four retired from the shipped tables and not reused; ARGS-CMD-11 (note), 13 and 16 (SHOULD, no shipped row) | One or more dumps, `--vocabulary`, `--exemptions`; with no dump it runs the registry rows only |
| `surface_diff.py` | ARGS-EVO-01 to 05, 09, 10, 22 through change codes G01 to G13, R01 to R03 and D01 | `--baseline` at the last release tag, `--ledger`; parser-model dumps on both sides for G09 |
| `schema_lint.py` | SEAM-03 and SEAM-04 on a config schema; FAM-VOC-03 and FAM-VOC-20 on schema keys | `--contract contract.toml` listing the config schema with `role = "config"` |
| `json_sample_lint.py` | FAM-VOC-03, 15, 16 on emitted keys; the path class SEAM-17 points at | A captured document and `--tool`; the json-documents skill owns the rest |

Exit 0 is clean, 1 is findings (a MUST finding, or a SHOULD finding without `--must-only`, or a stale exemption or ledger row), 2 is a usage error, a broken input file, no rule ran, or a crash. `--must-only` still prints SHOULD findings and fails only on MUST. `surface_dump.py` exits 1 when the dump is capped or drops more than 10% of candidate rows.

The last two lines of every report are `ran:` and `did not run:`. A help-walk dump loses `required`, `conflicts`, `hidden`, `deprecated`, `global`, `arity`, `delimiter`, switch defaults and value types, so the rows that read them print `did not run: ID (field NAME lost)`. That line is never a pass: dump from the parser model, or run the row's shell block. The probe halves no script decides run from the labelled blocks in their depth file: for the MUST list that is ARGS-VAL-01, 21, 22, 26, 29, 33; ARGS-CMD-15, 17, 23, 24, 25; ARGS-EVO-06, 08; SEAM-05, 08, 15, 20, 22, 23, 26; FAM-VOC-05. Watch a probe fail once on a known-bad build before trusting its pass.

## Judgment rules

A finding from a test reports as `unverified: reading heuristic ID` and never counts toward a pass rate.

| Test | Question | Rows | File |
|---|---|---|---|
| Third-state test | Can a caller pass two of these switches and get an error from us? | ARGS-VAL-07 | `value-grammar.md` |
| Bare-form test | Is `--x` followed by any operand always meant as x with its default? | ARGS-VAL-11 | `value-grammar.md` |
| Comma-in-domain test | Can one realistic legal value of this flag contain a comma? | ARGS-VAL-14 | `value-grammar.md` |
| Origin test | Does this argv element come from outside the process? | ARGS-VAL-26 | `value-grammar.md` |
| Named-role test | Which input is the thing the verb acts on? | ARGS-CMD-01, 02, 04 | `command-shape.md` |
| Effect-class test | Do two leaves change the same kind of state? | ARGS-CMD-06, 07 | `command-shape.md` |
| Constraint test | After this command, did the file that declares constraints change? | ARGS-CMD-08 | `command-shape.md` |
| Command-split test | Does this flag change what the command is? | ARGS-CMD-14 | `command-shape.md` |
| Verdict test | Does this command's purpose conclude with a verdict? | ARGS-CMD-18 | `command-shape.md` |
| Who-can-observe-it test | Does any released artifact, doc, installer, CI file or skill use the old spelling? | ARGS-EVO-09 | `surface-evolution.md` |
| Same-argv-different-outcome test | Does an unchanged invocation now give a different stdout, exit code or side effect? | ARGS-EVO-17 | `surface-evolution.md` |
| Would-a-caller-act-differently test | After reading the new help, would a caller pass different arguments or expect a different result? | ARGS-EVO-18 | `surface-evolution.md` |
| Rewrite-from-this-line test | Is the stderr line enough to produce a working call with no docs? | ARGS-EVO-23 | `surface-evolution.md` |
| Stem-twin read | Does setting the var have exactly the effect of passing the flag with that value? | SEAM-02 | `flag-env-config.md` |
| Expression test | Does this `--filter` or `--select` take a language, or a closed set? | SEAM-24 | `flag-env-config.md` |
| Producer-pipe test | Would a CI one-liner need a temp file to use this flag? | SEAM-25 | `flag-env-config.md` |
| Whose-file test | Does this flag point at the tool's file or the project's? | FAM-VOC-07 | `family-vocabulary.md` |
| Lock-meaning test | Does a `--frozen` run still reach the network or write the lock? | FAM-VOC-09 | `family-vocabulary.md` |
| Same-concept test | Does an existing name already carry this concept? | FAM-VOC-13 | `family-vocabulary.md` |
| Which-version test | Which thing does this `version` version? | FAM-VOC-18 | `family-vocabulary.md` |
| Letter census | Do two of git, curl, docker, kubectl, cargo and uv disagree with this letter's meaning? | FAM-VOC-25 | `family-vocabulary.md` |

## Where the depth is

The depth lives in the `cli-json-reference` skill, which this skill requires. An agent that cannot discover skills reads it at `.claude/skills/cli-json-reference/`. Read the one file that fits the task; each opens with its dates and versions.

| You are doing this | Read |
|---|---|
| Choosing what value a flag takes: a boolean or `--no-` pair, an optional value, a list, a `KEY=VALUE` map, an enum, a duration, an instant or a filter; handling `--`, a value that begins with `-`, or a caller value passed to a child process | [cli-json-reference/value-grammar.md](../cli-json-reference/value-grammar.md) (ARGS-VAL-01 to 33) |
| Deciding operand or flag, naming a command or a group, adding a mode flag, `--check`, `--quiet`, `--diff` or `--fix`, dispatching external subcommands, or reading stdin | [cli-json-reference/command-shape.md](../cli-json-reference/command-shape.md) (ARGS-CMD-01 to 25) |
| Renaming, deprecating or removing any spelling, changing a default, making an argument required, marking surface experimental, or cutting a release | [cli-json-reference/surface-evolution.md](../cli-json-reference/surface-evolution.md) (ARGS-EVO-01 to 23) |
| Adding an env var or config key for a setting, choosing the layer order, parsing an env value, adding `--format`, `--json`, `-o`, `--fields` or a flag that reads a document, or printing config | [cli-json-reference/flag-env-config.md](../cli-json-reference/flag-env-config.md) (SEAM-01 to 28) |
| Choosing a long flag name, a short letter or a value name; `--config`, `--project`, `-C`, `--no-input`, `--locked`; a JSON word such as `digest`, `kind` or `version` shared across tools | [cli-json-reference/family-vocabulary.md](../cli-json-reference/family-vocabulary.md) (FAM-VOC-01 to 26) |
| Setting up the scripts, reading a `did not run` line, writing an exemption, ledger or retirement row, or rotating the baseline | [cli-json-reference/checks.md](../cli-json-reference/checks.md) (FAM-GATE) |

## Pinned defaults

House decisions. An adopter overrides each once, in the file the table names, and records why. An override at one call site is not an override: it is a finding.

| Default | Rows | Override once in |
|---|---|---|
| Negation is `--no-<positive>`, `--clear-X` only empties a list; a value word instead of an optional value; one enum instead of interacting switches | ARGS-VAL-03, 07, 11 | a `[[pin]]` row in `exemptions.toml` naming a decision file |
| Lists repeat, identifier lists also split on `,`; a repeated scalar is a usage error; a repeated map key is last-wins unless help says `duplicate keys are an error` | ARGS-VAL-13, 15, 16 | a `[[pin]]` row |
| `<DURATION>` is `^[0-9]+(ms\|s\|m\|h\|d)$`, sizes use `B KiB MiB GiB`, no unit in a flag name; an instant is RFC 3339 or a duration read as "ago"; `--` is mandatory on passthrough | ARGS-VAL-18, 22, 33 | a `[[pin]]` row |
| The operand-pair categories, the verb registry and noun leaves, `update`/`upgrade`/`sync`, group depth 3, singular group names, `--check` as the only gate spelling | ARGS-CMD-01, 06, 08, 10, 18 | `vocabulary.toml` |
| Usage code 64 (2 under argparse), config-error code 78, the pending-work exit code, declared in the tool's stability document: 1 in 0/1/2 tools, and in a sysexits tool a code its error table does not use (the catalog's UX-AGENT table and TS-CLI-01 give 65 to `data`, so a tool on those tables declares a different pending code) | FAM-VOC-10, ARGS-CMD-15, SEAM-05 | usage codes: `[exit.usage]` in `vocabulary.toml`; the pending-work and config-error codes: the tool's stability document |
| Config keys in snake_case; env booleans `1 true yes on` and `0 false no off`; an empty env value means unset and `none` clears; layer order flag > env > explicit file > project > user > system > default; help tags `[env: X]`, `[config: a.b]`, `[default: v]`; the human format `plain` | SEAM-03, 06, 07, 10, 16, 21 | `vocabulary.toml`; one setting's deviation is an `[[env_exception]]` row |
| Letters: bound `-h -V -v -q -j -o -g -y -u -n -C`, `-c` bound-weak, `-f -i -l -W -?` reserved; no short on `--force`; `--config` the tool's file, `--project` the project's; Cargo's `--locked` and `--frozen`; `-C/--directory`; `--no-input`; a switch `--dry-run`; no valued `--version` | FAM-VOC-02, 04b, 06, 07, 09, 22 to 24, 26 | the `vocabulary.toml` row |
| The warning and tombstone lines; `TOOL_DEPRECATIONS=allow\|warn\|deny`, default `warn`; windows of 2 minors and 120 days on 0.x, 2 releases and 12 months from 1.0; all of 0.x one major line; window closure at 12 months; help prefixes `(Deprecated: use NEW)` and `(experimental)` | ARGS-EVO-05, 06, 08, 11, 12, 13, 15, 20 | `stability.md` |

ARGS-VAL-07 and 18 are house rows that no measured foreign tool follows yet; of the measured foreign tools only cargo follows ARGS-VAL-16.

## Ask the owner

Do not decide these. Propose a default and ask.

- Renaming, removing or reassigning any shipped spelling: a command, an alias, a long flag, a short letter, a choice, an env var or a config key. Propose the window and the removal release (ARGS-EVO-11).
- Any breaking change in the classification table, a pre-1.0 hard break (ARGS-EVO-09), and a changed default with the switch that restores it.
- Every `[[exemption]]` and `[[pin]]` row and the decision file it cites, and every override of a pinned default.
- A new bound short letter, a verb added to `[verbs]` or `local_verbs`, a new `[[operand_pair]]` category, an `[[env_exception]]`, and the meaning of a shipped `--profile`.
- The env prefix, the pending-work exit code and the version policy in `stability.md`.
- Whether a tool is family or foreign; a tool that mirrors a third-party CLI argument for argument stays out of `[[tool]]`.
- Closing a window as a removal or as a documented synonym (ARGS-EVO-20).
- Whether a new flag gets an env var and a config key. If it does, SEAM-01 names them.

## What agents get wrong here

Ranked by how often each class showed up across the measured CLIs, check scripts, parsers and held-out tools.

1. **Habit transfer from another tool.** `--x false` and `--force=true`, `--format JSON`, `-o json`, `--format text`, `@file`, `--dry-run=client`, and no `--` before a child's flags. ARGS-VAL-01, 17, 22; SEAM-21, 22, 25; FAM-VOC-26.
2. **Synonym invention.** `--threads` beside `--jobs`, `--cwd`, `--out`, a `delete` leaf for a manifest entry (that is `remove`), an `info` leaf, an env name derived from prose. FAM-VOC-03, 13, 22; ARGS-CMD-06, 07; SEAM-01.
3. **Parser convenience over contract.** `Option<Option<T>>`, `nargs="+"`, `trailing_var_arg`, `env =` with a parser default, `conflicts_with` beside an env binding, a hand-coded conflict. ARGS-VAL-10, 12, 22; SEAM-08, 11; ARGS-CMD-05.
4. **Rename treated as a refactor.** The old spelling deleted in the same change, a silent alias called a deprecation, a warning without the replacement or the version. ARGS-EVO-02, 06, 07, 08.
5. **Silent acceptance read as success.** `--since=banana`, `--author --oneline`, a surplus operand, `TOOL_OFFLINE=banana`, each at exit 0. ARGS-VAL-23, 33; ARGS-CMD-24; SEAM-05.
6. **Shape copied from a sibling command.** Flag against operand, operand order and operand name taken from the last command read. ARGS-CMD-01, 02, 03, 12.
7. **Short-letter guessing.** `-v` for the version, `-f` for force, `-i` for interactive, `-l` for a label. FAM-VOC-04b, 05, 06, 25.
8. **Trusting the boundary.** An argv array treated as safe, `^[\w-]+$` as validation, a PATH external run for a retired name, an `isatty` branch that picks the request. ARGS-VAL-26; ARGS-CMD-17, 23, 25.
9. **Reading a skipped check as a pass.** A help-walk dump lost the field and the row never ran. FAM-GATE-02.

As a caller: write `--flag=value` as the one calling habit, probe `"$BIN" SUB --help` before the first use of a spelling, read env names from its `[env:]` tags, and on any `warning: ... deprecated` line rewrite the call with the named replacement before continuing.

## Siblings

- `ux-cli` owns help layout, `--version`, typo suggestions and install hints, global flag position, error wording, colour and destructive-command confirmation (UX-CLI, UX-ACT-12 to 17, UX-TEXT). It sends its renames here for a window.
- `ux-agent-interfaces` owns the presence of `--format json`, one document per run and MCP tools (UX-AGENT). `json-documents` owns the shape, naming and versioning of the JSON a command emits or reads, and points at SEAM-20 to 23 for output selection.
- `cli-json-review` audits a whole tool or tool family against this skill and `json-documents`. `cli-json-reference` holds the depth files and the scripts.
- The language rule sets own exit-code tables, stdout and stderr routing, the tool's env prefix and the base layer order (CLI-13, CLI-15), and the usage code per runtime (EXIT-03, PY-CLI-05, GO-CLI-05, TS-CLI-01).
