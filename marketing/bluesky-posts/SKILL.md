---
name: bluesky-posts
description: "Scrape public Bluesky posts from keyword searches, profiles and post links, with replies: text, date, likes, reposts, replies, quotes, hashtags, links, images, video and author. No login, no API key. JSON, CSV, Excel. Runs the Apify Actor carabain-digital/bluesky-posts. Use for tasks like: Search Bluesky for a keyword; Latest posts of Bluesky profiles."
---

# Bluesky Posts Scraper

Scrape public Bluesky posts from keyword searches, profiles and post links, with replies: text, date, likes, reposts, replies, quotes, hashtags, links, images, video and author. No login, no API key. JSON, CSV, Excel.

Runs on Apify as the Actor [`carabain-digital/bluesky-posts`](https://apify.com/carabain-digital/bluesky-posts?fpr=4ijnom), billed per result to the user's own Apify account.

## Setup

The user needs an Apify API token in `APIFY_TOKEN` ([console.apify.com/settings/integrations](https://console.apify.com/settings/integrations)). No Apify account yet? [Sign up free](https://console.apify.com/sign-up?fpr=4ijnom): no credit card needed, and the Free plan includes $5 of credit every month, enough for about 5,050 posts with this Actor.

## Run it

Apify API, waits for the run and returns the items (up to 5 minutes; for bigger runs start it with `POST /v2/acts/carabain-digital~bluesky-posts/runs` and read the dataset afterwards):

```bash
curl -X POST 'https://api.apify.com/v2/acts/carabain-digital~bluesky-posts/run-sync-get-dataset-items' \
  -H "Authorization: Bearer $APIFY_TOKEN" -H 'Content-Type: application/json' \
  -d '{"searchTerms": ["web scraping", "apify"], "sort": "latest", "maxPostsPerInput": 200}'
```

Python (`pip install apify-client`):

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("carabain-digital/bluesky-posts").call(run_input={'searchTerms': ['web scraping', 'apify'], 'sort': 'latest', 'maxPostsPerInput': 200})
items = client.dataset(run["defaultDatasetId"]).list_items().items
```

MCP: add the Apify MCP server with this Actor as a tool: `https://mcp.apify.com/?actors=carabain-digital/bluesky-posts`.

## Input

| Field | Type | Description |
|---|---|---|
| `searchTerms` | array | Keywords, hashtags or phrases to search Bluesky for, one per line. Examples: `web scraping`, `#ai`, `"open source"`, `from:bsky.app`. Searches go as far back as you set **Max posts per input**. |
| `profiles` | array | Handles or profile links, one per line. Examples: `bsky.app`, `@jay.bsky.social`, `https://bsky.app/profile/nytimes.com`. Newest first, back to the account's first post. |
| `postUrls` | array | Links to single posts, one per line. Example: `https://bsky.app/profile/bsky.app/post/3lqcrlppg3k2f`. Switch on **Replies** to get the replies too. |
| `includeReplies` | boolean | For every post URL also return all replies under it, nested ones included. Each reply is one more row and one more charge. Default: `false`. |
| `sort` | string | `latest` is newest first and goes as deep as **Max posts per input**; `top` is Bluesky's ranking, at most 100 posts per search. Values: `latest`, `top`. Default: `"latest"`. |
| `profileFilter` | string | Which posts of a profile to read. Replies to other people are only in `Posts and replies`. Values: `posts_no_replies`, `posts_with_replies`, `posts_and_author_threads`. Default: `"posts_no_replies"`. |
| `includeReposts` | boolean | A profile's reposts of other people's posts are rows too (`is_repost` true, `reposted_by` set). Switch off to get only the profile's own posts. Default: `true`. |
| `since` | string | Only posts from this date on. Example: `2026-12-01` or `2026-12-01T08:00:00Z` (UTC). Empty for no limit. |
| `until` | string | Only posts up to this date (a bare date includes that whole day). Example: `2026-12-07`. Empty for no limit. |
| `lang` | string | Only posts tagged with this language, ISO 639-1. Example: `en`, `nl`. Empty for all languages. |
| `maxPostsPerInput` | integer | Stops each search or profile after this many posts. Example: `500`. A post URL gives its post plus replies up to this number. Default: `50`. |
| `limit` | integer | Cap for the whole run, `0` for none. Default: `0`. |

## Examples

**Search Bluesky for a keyword**: The newest public Bluesky posts that match a keyword (web scraping, apify), with author, text, date and like, repost and reply counts. Replace the keywords with your own brand, topic or hashtag. Export to JSON, CSV or Excel.

```json
{
  "searchTerms": [
    "web scraping",
    "apify"
  ],
  "sort": "latest",
  "maxPostsPerInput": 200
}
```

**Latest posts of Bluesky profiles**: The newest posts of @nytimes.com and @npr.org with text, date, likes, reposts, replies, images, video and links. Replace the handles with any public Bluesky profiles. Export to JSON, CSV or Excel.

```json
{
  "profiles": [
    "@nytimes.com",
    "@npr.org"
  ],
  "maxPostsPerInput": 100
}
```

## Output

One dataset item per result. Main fields: `author_handle`, `created_at`, `text`, `like_count`, `reply_count`, `repost_count`, `media_type`, `source`, `url`.

| Field | Type | Description |
|---|---|---|
| `id` | string | Stable ID: `bluesky:<author DID>/<post key>` |
| `uri` | string | AT-protocol URI of the post |
| `cid` | string | Content ID of this version of the post |
| `url` | string | Link to the post on bsky.app |
| `text` | string | Text of the post |
| `created_at` | string | When the post was published, UTC ISO 8601 |
| `author_handle` | string | Author handle |
| `author_name` | string | Author display name |
| `author_did` | string | Author DID, stable even when the handle changes |
| `author_avatar` | string | Author profile picture URL |
| `reply_count` | integer | Number of replies |
| `repost_count` | integer | Number of reposts |
| `like_count` | integer | Number of likes |
| `quote_count` | integer | Number of quote posts |
| `bookmark_count` | integer | Number of bookmarks |
| `languages` | array | Language codes the author tagged the post with |
| `hashtags` | array | Hashtags of the post, without `#` |
| `mentions` | array | Handles mentioned in the post, without `@` |
| `links` | array | Web links in the post and its link card |
| `media_type` | string | `text`, `image`, `video` or `link` (link card) |
| `images` | array | Full-size image URLs |
| `video` | string | Video playlist URL (HLS) |
| `external` | object | Link card: `{url, title, description, thumb}` |
| `quoted_uri` | string | AT URI of the post this one quotes |
| `reply_parent_uri` | string | AT URI of the post this one replies to |
| `reply_root_uri` | string | AT URI of the first post of the thread |
| `is_reply` | boolean | Whether the post is a reply |
| `is_repost` | boolean | Whether the profile reposted this post (profile inputs): the author is then the original author |
| `reposted_by` | string | Handle of the profile that reposted it |
| `reposted_at` | string | When it was reposted, UTC ISO 8601 |
| `source` | string | Which kind of input produced the row: `profile`, `search`, `post` or `reply` |
| `input` | string | The profile, search term or post URL that produced the row |
| `position` | integer | Position of the post within its input, starting at 1 |
| `scraped_at` | string | When the row was scraped, UTC ISO 8601 |

## Price

Pay per result: $0.99 per 1,000 posts on the Apify Free plan, less on paid plans. No subscription; Apify bills the run to the user's account.

Store page, reviews and full documentation: [Bluesky Posts Scraper](https://apify.com/carabain-digital/bluesky-posts?fpr=4ijnom)

Guide with use cases, a tutorial and FAQ: [Bluesky Posts Scraper on data.carabaindigital.com](https://data.carabaindigital.com/actors/bluesky-posts/)
