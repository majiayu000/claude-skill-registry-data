---
name: rebuild-rag
visibility: public
category: kb-build
description: Rebuild or repair an A2MC RAG/GraphRAG index (ChromaDB vector store + NetworkX knowledge graph) that the ReasoningModule queries before every Claude API call — for ANY onboarded model, each of which has its OWN build script (FATES `build_rag_index.py`, EcoSIM `build_ecosim_rag.py`, PFLOTRAN `build_pflotran_rag.py`) with different flags. Use when the user asks to "rebuild the RAG", "reindex", "rebuild the EcoSIM/PFLOTRAN index", "bump the wiki to a new commit", "the RAG/index stopped working / returns nothing / returns stale content", "I edited the curated YAML — refresh the graph", "add a model to the RAG", or after any edit to a wiki / CDL / curated_relationships.yaml. Codifies per-model routing, the build pipeline, how to actually COMMIT the result (chroma.sqlite3 carries skip-worktree, so `git add` stages nothing and a rebuild is silently lost), and the footguns (loader pattern-probe symlink trap, --rebuild vs --graph-only, interpreter per machine, dropped curated edges, PFT-count env var).
modes:
  requires_fates: false
  nutrient_pathway: any
  scope: [rag]
  summary: "Rebuild/refresh the RAG index; model-agnostic."
gates:                     # the checkers that judge this skill's steps; the field runs nothing
  - tool: tools/check_rag_index_committed.py   # check 8: the committed index matches its expected counts
    when: commit
    blocks: true
    args: --staged
  - tool: tools/check_graph_coverage.py   # check 19: every curated relation field reaches an edge
    when: commit
    blocks: true
  - tool: tools/check_kb_readme.py   # check 34: a knowledge-base change is recorded in that model's knowledge-base README
    when: commit
    blocks: true
    args: --staged
  - tool: tools/check_kg_html_current.py   # check 35: a graph's HTML view matches the graph
    when: commit
    blocks: true
    args: --staged
  - tool: tools/check_kg_html_current.py   # remind-kg-html.py runs it at edit time
    when: edit
    blocks: false
  - tool: tools/check_kb_preserved.py   # check 42: nothing the committed knowledge base holds is lost
    when: commit
    blocks: true
    args: --staged
  - tool: tools/check_ecosim_seed_citations.py   # the EcoSIM build checks its seed's citations first (exit 5)
    when: build
    blocks: true
  - tool: tools/check_pflotran_seed_citations.py   # the PFLOTRAN build checks its seed's citations first (exit 5)
    when: build
    blocks: true
  - tool: tools/check_ats_seed_citations.py   # the ATS build checks its seed's citations and deck instances first (exit 5)
    when: build
    blocks: true
  - tool: tools/check_dvmdostem_seed_citations.py   # the DVM-DOS-TEM build checks its seed's citations and reader lines first (exit 5)
    when: build
    blocks: true
  - tool: tools/check_ecosys_seed_citations.py   # the ecosys build checks its seed's citations and reading lines first (exit 5)
    when: build
    blocks: true
  - tool: tools/check_rag_coverage.py   # an adapter build's staged index: sources, chunk types, canaries (exit 4)
    when: build
    blocks: true
    args: --require
  - tool: tools/check_model_rag_queries.py   # the staged build's golden queries, counts and patch queries (exit 4)
    when: build
    blocks: true
    args: --require
  - tool: tools/check_kb_preserved.py   # the staged build against the committed knowledge base (exit 6)
    when: build
    blocks: true
---

# Rebuild the RAG/GraphRAG Index

The full reconstruction guide is **`docs/a2mc_reference/rag_build_roadmap.md`** — read it for the architecture, file inventory, and Recipe 1/2 detail. This skill is the operational runbook: pick the right rebuild mode, avoid the footguns, verify the result.

> **Interpreter, by machine.** Call it `$PY` below.
> - **Mac:** Python **3.10** from python.org — `/Library/Frameworks/Python.framework/Versions/3.10/bin/python3`. Homebrew 3.12 fails on PEP-668.
> - **Perlmutter:** `~/a2mc_env/bin/python` (3.11) — verified to import `chromadb` + `sentence_transformers`. A bare system `python3` fails ([[reference_perlmutter_a2mc_env_python]]).

