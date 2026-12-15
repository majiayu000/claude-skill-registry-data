---
name: threads-posts
description: "Scrape public Threads (Meta) posts from profiles, keyword searches and post links, with replies: text, date, likes, replies, reposts, images, videos, links and author. No login, no API key. JSON, CSV, Excel. Runs the Apify Actor carabain-digital/threads-posts. Use for tasks like: Latest posts of Threads profiles; Search Threads for a keyword."
---

# Threads Posts Scraper

Scrape public Threads (Meta) posts from profiles, keyword searches and post links, with replies: text, date, likes, replies, reposts, images, videos, links and author. No login, no API key. JSON, CSV, Excel.

Runs on Apify as the Actor [`carabain-digital/threads-posts`](https://apify.com/carabain-digital/threads-posts?fpr=4ijnom), billed per result to the user's own Apify account.

## Setup

The user needs an Apify API token in `APIFY_TOKEN` ([console.apify.com/settings/integrations](https://console.apify.com/settings/integrations)). No Apify account yet? [Sign up free](https://console.apify.com/sign-up?fpr=4ijnom): no credit card needed, and the Free plan includes $5 of credit every month, enough for about 5,000 posts with this Actor.

## Run it

Apify API, waits for the run and returns the items (up to 5 minutes; for bigger runs start it with `POST /v2/acts/carabain-digital~threads-posts/runs` and read the dataset afterwards):

```bash
curl -X POST 'https://api.apify.com/v2/acts/carabain-digital~threads-posts/run-sync-get-dataset-items' \
  -H "Authorization: Bearer $APIFY_TOKEN" -H 'Content-Type: application/json' \
  -d '{"usernames": ["@zuck", "@nasa"], "maxPostsPerInput": 30}'
```

Python (`pip install apify-client`):

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("carabain-digital/threads-posts").call(run_input={'usernames': ['@zuck', '@nasa'], 'maxPostsPerInput': 30})
items = client.dataset(run["defaultDatasetId"]).list_items().items
```

MCP: add the Apify MCP server with this Actor as a tool: `https://mcp.apify.com/?actors=carabain-digital/threads-posts`.

## Input

| Field | Type | Description |
|---|---|---|
| `usernames` | array | Threads usernames or profile links, one per line. Examples: `@zuck`, `nasa`, `https://www.threads.com/@zuck`. Newest posts first, back to the profile's first post. |
| `searchQueries` | array | Keywords to search Threads for, one per line. Examples: `web scraping`, `#ai`. Threads returns about 20-30 posts per search without a login. |
| `postUrls` | array | Links to single posts, one per line. Example: `https://www.threads.com/@zuck/post/DgfgliqGxvH`. Switch on **Replies** to get the post's replies too. |
| `includeReplies` | boolean | For every post URL also return the replies Threads shows without a login (about 25). Each reply is one more row and one more charge. Default: `false`. |
| `searchSort` | string | `top` is Threads' default ranking; `recent` favours the newest posts. Values: `top`, `recent`. Default: `"top"`. |
| `maxPostsPerInput` | integer | Stops each profile or search after this many posts. Example: `100`. Profiles can go back hundreds to thousands of posts, searches end at 20-30. Default: `50`. |
| `limit` | integer | Cap for the whole run, `0` for none. Default: `0`. |

## Examples

**Latest posts of Threads profiles**: The newest posts of @zuck and @nasa with text, date, likes, replies, reposts, images, videos and links. Replace the usernames with any public Threads profiles. Export to JSON, CSV or Excel.

```json
{
  "usernames": [
    "@zuck",
    "@nasa"
  ],
  "maxPostsPerInput": 30
}
```

**Search Threads for a keyword**: Public Threads posts that match a keyword (web scraping, recent first), with author, text, date and like and reply counts. Replace the keywords with your own brand, topic or hashtag. Export to JSON, CSV or Excel.

```json
{
  "searchQueries": [
    "web scraping",
    "apify"
  ],
  "searchSort": "recent"
}
```

## Output

One dataset item per result. Main fields: `username`, `created_at`, `text`, `like_count`, `reply_count`, `repost_count`, `media_type`, `source`, `url`.

| Field | Type | Description |
|---|---|---|
| `id` | string | Stable ID: `threads:<post code>` |
| `code` | string | Post code, the last part of the post URL |
| `post_id` | string | Numeric post ID |
| `url` | string | Link to the post on threads.com |
| `username` | string | Author username, without @ |
| `full_name` | string | Author display name |
| `is_verified` | boolean | Whether the author has the verified badge |
| `profile_pic_url` | string | Author profile picture URL (expires after a few days) |
| `user_id` | string | Numeric author ID |
| `text` | string | Text of the post |
| `created_at` | string | When the post was published, UTC ISO 8601 |
| `language` | string | Language Threads detected in the text, ISO 639-1 |
| `like_count` | integer | Number of likes |
| `reply_count` | integer | Number of direct replies |
| `repost_count` | integer | Number of reposts |
| `quote_count` | integer | Number of quote posts |
| `media_type` | string | `text`, `image`, `video` or `carousel` |
| `images` | array | Image URLs (every slide of a carousel; video posts: the cover) |
| `videos` | array | Video URLs (best quality first one of each video) |
| `links` | array | Web links in the text and the link preview |
| `topic` | string | Topic tag the post was filed under |
| `is_reply` | boolean | Whether the post is a reply to another post |
| `reply_to_username` | string | Username of the author this post replies to |
| `reply_to_post_id` | string | Numeric ID of the post this one replies to |
| `quoted_post` | object | The post this one quotes: `{username, text}` |
| `source` | string | Which kind of input produced the row: `profile`, `search`, `post` or `reply` |
| `input` | string | The username, search query or post URL that produced the row |
| `position` | integer | Position of the post within its input, starting at 1 |
| `scraped_at` | string | When the row was scraped, UTC ISO 8601 |

## Price

Pay per result: $1.00 per 1,000 posts on the Apify Free plan, less on paid plans. No subscription; Apify bills the run to the user's account.

Store page, reviews and full documentation: [Threads Posts Scraper](https://apify.com/carabain-digital/threads-posts?fpr=4ijnom)

Guide with use cases, a tutorial and FAQ: [Threads Posts Scraper on data.carabaindigital.com](https://data.carabaindigital.com/actors/threads-posts/)
