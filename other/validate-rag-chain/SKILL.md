---
name: validate-rag-chain
visibility: public
category: kb-build
description: Validate the source→wiki→curated-YAML→RAG chain before shipping, using the three A2MC validators in dependency order. Use when the user asks to "validate the wiki/RAG", "check the wiki against source", "did the rebuild regress", "check for hallucinations before merging the wiki", "validate the curated YAML", or after generating a wiki / editing curated_relationships.yaml / rebuilding the RAG at a new commit. Runs codebase_wiki_validator (wiki↔source) → yaml_wiki_validator (YAML↔wiki+param+output) → rag_diff (profile vs reference), applies the Green/Yellow/Red banding and the fabrication-vs-false-positive triage. Distilled from docs/a2mc_reference/rag_validation_workflow.md.
modes:
  requires_fates: false
  nutrient_pathway: any
  scope: [rag]
  summary: "Validate the RAG chain (3 validators); model-agnostic."
---

# Validate the RAG Chain (3 validators, in order)

Full playbook, dimension tables, and the worked api-31-0→api-43-1 example are in
**`docs/a2mc_reference/rag_validation_workflow.md`**. This skill is the run-order +
triage runbook.

> **Why.** The chain `source → wiki → curated YAML → RAG → AI calibration` has four hops; a
> hallucination at any hop propagates downstream silently. The three validators close every
> edge. Run them **in dependency order and fix any Red before the next tier** — a Step-2
> "BOTH found" verdict is meaningless if the Step-1 wiki claim it rests on was fabricated.

## When to run

1. **Before canonizing a new/regenerated wiki** (the `generate-codebase-wiki` subagents can
   hallucinate — validate before it becomes the source of truth).
2. **After a curated-YAML edit** (hand edits drift from the wiki + param file).
3. **After a RAG rebuild at a new commit** (diff vs the prior milestone catches regressions).

A one-line YAML tweak doesn't need the full sweep — re-run only the affected layer.

## Step 1 — wiki vs source, ROUTED BY MODEL

"Does the wiki cite real files, real line numbers, real routines, real parameter names?"

| model | validator |
|---|---|
| **ELM / FATES** | `tools/codebase_wiki_validator.py` (below) |
| **EcoSIM, PFLOTRAN** | `tools/validate_wiki_vs_source.py --model <m> --wiki <dir> --source "$A2MC_MODEL_PATH" --output <report>`, which takes the citation grammar (source extensions, routine declarations, module files) from `models/<m>/spec.py`; then the model's own series, `tools/validate_ecosim_wiki.py` or `tools/validate_pflotran_wiki.py`, with the same `--wiki` and `--source`: every page pins the wiki's commit, and the names a user types are in the source (EcoSIM: the namelist members of a `member` table and every `_col`, `_pft`, `_vr` name; PFLOTRAN: every backticked upper-case deck card). `--source` is a checkout AT the wiki's commit; for a wiki patched to a later commit, a checkout at the patched commit and `--commit <base>,<patched>` |
| **ATS** | `tools/validate_wiki_vs_source.py --model ats`, then `tools/validate_ats_wiki.py --wiki <dir> --source <src>`: ATS documents its own source only, so this classifies the Amanzi symbols the generic check cannot find, and verifies the deck factory keys the wiki prints |

The wiki directory is the profile's `model_wiki_subdir` (adapters) or `fates_wiki_subdir` / `elm_wiki_subdir` (FATES) in `rag/milestones.json`, and the source must be at the commit the knowledge base describes (`kb` in `python tools/kb_profile.py --model <m> --list`). Every validation step below routes by model the same way. Every knowledge-base BUILD step's tool for every model, in one table: [[reference_per_model_kb_build_tools]].

```bash
python tools/codebase_wiki_validator.py \
    --wiki   docs/fates-knowledge-base/fates-codebase-wiki-<HASH> \
    --source <path-to-source-checkout-at-that-commit> \
    --param-file docs/fates-knowledge-base/fates_params_info_<HASH>.json \
    --output docs/a2mc_reference/wiki_source_validation_fates_<HASH>.md
```

