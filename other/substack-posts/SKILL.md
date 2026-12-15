---
name: substack-posts
description: "Scrape Substack without login: posts of any newsletter (or search all of Substack by keyword) with author, date, likes, comments count and paywall flag, optional full text and comments. Public API, no cookies. JSON, CSV, Excel. Runs the Apify Actor carabain-digital/substack-posts. Use for tasks like: Latest posts of a Substack newsletter; Search Substack posts by keyword; Substack posts with full text; Substack posts with their comments."
---

# Substack Scraper: Posts, Comments & Search

Scrape Substack without login: posts of any newsletter (or search all of Substack by keyword) with author, date, likes, comments count and paywall flag, optional full text and comments. Public API, no cookies. JSON, CSV, Excel.

Runs on Apify as the Actor [`carabain-digital/substack-posts`](https://apify.com/carabain-digital/substack-posts?fpr=4ijnom), billed per result to the user's own Apify account.

## Setup

The user needs an Apify API token in `APIFY_TOKEN` ([console.apify.com/settings/integrations](https://console.apify.com/settings/integrations)). No Apify account yet? [Sign up free](https://console.apify.com/sign-up?fpr=4ijnom): no credit card needed, and the Free plan includes $5 of credit every month, enough for about 18,518 substack post or comments with this Actor.

## Run it

Apify API, waits for the run and returns the items (up to 5 minutes; for bigger runs start it with `POST /v2/acts/carabain-digital~substack-posts/runs` and read the dataset afterwards):

```bash
curl -X POST 'https://api.apify.com/v2/acts/carabain-digital~substack-posts/run-sync-get-dataset-items' \
  -H "Authorization: Bearer $APIFY_TOKEN" -H 'Content-Type: application/json' \
  -d '{"startUrls": ["https://www.lennysnewsletter.com"], "maxItems": 50}'
```

Python (`pip install apify-client`):

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("carabain-digital/substack-posts").call(run_input={'startUrls': ['https://www.lennysnewsletter.com'], 'maxItems': 50})
items = client.dataset(run["defaultDatasetId"]).list_items().items
```

MCP: add the Apify MCP server with this Actor as a tool: `https://mcp.apify.com/?actors=carabain-digital/substack-posts`.

## Input

| Field | Type | Description |
|---|---|---|
| `startUrls` | array | One per line: a newsletter link (`https://www.lennysnewsletter.com`, `https://stratechery.substack.com`), just its name (`stratechery`), a post link (`https://www.lennysnewsletter.com/p/some-post`, `https://substack.com/@lenny/p-222701104`) or a profile (`@lenny`, `https://substack.com/@lenny`). A newsletter gives its posts, newest first; a post link gives that one post. |
| `searchQueries` | array | Optional keywords, one per line, searched across all of Substack: `artificial intelligence`, `climate policy`. Each returns the best matching posts of any newsletter. Example: `product management`. |
| `maxItems` | integer | Stops each newsletter and each keyword after this many posts. Example: `100`. Comments come on top of this and are charged as rows. Default: `25`. |
| `sort` | string | How a newsletter's posts are ordered. Keyword searches always return the best match first. Values: `new`, `top`. Default: `"new"`. |
| `publishedAfter` | string | Optional date `YYYY-MM-DD`: skip older posts. Example: `2026-01-01`. |
| `includeContent` | boolean | Add the post text as plain text (`content`) and HTML (`contentHtml`). Paywalled posts return the free preview only. One extra request per post, charged as an add-on. Default: `false`. |
| `includeComments` | boolean | Also return the comments of each post as extra rows with `type: comment` (author, text, likes, reply depth). Each comment is charged as a row. Some paid newsletters hide comments from non-subscribers. Default: `false`. |
| `maxCommentsPerPost` | integer | Cap of comments (replies included) per post when comments are on. Example: `50`. Default: `100`. |

## Examples

**Latest posts of a Substack newsletter**: The newest posts of a newsletter with author, date, likes, comment count and paywall flag. Replace the link with your own newsletter.

```json
{
  "startUrls": [
    "https://www.lennysnewsletter.com"
  ],
  "maxItems": 50
}
```

**Search Substack posts by keyword**: The best matching Substack posts for keywords across all newsletters, with newsletter, author, date and likes. Replace the keywords with your own.

```json
{
  "searchQueries": [
    "artificial intelligence"
  ],
  "maxItems": 50
}
```

**Substack posts with full text**: Posts of a free newsletter with the whole article as text and HTML, ready for AI or analysis. Paywalled posts return their free preview.

```json
{
  "startUrls": [
    "https://astralcodexten.substack.com"
  ],
  "includeContent": true,
  "maxItems": 20
}
```

**Substack posts with their comments**: Posts of a newsletter plus every comment and reply as its own row, with author, text and likes. Replace the link with your own.

```json
{
  "startUrls": [
    "https://astralcodexten.substack.com"
  ],
  "includeComments": true,
  "maxCommentsPerPost": 50,
  "maxItems": 5
}
```

## Output

One dataset item per result. Main fields: `title`, `publicationName`, `authors`, `publishedAt`, `audience`, `isPaywalled`, `likes`, `commentCount`, `wordcount`, `url`.

| Field | Type | Description |
|---|---|---|
| `id` | string | Stable ID: `substack:post:<id>` or `substack:comment:<id>` |
| `source` | string | Always `substack` |
| `type` | string | `post` or `comment` |
| `url` | string | Post link on the publication (a comment: the post link plus `/comment/<id>`) |
| `title` | string | Post title (a comment: the title of its post) |
| `subtitle` | string | Post subtitle |
| `slug` | string | Post slug |
| `postId` | integer | Substack post id (a comment: the id of its post) |
| `postType` | string | `newsletter`, `podcast`, `thread` or `video` |
| `publishedAt` | string | Publication time (UTC ISO); for a comment its posting time |
| `audience` | string | `everyone` (free) or `only_paid`, `founding` (paid) |
| `isPaywalled` | boolean | True when the post is for paid subscribers: you get the preview and the free part of the text |
| `authors` | array | Post authors |
| `authorHandles` | array | Substack handles of the authors |
| `publicationId` | integer | Publication id |
| `publicationName` | string | Newsletter name |
| `publicationUrl` | string | Newsletter base URL |
| `publicationAuthor` | string | Newsletter owner (publication metadata, publication inputs only) |
| `publicationSubscribers` | string | Subscriber count as Substack shows it (publication inputs only) |
| `likes` | integer | Likes (hearts) on the post or comment |
| `commentCount` | integer | Comments on the post |
| `restacks` | integer | Restacks (reshares) |
| `wordcount` | integer | Words in the full post, also when only the preview is returned |
| `coverImage` | string | Cover image URL |
| `tags` | array | Post tags |
| `preview` | string | First lines of the post (about 200 characters) |
| `podcastUrl` | string | Audio file of a podcast post |
| `content` | string | Full text as plain text (only with `includeContent`; the preview for paywalled posts) |
| `contentHtml` | string | Full text as HTML (only with `includeContent`) |
| `text` | string | Comment text (comment rows) |
| `parentId` | integer | Id of the comment this one replies to; null for top-level comments |
| `depth` | integer | Reply depth of a comment, 0 for top-level |
| `authorName` | string | Comment author name |
| `authorHandle` | string | Comment author handle |
| `inputUrl` | string | The start URL or search keyword this row came from |
| `position` | integer | Place in that input's list (a comment: its post's place) |
| `scraped_at` | string | Scrape time (UTC ISO) |

## Price

Pay per result: $0.27 per 1,000 substack post or comments on the Apify Free plan, less on paid plans. No subscription; Apify bills the run to the user's account.
- Full text: $0.27 per 1,000. Charged per post whose text was fetched with Full text switched on (plain text and HTML).

Store page, reviews and full documentation: [Substack Scraper: Posts, Comments & Search](https://apify.com/carabain-digital/substack-posts?fpr=4ijnom)

Guide with use cases, a tutorial and FAQ: [Substack Scraper: Posts, Comments & Search on data.carabaindigital.com](https://data.carabaindigital.com/actors/substack-posts/)
