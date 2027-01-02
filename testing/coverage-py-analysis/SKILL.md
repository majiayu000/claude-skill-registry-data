---
name: coverage-py-analysis
description: "Use for any question or task about Python code coverage with pytest or unittest, including quick how-to questions, a CI gate on a minimum, and coverage that drops when tests run in parallel with xdist: coverage run, branch coverage, combining parallel data, .coveragerc source, omit and fail_under, and terminal, HTML, Cobertura XML, LCOV or JSON reports for CI."
---

# coverage-py-analysis

## Overview

Per [coveragepy-docs][cov]:

[cov]: https://coverage.readthedocs.io/en/latest/

> "Coverage.py is a tool for measuring code coverage of Python
> programs. It monitors your program, noting which parts of the
> code have been executed, then analyzes the source to identify
> code that could have been executed but was not."

The tool is the de facto Python coverage solution; pytest's
`pytest-cov` plugin is a thin convenience wrapper around it. As of
the source fetch on 2026-05-05, "Current version is 7.13.5 (March
2026), supporting Python 3.10-3.15 alpha and PyPy3"
([coveragepy-docs][cov]).

## When to use

- The project tests with pytest, unittest, or nose, and the team
  needs PR-time coverage signal.
- A SaaS coverage dashboard (Codecov, Coveralls, Codacy) consumes
  LCOV or Cobertura - both are first-party output formats.
- A multi-language project (Python + JS + Java) needs per-language
  coverage in a unified format (LCOV).

## Step 1 - Install + replace `python` with `coverage run`

```bash
pip install coverage[toml]
```

`[toml]` is needed only for older Python (<3.11); newer ones include
TOML parsing in stdlib.

Per [coveragepy-docs][cov]:

> "Replace your normal python command with this tool (e.g.,
> `python something.py` becomes `coverage run something.py`)."

In practice, run pytest under coverage:

```bash
coverage run -m pytest
coverage report
```

Or via `pytest-cov`:

```bash
pytest --cov=src --cov-branch --cov-report=term-missing --cov-report=xml --cov-report=lcov
```

## Step 2 - Enable branch coverage

Per [coveragepy-docs][cov], coverage.py defaults to **statement
coverage** (line coverage). Branch coverage requires opt-in:

```bash
coverage run --branch -m pytest
```

Or in `.coveragerc`:

```ini
[run]
branch = True
```

Branch coverage catches the case where every line is executed but
not every condition arm - `if x and y` where only the true branch
is tested.

## Step 3 - Author `.coveragerc`

The canonical config (`.coveragerc` or `[tool.coverage]` in
`pyproject.toml`):

```ini
[run]
source = src
branch = True
parallel = True
omit =
    */tests/*
    */migrations/*
    */conftest.py

[report]
fail_under = 80
show_missing = True
skip_covered = False
exclude_lines =
    pragma: no cover
    raise NotImplementedError
    if __name__ == .__main__.:

[xml]
output = coverage.xml

[html]
directory = htmlcov

[lcov]
output = coverage.lcov

[json]
output = coverage.json
```

Per [coveragepy-docs][cov], the key settings:

| Setting    | Use                                                              |
|------------|------------------------------------------------------------------|
| `[run] source`   | Restricts measurement to these paths and reports files that never ran ([source docs][cov-source]). |
| `[run] branch`   | Enables branch coverage (Step 2).                                 |
| `[run] omit`     | Excludes files (tests, migrations, generated code).               |
| `[report] fail_under` | Exits with status 2 if the total is below the threshold; every reporting command (`report`, `xml`, `lcov`, `json`, `html`) applies it ([config docs][cov-config], [cmdline.py][cov-cmdline]). |

`exclude_lines` patterns let the team mark unreachable / not-meant-to-be-tested
code with magic comments (`# pragma: no cover`) and sentinel patterns
like `raise NotImplementedError`.

## Step 4 - Combine parallel runs

Pytest-xdist runs tests in worker processes that `coverage run`
did not start, so they are not measured unless coverage starts itself
in subprocesses. Set `[run] patch = subprocess` (coverage.py 7.10+);
it also turns on `parallel = True`, so each process writes its own
`.coverage.<host>.<pid>.<rand>` file ([subprocess docs][cov-sub]):

```ini
[run]
patch = subprocess
```

```bash
coverage run -m pytest -n auto
coverage combine
coverage report
coverage xml
coverage lcov
```

`coverage combine` merges the per-process files into the final
`.coverage`. Since coverage.py 7.14.0 the reporting commands also
combine pending parallel data files implicitly
([changelog][cov-changes]); run `combine` explicitly on older
versions or when you need the combined file itself. `pytest --cov=src
-n auto` (pytest-cov) measures and combines xdist workers on its own
([pytest-cov xdist][pytest-cov-xdist]).

