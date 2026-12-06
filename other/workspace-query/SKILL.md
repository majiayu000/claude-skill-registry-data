---
name: workspace-query
description: 'Queries a multi-repo graph for dependencies, consumers, paths, and directional connections. Use to find callers, publishers, subscribers, database access, or API contract users. To refresh the graph, use workspace-scan.'
argument-hint: 'deps REPO | consumers REPO | path FROM TO | connections REPO | resource NAME'
allowed-tools: Bash(python3 ${CLAUDE_PLUGIN_ROOT}/scripts/workspace.py *)
---

# Workspace Query

## Overview

Look up cross-repository relationships and return the files that support the result.

## When to Use

Use this for dependency inspection, cross-repo impact analysis, or gathering repository candidates for a plan.

## Input

Pass repository IDs from `.mz/workspace.json`. Choose `deps` for dependencies, `consumers` for downstream users, `path` for the shortest connection in dependency order, or `connections` for protocol and resource details. Use `resource` with an exact resource name.

## Core Process

1. Run the corresponding query, with the selected repository IDs in place of the examples.

   ```sh
   python3 "${CLAUDE_PLUGIN_ROOT}/scripts/workspace.py" query deps web --json
   python3 "${CLAUDE_PLUGIN_ROOT}/scripts/workspace.py" query consumers api --transitive --json
   python3 "${CLAUDE_PLUGIN_ROOT}/scripts/workspace.py" query path web api --json
   python3 "${CLAUDE_PLUGIN_ROOT}/scripts/workspace.py" query connections api --direction incoming
   python3 "${CLAUDE_PLUGIN_ROOT}/scripts/workspace.py" query resource KAFKA_ACCOUNT_CREATED_TOPIC --protocol kafka
   ```

1. Use `--kind package`, `--kind api`, or `--kind deployment` to filter edges. Use `--require-fresh` when the result informs implementation scope or a release decision.

1. Filter connection results by protocol, scope, or direction as needed. Report each resource role, matching repos, and conditional observations. For one-sided observations, report the side the scanner found.

1. Present the matching IDs with the evidence paths. If the snapshot is missing or stale, use workspace-scan and retry once. When an answer depends on Kafka topics, database access, or a missing edge, use the coverage review in workspace-scan to check the relevant source.

## Verification

Check status and freshness separately. A freshness check verifies the recorded inputs. An empty result means the snapshot contains no matching edge or path. Establish absence of a dependency from source evidence when the distinction matters.
