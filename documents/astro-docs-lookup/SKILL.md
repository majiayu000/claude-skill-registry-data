---
type: Skill
name: astro-docs-lookup
description: "Look up official Astro docs for version-sensitive APIs, config keys, and upgrade paths before coding."
license: MIT
metadata:
  type: Skill
  author: Incluud
  source: "https://github.com/incluud/astro-agent-skills/tree/main/skills/docs-lookup"
  source-license: MIT
  synced: "2026-11-28"
  upstream-commit: "4b4355e"
---

# Astro Docs Lookup

Use this skill when answering Astro questions that depend on current documentation, exact API names, integration setup, upgrade paths, or version-sensitive behavior.

## Workflow

### 1. Define the exact question

Reduce the request to a specific topic before searching:

- integrations
- content collections
- routing
- assets and images
- rendering modes
- deployment adapters
- migrations or upgrade guides

If the user includes an error message, search that message directly as part of the lookup.

### 2. Prefer official Astro sources

Start with the official Astro documentation and related official references. If the agent has Astro docs tooling or an MCP available, use it. If not, search the official docs site directly.

Avoid relying on blog posts or community snippets when the question is about syntax, configuration, or breaking changes.

### 3. Search with version awareness

Use specific search terms, not broad ones:

- `content collections schema`
- `view transitions`
- `netlify adapter output server`
- `upgrade guide`

When version drift is possible, verify the current version behavior instead of assuming older examples still apply.

### 4. Answer with usable output

When replying:

- start with a direct answer
- include a minimal working snippet when useful
- call out caveats, version constraints, or migration notes
- link the relevant Astro doc page when the topic is deep or likely to change

### 5. If the first search fails

Try one of these before giving up:

- narrower search terms
- the feature’s official package or adapter name
- the exact config key
- the upgrade or migration guide instead of the feature page

## Response Shape

A good answer usually includes:

1. the short answer
2. the relevant example
3. the important caveat
4. the official reference

If you cannot verify the behavior from current official docs, say so explicitly instead of guessing.

## In this repo

This skill is load-bearing here because upstream Astro material is written against Astro 6 while this repo runs Astro ^7.4. Prefer the official docs site and the current upgrade guide over community snippets, and pair with `mcp-ai-wpoos-astro-forge` / `mcp-ai-wpoos-astro-storefront` for repo-specific behaviour.

Source: [incluud/astro-agent-skills](https://github.com/incluud/astro-agent-skills) — MIT, see `LICENSE`.