**Without `patch = subprocess` (or pytest-cov), xdist workers are not
measured** - only the controller process is, so code the tests
exercise shows as missed.

## Step 5 - Pick the output format

Per [coveragepy-docs][cov], coverage.py emits five formats:

| Command            | Output                                | Use                                          |
|--------------------|---------------------------------------|----------------------------------------------|
| `coverage report`  | Terminal text                         | CI log readability + dev loop.                |
| `coverage html`    | `htmlcov/index.html`                   | Human review with per-line drill-down.        |
| `coverage xml`     | `coverage.xml` (Cobertura format)      | Jenkins, Azure DevOps; cross-tool aggregation. |
| `coverage lcov`    | `coverage.lcov`                        | Codecov, Coveralls, cross-tool diffing.       |
| `coverage json`    | `coverage.json`                        | Programmatic post-processing.                 |

A typical CI emits `xml` + `lcov` + `report`:

```bash
coverage xml      # for Jenkins
coverage lcov     # for Codecov
coverage report   # for the CI log
```

## Step 6 - `coverage report --fail-under`

For a self-contained gate (without external scripting):

```bash
coverage report --fail-under=80
```

Or per the `.coveragerc` `[report] fail_under = 80` setting. Exit
code is non-zero if total coverage is below; CI fails.

For per-file gates (the same pattern as Jest's `coverageThreshold`,
see `js-unit-tests` in qa-unit-tests-js), parse the JSON output:

```python
# scripts/per_file_gate.py
import json, sys

CRITICAL_PATHS = {
    'src/api/payments.py':       {'lines': 100, 'branches': 100},
    'src/api/auth.py':           {'lines': 95,  'branches': 90},
}

data = json.load(open('coverage.json'))
failures = []

for path, requirements in CRITICAL_PATHS.items():
    f = data.get('files', {}).get(path)
    if not f:
        failures.append(f"{path}: file not found in coverage report")
        continue
    line_pct   = f['summary']['percent_statements_covered']
    branch_pct = f['summary'].get('percent_branches_covered')  # only with branch = True
    if line_pct < requirements['lines']:
        failures.append(f"{path}: line% {line_pct:.1f} < {requirements['lines']}")
    if branch_pct is None:
        failures.append(f"{path}: no branch data - enable branch = True")
    elif branch_pct < requirements['branches']:
        failures.append(f"{path}: branch% {branch_pct:.1f} < {requirements['branches']}")

if failures:
    print('\n'.join(failures))
    sys.exit(1)
```

`percent_covered` is the combined statements-plus-branches figure;
the separate `percent_statements_covered` and
`percent_branches_covered` totals exist since coverage.py 7.12.0
([jsonreport.py][cov-json], [changelog][cov-changes]).

Per-file gates beat global gates for the same reason as in Jest:
critical paths get a strict floor; the rest gets a refactor-friendly
global.

## Step 7 - `# pragma: no cover` discipline

`exclude_lines` lets the team annotate unreachable code:

```python
def divide(a, b):
    if b == 0:                  # pragma: no cover
        raise ZeroDivisionError("intentional unreachable")
    return a / b
```

Use sparingly. Each `pragma: no cover` is a confession that the
code is excluded from coverage - make sure the exclusion is
intentional and reviewable.

The only built-in line exclusions are `# pragma: no cover` and lines
holding only `...` ([excluding docs][cov-exclude]). The
`raise NotImplementedError` and `if __name__ == .__main__.:` patterns
in Step 3 are additions; because `exclude_lines` replaces the default
list, Step 3 re-lists `pragma: no cover` (`exclude_also` adds to the
defaults instead).

## Step 8 - CI shape

```yaml
- uses: actions/setup-python@v5
  with:
    python-version: '3.13'

- run: pip install -e '.[dev]'

- name: Run tests with coverage (parallel)
  run: |
    coverage run -m pytest -n auto   # needs [run] patch = subprocess (Step 4)
    coverage combine

- name: Emit reports
  run: |
    coverage xml --fail-under=0    # fail_under applies to every report
    coverage lcov --fail-under=0   # command; gate only on the last one
    coverage json --fail-under=0
    coverage report --fail-under=80

- name: Per-file gate
  run: python scripts/per_file_gate.py

- name: Upload to dashboard
  uses: codecov/codecov-action@v5
  with:
    files: coverage.lcov

- name: Save baseline (main only)
  if: github.ref == 'refs/heads/main'
  uses: actions/upload-artifact@v4
  with:
    name: coverage-baseline
    path: coverage.lcov
```