## Step 0 — WHICH MODEL? There is one build script per model, and they are NOT interchangeable

**Do this before Step 1.** A2MC's *workflow* is generic; anything that reads a **model's own artifacts** is a parallel per-model script ([[feedback_per_model_scripts_not_generic]]). Running FATES's builder for a PFLOTRAN profile does not fail usefully — it writes into the wrong collection.

| Model | Script | Profiles registered (2026-10-15) | Collection | Flags it accepts |
|---|---|---|---|---|
| **ELM / FATES** | `scripts/build_rag_index.py` | `api-43-1` (canonical), `api-31-0` (legacy) | `fates_knowledge` | `--rebuild` `--graph-only` `--test` `--profile` `--allow-generic-cdl` |
| **EcoSIM** | `scripts/build_ecosim_rag.py` | `ecosim-cb243228` (live), `ecosim-2dea74d9` (legacy) | `ecosim_knowledge` | `--rebuild` `--reason` `--graph-only` `--profile` `--no-write-counts` `--allow-shrink` |
| **PFLOTRAN** | `scripts/build_pflotran_rag.py` | `pflotran-157a26f7` | `pflotran_knowledge` | `--rebuild` `--reason` `--profile` `--no-write-counts` |
| **ATS** | `scripts/build_ats_rag.py` | `ats-88356cde` (2026-11-05) | `ats_knowledge` | `--rebuild` `--reason` `--graph-only` `--profile` `--no-write-counts` `--allow-shrink` `--param-file` `--output-file` |
| **DVM-DOS-TEM** | `scripts/build_dvmdostem_rag.py` | `dvmdostem-a0d37bcb` (2026-11-19) | `dvmdostem_knowledge` | `--rebuild` `--reason` `--profile` `--no-write-counts` |
| **ecosys** | `scripts/build_ecosys_rag.py` | `ecosys-8e15619` (2026-11-27) | `ecosys_knowledge` | `--rebuild` `--reason` `--profile` `--no-write-counts` |

**The flag sets genuinely differ — do not copy a command across rows.** PFLOTRAN has **no `--graph-only`** and **no `--allow-shrink`**; EcoSIM has **no `--test`**. Every builder takes `--profile`; FATES and EcoSIM each have more than one registered profile. This table covers the build step. Every knowledge-base BUILD step's tool for every model, in one table: [[reference_per_model_kb_build_tools]].

**The Profiles column is the inventory, not the answer to which one applies**, and it goes stale whenever a profile is registered: `python tools/kb_profile.py --model <m> --list` is the live list. Which profile applies is a property of the commit in use, so resolve it rather than picking from a list: `python tools/kb_profile.py --model <m>` names the profile covering `$A2MC_MODEL_PATH`'s commit, and `--commit <sha>` the one covering an archived binary's commit. Without `--profile` the two adapter builders resolve it the same way, and with no checkout at all take the model's single live profile; FATES's builder uses the active env profile. **After `tools/kb_patch.py apply`, update the SAME profile** (Step 1b): a patch keeps its name (`generate-codebase-wiki` Workflow P).

Per-model behaviour worth knowing before you run:

- **PFLOTRAN refuses to write an empty graph** rather than emitting a profile that *looks* built (`build_pflotran_rag.py:25-28`). It also prefers the live mass-balance tape and falls back to the committed output registry `docs/pflotran-knowledge-base/pflotran_output_info_157a26f7.json`, saying **NEITHER** rather than silently building with zero output nodes (`20260806b`). **The deck comes from the knowledge base:** the milestone's `param_file` is the example deck in `docs/pflotran-knowledge-base/example_deck_157a26f7/`, read before any case's `$A2MC_PFLOTRAN_DECK`, so no case config is needed: `$PY scripts/build_pflotran_rag.py`. The build's loss check (Step 1b) only REPORTS a changed attribute, so read its `changed` line.
- **ATS reads one deck for both surfaces**: the milestone's `param_file` is the example deck in `docs/ats-knowledge-base/example_deck_<commit>/`, which declares the outputs too, so no case config is needed. It runs `tools/check_ats_seed_citations.py` first, which needs an ATS checkout at the profile's commit in `$A2MC_MODEL_PATH`; without one the citations are reported as not checked and the build stops.
- **DVM-DOS-TEM and ecosys build from committed files alone**: the wiki, the curated seed, and the milestone's `param_file` and `output_cdl`, which for DVM-DOS-TEM are a byte copy of its parameter files and the JSON registry of its output table, and for ecosys the field map of every input file (`docs/ecosys-knowledge-base/ecosys_input_fields_<commit>.yaml`, since ecosys reads its inputs by position and they carry no names) and the output registry of its text tapes. Each runs its seed's citation checker first, which reads the model checkout and reports NOT CHECKED without one; the build then goes on.
- **EcoSIM and ATS have a count-regression guard**: a >2 % drop in docs/nodes/edges vs `expected_counts` in `rag/milestones.json` fails the build. Bypass only with `--allow-shrink`, deliberately.
- **The adapter builders write `expected_counts` back** into `rag/milestones.json` on success, which *arms* that guard for next time — so a build normally dirties `milestones.json` too. Suppress with `--no-write-counts`.

