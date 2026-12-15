---
name: discord-servers
description: "Scrape public Discord servers from Discord's own server directory by keyword or category: name, description, member and online counts, language, verified flag, creation date and invite link. Or look up invite codes. No login, no user data. Export to JSON, CSV or Excel. Runs the Apify Actor carabain-digital/discord-servers. Use for tasks like: AI and machine learning Discord servers; Biggest gaming Discord servers with 10K+ members."
---

# Discord Servers Scraper

Scrape public Discord servers from Discord's own server directory by keyword or category: name, description, member and online counts, language, verified flag, creation date and invite link. Or look up invite codes. No login, no user data. Export to JSON, CSV or Excel.

Runs on Apify as the Actor [`carabain-digital/discord-servers`](https://apify.com/carabain-digital/discord-servers?fpr=4ijnom), billed per result to the user's own Apify account.

## Setup

The user needs an Apify API token in `APIFY_TOKEN` ([console.apify.com/settings/integrations](https://console.apify.com/settings/integrations)). No Apify account yet? [Sign up free](https://console.apify.com/sign-up?fpr=4ijnom): no credit card needed, and the Free plan includes $5 of credit every month, enough for about 16,666 discord servers with this Actor.

## Run it

Apify API, waits for the run and returns the items (up to 5 minutes; for bigger runs start it with `POST /v2/acts/carabain-digital~discord-servers/runs` and read the dataset afterwards):

```bash
curl -X POST 'https://api.apify.com/v2/acts/carabain-digital~discord-servers/run-sync-get-dataset-items' \
  -H "Authorization: Bearer $APIFY_TOKEN" -H 'Content-Type: application/json' \
  -d '{"keywords": ["ai", "machine learning", "chatgpt", "midjourney", "llm"], "limit": 150}'
```

Python (`pip install apify-client`):

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("carabain-digital/discord-servers").call(run_input={'keywords': ['ai', 'machine learning', 'chatgpt', 'midjourney', 'llm'], 'limit': 150})
items = client.dataset(run["defaultDatasetId"]).list_items().items
```

MCP: add the Apify MCP server with this Actor as a tool: `https://mcp.apify.com/?actors=carabain-digital/discord-servers`.

## Input

| Field | Type | Description |
|---|---|---|
| `keywords` | array | One search per line, for example `python`, `web3` or `language learning`. Discord's directory returns the 10-25 best matches of one keyword, so use several keywords (or a category) for more servers. Leave empty to browse a category. |
| `category` | string | Only servers in this directory category. Without keywords it lists the whole category, popular first: about 3,000 servers deep. Example: `gaming`. Values: `all`, `gaming`, `music`, `education`, `science & tech`, `entertainment`. Default: `"all"`. |
| `inviteCodes` | array | Look up specific invites: a code such as `python` or a link such as `https://discord.gg/python`. Gives name, description, member and online counts. Expired or unknown invites are skipped. Works without keywords. |
| `min_members` | integer | Skip servers with fewer members. Example: `1000`. |
| `limit` | integer | Stop after this many servers in total. Example: `500`. Browsing costs about one request per 12 servers, with a pause between them. Default: `100`. |
| `includeDetails` | boolean | Open every directory server's page to add the vanity invite link, boosts, category, keywords, the long 'about' text, social links and reasons to join. Adds $1 per 1,000 enriched servers. Slower: one more request per server. Default: `false`. |

## Examples

**AI and machine learning Discord servers**: The best-matching public Discord servers for AI, machine learning, ChatGPT, Midjourney and LLM keywords with member and online counts, language and verified flag. One keyword gives about 20 servers, so five keywords give roughly 100. Export to JSON, CSV or Excel.

```json
{
  "keywords": [
    "ai",
    "machine learning",
    "chatgpt",
    "midjourney",
    "llm"
  ],
  "limit": 150
}
```

**Biggest gaming Discord servers with 10K+ members**: Browse Discord's Gaming category, most popular first, and keep servers with at least 10,000 members: member and online counts, language, verified flag and creation date. Add the full-details add-on for the vanity invite link of each server.

```json
{
  "category": "gaming",
  "min_members": 10000,
  "limit": 300
}
```

## Output

One dataset item per result. Main fields: `name`, `member_count`, `online_count`, `category`, `verified`, `invite_url`, `url`.

| Field | Type | Description |
|---|---|---|
| `id` | string | Stable ID, `discord:<server id>` |
| `source` | string | Always `discord` |
| `found_via` | string | `directory` (Discord server directory) or `invite` (invite code lookup) |
| `name` | string | Server name |
| `description` | string | Short description the server set for the directory or its invite |
| `about` | string | Long 'about' text (includeDetails add-on, directory rows) |
| `member_count` | integer | Approximate member count |
| `online_count` | integer | Approximate members online now |
| `category` | string | Directory category: Gaming, Music, Education, Science & Tech, Entertainment (includeDetails add-on) |
| `keywords` | array | Keywords the owner set (includeDetails add-on) |
| `locale` | string | Preferred language of the server |
| `verified` | boolean | Discord-verified server |
| `partnered` | boolean | Discord Partner server |
| `nsfw_level` | integer | Discord's NSFW level of the server (invite rows): 0 default, 1 explicit, 2 safe, 3 age-restricted |
| `boosts` | integer | Server boosts (invite rows, or includeDetails add-on) |
| `created_at` | string | When the server was created (UTC), derived from its id |
| `url` | string | Page of the server in Discord's directory (directory rows) |
| `invite_code` | string | Invite code: the vanity code (includeDetails add-on) or the code you gave |
| `invite_url` | string | Invite link, https://discord.gg/<code>. Null for a directory server without a vanity code |
| `channel_name` | string | Channel the invite lands in (invite rows) |
| `invite_expires_at` | string | When the invite expires; null when it never does (invite rows) |
| `icon_url` | string | Server icon |
| `banner_url` | string | Server banner |
| `splash_url` | string | Invite / discovery splash image |
| `social_links` | array | Social links the server lists (includeDetails add-on) |
| `reasons_to_join` | array | 'Reasons to join' bullets the owner wrote (includeDetails add-on) |
| `features` | array | Discord feature flags of the server (COMMUNITY, DISCOVERABLE, VERIFIED, ...) |
| `search_keyword` | string | The keyword that found this server; null for category browsing and invites |
| `scraped_at` | string | When the row was scraped (UTC) |

## Price

Pay per result: $0.30 per 1,000 discord servers on the Apify Free plan, less on paid plans. No subscription; Apify bills the run to the user's account.
- Full details: $1.00 per 1,000. One directory server enriched with its vanity invite link, boosts, category, keywords, the long about text, social links and reasons to join. Only enriched servers are charged.

Store page, reviews and full documentation: [Discord Servers Scraper](https://apify.com/carabain-digital/discord-servers?fpr=4ijnom)

Guide with use cases, a tutorial and FAQ: [Discord Servers Scraper on data.carabaindigital.com](https://data.carabaindigital.com/actors/discord-servers/)
