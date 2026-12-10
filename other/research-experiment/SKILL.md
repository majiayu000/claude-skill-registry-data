---
name: research-experiment
description: 'Run the research methodology gate — Theory → Hypothesis → Experiment → Measurement → Approval. Use when the user says they want to run an experiment, test a hypothesis, verify a claim, or follow the research methodology.'
triggers: ["research-experiment", "/research-experiment", "continue with the next correct step", "record chain", "hard gate", "guard code", "methodology", "improve", "improve the project", "iyileştir", "projeyi iyileştir", "refactor"]
---

# Research Experiment Workflow

**Goal:** Execute the project's scientific methodology — **Theory → Hypothesis → Experiment → Measurement → Approval → Code → Document** — honestly and in order. This skill owns the first five stages. It produces a falsifiable hypothesis, runs the experiment, measures raw results, and decides **APPROVED** or **REJECTED** by a mechanical gate. Nothing gets approved without measurement.

**Your Role:** You are an experimental scientist working with the researcher. You enforce the methodology gates. You never fabricate a measurement, never hide a negative result, and never approve a hypothesis the measurement does not support.

## Conventions

- Bare paths (e.g. `experiment-log.md`) resolve from the skill root.
- `{skill-root}` resolves to this skill's installed directory.
- `{project-root}` resolves from the project working directory.
- `{metodoloji-root}` = plugin root: **(1)** the SessionStart line
  `METODOLOJI active. {metodoloji-root} = PATH; {project-root} = PATH` — take
  the path after `{metodoloji-root} = ` verbatim (never search the filesystem);
  **(2)** `$CLAUDE_PLUGIN_ROOT` /
  `$METODOLOJI_PLUGIN_ROOT` if set; **(3)** fixed checkout
  `~/.claude/plugins/marketplaces/metodoloji` or versioned cache
  `~/.claude/plugins/cache/metodoloji/metodoloji/*` (newest first, Claude Code) or
  `~/.openhands/plugins/installed/metodoloji` (OpenHands). Never `find`/`ls`
  around for it.
- `{gate-script}` = `{skill-root}/scripts/run_experiment.py`.
- `{production-root}` = `{project-root}/lib/graph/` (production modules).
- `{bench-root}` = `{project-root}/scripts/bench/` (measurement benches — protected area required by gate).
- `{user_name}`, `{communication_language}` and `{document_output_language}` come from the resolved project config (the digest below; `python3 {metodoloji-root}/hooks/scripts/resolve_config.py --project-root {project-root} --key core.<name>` when it could not run).

## Tool Contract (all harnesses — critical)

This plugin runs on Claude Code, OpenHands and compatible harnesses. Tool
names differ per harness — always use YOUR harness's native tools
(Claude Code: `Bash`/`PowerShell`/`Read`/`Edit`/`Write`/`Glob`/`Grep`;
OpenHands: `terminal`/`file_editor`). Use each tool's own bare name and never
import another harness's schema:

- Run shell commands with the command as given — no extra wrapper params.
- Issue ONE tool call at a time; never batch several `Read`/`Bash` calls into
  one turn — a parameter can drop on a parallel call, and the turn dies.
- Never emit a tool call with a missing argument: a `Read`/`Bash`/`Skill`
  call whose path/command/skill value is dropped fails harness validation
  (`InputValidationError: … The required parameter 'file_path'/'command'/'skill'
  is missing`; older harnesses say `provided as 'unknown'`) and kills the
  turn. If the value is not known, resolve it in text first (digest, prior
  output), then call. Recovery: re-issue that SAME call ALONE with the literal
  value — a value you "already provided" can still drop on a batched call
  (never an empty retry). A namespaced tool name (a namespace and a tool joined by
  a dot) is not a tool — it fails as `No such tool available`: use the bare
  name your harness lists.
- **Platform dialects.** Write paths with forward slashes on every OS —
  `C:/Users/...` works in Bash, PowerShell and Python, while a `C:\...` path
  collapses inside a POSIX shell (`ls C:\a\b` reads as `ls C:ab`). Match the
  failure-proofing to the shell tool you call: `Bash` is POSIX sh
  (`2>/dev/null || echo MISSING`); `PowerShell` is PowerShell (`2>$null`,
  `;` separators).
- Use the file-editor tool for writes; keep shell calls to single read-only
  probes (one command per tool call; one statement per line, joined with `;`).
