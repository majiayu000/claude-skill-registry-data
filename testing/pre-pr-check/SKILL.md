---
name: pre-pr-check
description: Run geonnax's full pre-PR verification — ruff lint and format on the whole repo, ty on src/geonnax, the fast test tier as CI runs it, the slow and integration tiers and doctests of what changed (a pull request does not run them), the capability index, the lockfile and the link-clean two-tool docs build. Use before committing, pushing or opening a pull request, and after any change to public API, dependencies, docstrings or docs.
---

# Pre-PR check

Run from the repo root once, before the pull request, and fix what fails. While you fix it, re-run only what failed; do not repeat a check that passed on the same files. Report results
honestly: what ran, what passed, what was skipped and why.

## Always

```bash
uv run --group lint ruff check .          # entire repo: src/, tests/, scripts/, notebook cells
uv run --group lint ruff format --check .
uv run poe typecheck                            # ty check src/geonnax (what CI runs)
uv run poe test                                 # the unit tier, as every PR runs it
```

CI runs the unit tier on every PR (`uv run poe test` is the same selection);
the slow and integration tiers (`uv run poe test-extended`) run after the merge. On a machine short of memory, lower
the worker count (`-n 2`): JAX compilation in each xdist worker takes
gigabytes.

## The tiers and doctests of what you touched

A pull request runs the `slow` and `integration` tiers only with the `ci:full` label, and no workflow runs the doctests, so run
those of what you touched:

```bash
uv run pytest -o addopts= -n 2 -m "slow or integration" tests/test_<area>.py
uv run pytest -o addopts= --doctest-modules src/geonnax/<module>.py   # or the package dir
```

`uv run poe test-all` runs every tier of the whole suite; `uv run poe doctest` every
docstring example. A layer or operator change runs `tests/backbones/test_unet.py`,
`tests/layers/test_spectral.py` and the wavelet tests; an
uncertainty core `tests/test_geonnax.py`, `tests/uncertainty/test_heads.py`,
`tests/layers/test_spectral_norm.py`. Any move between files runs
`tests/test_layout.py`.

## When the public API changed

```bash
uv run poe capabilities
uv run pytest -o addopts= tests/test_capabilities.py tests/test_geonnax.py
```

…plus the `::: geonnax.<module>.<Name>` entry on pages that list classes one
on the module's page (`docs/api/<module>.md`). A rename or removal of a
public name, constructor argument or parameter field is listed in the PR
body with its new spelling and the consumers that must follow (pyrox and
vardax pin geonnax by tag).

## When dependencies changed

`uv lock` and commit `uv.lock`; no new runtime dependency without
discussion, and never numpyro (`test_no_numpyro_import_in_package`).

## When docs or docstrings changed

- `uv run pytest -o addopts= tests/test_docstrings.py tests/test_docstrings_render.py`
  (no RST markup; plural `Examples:` with a `>>>` or fenced body) and the
  doctests of the modules you touched.
- `uv run poe docs` (mystmd needs `npm install -g mystmd`): both halves must build
  and the assembled site must be link-clean. `docs.yml` runs the same build on
  the pull request, and `pages.yml` deploys from `main`.

## Before pushing

- `git status` shows no stray files (`.plans/`, notebook `.py` drafts,
  `site/`, `coverage.xml`).
- Conventional Commits title with a lowercase subject; `!` and a
  `BREAKING CHANGE:` footer for a breaking change.
- Push only to your feature branch, only when asked.
