---
name: jupyter-architect
version: 1.1.2
description: "Jupyter ML notebook standards: thin numbered notebook driven by a src/<pkg> package (constants, StrEnum variants, frozen dataclasses, model factories), joblib disk caches for fits and searches, run-all from an empty kernel, headless nbconvert, ranked results tables; scikit-learn 1.9, JupyterLab 4.6. Use when creating, refactoring, speeding up or reviewing a Jupyter notebook for ML coursework or experiments."
---

# Jupyter Architect

Conventions for machine-learning notebooks that stay readable, reproducible and fast to rerun. The notebook tells the story in order; a small Python package holds the logic; disk caches make a fresh kernel cheap. Targets **Python 3.14, scikit-learn 1.9, JupyterLab 4.6**.
Package code follows [python-architect](../../languages/python-architect/SKILL.md); repo pins and tasks follow [repo-tooling-architect](../repo-tooling-architect/SKILL.md). Skeletons in [RECIPES.md](RECIPES.md). Pinned versions in [STACK.md](STACK.md).

## 1. When to use

- **Use** for a notebook that is a deliverable or a long-lived experiment log: coursework (TP) exercises, model comparisons, ablations.
- **Skip** for a scratch notebook you will delete this week; the package and caches cost more than they save.
- **Not for** production training pipelines or services: those are plain packages with a CLI, see [python-architect](../../languages/python-architect/SKILL.md).

## 2. Repo layout

- **One notebook at the repo root**, named after the analysis or deliverable (`analysis.ipynb` or `experiment.ipynb`). Several notebooks only when the assignment asks for several deliverables.
- **Logic in `src/<pkg>/`**, named after the domain (`housing`, `fraud`, `fashion`, `titanic`), `src/` layout, installed editable by `uv sync`.
- **`data/` and `results/` are gitignored.** `data/` holds downloads; `results/` holds caches, tuned models and logs. Nothing in either is hand-edited.
- **Tests in `tests/`** cover the package, not the notebook (§10).

