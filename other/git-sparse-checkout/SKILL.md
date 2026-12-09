---
name: git-sparse-checkout
description: Extreme disk and token reduction using git sparse-checkout on monorepos and large repositories.
---

# Git Sparse Checkout

## Objective
Download and index only the specific directories required for agent operations, reducing workspace footprint by up to 90%.

## Commands
```bash
git clone --filter=blob:none --sparse <repo_url>
cd <repo_dir>
git sparse-checkout set <target_subdirectory>
```