FATES's validator reports five dimensions: (1) file-citation existence, (2) line-bound validity, (3) routine
declaration presence, (4) parameter-name validity, (5) module-file presence.

**Triage Dim 4 carefully** — it has a known false-positive rate because the wiki uses the
param prefix (`fates_*`) for derived-type names, namelist flags, and filenames. Read the
report's "wiki-only parameter names" table before calling them fabrications. **Dim 5 is the
strongest signal** — a `PRTMyHypothesisMod.F90`-style placeholder module is unambiguously
fake. Get to Yellow/Green here before Step 2.

## Step 2 — YAML vs wiki + param + output  (`yaml_wiki_validator.py`)

"Are the curated relationships consistent with the wiki + param file + output CDL at this
commit?" **Skip if Step 1 is Red.**

The command below is FATES's. For an adapter model add `--model <m>` and pass the files its milestone names: `curated_yaml_path`, and `param_file` and `output_cdl` under `knowledge_base_dir` (EcoSIM: Green on all five dimensions, 2026-10-15). PFLOTRAN's milestone carries neither a parameter file (its parameters live in the input deck) nor an output CDL, so this validator does not apply to it; Step 2b's citation checker is its seed gate. For ATS it judges parameters and outputs only: its mechanism and code-reference dimensions expect FATES's `File::routine`, and the ATS seed's `[src: path:N]` citations are judged by Step 2b's checker instead. `tools/validate_curated_yaml.py --model <m> --version <profile> --param-file <surface>` then checks the same seed against the model's real parameter and output surfaces through its spec, rather than against the wiki (EcoSIM: once per parameter surface).

```bash
python tools/yaml_wiki_validator.py \
    --yaml rag/data/curated_relationships.yaml \
    --wiki docs/fates-knowledge-base/fates-codebase-wiki-<HASH> \
    --param-file docs/fates-knowledge-base/fates_params_info_<HASH>.json \
    --output-cdl docs/fates-knowledge-base/elm_fates_output_info_<HASH>.cdl \
    --output docs/a2mc_reference/yaml_wiki_validation_<HASH>.md
```

