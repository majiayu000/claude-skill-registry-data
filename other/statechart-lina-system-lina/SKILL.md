---
name: statechart
description: "Check a TLA+ model with TLC or a Lean 4 proof and draw it as Mermaid. Report shortest bug paths for TLA+, and plain-English lemma graphs, proof trees, gaps, failing steps, native code, and custom axioms for Lean 4. Use for /statechart."
disable-model-invocation: true
---

# Statechart

Draw how a TLA+ system moves between states or how a Lean 4 proof works, in the person's words.

## Run

`scripts/statechart` runs `scripts/statechart.ts` with Node 22.18–22.x / 23.6+, Bun 1.1.5+, or Deno 2.0+ (on Windows: `node --disable-warning=ExperimentalWarning <skill dir>/scripts/statechart.ts`). `--out DIR` must be new or empty in both modes.

- **TLA+:** `<skill dir>/scripts/statechart SPEC.tla [--config FILE] [--view FILE] [--out DIR]` (work in a scratch folder; first run installs TLC & Java via `mise`, needing network; `--tactics` exits 2).
- **Lean 4 (`v4.34.1` pinned or standalone):** `<skill dir>/scripts/statechart FILE.lean THEOREM [--view FILE] [--tactics] [--out DIR]`
  - `THEOREM`: full name or unique dotted suffix (unsafe decls / non-theorems exit 2). `--config` exits 2.
  - Default `--out`: `<short-theorem>-proof` beside `FILE.lean` (point `--out` at a scratch folder).
  - `--tactics`: show raw tactic lines in `proof.mmd`.
  - Toolchain lookup: `LEAN_SYSROOT`, then `lean`/`lake` on `PATH`, then pinned `mise` `http:lean` `v4.34.1` (must report `v4.34.1`, else exit 2). Lake runs call `lake setup-file` in place (creates `.lake/` and maybe `lake-manifest.json`), so copy Lake packages to a temp folder first.

## TLA+ workflow

- **Write the spec:** Write each user rule as an `INVARIANT` (never weaken to make it hold). Write `Next` as a disjunction of named actions (else TLC names every step `Next`). End states with no outgoing step break `NoDeadlock` (named `CHECK_DEADLOCK` if `NoDeadlock` is already an `INVARIANT`/`PROPERTY`); add a no-op end-state action (`Done == ... /\ UNCHANGED vars`) and label it in `step()`.
- **Pick the chart (`--view FILE`):**
  - `state(vars)` returns a string (flat), array (parent states), or `{ Region: val }` (parallel regions). TLA+ sequences are 1-keyed objects (`v.pc[1]`), sets are arrays. Label in the person's words without variable names.
  - `step(action, from, to)` returns an action label (share labels to merge arrows), appending `[condition]` in the person's words when guarded (in regions charts, omit other-region brackets; added automatically unless overridden). Name unlabeled branch outcomes in the label.
  - Optional: `group(vars)` (phase name; mixed states get no color), `colors` (`blue`, `orange`, `purple`, `yellow`, `teal`, `tan`, `pink`), `title`. Keep `state()`, `group()`, `step()` pure functions of their arguments (called at most once per state/step and reused in `report.md`).
  - Steps staying inside one chart state are omitted. Aim for ≤ 20 arrows: coarsen `state()` first (preserving bug paths, `breaks` vs `mayBreak`, and distinct broken rules), then return `null` from `step()` to hide steps while keeping every state reachable from a start, keeping ≥ 1 outgoing step for stepping states, hiding all or none of an arrow's steps, and listing hidden steps in the hand-off.
- **Read the report:** `breaks` = all underlying states break, `mayBreak` = some break (legend merges rules per mark, so name which state breaks which rule). In regions charts, a state gets marked when every combo containing it can break or a breaking combo has no marked state. TLC explores past broken states (keep constants small or use `CONSTRAINT`). With `VIEW`/`SYMMETRY`, arrows point to representatives (`report.md` notes this). `CONSTRAINT`/`ACTION_CONSTRAINT` past-bound states or excluded steps are drawn only if a shortest bug path ends there. Reruns after first break cap at 100,000 distinct states (skipped rules appear under "Rules not checked"). `tlc.out` holds the initial run; `tlc-RULE.out` holds omitted bug paths; duplicate `-XX:+UseParallelGC` warnings appear once.

## Lean 4 workflow

One run elaborates `FILE.lean` once and writes up to four files into `--out`:
- `lemmas.mmd`: theorem dependency `flowchart TD` (≤ 60 nodes), docstring summary above short name, `Arrows mean uses`. Solid = compiler auxiliaries, dotted `via def` = user defs/opaques/inductives, thick = shortest unproven paths.
- `proof.mmd`: tactic proof tree `flowchart TD` (≤ 40 blocks), strips type/binder preambles and parent prefixes (`mp.`), translates standard case tags (`mp`, `mpr`, `inl`, `inr`, `zero`, `succ`, `nil`, `cons`, `true`, `false`). Without `--tactics`, shows claims, new assumptions, invoked lemmas, and outcome (`Proven`, `Unproven gap (sorry)`, `Failing step`, `Open goal`, `Depends on unproven gap`).
- `report.md`: verdict, shortest unproven paths, axioms, untruncated hypotheses/goals/tactics, lemma statements, scoped diagnostics.
- `facts.json`: `format: 1` JSON from `scripts/lean/Extract.lean`.

### Lean 4 `--view FILE` & soundness

Exports: `title` (string or `{ lemmas?, proof? }`), `lemma(info)` (string, `{ label, group?, hide? }`, `null` to hide clean supporting lemma, or `undefined`), `group(info)` (string, `null`, or `undefined`), `branch(info)` (string or `{ label, detail? }`; `info` has `id`, `goal`, `newHyps`, `tactics`, `lemmas`, `status`, `caseTag`, `rawCaseTag`, `depth`, `isRoot`, `isLeaf`, `times` — when `times > 1` folds differing goals, `goal` is `""` and `newHyps` is empty), `caseLabel(tag, info)` (string or `undefined`).

Soundness rules: (1) views cannot hide the target, any `sorry`/error/custom-axiom/native node, or any lemma depending on one (exits 2); (2) views cannot alter trust classes, shapes, thick edges, or badges; (3) hiding a clean supporting lemma bridges transitive edges, preserves axioms (`checkAxioms` = `Lean.collectAxioms`), and records hidden count in legend and `report.md`.

### Exit codes and trust boundary

`0`: closed proof using at most `propext`, `Classical.choice`, `Quot.sound`. `1`: audit finding (`sorry`, failing step, open goal, native code like `native_decide`/`Lean.ofReduceBool`, custom axiom). `2`: invalid args, bad `--view` or soundness error, unsupported Lean pin, `module`-header file, missing/ambiguous theorem, or `checkAxioms`/`checkTree` failure. `130`/`143`: `SIGINT`/`SIGTERM` killed worker group, wrote nothing. Lean charts explain proofs and do not replace standalone build/axiom gates.

## Show & hand off

Show `chart.mmd` (TLA+) or `lemmas.mmd` + optional `proof.mmd` (Lean 4) as `mermaid` blocks. Above 500 states in TLA+, only bug paths draw (no `chart.mmd` if clean). Render images with Pele per `references/render.md` when requested or too large to read. Hand off the Mermaid text, regenerate command (`--out`), and: for TLA+, one line per bug (rule, user sentence, numbered path), omissions, hidden steps, and replay bug paths against real code when modeling code; for Lean 4, unproven paths, exit verdict, and hidden supporting lemmas.
