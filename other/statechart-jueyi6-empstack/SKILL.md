---
name: statechart
description: Check a TLA+ flow or a Lean 4 proof and draw it as Mermaid, with the path to each bad state or unproven gap.
disable-model-invocation: true
---

# Statechart

Draw how a TLA+ system moves between states or how a Lean 4 proof works, in the operator's words.

## Run the script

`scripts/statechart` needs Node 22.18 to 22.x or 23.6 or later, Bun 1.1.5 or later, or Deno 2.0 or later. On native Windows, run `node --disable-warning=ExperimentalWarning <skill dir>/scripts/statechart.ts` with Node 22.18 to 22.x, or 23.6 or later.

- The first positional argument picks the mode: a `.tla` spec or a `.lean` file.
- Point `--out DIR` at a new or empty folder outside the repo. Without it, Lean output lands beside `FILE.lean`.
- `--config` is TLA+ only and `--tactics` Lean 4 only. Either one exits 2 in the other mode.

## TLA+ models

### Write the spec

Work in a scratch folder outside the repo.

- Keep names and strings in the spec ASCII, since the installed TLC 1.7.4 cannot read others such as Korean. The operator's words go in the view.
- Write each rule the operator agrees to as an `INVARIANT`, adding any variable a rule needs. Never weaken a rule to make it hold.
- Write `Next` as a disjunction of actions, such as `YouPressPlay \/ YouPressStop`.
- A state with no step out breaks `NoDeadlock`, even a valid end state. If an `INVARIANT` or `PROPERTY` already uses `NoDeadlock`, the rule is named `CHECK_DEADLOCK`. Add a no-op end-state action to `Next`, such as `Done == phase \in {"paid", "failed"} /\ UNCHANGED vars`, and label it in `step()`.

### Write the view

A `--view FILE` module holds the operator's state labels, arrow labels, phases, colors and title. Its `state(vars)` export picks the chart shape:

- A string draws a flat chart: `export const state = (v) => (v.paid ? "Paid" : "Paying");`
- An array draws parent states: `export const state = (v) => v.main.split(".");`
- An object draws one parallel region per key: `export const state = (v) => ({ Playback: v.playback, Volume: v.volume });`

Label states with what the operator sees or cares about, such as "Paying" or "Lease held, write pending", never variable names. In `vars`, a TLA+ sequence is an object keyed from 1 (`v.pc[1]` is `pc[1]`) and a set is an array. Steps that stay inside one state label are not drawn: split the label when the operator must see one.

`step(action, from, to)` labels arrows from the TLC action name and the before and after `vars`. Write what the operator sees happen, such as "you press play" or "the connect fails", never code or action names. Give actions that make the same chart transition the same label, so they share one arrow.

- A step that requires a condition → append it in brackets, such as `you press play [while the file loads]`. In a regions chart, leave out other regions' conditions: the command adds them, such as `[when Offline]`, inside your brackets if the label ends in some.
- An unlabeled value decides the target state → name the outcome, such as "the roster read fails".

Optional exports: `group(vars)` returns a phase name, and a chart state whose model states span groups gets no color; `colors` maps each group to `blue`, `orange`, `purple`, `yellow`, `teal`, `tan` or `pink`; `title` sets the heading. `state()`, `group()` and `step()` depend only on their arguments.

### Run TLC

```sh
<skill dir>/scripts/statechart SPEC.tla [--config FILE] [--view FILE] [--out DIR]
```

The first TLA+ run installs TLC and Java with `mise`, which must already be installed, and needs the network. Without `mise`, set `TLA2TOOLS` to the path of `tla2tools.jar` and `JAVA` to a Java 11 or later binary.

TLC runs with one worker on the config as written. When a rule breaks, the command drops it and reruns until none breaks. Reruns after the first break stop at 100,000 distinct states.

- A rerun hits that cap or stops on an error → `report.md` lists the skipped rules under "Rules not checked" and the chart leaves them unmarked: they may hold or break. Remove the broken rules from the config or shrink the model to check them.
- More than 500 states on the config as written → only bug paths are drawn, and no `chart.mmd` is written when no rule breaks. Every rule is still checked, and `report.md` gives the state count and each bug path. Shrink the model to draw the whole graph.
- The view fails on a state or step → exit 2 with no chart, but `report.md` still gives every rule and bug path in the model's own values. Fix the view and rerun into a new `--out` folder for the chart.

### Read the report

- A state gets `breaks` when every model state behind it breaks a rule, `mayBreak` when only some do. The Legend can merge several rules onto one mark.
- In a regions chart, a state gets a mark when every combination of region states that includes it can break a rule. When a breaking combination has no marked state, all its states get a mark.
- TLC explores past broken states, so the chart shows post-bug states, and an unbounded model runs forever. Keep constants small or add a `CONSTRAINT`. Each minute of a run prints TLC's state count to stderr: states left on queue that keep growing mean it will not end soon.
- With `VIEW` or `SYMMETRY`, an arrow can point to the representative of the state the step reached. `report.md` notes when it does.
- TLC checks rules on states and steps past a `CONSTRAINT` or `ACTION_CONSTRAINT`, but does not explore them or check them for deadlock. The chart draws one only when a shortest bug path ends there, and `report.md` gives that path.
- `tlc.out` holds TLC's output on the config as written. When the chart omits a broken rule's bug path, `tlc-RULE.out` holds the run that found it.

### Trim a busy chart

Aim for 20 arrows or fewer. Rerun into a new `--out` folder after each change.

1. Coarsen `state()` labels: merge values that behave alike and drop details the operator does not need. Keep every bug-path state and every mark. Never turn a `breaks` state into `mayBreak` or merge states that break different rules.
2. Still too busy → return `null` from `step()` for unneeded steps, such as a universal reset or a duplicate arrow.
   - Keep every chart state reachable by arrows from a start state, and an outgoing arrow on every chart state that can step in the model.
   - Hide all steps behind an arrow, or none, so its condition does not narrow.