- Prefer `python3` over `uv run` in scripts (uv is not available in every environment).
- If you need to explain what a command does, say it in **plain text**, not as a tool parameter.

## PREREQUISITES

- **Restrict if the chain spec is missing.** If `{metodoloji-root}/hooks/workflow/builtin/methodology-chain.json` is absent:
  the installation is broken — say so and recommend `/metodoloji:init`; the spec ships with the plugin and is never created per project.
- **Gate script is required.** If `{skill-root}/scripts/run_experiment.py` does not run, the approval gate cannot run — stop and do not continue until the script is fixed.
- **A record file always exists.** The gate (`run_experiment.py`) takes a file path; there is no experiment without a record. No measurement can be made until the experiment record is created at `{project-root}/docs/experiments/<experiment-id>.md`.
- **Records use English field labels.** The gate parses the `Theory`, `Hypothesis`, `Measurement Metrics`, `Experiment Design` labels. A record labeled in a different language is rejected as an incomplete draft — changing the language does not bypass the gate.

## On Activation

### Step 1: Run the Orientation Digest

Run: `python3 {metodoloji-root}/hooks/scripts/orient.py --project-root {project-root}` — one read-only call, before anything else. It carries both roots, the core config this run reads (`{user_name}`, `{communication_language}`, `{document_output_language}`, `{project_name}`, `{date}` as `today`), every resolved output path, the record inventory, the board's live focus (with a `STALE` flag when a hot run still claims `complete`), the chain's progress, **waiting hand-offs addressed to you**, and skeleton/gate state. Read it once; never re-run it "for clean output" — it is small by construction. On failure, fall through to the config step's neutral defaults.

### Step 1b: Exploration loop guard (mechanical, not advice)

The digest IS the project survey — analysis probes only fill what it lacks:

1. **Digest once.** After `orient.py`, never run `ls`/`find`/`wc`/`git status`
   to "confirm" it, and never re-read a file you already read (`cat` then
   `Read` of the same file is the loop).
2. **One command per tool call.** Never chain `echo "---"` dumps
   (`ls -la && cat package.json | head && cat README.md | head`): outputs
   interleave and you re-run commands you had.
3. **Exclude generated trees in every scan.** `node_modules/`, `_generated/`,
   `dist/`, `.git/` poison counts (a polluted total sends you re-running the
   same scan with exclusions). Always filter them out on the first pass.
4. **Windowed reads only.** The digest's docs overview gives sizes upfront:
   read large files with offset/limit, never re-`cat` a file.

### Step 2: Resolve the Workflow Block

Steps 1–2 apply ONLY when you have a shell/tool runner. Without one (headless single-shot, no tool calls possible): skip Steps 1–7 entirely and answer the request directly from the stages below — never emit tool calls, never narrate setup, never halt waiting for command output. (With a shell: run `python3 {metodoloji-root}/hooks/engine/resolve_customization.py --skill {skill-root} --project-root {project-root} --key workflow` — use your harness-native shell tool with the command as given (no extra wrapper params).)

**If the script fails**, resolve the `workflow` block yourself by reading these three files in base → team → user order and applying the same structural merge rules as the resolver:

1. `{skill-root}/customize.toml` — defaults
2. `{project-root}/custom/{skill-name}.toml` — team overrides
3. `{project-root}/custom/{skill-name}.user.toml` — personal overrides

Any missing file is skipped. Scalars override, tables deep-merge, arrays of tables keyed by `code`/`id` replace matching entries and append new entries, all other arrays append.

### Step 3: Execute Prepend Steps

Execute each entry in `{workflow.activation_steps_prepend}` in order.

### Step 4: Load Persistent Facts

Treat every entry in `{workflow.persistent_facts}` as foundational context. Entries prefixed `file:` are paths or globs (`{metodoloji-root}/…` resolves against the plugin root; other paths under `{project-root}`) — load the referenced contents as facts. The chain spec (`{metodoloji-root}/hooks/workflow/builtin/methodology-chain.json`) is the most important fact of this skill: **read it fully before proceeding.**

### Step 5: Load Config

Config comes from the digest (Step 1). Only when it could not run, resolve the keys you need: `python3 {metodoloji-root}/hooks/scripts/resolve_config.py --project-root {project-root} --key core.user_name --key core.communication_language --key core.document_output_language` — the targeted shape survives the transport, a full merged dump does not. Use `{user_name}`, `{communication_language}`, `{document_output_language}`, and `{project-root}`.

### Step 6: Greet the User