Five dimensions: (A) every YAML parameter has a wiki page, (B) every YAML mechanism has a
matching wiki section, (C) every `affects:` output is in the CDL, (D) every `code_reference`
(`File::routine`) resolves at source, (E) `calibration_notes` citation freshness sample.
Dim A "wiki-absent parameters" and Dim D failures are usually **renames at the new commit**
(`fates_cnp_km_nh4` → `fates_cnp_eca_km_nh4`) — cross-reference the param file / upstream
commit log and fix the YAML (the `inject-knowledge` skill's edit conventions apply).

### Step 2b — model-specific knowledge-base checks

These read one model's own artifacts, so each exists for one model only ([[feedback_per_model_scripts_not_generic]]):

| model | check | asserts |
|---|---|---|
| EcoSIM | `tools/check_ecosim_seed_citations.py` | every `file:line` and routine the curated seed cites resolves at the profile's knowledge-base commit |
| PFLOTRAN | `tools/check_pflotran_seed_citations.py` | every citation in the PFLOTRAN seed points at something that exists, in the source or the input deck |
| ATS | `tools/check_ats_seed_citations.py` | every `[src: path:N]` citation resolves at the profile's commit and a quoted key sits within three lines of it (S1, S2); every deck address the seed lists is an instance of the parameter listing it, every calibratable address of the example deck is listed, and each default matches the deck (S3, S4); every `doc_reference` is a wiki page (S5); no citation points into a factory family the deck does not build (S6) |
| DVM-DOS-TEM | `tools/check_dvmdostem_seed_citations.py` | every citation in the curated seed resolves, and each parameter's reader line is the line that reads its label |
| ecosys | `tools/check_ecosys_seed_citations.py` | every `f77src/...:NNN` citation resolves (S1); each parameter's `code_location` cites the line the field map says reads it (S2); every parameter is a field of the plant-type, soil, site or topography file and every output a registry column (S3); a parameter declared inert is named by nothing (S4) |
| PFLOTRAN, ATS | `tools/check_pflotran_tested_params_in_kb.py` / `tools/check_ats_tested_params_in_kb.py --param-list <a case's parameter list>` | every parameter a case calibrates is set by the knowledge base's example deck, is a graph node with a mechanism and a route to an output, and has a cited seed entry and a wiki page; the seed's citations resolve at the profile's commit |
| DVM-DOS-TEM, ecosys | `tools/check_dvmdostem_tested_params_in_kb.py` / `tools/check_ecosys_tested_params_in_kb.py --param-list <a case's parameter list>` | every parameter a case calibrates is placed in an input file by the knowledge base (DVM-DOS-TEM's parameter-file copy, ecosys's field map), is a graph node with a mechanism and a route to an output, and has a cited seed entry and a wiki page; the seed's citations resolve at the profile's commit |
| EcoSIM | `tools/check_ecosim_tested_params_in_kb.py --param-list <a case's parameter list>` | every parameter a case calibrates is read on the live path at that commit, reaches a mechanism and an output in the graph, has a source-cited seed entry and wiki row, and the generated reference pages are current (checks S1–W2) |
| FATES | none on this line | |

The generated pages the last check compares against come from `tools/ecosim_param_source_map.py`; regenerate them with the command in their `**Generated by:**` line after any source change.

## Step 3 (optional) — RAG profile diff  (`rag_diff.py`)

"How does this milestone's RAG compare to a known-good reference?" Skip on a first build
(no reference profile yet).

```bash
python tools/rag_diff.py \
    --profile-a-graph <reference-graph>.json --profile-a-wiki <ref-wiki> \
    --profile-a-param <ref-param> --profile-a-name <ref-name> \
    --profile-b-graph rag/fates_knowledge_graph.json --profile-b-wiki <new-wiki> \
    --profile-b-param <new-param> --profile-b-name <new-name> \
    --output docs/a2mc_reference/rag_diff_<ref>_vs_<new>.md
```

Four dimensions: nodes, edges, params, mechanisms. **Expected diff for a clean version bump
is "small reorder + a handful of renames."** Unexpectedly large removed-nodes/edges =
something dropped; large added = something duplicated or mis-categorized → root-cause back
in Step 1/2.

## Step 4 (post-rebuild) — index self-test, ROUTED BY MODEL

The three validators above check the *source→wiki→YAML→graph* chain; they do **not** catch a whole
knowledge base silently missing from the **vector index** (the 2026-07-05/06 ELM-wiki-absent bug — the
retriever answered FATES-only with no error). After a build, run the one for your model:

| model | run this |
|---|---|
| **ELM / FATES** | `python tools/check_rag_coverage.py --profile <profile>`  (docs/33 §3c) — plus `tools/check_rag_queries.py` for content |
| **EcoSIM** | `python tools/check_model_rag_queries.py` (`ecosim-cb243228` today; `ecosim-2dea74d9` is legacy) — plus `tools/check_rag_coverage.py --profile <profile>` |
| **PFLOTRAN** | `python tools/check_model_rag_queries.py --model pflotran` (`pflotran-157a26f7`) — plus `tools/check_rag_coverage.py --profile <profile>` |
| **ATS** | `python tools/check_model_rag_queries.py --model ats` (`ats-88356cde`) — plus `tools/check_rag_coverage.py --profile <profile>` |

Neither needs a written profile name: each resolves the profile for the checkout's commit through `tools/kb_profile.py`, and with no checkout the model's single live profile. Pass `--profile <p>` only to check a specific registered one, such as a legacy profile. After the commit, `python tools/check_rag_index_committed.py` asserts every profile's COMMITTED index matches its committed `expected_counts` (the pre-commit hook runs it with `--staged`).

**`check_model_rag_queries.py` serves every adapter model**: it reads the per-profile `collection` from `rag/golden_queries.yaml` and queries that
vector store directly, so it needs none of the FATES retriever plumbing and works for any registered
profile. It carries **both** guards in one run — a count-regression check against
`rag/milestones.json` and the golden-query content assertions, plus graph node floors.

`check_rag_coverage.py` covers every profile: it reads the collection from the profile's milestone, and `rag/canary_queries.yaml` carries a block for each live adapter profile. An adapter update runs both checkers on its staged copy before anything in `rag/` changes (`rebuild-rag` Step 1b), so running them here checks what was committed.

### Step 4b — the curated-seed coverage gate (`validate_seed_coverage.py`)

**Run this after any curated-seed or curated-YAML edit**, for every model:

```bash
python tools/validate_seed_coverage.py --seed <the file the profile was built from>
```

C1 asserts every category with parameters has at least one mechanism; C2 asserts every calibratable
parameter is named by at least one. It exists because the seed builder prints
`[SKIP] category X has no assigned mechanisms` and then **exits 0**, so a partial seed reads as a
finished one — and an unreachable parameter is invisible to Phase 3, which can only recommend what a
mechanism reaches.

**Model-agnostic, verified on all three shapes** rather than assumed: `models/ecosim/curated_seed.yaml`
(PASS 10/10, 44/44), `models/pflotran/curated_seed.yaml` (FAIL, 4 unreachable) and
`rag/data/curated_relationships_api-43-1.yaml` (FAIL, unreachable parameters plus an orphan
mechanism), and since 2026-11-06 `models/ats/curated_seed.yaml` (PASS, 30 of 30 reachable, 2 inert). Read `rag/metadata/<profile>.json` for which file to pass — adapters keep it at
`models/<model>/curated_seed.yaml`, only the FATES profiles use `rag/data/`.

## Verdict scheme & triage

Banding (all three validators): **Green** ≥90% every dimension · **Yellow** any dim 70–90% ·
**Red** any dim <70%. Don't chase every line item — categorize first:

| Category | Action |
|---|---|
| Real fabrication (placeholder module, dead routine) | fix now — wiki rewrite or YAML refinement |
| Validator false positive (regex hit on derived-type / namelist / filename) | note in report's false-positive section; queue validator improvement |
| By-design scope mismatch (FATES wiki cites ELM-side file) | repath the citation or move the section to the other model's wiki |
| Renamed at this commit | cross-ref upstream commit log; update wiki/YAML to the new name |

A real first-pass outcome (api-31-0→api-43-1): Step 1 Red→Yellow after triaging Dim-4 false
positives; Step 2 Red→Yellow after fixing renamed phantoms; Step 3 within expected drift.
Whole pass ~half a working day for a coupled pair; re-runs after fixes are seconds.

## Notes

- Reports are Markdown tables, stack-readable when run in order; name them
  `tools/<name>_validator.py` → `docs/a2mc_reference/<check>_<HASH>.md`.
- This is **step 4** of the adapter-kit pipeline: `generate-codebase-wiki` →
  `rebuild-rag` → `inject-knowledge`/curated YAML → **validate**. Recipes V1 (patch wiki
  fabrications), V2 (curated-YAML drift after a bump), V3 (suspected regression) in the
  roadmap.
- **After a model-source change lands**, `model-evolution` step 8 calls this skill between the knowledge-base update and the record in `docs/<model>-knowledge-base/README.md`.
- Not yet covered (deferred): param-file↔source consistency (EcoSIM has it, Step 2b), end-to-end retrieval smoke
  tests beyond the golden queries. If you build either, follow the `tools/<name>_validator.py` convention and add a
  section to the roadmap.
- Branch note: this is forward-dev tooling (milestone bumps live on `main`/adapter-kit);
  on a version-pinned manuscript branch its main use is a sanity pass after a curated-YAML
  injection + `--graph-only` rebuild.

