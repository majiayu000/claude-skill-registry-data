---
name: scavio-setup
description: Use when setting up or troubleshooting the Scavio plugin - signing in, checking which tools are available, checking the account balance, or handling a sign-in, out-of-credits or rate-limit error from a Scavio tool.
---

# Scavio setup

Scavio gives Claude live data from Google, 40 US retailers, Mercado Libre, Vinted, Allegro, TikTok, YouTube, Instagram, Zillow, Redfin and Realtor.com, and reads any public web page or site. This plugin connects to Scavio's hosted server; there is nothing to install or run locally.

## When to use

- "How do I sign in to Scavio" / "connect Scavio"
- "Which Scavio tools do I have"
- "How much balance do I have left"
- A Scavio tool returning a sign-in, out-of-credits or rate-limit error

## 1. Sign in

The plugin signs in through OAuth. Run `/mcp`, select `plugin:scavio:scavio`, and choose Authenticate. A browser window opens on scavio.dev: sign in (or create a free account) and approve access. No API key is pasted anywhere; Claude Code stores the credential.

## 2. Confirm the connection

Call `get_usage`. It takes no arguments and is not charged. It returns `plan`, `credit_balance`, `credits_used_this_period` and `period_start`. If it answers, the sign-in works.

## 3. Tools

| Tool | Use |
|---|---|
| `extract_url`, `map_website`, `batch_extract`, `crawl_website` and their status and cancel tools | Reading pages and sites (scavio-extract skill) |
| Google, retailer, marketplace, social media and real estate tools | Live data from one platform (the skill named after it) |
| `get_usage` | Plan and balance |

Nothing is posted, sent or changed on any website. Crawl and batch tools start and cancel jobs on the user's own Scavio account.

## 4. Errors

| Error | What to do |
|---|---|
| Connection no longer authorized | Run `/mcp`, select `plugin:scavio:scavio`, clear the authentication, sign in again, then retry. |
| No credits left | Stop retrying: a retry fails the same way. Tell the user their Scavio balance is used up; they can manage the account at scavio.dev. |
| Rate or concurrency limit | Let running calls finish, then send fewer at a time. |
| Invalid parameter | Read the message, fix the input, and try again. |
| Upstream temporarily unavailable | Wait a few seconds and retry once, then report it. |

If the user has no Scavio account yet, the sign-in page lets them create one.
