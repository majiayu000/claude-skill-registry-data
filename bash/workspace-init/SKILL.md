---
name: workspace-init
description: 'Initializes a multi-repo workspace and adds graph guidance to its agent instructions. Use when setting up a folder of sibling Git repos or teaching agents how to find dependencies. To refresh an existing graph, use workspace-scan.'
argument-hint: '[workspace root]'
disable-model-invocation: true
allowed-tools: Bash(python3 ${CLAUDE_PLUGIN_ROOT}/scripts/workspace.py *)
---

# Workspace Init

## Overview

Discover independent Git checkouts under a common directory, create their inventory, and add workspace graph instructions to the root agent guides.

## When to Use

Use this once from the directory that contains the repositories. Run it again to repair or update the generated guidance.

## Input

Use the supplied workspace root. With no path, use the nearest existing workspace config or the current directory.

## Core Process

1. Run the initialization command with the chosen root. Omit `--root <path>` to use the current directory and its ancestors.

   ```sh
   python3 "${CLAUDE_PLUGIN_ROOT}/scripts/workspace.py" --root "<path>" init
   ```

1. Report the repository count and the generated inventory at `.mz/workspace.json`. Point out which root instruction files were updated by the command. Existing inventory entries remain authoritative on rerun. To add a checkout, add its ID and workspace-relative path to the inventory.

1. Run workspace-scan when the user requests the first snapshot.

## Verification

The command must report a repository count. The root `AGENTS.md` should contain one marked workspace section, and rerunning with the same inputs should have no effect.