## Lean 4 proofs

### Run Lean

1. A file in a Lake package → copy the package into a temporary folder first. The run calls `lake setup-file` in place, which writes `.lake/` and may create `lake-manifest.json`.
2. Run on a `.lean` file pinned to Lean `v4.34.1`, or a standalone `.lean` file with no `lean-toolchain`:

   ```sh
   <skill dir>/scripts/statechart FILE.lean THEOREM [--view FILE] [--tactics] [--out DIR]
   ```

   - `THEOREM` is a full declaration name or a unique dotted suffix in `FILE.lean`. Unsafe declarations and non-theorem definitions exit 2.
   - Toolchain lookup checks `LEAN_SYSROOT`, then `lean` and `lake` on `PATH` from the package root, then a pinned `mise` `http:lean` install for `v4.34.1`. That install has macOS and Linux builds only, so on Windows install `v4.34.1` with elan or set `LEAN_SYSROOT`. When that `lean` is elan's, elan is asked for `v4.34.1` whatever its default is, and downloads it if missing. Any other `lean` of another version is passed over for the next source. A `LEAN_SYSROOT` or `mise` binary must report `v4.34.1`; any other pin or version there exits 2.

Elaborating runs the file's `#eval`, `run_cmd` and macros and the package's initializers, so chart only code you would build. The charts explain a proof and do not replace a standalone build or axiom check.

### Read the output

One run writes up to four files into `--out`:

- `lemmas.mmd`: the theorem's dependency `flowchart TD`, capped at 60 nodes, arrows meaning "uses". Each lemma shows its docstring summary above its short name. Solid edges cross compiler auxiliaries only, dotted `via def` edges cross user definitions, opaques or inductives, and thick edges trace shortest unproven paths.
- `proof.mmd`: the proof tree `flowchart TD` when the theorem has tactic steps, capped at 40 blocks. Boxes show claims, new local assumptions, invoked lemmas and an outcome: `Proven`, `Unproven gap (sorry)`, `Failing step`, `Open goal` or `Depends on unproven gap`. The standard case tags (`mp`, `mpr`, `inl`, `inr`, `zero`, `succ`, `nil`, `cons`, `true`, `false`) already read as plain English. `--tactics` adds the raw tactic lines.
- `report.md`: the audit verdict, shortest unproven paths, full axiom list, untruncated hypotheses, goals and tactics per block, lemma statements, and Lean diagnostics for the target theorem.
- `facts.json`: `format: 1` JSON from `scripts/lean/Extract.lean`.

The exit code gives the verdict:

- `0`: a closed proof that uses at most `propext`, `Classical.choice` and `Quot.sound`.
- `1`: an audit finding: `sorry`, a failing step in the target theorem, an open goal, unchecked native code such as `native_decide` or `Lean.ofReduceBool`, or a custom axiom.
- `2`: invalid arguments, a bad `--view` export or soundness violation, an unsupported Lean pin, a `module`-header file, a missing or ambiguous theorem, or a `checkAxioms` or `checkTree` invariant failure.
- `130` or `143`: `SIGINT` or `SIGTERM` stopped the run, and nothing was written.

### Write the view

A `--view FILE` module gives `lemmas.mmd` and `proof.mmd` plain-English titles, claims, group names and branch descriptions.

- `title` is a string or `{ lemmas?: string, proof?: string }`.
- `lemma(info)` returns a string, `{ label, group?, hide? }`, `null` to hide a clean supporting lemma, or `undefined`.
- `group(info)` returns a subgraph title to replace raw module names, `null`, or `undefined`.
- `branch(info)` returns a string or `{ label, detail? }` for a proof-tree node. `info` carries stable `id` values like `"root"` and `"root.0"`, plus `goal`, `newHyps`, `tactics`, `lemmas`, `status`, `caseTag`, `rawCaseTag`, `depth`, `isRoot`, `isLeaf` and `times`. When `times > 1` folds branches with different goals, `info.goal` is `""` and `info.newHyps` is empty.
- `caseLabel(tag, info)` returns an edge label for a split branch, or `undefined`.

A view that hides the target theorem, a node with `sorry` or a failing step, a custom axiom, a native computation node, or a lemma that depends on an unproven gap or axiom exits 2. Status classes, red or amber shapes, thick edges and trust badges always come from Lean facts. Hidden clean lemmas are bridged across, keep their axioms, and are counted in the legend and `report.md`.

## Hand off

1. Show each chart as a `mermaid` code block, with the command that regenerates the files into a new `--out` folder: `chart.mmd` for TLA+; for Lean 4, `lemmas.mmd` first and `proof.mmd` as an optional drill-down.
   - The operator asks for an image, or a chart is too large to read as text → unless the operator asks for another renderer, run **diagram**'s script, `<skill dir>/../diagram/scripts/diagram.mjs`, on each `.mmd` file you show with `--css <skill dir>/references/chart.css`, and show each SVG it writes the way **diagram** says. Exit 3 means Pele is missing: install it as **diagram** says and rerun. On any other Pele error, show the operator the Mermaid text and the error.
2. Add what `report.md` found.
   - TLA+ → one line per bug with the rule, the operator's sentence for it, the states that break it (the Legend can merge rules onto one mark), and the numbered path from `report.md`. Then what the model leaves out and any steps hidden by `--view`.
   - Lean 4 → each unproven path, the exit verdict, and any supporting lemmas hidden by `--view`.
3. When a TLA+ model describes code, replay each bug path against the real code as a test or live repro, one step per action. A bug that does not occur means the model is wrong until you prove otherwise.
