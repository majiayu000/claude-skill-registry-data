---
name: simplify
description: 'Use when the user asks to autodecomplexify or simplify a change-set, diff, branch, module, file set, or dependency slice without losing required behavior, or to refactor through a behavior-preserving restructure that pins the contract and migrates callers, removing dead code, unused settings, and redundant wrappers or routing structural cuts to the owning level.'
---

# Simplify

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

A simplification request looks past the diff hunks to the callers, module boundaries, and dependency edges around them. You either execute module-interior and dependency-slice simplification directly here with all in-scope callers migrated, or route cuts that belong to another level while integrating everything into one verified outcome.

All writes are reversible local writes inside VCS-tracked paths in scope plus proven internal callers, their tests, and doc pointers, with version control as rollback and zero remote mutation. Cuts at a boundary surface (public API, wire or on-disk format, partner config, plugin point, or stored data) wait for an explicit recorded yes; on silence, keep the boundary intact.

## 1. Resolve the scope and inspect surroundings

Resolve what is under review before judging anything:

- An explicit `simplify against <ref>` diffs against that revision directly.
- A named path, file set, or module without a ref becomes the complete authorized surface itself (not just recently touched lines), evaluated in `module` mode or `dependency` mode (adding entering and leaving imports, re-exports, feature flags, and build edges).
- Otherwise resolve the base from pull-request evidence, then upstream tracking branch, then remote default branch; never guess `main` or `master`, and never fall back to a working-tree-only diff when committed branch history exists. Stop and ask if no base resolves. Read authorized untracked files alongside tracked changes without deleting them. An empty diff after resolution is exit `11`.

`simplify --surgical`, `added lines only`, or `no caller moves` restricts the run to remove-only edits inside the diff hunks with no caller migration. Without those flags, cover added lines, modified lines, and affected callers or module structure.

Inspect callers, contract boundaries, dependencies, and artifact classes before deciding a cut. Derive the consumer contract and real invariants (protocol, error, security, persistence, compatibility) from call sites, tests, and public signatures, never from internals. Load `references/quality.md` when triaging structural shape signals in a module interior, and `references/efficiency.md` when cost signals ride along with a structural route.

This step is done when the scope, mode, consumer contract, and invariant checks are recorded.

## 2. Classify each cut by level, or essential versus residue

Each scope belongs to one owner with disjoint write sets:

- Module interior, file set, or dependency slice shrinking inside its consumer contract (including dead code, unused imports/settings, and shallow layers): handle directly here.
- An addition still taking shape before adding a helper, wrapper, config key, or dependency: `minimalism-driven`.
- Weight carried by explanatory comments (excluding legal notices, tool directives, and public docs without another home): `no-comments`.
- Collapsing modules, crates, or dependency-graph layout on an approved direction (explicit human invocation only): `architecture-simplification`.
- Residue spread across multiple artifact classes (code, docs, tests, config, workflows, generated sources) with the boundary unchanged: `guillotine`.
- Removing a consumer-facing surface, compat shim, adapter, or version gate on explicit recorded yes: `refactor-break-compat`.

For any change larger than an edit visible at a glance, work in five steps in strict order: question the requirement (verify who owns it and why it exists instead of accepting a ticket, linter note, or legacy behavior as reason; flag an unjustified requirement for human confirmation if dropping it crosses a boundary), delete unnecessary parts, flags, layers, retries, or steps before tuning anything, optimize only what survives (consolidating parallel caller copies and wrapper-on-wrapper boundaries), accelerate the edit, build, check, and review loop on surviving paths, and automate last only when precision and reviewability justify it.

For module-interior and dependency-slice cuts handled here, walk every reachable function, branch, and edge and classify each divergence as essential (fold into the general case) or residue (cut with a one-line reason). Guard both axes of reader load: layers between question and answer, and hidden or mutable state a reader must hold in mind. Challenge shallow layers first (forwarding tiers, single-use layers, adapters with no second implementation, pass-through modules, depth with no decision boundary) and collapse them into their surviving owners unless a named invariant requires them. Shrink state scope toward the narrowest lifetime: prefer return values over mutations, locals over fields, fields over module state, and module state over globals; derive values instead of synchronizing copies; enforce an invariant once at the boundary rather than in every consumer. If a reader cannot quickly answer where a value comes from and what can change it, cut layers or shrink state scope.

