---
name: linkedin-suite
description: "LinkedIn integration via MCP: OAuth PKCE authentication, profile retrieval, posting updates with media, network feed monitoring, connections, messaging, and talent/people search."
origin: GlacierEQ/linkedin-suite
---

# LinkedIn Integration Suite

## Overview

The LinkedIn Integration Suite provides full programmatic capability for AI agents to interact with LinkedIn via the native `linkedin-mcp` server.

## Architecture

- **MCP Server**: `/usr/bin/linkedin-mcp`
- **Authentication**: OAuth 2.0 PKCE flow (`linkedin_oauth_login`) or `LINKEDIN_ACCESS_TOKEN` / `LINKEDIN_CLIENT_ID` + `LINKEDIN_CLIENT_SECRET`
- **Transport**: Standard JSON-RPC 2.0 stdio

## Core Capabilities

1. **Authentication**:
   - `linkedin_oauth_login`: Initiates interactive OAuth PKCE flow in the browser, exchanges authorization code, and persists tokens securely.
   - Pre-configured access token via `LINKEDIN_ACCESS_TOKEN` environment variable for non-interactive execution.

2. **Profile & Identity**:
   - `linkedin_get_my_profile`: Retrieve full authenticated member profile (headline, vanity URL, photo, email, member ID).
   - `linkedin_get_user_info`: Fetch OpenID Connect userinfo details.

3. **Publishing & Content**:
   - `linkedin_create_post`: Publish rich text posts with visibility control (`PUBLIC`, `CONNECTIONS`, `LOGGED_IN`), media URLs/paths, and alt text.
   - `linkedin_list_posts`: Enumerate authored posts and performance history.
   - `linkedin_delete_post`: Remove published posts by URN/ID.

4. **Network & Communications**:
   - `linkedin_get_feed`: Read recent network activity and industry updates.
   - `linkedin_get_connections`: List professional connections with pagination.
   - `linkedin_search_people`: Search people and professionals by keywords and titles.
   - `linkedin_send_message`: Send direct messages to 1st-degree connections.

## Security & Rate Limiting

- Never store access tokens in git-tracked repositories.
- Adhere to LinkedIn API rate limits; avoid high-frequency automated scraping loops.
- Use `PUBLIC` visibility only for approved public announcements; default to `CONNECTIONS` or draft review.
