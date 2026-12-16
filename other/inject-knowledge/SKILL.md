---
name: inject-knowledge
visibility: public
category: calibration
description: Inject a human-originated domain fact (a discovery, a parameter insight, a mechanism/relationship) into A2MC's curated knowledge so the calibration agent surfaces it — placing it correctly across the up-to-three channels (site discoveries.json, generic parameters.json, curated_relationships.yaml), validating, and rebuilding the graph. Use when the user says "add this finding/parameter knowledge to A2MC's AI", "inject the X discovery into the KB", "make the agent aware of X", "author a curated relationship for X", or wants a manuscript/literature insight to reach the reasoning pipeline. This is the HUMAN-originated counterpart to curate-knowledge (which promotes run-originated proposals); both are Tier-3 curated writes and you (the human-in-the-loop) own the truth call. Distilled from graphrag_curated_yaml_roadmap.md + dev log 20260519d (the clumping_index injection).
modes:
  requires_fates: false
  nutrient_pathway: any
  scope: [rag]
  summary: "Inject curated domain knowledge via the YAML overlay; model-agnostic."
gates:                     # the checkers that judge this skill's steps; the field runs nothing
  - tool: tools/check_ecosim_seed_citations.py   # check 40: the staged EcoSIM seed's citations resolve
    when: commit
    blocks: true
    args: --staged --skip-warnings
  - tool: tools/check_pflotran_seed_citations.py   # check 41: the staged PFLOTRAN seed's citations resolve
    when: commit
    blocks: true
    args: --staged --require-citations
---

# Inject Domain Knowledge into the Curated KB

This is **step 3** of the knowledge-base pipeline and a Tier-3 **curated write** — the same
class the v2.90 write gate protects (`20260612d`). It is **judgment-scaffolding, not
automation**: the skill does not decide whether a fact is true or belongs in the KB. **You
do.** It makes sure that *once you've decided*, the fact lands in the right channels, clears
the validation gates, and reaches every trigger path — the mechanics that fail silently.

> **Why the discipline matters.** The curated KB shapes the AI's diagnoses. The May 2026
> contamination (`20260519a`) was 70 unvetted entries — including `do_not_repeat` rules that
> forbade the AI's own best fixes. A wrong injection here is worse than no injection. Hold a
> human-originated fact to the **same bar** `curate-knowledge` holds a run-originated one.

## Step 0 — the truth call (human, before any file edit)

> **Paths are relative to the repo root.** The KB files you edit (`use_cases/{Model}_{Case}/memory/gained_knowledge/`,
> `memory/gained_knowledge/parameters.json`, `rag/data/curated_relationships.yaml`) assume your cwd is the
> A2MC repo root. If unsure, anchor first — `A2MC_ROOT="${A2MC_ROOT:-$(git rev-parse --show-toplevel)}";
> cd "$A2MC_ROOT"` — so you don't edit a stray copy under the wrong cwd. Never write `$A2MC_ROOT/…` while
> `A2MC_ROOT` is empty (that expands to the filesystem root).

Before injecting, satisfy yourself — and state the basis in the entry's `references`:

- **Is it actually true / supported?** A site finding needs the run, figure and calibration log it came
  from; a mechanism claim needs RAG / `docs/fates-knowledge-base/` or primary literature.
  Do **not** inject a plausible-sounding guess — that is the exact contamination failure mode.
- **Is it already in the KB?** Grep `discoveries.json` / `parameters.json` / the YAML. Don't
  duplicate or let a weaker entry shadow a better-established one.
- **Scrutinize any `do_not_repeat`.** Highest-risk field — inject "never do X" only if X is a
  demonstrated dead end, not one failed attempt.
- **Set `verified` honestly — and cite what verified it (docs/33 §3b gate).** Default
  **`verified: false`**. Flip to `true` **only** with a `verified_by` link — the Phase-5 test /
  experiment id / topic-stem that confirmed it. A Phase-3 diagnosis or Phase-4 hypothesis is a
  *hypothesis* (`verified: false`) no matter how well-supported by enrichment stats + source reading;
  only a run earns `verified: true`. `MemoryManager.add_discovery(verified=True, ...)` **raises**
  without a `verified_by`, and `review_pending_knowledge.py promote` marks entries UNVERIFIED unless
  `--verified-by <id>` is passed (`feedback_no_kb_injection_before_verified_test`). Pick a `confidence`
  you can defend.

If you can't clear Step 0, stop — the right outcome may be "don't inject yet."

## Step 1 — pick the channels (not every fact needs all three)