Require proof before cutting dead weight: a field is dead only when written and never read across all receiver forms (`self.`, `this.`, Go receiver); a flag or config key is dead only when every environment agrees it lost; a wrapper is redundant only when it does pure forwarding with no validation, error mapping, instrumentation, or boundary role; an import or build edge is dead only when zero static, dynamic, reflective, or plugin consumers remain. Keep anything with reflective serialization/DI markers or uncertain live consumers.

This step is done when every item in scope has one owner or an essential/residue classification and every boundary cut has a recorded yes or no.

## 3. Cut, migrate callers, and prove each increment

Before the first structural cut that reshapes code (merging layers, moving responsibility, reshaping an interface), pin the observable contract: run an existing test suite covering the boundary, or a before-and-after output comparison through the public entry point, and see it pass on the untouched code. Type checks and linters do not count as a pin. If no such check can exercise the behavior, stop and name the missing seam before cutting. After the final increment, rerun the same check through the real public entry point (CLI, API, library call, or UI) as the equivalence proof. A pure deletion of dead code is proven by the verifier below alone.

Run the baseline verifier first. If new baseline failures exist (outside matching pre-recorded baseline failures on untouched files), stop before cutting.

Delete residue, collapse special cases into the general case, inline single-use indirection, and migrate every in-scope caller, test reference, and doc pointer in the same change. Leave zero shims, aliases, tombstones, dual paths, or deprecated wrappers behind. Apply cuts as atomic single-concern commits (or uncommitted increments when the caller withholds commit authority).

After each increment, run the narrowest applicable verifier and then the repository's own test command, plus every named invariant check; revert the increment immediately on red. Test edits cover mechanical migration to the new internal contract only (or approved contract updates with reasons), never deleting, suppressing, or weakening assertions. For non-trivial changes, run one second pass over the surviving result after verification passes, because removing the first layer of residue often exposes further dead wrappers or state. Close with a ghost sweep across code, tests, docs, configs, env/deployment wiring, errors, and logs so zero stale references to removed symbols remain.

## autodecomplexify

For repository-wide simplification, rank the causes of complexity by descending count of distinct downstream consumers that must change for the same representative contract change, and route the work to `codebase-design`, `architecture-simplification`, `guillotine` or `breaking-driven`. Trace each dependency to observable use; a second edge to the same caller adds nothing. Report equal counts as ties and unknown reach separately. Ranking authorizes no removal: remove duplication before adding structure, and require explicit boundary decisions for any boundary cut. Set no deletion quota.

## What comes back

Return the integrated result: any requirement questioned and its disposition, cuts applied per level with commits (or `uncommitted`), migrated callers, boundary decisions, reverted increments, ghost-sweep outcome, and verifier evidence. Emit the exact `simplify result` block for callers (`0` clean, `11` empty diff, `12` empty survivor set, `13` auto-reverted regression, `14` new bloat caught and chain reverted, `15` mixed-concern commit):

```text
simplify result
code:      <0 | 11 | 12 | 13 | 14 | 15>
base:      <resolved base and how it was resolved>
cuts:      <owner skill and commit per cut, or uncommitted | none>
verifier:  <command and exit code after the last increment>
inherited: <failures whose identity matches the baseline and whose files no cut touched, left as found | none>
```

A finding whose level stays unclear is reported as a candidate rather than force-applied, and line delta is reported evidence only, never a target.

## Reach for more only when

| File | Load when |
|---|---|
| `references/quality.md` | Triaging structural shape signals inside a change or module interior |
| `references/efficiency.md` | Cost signals (recomputed work, leaks, hot-path bloat) accompany a structural simplification route |
