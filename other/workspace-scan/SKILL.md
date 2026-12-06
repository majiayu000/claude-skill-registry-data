---
name: workspace-scan
description: 'Builds or refreshes the dependency graph for a multi-repo workspace and checks coverage on request. Use when asked to scan, rescan, index sibling projects, or check which relationships the scan missed.'
argument-hint: '[workspace root]'
allowed-tools: Bash(python3 ${CLAUDE_PLUGIN_ROOT}/scripts/workspace.py *), Glob, Grep, Read
---

# Workspace Scan

## Overview

Create a local snapshot of repo dependencies, directional resource connections, and API contract usage from the configured checkouts.

## When to Use

Use this to build the first snapshot or refresh it after the repository inventory or dependency evidence changes.

## Input

Use the supplied workspace root, or resolve it by looking for `.mz/workspace.json` in the current directory and its ancestors.

## Core Process

1. Run the scan. Add `--root "<path>"` before `scan` to select a workspace outside the current directory's ancestry.

   ```sh
   python3 "${CLAUDE_PLUGIN_ROOT}/scripts/workspace.py" scan
   ```

1. Report the scanned repository, edge, and connection counts and any diagnostics. Repo edges point from consumer to provider. Connection roles describe how each repo calls, serves, publishes, subscribes, connects, or uses a resource. Use `query connections REPO` or `query resource NAME` to inspect matches and evidence.

1. If the config is missing, direct the user to workspace-init. If the scan reports unavailable repositories or invalid inputs, name the affected repos and files.

1. When asked to verify coverage, trace the relevant relationships in the checked-out source and compare them with the snapshot. Use the named services or resource as the search scope. For messaging, follow publish calls and registered handlers through their topic configuration. For databases, follow client wiring and migrations to the configured store. Use checked-in contracts and deployment configuration to resolve identities and mark environment-dependent links as conditional. Cite file and line evidence for gaps.

1. Distinguish verified omissions from conditional or one-sided observations. The scan uses the checked-out source and configuration. Check freshness and coverage independently.

## Verification

The command reports its scan count and writes `.mz/workspace-graph.json` when it publishes a snapshot. Exit status 3 indicates coverage gaps, changed inputs, or another scan in progress. Read the command's diagnostic to distinguish these cases.