> ### ⚠️ A BUILD WILL SILENTLY NOT COMMIT — read Step 4 BEFORE you build
> `rag/chroma_db/<profile>/chroma.sqlite3` carries `--skip-worktree` in every clone, so `git add` and even `git add -A` stage **nothing** and print no error. This is not hypothetical: it is exactly how the 2026-08-01 PFLOTRAN rebuild was lost (`20260806b` §Problem 3). **And the UUID-named segment folder beside it holds the vectors.** It must be committed with the database. A database without it still opens, counts every document and answers queries, from an index of a handful of vectors (`20260930e`).

## Step 1 — classify the task (decision tree)

**Commands below are written for FATES.** For EcoSIM, PFLOTRAN or ATS, read Step 1b instead: an adapter build is an update in place, and this table's modes do not apply to it.

| What changed | Mode | Command (FATES; see Step 0 for the other models) |
|---|---|---|
| Edited `rag/data/curated_relationships.yaml` only | graph-only | `$PY scripts/build_rag_index.py --rebuild --graph-only --test` |
| Added/changed CDL definitions (`fates_params_info.cdl`, output CDL) | full rebuild | `$PY scripts/build_rag_index.py --rebuild --test` |
| Wiki content at a **new commit** (e.g. e85d997 → e027a40) | **Recipe 1** (below) | symlink first, then full rebuild |
| A **new model** entirely (EcoSim, ReSOM, …), or a full from-nothing build | use **`build-rag-from-scratch`** | that orchestrator owns wiki-gen + parser/loader registration; this skill is only the (re)index step it calls |
| Index "just stopped working" | diagnose first (Step 5) | usually Python version or empty `chroma_db/` |

**FATES: never** rely on an incremental add for a content change: `add_documents()` dedupes by `chunk_id` and silently SKIPS existing entries. A wiki edit that preserves chunk count but changes text is ignored unless you `--rebuild`. The adapter builders do not add-only (Step 1b).

## Step 1b — an ADAPTER knowledge base is UPDATED in place, not rebuilt

An adapter profile (EcoSIM, PFLOTRAN, ATS, DVM-DOS-TEM, ecosys) is built at the model commit a case starts from, then patched in place as the model evolves. The committed knowledge base is the record of what was learned, and every build is checked against it. Three words, one meaning each:

| word | command | when |
|---|---|---|
| **update** | the model's builder with **no flags** (add `--profile <p>` if needed, and `--reason "<one line>"` for the record) | the default: every patch, seed edit, wiki edit and accepted graph gap |
| **full re-embed** | `--rebuild` | only when every chunk changes: a new embedding model, new chunking rules, a corrupted index. On a profile with patches it is refused without `--reason`, which is recorded |
| **from scratch** | `build-rag-from-scratch` | only when a person asks for it, typically because the model in use has moved far from every registered milestone |

What an update does (`tools/kb_build_guards.py`, `tools/kb_index_sync.py`):

1. builds into `tmp/kb_staging/<profile>/`, a copy of the committed index, graph and metadata;
2. updates the index in proportion (new and changed chunks embedded, vanished ones deleted, the rest untouched) and regenerates the graph whole;
3. runs every guard against the stage: coverage, the golden queries (every milestone patch must carry one tagged `patch: <commit>`), and `tools/check_kb_preserved.py`, which fails on any node, edge (source, relation, target) or chunk source the committed knowledge base holds and the stage does not;
4. appends what the build added, changed and retired to `build_history` in `rag/metadata/<profile>.json`;
5. replaces only the parts of `rag/` it produced, then writes the expected counts.