A single fact reaches the agent through up-to-three independent trigger paths. Inject into
each channel the fact actually belongs in; **missing an applicable channel means that
trigger path never surfaces it** (the `20260519d` clumping_index fact needed all three).

| Channel | File | Inject when the fact is… | Trigger path it feeds |
|---|---|---|---|
| **Site discovery** | `use_cases/{Model}_{Case}/memory/gained_knowledge/discoveries.json` | a site-specific finding / mechanism observed in runs | `MemoryManager.get_relevant_context()` matches its `affects` against `failing_targets` (Phase 3/4/6) |
| **Generic parameter** | `memory/gained_knowledge/parameters.json` (under the `"parameters"` key) | knowledge about a specific parameter — bounds, interpretation, asymmetry, what it's a calibration lever for | `ReasoningModule.query()` when that parameter is in the call's `parameters` arg |
| **Curated relationship** | `rag/data/curated_relationships.yaml` | a mechanism or parameter→output relationship the RAG/graph should surface semantically | ChromaDB semantic search + graph traversal (after a rebuild) |

## Step 2 — channel A: site discovery JSON

Add one entry keyed by a descriptive `snake_case` name (schema matches existing entries):

```json
"clumping_index_overstory_radiation_anomaly": {
  "source": "curated",
  "confidence": 0.85,
  "verified": false,
  "verified_by": "",
  "date_added": "2026-06-17T00:00:00",
  "description": "...",
  "mechanism": "...",
  "affects": ["FATES_GPP_PF", "FATES_LEAFC_PF", "FATES_MORTALITY_CSTARV_CFLUX_PF"],
  "affects_pfts": [9],
  "implications": ["..."],
  "parameters_involved": ["fates_rad_leaf_clumping_index"],
  "do_not_repeat": [],
  "references": ["use_cases/{Model}_{Case}/memory/logs/<the log>", "<source.F90 or paper>"]
}
```

`affects` must be **real output variable names** (the matching key) — check the output CDL.

## Step 3 — channel B: generic parameter JSON

Add under `["parameters"]["<fates_name>"]`:

```json
"fates_rad_leaf_clumping_index": {
  "type": "...", "fates_name": "fates_rad_leaf_clumping_index",
  "official_dimension": "fates_pft",
  "physically_meaningful_range": [..],
  "biological_interpretation": "...",
  "mechanism": "Canopy_Radiation_Extinction",
  "calibration_lever_for": ["FATES_GPP_PF", ...],
  "asymmetry_warning": "understory PFT's own clumping is inert; only canopy-PFT clumping matters",
  "added": "2026-06-17", "added_from": "use_cases/{Model}_{Case}/memory/logs/<log>"
}
```

The `asymmetry_warning`-style caveat is the highest-value field — it's what stops the agent
tuning a parameter that can't move the target.

## Step 4 — channel C: curated YAML (up to three subsections)

A relationship fact often needs entries under **all three** YAML sections so both retrieval
modes find it:

- **`categories:`** — add the parameter under its category (create the category if new).
- **`mechanisms:`** — `description`, `code_reference` (`Module.F90::routine (FATES api-31)`),
  `doc_reference`, `parameters: [...]`, `affects: [...]`, multiline `notes: |` (formula,
  caveats, the site finding with a calibration-log cross-ref).
- **`parameters:`** — `category`, `controls: [...]`, `affects: [...]`, `related_to: [...]`,
  multiline `calibration_notes: |`.

**Two YAML footguns:** (1) `related_to` is **not** auto-bidirectional — add the reverse
entry too, or graph traversal misses it. (2) Every parameter/output you reference must exist
in the param file / output CDL, or the graph builder **silently drops that edge**
(`graph_builder.py:414`, watch for `skipped edge: endpoint not found`).

## Step 5 — validate every file you touched (before commit, before rebuild)

```bash
PY=/Library/Frameworks/Python.framework/Versions/3.10/bin/python3
$PY -c "import json; json.load(open('use_cases/ELM-FATES_Kougarok/memory/gained_knowledge/discoveries.json'))"
$PY -c "import json; json.load(open('memory/gained_knowledge/parameters.json'))"
$PY -c "import yaml; yaml.safe_load(open('rag/data/curated_relationships.yaml'))"
# Memory smoke test — the new discovery surfaces for its targets:
$PY -c "from memory import MemoryManager; m=MemoryManager('use_cases/ELM-FATES_Kougarok/memory/gained_knowledge'); print(m.get_relevant_context(failing_targets=['FATES_GPP_PF']))"
```

## Step 6 — bring the graph and the index along + validate the chain

