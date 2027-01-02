---
name: qa-design
description: "Run a multi-agent QA review of the design of a Python package. It checks dependency direction, shared-base leakage, composition violations, dead modules, needless abstraction, consistent naming and consistent coding patterns. This is the design dimension of the qa skill. Use when the request contains the word QA or names qa-design. Do not use for any other request to review, check or look at something, such as 'what do you think of this structure' or 'is this a good design': do that work directly. For any review of a branch or of changes before a push or merge, use pr-review. For several dimensions at once, use qa."
---

# qa-design

> **Chassis required.** Take the folder this skill was loaded from and make it an absolute path. Read `../qa/SKILL.md` from that folder FIRST, and follow its project discovery, ground rules, severity rubric, finding schema, orchestration, verification, and reporting. This file defines only the design dimension.
>
> `$QA` below is the absolute path of `../qa/scripts/qa_manifest.py` from that folder.

## Phase 0 manifest: import graph (`IMPORT_GRAPH`)

```bash
python3 $QA imports
```

The output has three blocks: `EDGES` between subpackages and top-level modules of the source root (a subpackage appears by name, a top-level module as `name.py`, the package `__init__` as `(root)`; edges marked `[type-only]` exist only under `if TYPE_CHECKING:`), `CYCLES` among runtime edges, and `NEVER_IMPORTED` modules no in-package module imports.

Also run the `SURFACE_MANIFEST` from `qa-surface` for cross-family consistency: its `bases=` column groups classes into families by in-package base class.

**Layering contract (`LAYERING`).** Take it from the profile's Layering section. Otherwise extract it from the convention files and explanation docs; if none states one, use this default and label every finding it produces as judged against the default: foundation subpackages and top-level modules (names like `base`, `core`, `utils`, `common`, `constants`, `_internal`) import no feature subpackage, and type-only edges are tolerated.

## Phase 0 manifest: pattern inventory (`PATTERN_INVENTORY`)

```bash
python3 $QA patterns
```

The output has two blocks. `MIXED` lists each concern the package handles with more than one pattern. For each pattern it gives the number of modules, the number of sites (places in the code that use the pattern) and every module that uses it. `SINGLE` lists the concerns with one pattern, with the same fields. A pattern a ruff rule can enforce carries `[lint-owned: <rule>]`.

## Units and batching

Units come from `$QA units source [--path <dir>]` (subpackages under the source root, ~5 modules per reviewer), plus one global consistency unit that ignores the path filter.

## Reviewer prompt (per unit)

```text
You are a design reviewer for the {package} package (chassis rules apply; return findings in the hub JSON schema).
UNIT: {unit} | FILES: {files} | IMPORT_GRAPH: {import graph}
LAYERING: {layering contract, with its source} | PROJECT_CONTRACT: {data contract and conventions}

Findings per category:

### dependency-direction
- Any IMPORT_GRAPH edge from this unit violating LAYERING (severity medium, high if it is part of a CYCLES entry).

### base-leakage
- Logic specific to one family or feature living in a shared base or foundation module that other families inherit or import.

### composition-violation
- Code re-implementing what the subpackages LAYERING names as shared primitives already provide (pipelines, unions, routing, validation helpers).

### dead-module
- NEVER_IMPORTED modules in this unit with no public export, no entry point (console scripts, plugin entry points, `__main__`), and no test-only role.

### needless-abstraction (simplification category)
- Abstractions with a single implementation and no plausible second one; flag with the simpler alternative.
- Speculative extension points: registries or dispatch tables with one entry (severity medium when presented as pluggable, per the chassis misleading-structure list).
- Parameters threaded through layers that every caller sets identically.

{extra categories for this dimension from the profile, if any}

Rules: cite file:line; at most 6 findings per unit, highest value first.
```

## Cross-family consistency prompts (global, one agent each)

Families are the groups the profile's Families section names; otherwise, classes sharing an in-package base in `SURFACE_MANIFEST`. When the package has fewer than two families of two or more classes, skip prompts 1 to 4 and say so in the report. Prompt 5 always runs. Prompt 6 runs unless `MIXED` is `none`, the profile's Patterns section is `(none)` or missing, and the convention files name no pattern; when it is skipped, say so in the report. Prompts 1 to 5 receive the family list, `SURFACE_MANIFEST`, and `IMPORT_GRAPH`; prompt 5 also receives `NAMING_CONVENTIONS`. Prompt 6 receives `PATTERN_INVENTORY`, `PATTERN_RULES` and `PROJECT_CONTRACT`, which carries what the convention files state (step 2 of Which pattern is kept). Categories: `naming-consistency`, `state-attr-convention`, `error-style`, `metadata-consistency`, `verb-consistency`, `pattern-consistency`.

1. Parameter naming: the same concept must use the same name across families; list divergences with all class names.
2. Learned or cached state: follow the convention the project states (for example, scikit-learn's trailing underscore for attributes set in `fit`); flag exceptions. Skip when no convention is stated or evident from a majority.
3. Error style: the same failure mode (missing input, invalid configuration, use before initialization or fitting) must raise the same exception type with the same message shape across families.
4. Class metadata: tags, registries, class attributes, or decorators declaring capabilities are applied consistently for equivalent capabilities.
5. Verbs, prefixes and parameters across the package. Use the functions in `SYMBOLS` and `UNEXPORTED_PUBLIC`, and read a body where the name alone cannot settle it. Flag:
   - a verb or prefix used with two meanings in different modules. Examples: a `get_` that raises in one module and returns `None` in another; a `check_` that raises in one module and returns a boolean in another;
   - the same concept passed under two parameter names across functions.

   Write one finding per verb or concept, listing every divergent site. The suggestion names the one form to keep, per `NAMING_CONVENTIONS`. Per-name issues inside one module belong to `qa-source` (`naming`), not here.
6. Coding patterns across the package, judged by `PATTERN_RULES`. For each concern under `MIXED` in `PATTERN_INVENTORY`, read every site of the patterns to move. Also read two or three sites of the kept pattern, chosen by the order in `PATTERN_RULES`. When no pattern is kept, read the sites of every pattern. Decide whether the patterns overlap. Then compare each concern under `SINGLE` with the pattern the profile or the convention files name, and read its modules when they differ. Then check each concern the profile's Patterns section adds, by reading the modules it names. When it names no modules, search the source root for each pattern it lists for that concern.

## Aggregation

Dedup by `id`. A style issue the linter could own becomes at most ONE finding proposing the lint rule (chassis exclusion rule).