A failure leaves `rag/` byte-identical and the stage in place: exit 3 a count drop (EcoSIM, ATS), 4 a guard, 5 the seed's citations, 6 a loss. **A loss is restored, never waved through:** restore the input that carried it, or, when the model genuinely dropped it, retire it in `docs/<model>-knowledge-base/retired.yaml` with a reason, a date and the PI's approval. **A seed edit is an update, not `--graph-only`:** the seed's text is in the index's curated chunks too, and a graph-only build leaves them stale.

**When the model moves on top of the round's base:** a fix the round runs on top of its base binary is a patch: `generate-codebase-wiki` Workflow P, its tagged golden query, then an update. A new base is a new milestone (`generate-codebase-wiki` Workflow C), whose first build embeds every chunk; that is not a from-scratch build, which stays for a person's request.

## Step 2 — standard rebuild (current tree, no commit bump)

**For a registered milestone, this one line is enough and is guarded (v2.184):**

```bash
$PY scripts/build_rag_index.py --rebuild --test --profile <name>   # e.g. api-43-1
```

`--profile` resolves EVERY commit-pinned input (wiki subdirs, param file, FATES+ELM output CDLs) from `rag/milestones.json` — the registered pinned filenames, else the milestone **anchor** commit. You do NOT need `--fates-wiki-subdir` / `--param-cdl` / `--output-cdl` for a registered milestone (the checkout HEAD is usually a *later* commit than the anchor, so deriving filenames from HEAD used to silently fall through to the generic CDLs and shrink the index — the v2.183 near-miss).

Two guards now make that failure loud:
- **Input-contract guard** — if a registered milestone's resolved inputs don't match its registry entry, the build aborts (exit 2) before embedding. Override with `--allow-generic-cdl` only for a deliberate off-milestone build.
- **Count-regression guard** — a >2% drop in docs/nodes/edges vs the milestone's `expected_counts` fails the build (exit 3). Growth is fine; bump `expected_counts` when you legitimately add content.

Plain `--rebuild --test` (no `--profile`) still works for the active env profile.

Reads `docs/fates-knowledge-base/` + `docs/elm-knowledge-base/`, parses the two CDLs, overlays `rag/data/curated_relationships.yaml`, writes `rag/chroma_db/<profile>/` + `rag/graphs/<profile>.json`. Local, ~2 min, $0 (embeddings are local sentence-transformers, not an API call).

## Step 2b — Recipe 1: bumping the wiki to a new commit-pinned tree

The **#1 footgun.** The loader probes wiki dir names and **stops at the first match** (`rag/loader.py:587-595`), so a bare `--rebuild` keeps indexing the *legacy* tree even though a commit-pinned `fates-codebase-wiki-e85d997/` exists. The build looks like it succeeded but indexes the wrong content. Redirect with a symlink, archive the old artifacts for rollback, then rebuild:

```bash
cd docs/fates-knowledge-base
git mv fates-codebase-wiki fates-codebase-wiki-legacy        # if a bare dir is in the way
ln -s fates-codebase-wiki-e85d997 fates-codebase-wiki        # point the probe at the new tree
cd -
mv rag/chroma_db rag/chroma_db.legacy_$(date +%Y%m%d)        # rollback safety
mv rag/fates_knowledge_graph.json rag/fates_knowledge_graph.json.legacy_$(date +%Y%m%d)
$PY scripts/build_rag_index.py --rebuild --test
```

Pair a wiki bump with a **CDL refresh** — the CDLs are hand-managed, not auto-regenerated from source (`ncdump -h fates_params_default.nc > fates_params_info.cdl` against the FATES build matching the wiki commit). See Recipe 1 in the roadmap for the full sequence.

## Step 3 — verify (do not trust a silent success)

```bash
A2MC_RAG_ACTIVE=<profile> $PY -c "
from rag import HybridRetriever
r = HybridRetriever(auto_build=False)          # needs A2MC_RAG_ACTIVE, or explicit paths
print(r.get_stats())
print(r.get_targeted_context(param_names=['fates_cnp_pid_kp'],
      output_names=['FATES_LEAFC'], mechanisms=['PID_Controller'], pft=10)[:1500])
"
```

