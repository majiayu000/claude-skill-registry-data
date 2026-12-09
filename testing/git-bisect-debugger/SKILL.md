---
name: git-bisect-debugger
description: Automated binary search debugging pattern using git bisect to pinpoint regressions.
---

# Git Bisect Debugger

## Objective
Isolate the exact commit introducing a test failure or regression using binary search across git history.

## Automated Protocol
```bash
git bisect start
git bisect bad HEAD
git bisect good <known_good_commit_sha>
git bisect run python3 -m unittest discover -s tests -p "test_*.py"
git bisect reset
```
