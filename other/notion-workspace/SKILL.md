---
name: notion-workspace
description: "Notion workspace integration via MCP: search pages, query databases, read and write page markdown, inspect blocks, and manage comments."
origin: GlacierEQ/notion-workspace
---

# Notion Workspace Integration

## Overview

The Notion Workspace integration enables all AI agents across the estate to interact directly with Notion workspaces using the official Model Context Protocol (MCP) server (`notion-mcp-server`).

## Architecture

- **MCP Server**: `/usr/bin/notion-mcp-server --transport stdio`
- **Environment**: `NOTION_TOKEN` (provided via environment or secrets vault `$HOME/.env/vault/`)
- **Transport**: Standard JSON-RPC 2.0 stdio

## Core Capabilities

1. **Search & Discovery**:
   - `API-post-search`: Search pages, databases, and workspace content by title and filters.
   - `API-retrieve-a-database`: Retrieve metadata, schema, and properties of a database.
   - `API-query-data-source`: Query databases and data sources with structured filters and sorts.

2. **Page Operations**:
   - `API-retrieve-a-page`: Get full page metadata and properties.
   - `API-post-page`: Create new pages inside databases or parent pages.
   - `API-patch-page`: Update page properties, title, and metadata.
   - `API-move-page`: Relocate pages across workspace hierarchies.

3. **Markdown & Block Content**:
   - `API-retrieve-page-markdown`: Directly retrieve full page content formatted cleanly as Markdown.
   - `API-update-page-markdown`: Replace or update page content using Markdown strings.
   - `API-retrieve-a-block`: Read individual block elements.
   - `API-get-block-children`: Traverse nested blocks and children.
   - `API-patch-block-children`: Append new content blocks to a page or parent block.
   - `API-delete-a-block`: Archive or delete blocks.

4. **Collaboration & Users**:
   - `API-get-self`: Retrieve bot identity and integration permissions.
   - `API-get-user` / `API-get-users`: Inspect workspace members and guest access.
   - `API-retrieve-a-comment` / `API-create-a-comment`: Read and post discussion comments.

## Execution Rules

- **Markdown First**: Prefer `API-retrieve-page-markdown` and `API-update-page-markdown` for document reading and writing instead of parsing raw block JSON.
- **Fail Closed**: If `NOTION_TOKEN` is unset or invalid, fail with a clear authentication advisory pointing to the token setup rather than guessing IDs.
- **Idempotency**: Check page existence using `API-post-search` before creating duplicate pages.