- **Stats sanity:** the api-31-0 (legacy) build is ~2,581 vector docs, ~1,295 graph nodes, ~2,197 edges (CLAUDE.md §RAG/GraphRAG); every profile's own numbers are its `expected_counts` in `rag/milestones.json` (the adapter builders write them on success; FATES's are bumped by hand). 168 nodes means you ran a pre-Feb-2026 build — `--rebuild` again. 0 docs means the wiki path didn't match (the Step 2b footgun).
- **Content spot-check after a bump** (these are the claims that were wrong in the stale Feb-2026 index): phenology defaults `-68 / 638 / -0.01`, transpiration units in `mm`, and the phantom `fates_cnp_nfix` parameter **absent**. Open a matched `.md` and confirm it's the new commit's content, not legacy.

> ### THE VERIFY CHECKERS ROUTE BY MODEL TOO — the same fork as Step 0
> Step 0 routes the BUILD script by model and, until 2026-09-06, this step did not route the CHECKERS. Both names below are FATES-shaped, so on an adapter model a session reads `check_rag_queries.py`, finds it does not fit, and concludes the check does not apply — while **`tools/check_model_rag_queries.py` is model-GENERIC and covers exactly that case.** Its own docstring calls it "the non-FATES analog of `tools/check_rag_queries.py` ... works for ANY registered model profile". Measured that day: a curated-seed edit was rebuilt and shipped without the REQUIRED golden-query test for precisely this reason.
>
> | model | golden-query content + count regression | metadata coverage |
> |---|---|---|
> | **ELM / FATES** | `tools/check_rag_queries.py --profile <p>` (`api-43-1` today: `python tools/kb_profile.py --model fates --name-only`) | `tools/check_rag_coverage.py --profile <p>` |
> | **EcoSIM** | `tools/check_model_rag_queries.py`, which resolves the profile itself (`ecosim-cb243228` today); `--profile <p>` for the legacy one | `tools/check_rag_coverage.py --profile <p>` |
> | **PFLOTRAN** | `tools/check_model_rag_queries.py --model pflotran` (`pflotran-157a26f7`) | `tools/check_rag_coverage.py --profile <p>` |
> | **ATS** | `tools/check_model_rag_queries.py --model ats` (`ats-88356cde`) | `tools/check_rag_coverage.py --profile <p>` |
>
> **An adapter update runs both checkers on its own stage, with `--require`, before anything in `rag/` changes** (Step 1b). Run them by hand on the committed index after a commit. `tools/check_model_rag_queries.py --coverage-only` asks only whether every milestone patch carries a tagged golden query, and pre-commit check 43 runs it on a staged registry.
>
> **Also run after any curated-seed or curated-YAML edit:** `$PY tools/validate_seed_coverage.py --seed <the file the profile was built from>`. It is **model-agnostic and works on every shape** — verified on `models/ecosim/curated_seed.yaml`, `models/pflotran/curated_seed.yaml` and `rag/data/curated_relationships_api-43-1.yaml`. It asserts C1 every category has a mechanism and C2 every calibratable parameter is named by one, because the seed builder prints `[SKIP] category X has no assigned mechanisms` and then **exits 0**, so a partial seed reads as a finished one. Read the profile's own `rag/metadata/<profile>.json` for which file to pass — adapters use `models/<model>/curated_seed.yaml`, only the FATES profiles use `rag/data/`.
>
> **And for a seed that cites source, its citation checker:** `tools/check_ecosim_seed_citations.py` (every `file:line` and routine resolves at the profile's knowledge-base commit) `tools/check_pflotran_seed_citations.py` (against the source and the input deck) or `tools/check_ats_seed_citations.py` (against the source, the example deck's addresses and the factory families the deck builds). Each is model-specific on purpose; FATES has none on this line.