Tree and `pyproject.toml` in [RECIPES §1](RECIPES.md#1-repo-tree-and-pyproject).

## 3. What goes in the package

The notebook calls; the package implements. A code cell that needs a helper function, a loop over models, or more than ~15 lines is a sign the logic belongs in the package.

- **Constants** in `config.py`, `UPPER_SNAKE_CASE`: `TARGET`, `RANDOM_STATE`, `TEST_SIZE`, paths (`DATA_DIR`, `RESULTS_DIR`), domain values (`CAP = 500_001`).
- **`StrEnum` for every experiment axis** (`FeatureSet.BASE`, `FeatureSet.RATIOS`, `Hyperparams.TUNED`). The value is the label shown in tables, so labels cannot drift between sections.
- **Frozen dataclasses** for specs and results: `SearchSpec(name, estimator, params, n_iter)`, `RunResult(model, features, hyperparams, rmse, mae, r2, fit_s)`. Immutable records make tables trivially correct.
- **Factories return fresh, unfitted objects**: `make_preprocess(features=...)`, `make_model(estimator, preprocessor)`, `search_specs()`. No module-level fitted state, no globals read inside functions; every input is an argument.
- **Evaluation and tables**: `evaluate(...) -> list[RunResult]`, `summary_table(results, baseline=...)`. Plot helpers return the `Figure` and take an `ax` when useful.
- **What stays in the notebook**: the calls with the parameters a reader should see (`make_preprocess(features=FeatureSet.LOG)`), plots, markdown, interpretation. In coursework, the steps the grader expects stay visible as calls, not hidden behind one `run_everything()`.

Skeletons in [RECIPES §2](RECIPES.md#2-config-enums-and-dataclasses).

## 4. Notebook structure

- **Title cell**: exercise, dataset, target, one line on the deliverable.
- **Setup cell** first: imports from the package, `%load_ext autoreload` + `%autoreload 2`, display options. Package edits then apply without a restart.
- **Numbered headings** in markdown cells only: `## N. Title`, `### N.M Title`. Never a heading inside a code cell.
- **A caption before every code cell**: one italic line saying what the cell does and what to look at in its output.
- **Deliverable sections first**, in the assignment's order. Extra work comes after, titled `## N. Experiment (outside the deliverable): <topic>`. The last section is `## N. Summary of all results`.
- **Every analysis section ends with an interpretation cell.** Until it is written, the placeholder is `_Interpretation: pending._`, so gaps are greppable.
- **Top-to-bottom only.** No cell depends on a later cell or on being run twice; delete dead cells instead of leaving them unexecuted.

## 5. Caching

Three layers, each with an explicit key. A cache whose key misses something that changes the result is worse than no cache.

| Layer | Mechanism | Key | Invalidation |
|---|---|---|---|
| Data | existence guard on the extracted file | file path | delete `data/` |
| Fits | `joblib.Memory` in the package (`fit_cached`) | hash of model params, `X`, `y`, wrapper code, `cache_version` | params/data/wrapper only; bump `cache_version` or clear on transformer/helper edits |
| Searches | one `.joblib` per model under `results/tuning/<variant>/` + `tuning_log.csv` | name + variant directory | manual: delete the folder |

- **The data guard checks the same path the reader opens.** A guard on `data/x.csv` while reading `data/x/x.csv` re-downloads on every run.
- **Define cached functions in the package, never in a cell.** joblib keys a function by its module and source; a function defined in a cell is keyed by the cell, so a headless run and the kernel never share entries.
- **`joblib.Memory` does not hash called package internals.** It hashes only `fit_cached`'s own wrapper body, not custom transformers (`src/<pkg>/features.py`), helper functions, or library upgrades invoked inside `fit()`. Editing a custom transformer under `%autoreload 2` silently returns stale models - pass an explicit `cache_version` key or run `task nb:cache:clear` whenever transformer/helper code changes.
- **Return the fit time with the model**: `fit_cached(model, X, y) -> (model, seconds)`. Tables keep the real cost even on a cache hit.
- **Search caches do not invalidate themselves.** Put every axis that changes the search in the path (feature set, target transform), log the best params, and delete the folder when the search space changes.
- **Caches live in `results/`** and are disposable; `task nb:cache:clear` removes them.

Helpers in [RECIPES §3](RECIPES.md#3-cache-helpers).

## 6. Reproducibility and leakage

- **Split once**, at the top, with `RANDOM_STATE` from `config.py`. The split never changes after the first commit; experiments reuse it. Match the splitter to the data structure: `stratify=y` (`StratifiedKFold` for CV) for imbalanced classification, `GroupShuffleSplit`/`GroupKFold` for grouped entities (user/patient/site), and a chronological split/`TimeSeriesSplit` for time-ordered data (never shuffle future rows into train).
- **Fit only on train, inside a `Pipeline`.** Imputers, scalers, encoders, feature transformers and target transforms are steps, so cross-validation refits them per fold.
- **Select with CV, report on test once.** Hyperparameters, variants and thresholds are chosen on CV scores; the test set only reports.
- **`random_state` on every estimator, splitter and search.** Parallelism goes at the search level (`n_jobs=-1`) with estimators at `n_jobs=1`, never both.
- **Row-wise derived features** (ratios, flags) do not leak, but still go inside the `Pipeline` so train and test are built the same way.

## 7. Execution

- **Acceptance test: Restart Kernel and Run All passes.** The first run may be long; the second must be fast because every expensive step is cached.
- **Headless runs write to a separate temp file**: `jupyter nbconvert --to notebook --execute <nb> --output-dir <tmpdir> --output <stem>.executed.ipynb --ExecutePreprocessor.timeout=-1` (`--output` expects a filename, not an absolute path; use `tempfile.mkdtemp()` / `TemporaryDirectory()`). Replace the original atomically only if the cell sources are unchanged; compare sources, not file hashes, because JupyterLab rewrites outputs and metadata. Script in [RECIPES §5](RECIPES.md#5-headless-run-and-safe-replace).
- **Taskfile tasks**: `jupyter:start`, `nb:run`, `nb:cache:clear`. Long runs go to the background with a log file. Task list in [RECIPES §4](RECIPES.md#4-taskfile-tasks).
- **Never edit the `.ipynb` on disk while it is open in JupyterLab** without telling the user: autosave writes the browser copy back over the edit. Close the tab or use File, Reload Notebook from Disk at once. Editing package `.py` files has no such race, which is one more reason logic lives there.
- **Commit notebooks with outputs** when they are the deliverable; keep outputs small enough to review (§9).

## 8. Results tables

- **Collect long, display wide.** One row per run, one column per axis (`model`, `features`, `hyperparams`, `target`, `train`) and per metric. Pivots are views built from that table.
- **Every axis labelled on every row.** Fill defaults (`base`, `y`, `full`) instead of leaving blanks; use the enum values.
- **No duplicates.** A run shared by two sections (the base variant of an ablation equals the main comparison) appears once.
- **Rank by the primary metric, show the others' ranks** (`rank_mae`, `rank_r2`) so disagreements are visible, plus `delta_pct` against the baseline with the sign convention stated in the caption.
- **Round only for display**, and show the whole table: `pd.option_context("display.max_rows", None)`.

Helper in [RECIPES §3](RECIPES.md#3-cache-helpers).

## 9. Language and style

- **English everywhere**: markdown, identifiers, table labels, plot titles. One language per notebook, never mixed.
- **Short cells, one main output each.** `head()`, `value_counts()`, summary tables; never a whole frame or array.
- **Plots** have a title, labelled axes with units, shared limits when panels are compared, and `plt.tight_layout()`.
- **Numbers in prose** carry units and are copied from an output cell, not retyped from memory.

## 10. Package tests

- **pytest on the helpers**, per [python-architect](../../languages/python-architect/SKILL.md): factories return unfitted objects with the expected steps, transformers keep row counts and feature names, the split is reproducible, `summary_table` has no duplicate runs.
- **A leakage test** where cheap: fitting the preprocessor on train leaves test-only categories and values unseen.
- **The notebook's test is the headless run** (§7); do not unit-test notebook cells.

## 11. Anti-patterns

- Logic copied between cells instead of a package function; globals read inside helpers (`make_model` using a global `preprocess`).
- A heading or a caption inside a code cell; a code cell without a caption.
- Fitting anything on the full dataset, or resplitting per experiment.
- A cache keyed only by model name while the features change underneath it.
- Retyping results into markdown; tables whose rows lack the axis that distinguishes them.
- Running a multi-minute search on every kernel start.
- Editing the `.ipynb` on disk while JupyterLab autosaves the open copy.

## 12. Out of scope

- **Package code style, typing, tests** → [python-architect](../../languages/python-architect/SKILL.md)
- **Pins, Taskfile naming, `.gitignore`** → [repo-tooling-architect](../repo-tooling-architect/SKILL.md)
- **Reading long notebook outputs without flooding the context** → [token-economy](../../meta/token-economy/SKILL.md)
- **Plans and backlog that track notebook sections** → [docs-architect](../../workflows/docs-architect/SKILL.md)
