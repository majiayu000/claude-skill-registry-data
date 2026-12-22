---
name: python-checks
description: Runs the checks of a Python project (pyproject.toml, requirements.txt). Use before committing Python changes.
---

# Python checks

1. Read AGENTS.md and README first: their commands win over this list.
2. Work in the project's virtual environment; install from pyproject.toml or requirements.txt as the repository does.
3. Run the tools configured in pyproject.toml: formatter and linter (for example ruff or black), type checker if present, then `pytest`.
4. Do not add dependencies without asking; keep requirements and pyproject consistent.
5. Report what ran and what failed or was skipped.