- **Coverage self-test (docs/33 §3c), every profile:** `$PY tools/check_rag_coverage.py --profile <profile>` — asserts every expected `kb_source` is present above a floor and canary wiki files appear. This catches the ELM-wiki-absent bug class (a whole KB silently dropped: `kb_source 'elm' = 0`). Update `rag/canary_queries.yaml` floors after a legitimate rebuild; the *presence* invariant should hold.
- **Golden-query content test (REQUIRED after any content change; route by model per the table above):** `$PY tools/check_rag_queries.py --profile <profile>`. Coverage is metadata-only — it does NOT catch a *wrong answer* (a bad SZPF ordering formula, a mislabeled PFT identity: dev_logs `20260710r/t`). This one runs the embedding model + graph and asserts real query results: `must_contain` / `must_not_contain` per query (e.g. the correct `iscpf = (pft-1)*nlevsclass+size_class`, the wrong `(size_class-1)*numpft` absent) plus a graph PFT-identity check (PFT10/11/12 = the api-43 arctic `fates_pftname`). Assertions live in `rag/golden_queries.yaml` — **add a query there for every new content invariant you fix** so a regression fails loudly next time. It self-verifies (a negative run does fail); exit 1 = wrong content, exit 0 = pass or gracefully-skipped (no embedding model).

## Step 3b — graph-only rebuild after a curated-YAML edit

**FATES only.** An adapter seed edit is an update (Step 1b): EcoSIM's `--graph-only` regenerates the graph and leaves the curated chunks' text stale in the index.

```bash
$PY scripts/build_rag_index.py --rebuild --graph-only --test
```

Skips re-embedding (the vector index is unchanged) — seconds, not minutes. Watch the build log for `skipped edge: endpoint not found`: a curated edge whose parameter/output isn't in the CDL is **silently dropped** (`graph_builder.py:414`). Either add the endpoint to the CDL or use the YAML curated-only fallback. (To inject a *new fact* across all three memory channels before rebuilding, that's the `inject-knowledge` skill — this skill only re-indexes what's already authored.)

> **A graph-only rebuild is a CONTENT change, so Step 3's checks are not optional here.** This is the step most likely to be entered directly, and the silently-dropped edge above is exactly the failure they catch. Run both: the **golden-query test** (`check_rag_queries.py`) and `$PY tools/validate_seed_coverage.py --seed <the file the profile was built from>`. Cheap arithmetic check while you are here: **the edge count should rise by exactly the number of edges you authored.** If it rose by fewer, an endpoint did not resolve, and that is the dropped-edge case reading as success.
>
> **Check that the counts guard actually ran.** EcoSIM's builder gated both its count-regression check and its `expected_counts` write-back on `not args.graph_only` until 2026-09-06 — disarming them in the one mode a curated edit uses. Fixed there; if you add a builder for a new model, do not re-introduce that gate. A graph-only run should still print `expected_counts written to milestones.json`.

## Step 4 — COMMIT the build (the step that silently does nothing)

**A build you cannot commit is a build you did not do.** `chroma.sqlite3` is *tracked*, but ChromaDB rewrites it on every **read**, so it would show as modified forever. Every clone therefore sets `git update-index --skip-worktree` on it — which tells git to **stop looking at the file entirely**.

Consequence, verified 2026-08-07 on a live 11 MB index that genuinely differed from HEAD:

```
git add <the sqlite>   -> stages NOTHING (message mentions "sparse-checkout", which is confusing:
                          skip-worktree is the same index bit, there is no sparse checkout here)
git add -A             -> stages 0 files
```

So `rebuild → git add -A → commit → push` yields a commit containing **everything except the new index**, with no error. The graph (`rag/graphs/<profile>.json`) is plain JSON and commits normally, so you get a **half-updated RAG layer that looks complete**. That is precisely the 2026-08-01 PFLOTRAN failure: the graph landed, the 1374-chunk vector index did not, and the committed index sat at 1314 chunks with **zero curated content** until 2026-08-07.

**The sequence — un-skip FIRST, re-arm AFTER:**

```bash
F=rag/chroma_db/<profile>/chroma.sqlite3
git update-index --no-skip-worktree "$F"      # BEFORE the build, or at least before `git add`
$PY scripts/build_<model>_rag.py              # an adapter update (Step 1b); FATES: --rebuild --test
git status --porcelain "$F"                   # MUST show " M" — if empty, the flag is still set
git add "$F" rag/graphs/<profile>.json rag/metadata/<profile>.json rag/milestones.json   # metadata: the build history
git add docs/<model>-knowledge-base/README.md     # adapter models: the update's record, below
git add docs/<model>-knowledge-base/graph_html/   # the regenerated HTML view, below
git add rag/chroma_db/<profile>/<new-uuid>/      # the vectors: whatever `git status` shows under the folder; a full re-embed makes a new UUID
git rm -r --cached rag/chroma_db/<profile>/<old-uuid>/   # if the old folder was tracked
git commit
git update-index --skip-worktree "$F"         # re-arm, or read-churn dirties every later status
```