## Anti-patterns

| Anti-pattern                                                            | Why it fails                                                              | Fix |
|-------------------------------------------------------------------------|---------------------------------------------------------------------------|-----|
| xdist under `coverage run` without `patch = subprocess`                  | Worker processes aren't measured; coverage drops mysteriously.            | `[run] patch = subprocess` + `combine`, or pytest-cov (Step 4). |
| Not setting `source = src`                                              | Coverage measures all code run from the checkout (tests, conftest, scripts); only stdlib and installed packages are skipped by default, and never-imported files are missing from the report. | Set `source` to the project's own code (Step 3). |
| Statement coverage only (no `--branch`)                                  | Misses missing branch arms; correctness regressions invisible.            | Enable branch coverage globally (Step 2). |
| `# pragma: no cover` as escape hatch for "I'm too lazy to test this"     | Coverage number stays high; risk hidden.                                  | Reserve pragmas for truly unreachable / untestable; review each addition. |
| Running coverage in production / staging                                  | Instrumentation overhead; coverage's tracer slows the program.            | Coverage is for tests only. |
| Forgetting to omit `tests/` from `source`                                | Tests count as covered code; aggregate inflated.                          | Add `tests/` to `omit` (Step 3) or restrict `source` to `src/`. |
| `pytest-cov` without `--cov-branch`                                      | Same as above - statement-only coverage.                                  | Always pass `--cov-branch`. |
| Per-process `--cov-report=html` in xdist runs                            | Each worker writes a partial HTML; the report is incomplete.              | Generate reports after combine, not during pytest-cov. |

## Limitations

- **No native PR-context awareness.** Pair with
  `coverage-diff-reporter` for
  the diff vs main.
- **`# pragma: no cover` is repo-local.** No way to enforce that
  pragmas are reviewed in PRs from the coverage tool itself; pair
  with a custom lint (e.g. `flake8-coverage-pragma`).
- **C extensions aren't measured.** Pure-Python only; for C
  extensions use `gcov` or LLVM's instrumentation.
- **Async coverage is fine.** `asyncio` code is fully measured;
  the historical async-issues warnings have been resolved in 7.x.
- **Source must be readable.** Coverage emits "no source for code"
  warnings when running against installed packages with no source
  files. Run from the development checkout, not from `site-packages`.

## References

- [coveragepy-docs][cov] - overview, `coverage run` / `report` /
  `combine` workflow, branch coverage, `.coveragerc` config
  (`source`, `omit`, `branch`, `fail_under`), output formats
  (text, HTML, XML, LCOV, JSON), supported Python versions.
- [Managing processes][cov-sub] and [`[run] patch`][cov-config] -
  `patch = subprocess` for subprocess and xdist workers.
- [Specifying source files][cov-source] and
  [inorout.py][cov-inorout] - default measurement skips only the
  stdlib and installed third-party packages.
- [Excluding code][cov-exclude] - built-in exclusions.
- [CHANGES.rst][cov-changes] - 7.12.0 separate JSON totals; 7.14.0
  implicit combine in reporting commands.
- [jsonreport.py][cov-json] and [cmdline.py][cov-cmdline] - JSON
  summary keys; `fail_under` exit status 2 on every reporting command.
- [pytest-cov xdist][pytest-cov-xdist] - distributed coverage.

[cov-sub]: https://coverage.readthedocs.io/en/latest/subprocess.html
[cov-config]: https://coverage.readthedocs.io/en/latest/config.html
[cov-source]: https://coverage.readthedocs.io/en/latest/source.html
[cov-exclude]: https://coverage.readthedocs.io/en/latest/excluding.html
[cov-changes]: https://github.com/coveragepy/coveragepy/blob/main/CHANGES.rst
[cov-json]: https://github.com/coveragepy/coveragepy/blob/main/coverage/jsonreport.py
[cov-cmdline]: https://github.com/coveragepy/coveragepy/blob/main/coverage/cmdline.py
[cov-inorout]: https://github.com/coveragepy/coveragepy/blob/main/coverage/inorout.py
[pytest-cov-xdist]: https://pytest-cov.readthedocs.io/en/latest/xdist.html
- `lcov-analysis` - coverage.py
  `coverage lcov` produces the LCOV file this parser consumes.
- `lcov-analysis` (references/cobertura.md) - coverage.py
  `coverage xml` produces the Cobertura file this parser consumes.
- `coverage-diff-reporter` - 
  PR-comment formatter built on top of the parsed coverage.py
  output.
- `test-coverage-targeter` - picks which uncovered branches to target next, given the
  coverage.py output.