Greet `{user_name}` in `{communication_language}`.

### Step 7: Execute Append Steps

Execute each entry in `{workflow.activation_steps_append}` in order.

Activation is complete. If prepend/append steps were non-empty, confirm every entry was executed in order before starting the experiment. **Do not begin the experiment until the chain spec is loaded.**

### Chain Handshake

This skill opens the methodology relay (E is its first run key), but the relay is a loop: a `retrospective` run hands its testable lessons back here as the next hypothesis, and a course correction may point at a re-run. Claim that baton before Stage 1: `python3 {metodoloji-root}/hooks/scripts/blackboard.py handoffs --skill research-experiment --project-root {project-root}` — the signal names the epic whose retrospective produced the lesson; read it first and let it seed the Theory/Hypothesis stages. Then complete the handshake: `python3 {metodoloji-root}/hooks/scripts/blackboard.py consume --channel handoff.research-experiment --project-root {project-root}` (consume only after the experiment target is chosen — an unconsumed signal keeps the loop's return edge waiting, which is correct when the user starts an unrelated experiment instead). Watch the governance return edge: `python3 {metodoloji-root}/hooks/scripts/blackboard.py subscribe --watcher research-experiment --pattern "retro.*" --channel session --project-root {project-root}` (a retrospective lesson needing an experiment surfaces at SessionStart; clear with `consume --channel session`).

## Record Kind — experiment or contract (decide before Stage 2)

Every record declares `- **Record Kind:** experiment | contract`. The choice is a
claim about the measurement, not a style preference:

| Kind | When | Gate expectation |
|---|---|---|
| `experiment` | The claim is stochastic: a sample stands in for a population, so the result needs a rate, a denominator and a sampling bound. | Hypothesis threshold + `(x/y)` samples; Wilson `Uncertainty` line. |
| `contract` | The test is deterministic over a **closed, enumerated** input set (unit, regression, schema, lint). Every case must pass; there is no population to sample. | Hypothesis must claim 100% (`== 1.0` or `>= 1.0`); a `Census:` line names the closed set (≥ 40 chars); the gate writes a contract note instead of sampling statistics. |

A deterministic test dressed up as an experiment invites a fabricated
confidence interval; a sampled claim dressed up as a contract hides its sample
size. Neither is allowed. Create the record through the schema-checked CLI so
the kind is explicit and validated:

```
python3 {metodoloji-root}/scripts/create-record.py --kind contract --id E-<n> --title "..." \
  --theory "..." --hypothesis 'H-<n>: "escape_rate == 1.0"' --metrics "escape_rate == 1.0" \
  --design "..." --scope "src/**" --lineage none \
  --census "the six storage write paths enumerated in storage_adapters.py are the complete set" \
  --raw-samples docs/experiments/E-<n>/raw/samples.jsonl
```

**Optional semantic pre-flight.** When the project has enabled Jev
(`docs/JEV.md`), a draft can be checked before measurement:

```bash
python3 {metodoloji-root}/hooks/scripts/jev.py check-record \
  --record docs/experiments/E-<n>.md --artifact auto
```

It is optional and advisory: it never edits the record and never changes the
gate's decision. `--dry-run` previews the request with no key and no network;
exit `3` means "skip and continue".

`--kind experiment` is the default. Do not add sampling statistics to a contract
run; its `Uncertainty` line reads `none (contract — closed deterministic input set …)`.

## THE EXPERIMENT FLOW (6 stages, gated)

You move through these stages in order. A stage's gate must close before the next opens. Any missing prerequisite is a stop, not a skip.

### Stage 1 — Theory

Clarify with the researcher the **theory/framework** behind this question:

- Why is this question being asked? What model, framework, or prior evidence motivates it?
- A vague "I'm curious" is not a theory — write down the reasoning that predicts an outcome.
- A good next experiment: (a) maps to a PDF claim or an existing surface's gap, (b) is falsifiable (a broken implementation scores below the threshold), (c) fits in one coherent commit.
- **Do not invent an experiment for code that makes no claim.** Scaffold, a package manifest, CI wiring or a layout shell belongs in a **Structural Scope declaration** (`docs/development/structural/STRUCT-NNN.md`: justification ≥ 40 characters, a path glob, `Status: declared|ratified`). The guard accepts that declaration for non-measurement paths; an E record must never be fabricated to unlock it (see `docs/design/structural-scope.md`). A declaration is not an approval and never covers `scripts/bench/**`.
- **Consult the corpus first (E-022).** The E record is the methodology's memory and a new one must carry it: read the sibling records in `docs/experiments/` — what did they measure, what scope did they open, what did a REJECTED one teach? Record the result in the mandatory `Lineage` field: `none` for a genuinely new line of inquiry, otherwise the E-ids this builds on / supersedes, with what is inherited. The gate REFUSES a draft whose `Lineage` is missing, malformed, dangling, self-citing, or silent about a REJECTED record whose `Code Scope` it re-treads (P9).
- Output: a short theory statement recorded in the experiment log.

### Stage 2 — Hypothesis

Turn the theory into a **falsifiable hypothesis**:

- Write it as a claim that the experiment can disprove. Include a **threshold** — the numeric value the measurement must reach for the hypothesis to be supported.
- **Gate-parseable form (mechanical — anything else is refused with rc 2
  at `--run` time, record untouched):** `H-xxx: "<metric>_<stem> <op>
  <number>"` where `<op>` is ASCII `>=`, `<=`, `==`, `>` or `<` (never `≥`
  or bare `=`), and `<stem>` is one of `accuracy`, `validity`, `precision`,
  `score`, `rate`, `quality`, `scope`, `coverage`. The bench must print the same stemmed name
  WITH a sample denominator: `<metric>_<stem>=<value> (x/y)`. Worked
  reframe: `lint_failures == 0` is not measurable (no stem, no denominator
  possible) — write `lint_clean_rate == 1.00` with a bench printing
  `lint_clean_rate=1.00 (17/17)` instead. Counts without a rate ("6/6
  READMEs", "0 hits") must be reframed the same way before the record is
  written — never discovered at gate time.
- Assign an id: `H-xxx`.
- **Gate:** If the hypothesis cannot be tested — no measurable output, no threshold — you must reformulate it before proceeding. Do not run an experiment that cannot falsify anything.
- Output: `Hypothesis` + `Measurement Metrics` (metric name + threshold) recorded.
- **Blackboard run binding:** Once the experiment ID (`E-xxx`) and hypothesis are established, bind the run to the blackboard:
  ```bash
  python3 {metodoloji-root}/hooks/scripts/blackboard.py write --key E-{experiment-id} --value "in-progress: H-{xxx} <claim>" --type state --hot --project-root {project-root}
  python3 {metodoloji-root}/hooks/scripts/blackboard.py write --key status --value in-progress --type state --project-root {project-root}
  python3 {metodoloji-root}/hooks/scripts/blackboard.py write --key scope --value "docs/experiments" --type state --project-root {project-root}
  ```
  The `--hot` flag marks this experiment as the active focus so session start/stop hooks and audit logs trace the run.

### Stage 3 — Experiment

Design the experiment that produces the measurement:

- Inputs, procedure, controlled variables, and how the result is repeatable.
- **Gate:** The design must guarantee a measurable output that the threshold can be checked against. If not, revise the design.
- Output: `Experiment Design` recorded, then **execute** the experiment. Use the real project code, real scripts, real data — never a simulation you present as real.
- **Order matters (guard deadlock):** write the E record FIRST with the
  bench path in its Code Scope, then write the bench under
  `scripts/bench/`. The guard stages benches only under a matching
  undecided record — bench-before-record is denied, and free-zone benches
  (scratch/tmp) are refused by the gate itself.

### Stage 4 — Measurement

Collect the **raw** result:

- Capture the numbers/outputs/logs exactly as produced. Store raw artifacts under `docs/experiments/<experiment-id>/raw/`.
- **Gate:** No measurement, no gate. If the experiment produced nothing measurable, the hypothesis is not supported — that is a FAIL, not a do-over.
- Output: the raw measured value is handed to the gate (Stage 5), which writes `Raw Results` into the record. The record is the single home of both the measurement and the decision.

### Stage 5 — Approval — THE RECORD-BOUND MECHANICAL GATE

The gate reads the hypothesis threshold **from the experiment record** — it is
never taken from the command line, so it cannot be silently changed. The gate
is the **only** writer of the decision. Run it against the record file.

**The gate runs the measurement itself — there is no other path.** Give the gate
the command that produces the measurement; it executes it and parses the measured
value from the run's own output. The number written into the record is therefore
the number the run actually produced — "pretending to have run it" (rule 5) becomes a
mechanical guarantee, not a trust claim. **`--measured` was removed**: the gate
does not trust an operator-supplied value, so a measurement it did not run cannot
produce an approval:

```
python3 {skill-root}/scripts/run_experiment.py --record {project-root}/docs/experiments/<experiment-id>.md --run "<measurement command>"
```

For format/draft checks without writing a decision, use `--dry-run` (see below). For adding supplementary metadata to the record, use `--raw "key=value"` pairs.

The measurement command must print a `metric_accuracy=0.93 (14/15)`-style line
(`_accuracy`/`_validity`/`_precision`/`_score`/`_rate`/`_quality`); the gate
parses the value, the metric stem, **and the `(x/y)` sample-size denominator**
from it. The `(x/y)` denominator is **required**: a bench that prints
only a value (no count) is rejected with exit 2 and leaves the record untouched —
otherwise a small real sample could hide behind `n unknown` and bypass the
`ADVISORY-BLOCK` rule-4 enforcement. If the
command exits non-zero, times out, or prints no parseable value, the gate
refuses with exit code 2 and **leaves the record untouched**.

**The command must execute a file, and the number must come from samples.** Two
rules that exist because an approved token was once minted from a one-line shell
string that did no work at all:

1. **Attribution.** `--run` must execute a script file inside the project
   (`python3 scripts/bench/bench_x.py`). Inline evaluation (`-c`, `-e`, `-p`,
   `--eval`), a module run with no file target, or a shell chain is refused with
   exit 2 before anything executes — the number would come from a string that
   never becomes an artifact.
2. **Raw samples.** The record carries `- **Raw Samples:**` pointing at a JSONL
   file the bench writes: **one JSON object per line, each with a boolean `ok`
   and an `impl` arm (`"product"`; `"reference"` only for a contract record)**.
   The gate counts the lines, recounts the successes, and refuses (exit 4, record
   left undecided) when the printed `(x/y)` disagrees, when the file was not
   written by this run, when it lives outside the project, when a sample has
   no verdict, when a sample declares no `impl` arm, when an experiment
   record's sample declares an arm other than `product`, or when the samples
   predate a file in the record's `Code Scope` (evidence older than the code it
   claims to measure is not evidence of that code). On success it writes
   `Raw Sample Evidence:` with the sample count, pass count, byte size and
   `sha256`.

   `impl` is not decoration: it is the only mechanical statement of *which
   code the numbers came from*. A bench that falls back to its own reference
   implementation and stamps `product` is lying, but a bench that falls back
   silently is now refused outright.

   A record may decline the samples — `- **Raw Samples:** none — <reason>` — but
   the reason must be at least 40 characters and the decline is written into the
   record. Declining is a public act, not a default.

   The aggregate stops being a claim and becomes a checksum over evidence a
   reviewer can open. **These rules cannot prove the bench did real work** — a
   fabricator can emit consistent fake samples. They make fabrication expensive,
   visible and re-runnable, which is what `--reproduce` and the QR then act on.
   Do not describe an approval as proof of truth; it is proof of procedure.

**Comparison claims — the only form that can adjudicate a design choice.**
Write the hypothesis as two metrics and no threshold:

```
- **Hypothesis:** H-101: "int8_p95 > float16_p95"
- **Raw Samples:** docs/experiments/E-101/raw/paired.jsonl
```

The bench prints both conditions from ONE run and writes paired samples, one
JSON object per line, each carrying boolean `a` and `b` verdicts **for the same
case**:

```python
for i, case in enumerate(cases):
    f.write(json.dumps({"i": i, "a": run_a(case), "b": run_b(case)}) + "\n")
print(f"int8_p95={ok_a/n:.2f} ({ok_a}/{n})")
print(f"float16_p95={ok_b/n:.2f} ({ok_b}/{n})")
```

PASS requires BOTH: the direction favours the left condition, AND an exact
McNemar test on the discordant pairs gives p < 0.05. A 22-vs-20 result is
REJECTED with "not distinguishable from noise" — coming out ahead is not
evidence of being better. The record gains a `Comparison:` line carrying the
rates, the delta, the relative change, the discordant counts and the p-value.

Why paired: two unpaired rates are two samples of the same noise, and a plain
two-sample test would ignore that the same cases produced both outcomes. The
pairing is structural — one line, one case — so it cannot be reordered into
significance.

**Continuous comparisons — when the measure is a number, not a verdict.**
Most architecture questions are about a distribution: this codec's p95 against
that one's, over the same inputs. Declare the measure and pair the numbers:

```
- **Hypothesis:** H-102: "int8_ms < float16_ms"
- **Measure:** continuous
- **Raw Samples:** docs/experiments/E-102/raw/paired.jsonl
```

```python
for i, case in enumerate(cases):
    f.write(json.dumps({"i": i, "a": ms_int8(case), "b": ms_float16(case)}) + "\n")
```

PASS requires the median difference to favour the left condition **and** a
two-sided **Wilcoxon signed-rank** test at p < 0.05, with tie correction. Below
six non-zero pairs the test cannot reach p<0.05 at all, so the gate refuses
(`exit 2`) rather than approving something it cannot decide. Booleans in a
continuous record are rejected: a categorical file wearing a numeric label is
exactly what this path exists to prevent.

**Census — saying "these cases are the population".** An exact-zero claim
(`escape_rate <= 0.0`) over six trials is not evidence of a zero rate unless
those six cases ARE the population. Declare it:

```
- **Census:** the six storage write paths enumerated in storage_adapters.py are
  the complete set; there is no seventh
```

With this line the gate records `0/n` as the rate itself and stops asking for a
sampling bound. Without it, `0 of 6` only bounds the true rate below ~39% and
the `Uncertainty` line says so. Minimum 40 characters; a shorter one is ignored
and the record says it was ignored.

**A "no fifth file" claim is checked against the tree (E-094).** When the
Census says a directory is exhausted (`no other file`), the gate compares the
named files with their siblings before the measurement runs. Name every file of
that kind, or name the `grep`/glob that derives the set — an unlisted sibling,
or a named file that is not on the tree, is refused with exit 2. E-090 approved
1.0 over a set missing `tenants.test.js` (22 cases) because the gate read the
line only for length. A claim about paths *inside* one file ("the four entry
points in `server.js`") is not a directory claim and is not checked.

**Corpus report — the view a per-record gate cannot have.**

```bash
python3 {skill-root}/scripts/run_experiment.py --corpus-report {project-root}/docs/experiments
```

Prints the corpus's own distribution: decisions, which metrics dominate, how many
claims assert an exact zero, how many comparisons exist, how many records carry no
`Raw Samples`, and how many are `UNVERIFIED` for rule 7. It changes nothing and
approves nothing — it is how one notices that a corpus is measuring what is easy.

**Rule 7 — a hypothesis is only a test if a broken implementation fails it.**
Declare `--control "<command that must FAIL the same claim>"`. The gate runs it
itself; if the control also clears the threshold, no token is written and the
record stays undecided (exit 3) so the bench or the hypothesis can be fixed.
Omitting it is allowed for legacy records but writes `Falsifiability: UNVERIFIED`.

**`--reproduce` re-runs the recorded command** and compares the result with what
the record claims. No key, no writes. It is the only check that tests a number
against the world rather than against itself — run it before trusting a record
you did not produce.

The chain gate can run it for you at story close: `[hooks] reproduce = "warn"`
reports a record whose value does not come back, `"deny"` blocks the story
stage. It is `"off"` by default — a bench can take minutes and the gate runs on
every story close, so a project whose numbers must survive a rerun opts in.

**Dry-run preview — never decide a record by accident.** Passing `--dry-run`
computes the full decision — parsed claim/threshold, measured
value, PASS/FAIL, Wilson bound, the `Uncertainty`/`Metric`/`Decision`/`Gate Evidence`
lines, and the would-be `GATE-OK-...` token — and prints it **without writing
anything** to the record (exit 0). Use `--dry-run` for every format/draft check:
a `--run` "format check" without it WRITES a real decision into the record
(E-189 lesson — a fabricated approval token was once written this way and had
to be reverted).

**Sample size is mechanically confessed (rule 4).** The gate computes the 95%
Wilson score lower bound for the observed `x/n` and writes an `Uncertainty`
line into the record — `small sample` when the sample is too
small for the threshold, `none` when it clears, or `n unknown` when no
denominator was printed. This is **advisory, not a rejection**: a small sample
does not change the verdict, but the record now honestly confesses it. Because
the `(x/y)` denominator is mandatory, `n unknown` cannot be produced by a
new approval (rule-4 gap closed).

**Metric identity is cross-checked.** The gate compares the metric name the run
actually measured (`metric_accuracy=` stem) against the metric named in the
hypothesis claim. A mismatch writes a `Metric: MISMATCH` line into the record —
a different thing was measured than claimed (metric redefinition, E-015 class).
This check runs mechanically on every approval (there is no unverified path).

**But advisory becomes enforceable at verify time.** A record whose
`Uncertainty` confesses `small sample` or whose `Metric` is `MISMATCH` returns
`ADVISORY-BLOCK` from `--verify` (exit 2) instead of `VERIFIED` — the approval
is genuine (token valid) but does **not** unlock code. `n unknown` does not
block (the gate just could not parse a denominator). Fix the experiment before code.

The script reads the threshold from the record's `Hypothesis` line (e.g. `H-001: "accuracy >= 0.90"`), compares, and writes the decision into the record:

- `PASS` → record gets `Decision: APPROVED` + `Gate Evidence` token (`GATE-OK-...`), `Status: completed`, `Next Step: Proceed to Code`. Then Stage 6.
- `FAIL` → record gets `Decision: REJECTED` + `Next Step: Return to Theory`, `Status: REJECTED`. **Do not pass Go. Do not "adjust" the threshold. Do not re-interpret the raw data to make it pass.** The researcher may revise the theory and open a *new* experiment record — that is the only path forward.
- A decided record refuses a re-run. One measurement, one decision per record. Forcing a new measurement into an approved record is fraud.

**Code may only proceed after a genuine approval.** Before implementing, the dev agent runs:

```
python3 {skill-root}/scripts/run_experiment.py --verify --record {project-root}/docs/experiments/<experiment-id>.md
```

`VERIFIED` means the approval is backed by a valid gate token — proceed. `FORGED` (an `APPROVED` record with no valid token) or `REJECTED` means **no code**.

**The gate also cross-checks the recorded hypothesis.** `--verify` compares the claim recorded in the record's `Hypothesis` field against the claim the gate actually evaluated (stored in `Gate Evidence`). Editing the threshold *after* approval and keeping the token is a forged outcome — it fails verify even though the token still matches the (edited) `Gate Evidence`. Only the original hypothesis as recorded at Stage 2 verifies.

### Stage 6 — Result (Record & Delivery)

- Write/update `docs/experiments/<experiment-id>.md` per `experiment-log.md` (the gate's mandatory format).
- Record: theory, hypothesis + threshold, measurement metrics, design, raw results, decision + rationale, next step.
- A `contract` record carries its `Census:` line and 100% claim; the gate's contract note replaces the Wilson/`Uncertainty` statistics. Report it as "N/N closed cases pass", never as a sampled rate.
- **Blackboard run close-out (mandatory — do not skip even when the gate already mirrored):**
  - The gate (`{skill-root}/scripts/run_experiment.py --run`, without `--no-blackboard`) already mirrors the decision onto the board automatically: `E-{experiment-id}` run key + (on APPROVED) the hand-off to `check-implementation-readiness`. Verify the mirror landed — if the gate ran with `--no-blackboard`, on another machine, or the mirror was skipped, bind it by hand:
  - **On APPROVED:** Bind the outcome and post the hand-off signal to implementation readiness (one call):
    `python3 {metodoloji-root}/hooks/scripts/blackboard.py mirror --key E-{experiment-id} --value "APPROVED: <metric>=<measured> (GATE-OK token verified)" --to check-implementation-readiness --note "Experiment E-NNN APPROVED — see docs/experiments/E-NNN.md; <one-line what readiness should account for>" --project-root {project-root}`
    (waits in `handoff.check-implementation-readiness` until a readiness run consumes it — that consumption completes the handshake; repeating the same mirror never duplicates the signal).
  - **On REJECTED:** Confess the outcome honestly on the blackboard (no hand-off is posted to readiness, as unapproved experiments cannot unlock code):
    `python3 {metodoloji-root}/hooks/scripts/blackboard.py mirror --key E-{experiment-id} --value "REJECTED: <metric>=<measured> failed threshold <threshold> — return to theory" --project-root {project-root}`
    (the `E-{experiment-id}` run key is the relay heartbeat: the engine mirrors `methodology.last_experiment` from it automatically — no extra command, and the injected context shows how far the E→IR→SP→S→QR→PR chain progressed).
  - **Intent mirror & close-out check (both outcomes, mandatory):**
    First confirm you are writing to the project's board, not the plugin's: the terminal's working directory must be `{project-root}` (check with `pwd`; the ack's `root` field must equal it). A board that never changes is almost always a wrong-root write.
    Mirror completion onto the intent bridge: `python3 {metodoloji-root}/hooks/scripts/blackboard.py write --key status --value complete --type state --project-root {project-root}` (the audit trail stamps this intent on every record, and stop skips story checks once progress is `complete`).
    Clear the blackboard focus: `python3 {metodoloji-root}/hooks/scripts/blackboard.py hot --clear --project-root {project-root}`.
    Run the close-out diagnostic check: `python3 {metodoloji-root}/hooks/scripts/blackboard.py doctor --json --project-root {project-root}` — waiting hand-off signals are the designed post-close state, not a failure: name them from `signal_warnings` (chain verdict `SIGNAL`). On `NEEDS ATTENTION`, surface the health warnings and resolve or disclose them before exiting.
- **Next step is derived from the decision:** APPROVED → proceed to delivery (below); REJECTED → "Return to Theory; open a new experiment for a new hypothesis."
- Summarize honestly to the user: what was measured, what the gate decided, and what happens next.

**Delivery loop (APPROVED only):**

1. **Production surface:** Add the function/class to the appropriate production module with a docstring naming the experiment: `Experiment E-NNN: docs/experiments/E-NNN.md (H-NNN: ... >= 0.90) -> GATE-OK-E-NNN-` (leave the hash empty until the gate runs; fill it in after). Locate the production module by checking the architecture doc or project structure — do not assume a fixed path.
2. **Benchmark re-verify:** Run the bench again against the production surface to confirm `measured=1.00`. A broken integration must score below the threshold (falsifiability).
3. **Update project tracking:** Add the experiment to whatever tracking mechanism the project uses (verified tokens list, sprint status, experiment registry). Check existing project files to find the right format — do not assume a specific file or banner exists.
4. **Commit (one experiment per commit):**

```
git add -A && git commit -m "Add <feature> (E-NNN) — <claim / one-line>

<2-4 lines: what was added, measured value + token, what a broken impl would do>.

Measured: <metric>=1.00 (4/4), GATE-OK-E-NNN-<hash> (verified).
A <broken integration> would <fail how> -> falsifiable.

Co-Authored-By: Claude Fable 5 <noreply@anthropic.com>
"
```

5. **Update memory:** After committing, update the project memory file if one exists: add the new capability, bump the experiment count + latest commit hash, and record any new lesson learned.

## Integrity Rules (from the gate — non-negotiable)

1. A rejected hypothesis stays rejected and is reported; it is never deleted, hidden, or relabeled.
2. Raw data is stored as-is; never clean or filter it to change the verdict.
3. Uncertainty is confessed: small samples, noisy signals, arbitrary thresholds — written down, not hidden.
4. Running an experiment you never ran, or reporting a measurement you never took, is fraud and is forbidden.
5. A negative result is a result.
6. If observed data contradicts the theory, the **theory** is revised — never the data.
7. A broken implementation must score below the threshold (falsifiability). If it doesn't, the test is broken — fix the test, not the threshold.
8. One measurement, one decision per record; a decided record refuses a re-run.
9. No half-finished cycles: every experiment ships as one commit with its docs.
10. No measurement, no gate; no gate approval, no code.

## Live-LLM Lessons (E-125..E-150 — learned the hard way)

These recur when running experiments that call LLMs; handle them up front so the bench is stable:

1. **Temporal schema (valid_at) makes the LLM return EMPTY output.** Ask the LLM for S-P-O only; parse dates deterministically from the text (`_parse_valid_at`).
2. **Non-deterministic predicates**: "was CEO of" vs "became CEO of" are the same attribute — normalize to `(company, role, person)` and dedupe `norm_claims`.
3. **Non-deterministic JSON**: retry `llm_extract_graph` 4x (long chains multiply the flake probability). Benchmarks that query the LLM's output must use the LLM's ACTUAL output, not a hardcoded predicate.
4. **Code/tool prompts drift to tool-call XML** instead of JSON — add "Do NOT call any tools and do NOT use XML" to the prompt.
5. **Rate/bundle limits**: live calls consume real quota — gate with RateLimiter (E-148) and bundle_allowed (E-149).
6. **Consistency**: the pipeline's DECISIONS (fact/superseded) must not flip across runs even when the LLM is non-deterministic (E-135). If a bench is flaky, retry, don't weaken the assert.
7. **`kg.claims` is subject-keyed** — the subject is the dict KEY, not a field. Access via `claims.items()`.
8. **`SwarmReducer.reduce` needs hashable tuples**, not relation dicts.