YAML edits don't reach the agent until the graph is rebuilt. This is a graph-only rebuild
(vector index unchanged) — see the **`rebuild-rag`** skill:

```bash
$PY scripts/build_rag_index.py --rebuild --graph-only --test
# then confirm the new node is retrievable:
$PY -c "from rag import HybridRetriever; r=HybridRetriever(auto_build=False); print(r.get_targeted_context(param_names=['fates_rad_leaf_clumping_index'])[:1200])"
```

> **THE COMMAND ABOVE IS FATES'S — route by model (`rebuild-rag` Step 0).** Every knowledge-base BUILD step's tool for every model, in one table: [[reference_per_model_kb_build_tools]]. **An adapter seed edit is an update** (`rebuild-rag` Step 1b): the model's builder with no flags, `$PY scripts/build_ecosim_rag.py` or `$PY scripts/build_pflotran_rag.py` (its deck is the knowledge base's example deck). Not `--graph-only`: the seed's text is in the index's curated chunks too. The update fails on anything the committed knowledge base held and lost, and its `build_history` entry in `rag/metadata/<profile>.json` lists the edges it added. The retrieval spot-check is FATES-shaped too: `HybridRetriever`
> is the FATES plumbing, and an adapter profile is verified with
> `$PY tools/check_model_rag_queries.py --profile <profile>` (or `--model <model>`, which resolves it), which serves every adapter model
> and carries both a count-regression check and the golden-query assertions. An injected entry that cites source is then checked by the model's citation checker, `tools/check_ecosim_seed_citations.py` or `tools/check_pflotran_seed_citations.py`.
>
> **And the file you edited is not in the same place for every model.** Adapters keep the curated
> overlay at `models/<model>/curated_seed.yaml`; only the FATES profiles use
> `rag/data/curated_relationships_<profile>.yaml`. Read the active profile's
> `rag/metadata/<profile>.json`, which names the file its graph was built from, rather than guessing
> — measured 2026-09-06: an adapter model's curated seed was declared missing on the strength of an
> `ls rag/data/`, when it existed and was what had built that graph.
>
> **Verify the edit landed, by arithmetic.** The edge count should rise by exactly the number of
> edges you authored. A smaller rise means an endpoint did not resolve and the edge was silently
> dropped (`graph_builder.py:414`) — the build logs `skipped edge: endpoint not found` and then
> succeeds.
>
> **Wiring an accepted graph gap** from `models/<model>/graph_gap_candidates.yaml`: after the update,
> `$PY tools/graph_gaps.py verify models/<model>/graph_gap_candidates.yaml --graph rag/graphs/<profile>.json --mark`
> confirms the graph holds each entry's exact edge and stamps it `in_graph`; commit the file with the build.

If you added or renamed YAML relationships, run **`validate-rag-chain`** Step 2
(`yaml_wiki_validator`) — it catches phantom params (in YAML, not in the param file) and
unresolved `code_reference`s — **and its Step 4b**,
`$PY tools/validate_seed_coverage.py --seed <the file you edited>`, which asserts every category
still has a mechanism and every calibratable parameter is still reachable. An injection that adds a
mechanism without attaching it to a category leaves an orphan, which that gate reports and no other
check does.

## Step 7 — record it

Note what you injected, into which channels, and the evidence basis — a dev log if
substantial (the `log` skill), a one-line note otherwise. The curated JSONs are hand-vetted
manuscript knowledge (CLAUDE.md Rule 3); the audit trail matters as much as for
`curate-knowledge`.

## Notes

- **Pairs with `curate-knowledge`:** that skill promotes *run-originated* proposals the
  autonomous agent staged; this skill injects *human-originated* facts. Same curated stores,
  same judgment bar, opposite origin.
- **Branch fit:** unlike the other KB-build skills, this one **is** routinely useful on
  a version-pinned manuscript branch (e.g. a Kougarok-facing clumping-index injection). The
  api-31-0 RAG is the manuscript-reproducibility anchor, so keep injections additive and
  evidence-backed.
- Authoring/validation recipes (G1–G4): `docs/a2mc_reference/graphrag_curated_yaml_roadmap.md`.

## Related skills

- **`round-housekeeping`** — the POST-ROUND curation step (after the Phase-6 human gate, before the
  next Phase 0) that SEQUENCES this skill as one of its steps. It does not restate the procedure:
  this skill remains its single definition. `round-housekeeping` additionally ASSERTS the outcome —
  that the knowledge base is non-empty where the round produced findings — which nothing did before,
  and which is why one case reached thirty experiment cycles with an empty store.