**Verify the commit actually contains it** — the whole failure mode is believing it did:

```bash
git show --stat HEAD | grep chroma.sqlite3    # must appear
git ls-tree -r -l HEAD rag/chroma_db/<profile> # the segment folder's files too; --stat abbreviates long paths
$PY -c "
import chromadb; c=chromadb.PersistentClient(path='rag/chroma_db/<profile>')
col=c.get_collection('<collection>'); print('documents:', col.count())
g=col.get(include=['embeddings','metadatas'])
print('stored vectors:', sum(e is not None for e in g['embeddings']), '(must equal documents)')
print('curated chunks:', sum(str((m or {}).get('source','')).startswith('curated') for m in g['metadatas']))"
```

A count that matches the *pre-rebuild* number means the old index is still what is committed. `$PY tools/check_rag_index_committed.py` makes that comparison for every profile from the committed blobs, never the disk, and the pre-commit hook runs it with `--staged`.

**Regenerate the graph's HTML view, in the same commit** (`docs/<model>-knowledge-base/graph_html/`; every adapter model's knowledge base has one, and onboarding requires it). It embeds the graph's nodes and edges at render time, so a rebuild without it leaves a page describing the previous graph. Run the command that folder's `README.md` records, `$PY tools/render_kg_html.py --profile <profile> --targets <…>`, and check the page's stats line names the rebuilt graph's node and edge counts. `tools/check_kg_html_current.py` compares every page's embedded nodes and edges with its graph: pre-commit 35 refuses a commit that stages a graph and a page that disagree, and an agent hook runs it after a build. A case's own tested-parameter page in its report folder is that case's to regenerate.

**Record the update in the model's knowledge-base README, in the same commit** (adapter models): a row in `docs/<model>-knowledge-base/README.md`'s update history, and its current working version of the model if the commit the profile describes moved. `tools/check_kb_readme.py` (pre-commit 34) refuses a commit that stages a model's graph, index, metadata, seed or milestone entry without its README, and checks the README names every base and patch commit the registry holds. FATES profiles are out of its scope.

**Audit any clone for the flag:** `git ls-files -v | grep '^S'` lists every skip-worktree file.

## Step 5 — when the index "just stopped working"

1. Wrong Python (per machine, see the interpreter note at the top: python.org 3.10 on the Mac, `~/a2mc_env/bin/python` on Perlmutter).
2. `rag/chroma_db/` exists and non-empty.
3. `rag/graphs/<profile>.json` exists.
4. `--test` the existing index.
5. Still broken → FATES: `--rebuild`. An adapter: an update first (Step 1b); a full re-embed, with `--reason`, only for a corrupted index.

Cross-CWD failures (Perlmutter) trace to path resolution (`rag/hybrid_retriever.py` `_resolve_path`) and the NetworkX `edges="links"` JSON-key compat fix (`20260204a`).

## Notes

- **Other knobs:** `A2MC_PFTS` sets the PFT list — always set it (the site config does) so the graph builds PFT-specific nodes for exactly your calibrated PFTs (e.g. `A2MC_PFTS=10,11,12` for api-43 Kougarok). If unset, `graph_builder.py` `_resolve_pft_list` falls back to a site-agnostic all-12-PFT default `[1..12]` **and prints a warning** — usable but not tailored to your site.
- **An update that follows a model-source change** is step 8 of `model-evolution`, which orders it after the wiki patch or refresh and before `validate-rag-chain` and the README record.
- **After a commit bump or curated edit, validate the chain** before trusting it — the `validate-rag-chain` skill (wiki↔source, YAML↔wiki, profile diff).
- **Where it lives in code:** the roadmap §8 has a grep cheat-sheet for every default path, the wiki subdir patterns, the chunk-ID/dedup logic, and the curated-YAML loader.
- Branch note: wiki *bumps* and new-model adds are forward-dev (mostly `main`/adapter-kit); on a version-pinned manuscript branch the common use is a `--graph-only` refresh after a curated-YAML injection. A pinned (e.g. api-31-0) index is the manuscript-reproducibility anchor — don't bump its wiki commit here without reason.

