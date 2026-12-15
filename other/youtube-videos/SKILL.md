---
name: youtube-videos
description: "Scrape YouTube videos from search results, channels (videos, Shorts, live streams), playlists and video links: title, channel, views, duration, date, thumbnail. Optional likes, description and tags. No login, no API key. JSON, CSV, Excel. Runs the Apify Actor carabain-digital/youtube-videos. Use for tasks like: Most viewed YouTube videos of a search; Latest videos of a YouTube channel."
---

# YouTube Videos Scraper

Scrape YouTube videos from search results, channels (videos, Shorts, live streams), playlists and video links: title, channel, views, duration, date, thumbnail. Optional likes, description and tags. No login, no API key. JSON, CSV, Excel.

Runs on Apify as the Actor [`carabain-digital/youtube-videos`](https://apify.com/carabain-digital/youtube-videos?fpr=4ijnom), billed per result to the user's own Apify account.

## Setup

The user needs an Apify API token in `APIFY_TOKEN` ([console.apify.com/settings/integrations](https://console.apify.com/settings/integrations)). No Apify account yet? [Sign up free](https://console.apify.com/sign-up?fpr=4ijnom): no credit card needed, and the Free plan includes $5 of credit every month, enough for about 10,000 videos with this Actor.

## Run it

Apify API, waits for the run and returns the items (up to 5 minutes; for bigger runs start it with `POST /v2/acts/carabain-digital~youtube-videos/runs` and read the dataset afterwards):

```bash
curl -X POST 'https://api.apify.com/v2/acts/carabain-digital~youtube-videos/run-sync-get-dataset-items' \
  -H "Authorization: Bearer $APIFY_TOKEN" -H 'Content-Type: application/json' \
  -d '{"searchQueries": ["python tutorial"], "maxResults": 100, "searchSort": "viewCount", "searchUploadDate": "year", "searchType": "videos"}'
```

Python (`pip install apify-client`):

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("carabain-digital/youtube-videos").call(run_input={'searchQueries': ['python tutorial'], 'maxResults': 100, 'searchSort': 'viewCount', 'searchUploadDate': 'year', 'searchType': 'videos'})
items = client.dataset(run["defaultDatasetId"]).list_items().items
```

MCP: add the Apify MCP server with this Actor as a tool: `https://mcp.apify.com/?actors=carabain-digital/youtube-videos`.

## Input

| Field | Type | Description |
|---|---|---|
| `searchQueries` | array | Keywords to search on YouTube, one per line. Examples: `python tutorial`, `lofi hip hop`, `best pizza in rome`. Each query returns its own list of videos, up to Max videos per search or URL. |
| `startUrls` | array | YouTube links, one per line. Channels: `https://www.youtube.com/@MrBeast` (add `/shorts` or `/streams` for those tabs), `/channel/UC...`, `/c/name`. Playlists: `https://www.youtube.com/playlist?list=PL...`. Single videos: `https://www.youtube.com/watch?v=dQw4w9WgXcQ`, `https://youtu.be/...`, `https://www.youtube.com/shorts/...`. |
| `maxResults` | integer | Stop after this many videos for each search query, channel tab or playlist. Example: `200`. A channel tab or playlist ends where the channel does; a search ends after about 500-1,000 results. Default: `50`. |
| `limit` | integer | Cap on the whole run across all searches and URLs. `0` means no cap. Example: `1000`. Use it with Maximum cost per run to bound the spend. Default: `0`. |
| `channelTab` | string | Which tab to read for channel URLs that do not name one. A URL that ends in `/shorts` or `/streams` always uses that tab. Newest first. Values: `videos`, `shorts`, `streams`. Default: `"videos"`. |
| `searchSort` | string | How YouTube orders search results. `Relevance` is YouTube's own ranking. YouTube's sort by upload date does not work for scrapers: use the Search upload date filter instead. Values: `relevance`, `viewCount`, `rating`. Default: `"relevance"`. |
| `searchUploadDate` | string | Only search results uploaded within this period. Combine with `View count` to get the most viewed videos of the week. Values: `any`, `hour`, `today`, `week`, `month`, `year`. Default: `"any"`. |
| `searchType` | string | `All` includes the Shorts that YouTube mixes into search results (they have views but no channel or exact date). `Videos only` leaves them out. Values: `all`, `videos`. Default: `"all"`. |
| `includeDetails` | boolean | Also open every video's page: exact publish date, full description, keywords, category, likes, comment count and exact view count. Adds $1.00 per 1,000 videos on top of the base price, and one extra request per video (about 10 videos per second). Single video URLs always include these for free. Default: `false`. |

## Examples

**Most viewed YouTube videos of a search**: The 100 most viewed YouTube videos for a search from the last year, with channel, views, length and date. Replace the query with any keyword. Export to JSON, CSV or Excel.

```json
{
  "searchQueries": [
    "python tutorial"
  ],
  "maxResults": 100,
  "searchSort": "viewCount",
  "searchUploadDate": "year",
  "searchType": "videos"
}
```

**Latest videos of a YouTube channel**: The 50 newest videos of two YouTube channels with views, length and upload age, for competitor tracking. Replace the URLs with any channels, or add /shorts or /streams. Export to JSON, CSV or Excel.

```json
{
  "startUrls": [
    "https://www.youtube.com/@MrBeast/videos",
    "https://www.youtube.com/@LofiGirl/videos"
  ],
  "maxResults": 50
}
```

## Output

One dataset item per result. Main fields: `title`, `channelName`, `views`, `durationText`, `publishedText`, `isShort`, `isLive`, `input`, `url`.

| Field | Type | Description |
|---|---|---|
| `id` | string | Stable ID: `youtube:<video id>` |
| `videoId` | string | YouTube video ID |
| `url` | string | Video URL (a `/shorts/` URL for Shorts) |
| `title` | string | Video title |
| `channelName` | string | Channel name (not in Shorts found by a search) |
| `channelId` | string | Channel ID |
| `channelUrl` | string | Channel URL |
| `channelHandle` | string | Channel handle with the @, when the channel has one |
| `views` | integer | View count. Exact in search results and with Full details; rounded (`118M` becomes 118000000) in channel tabs and playlists; null for live and upcoming streams (their total views with Full details) |
| `viewsText` | string | Views as YouTube shows them (`49,676,520 views`, `118M`, `7,679 watching`) |
| `durationSeconds` | integer | Length in seconds (null for live streams and for Shorts without Full details) |
| `durationText` | string | Length as shown (`4:26:52`) |
| `publishedText` | string | When it was published, as YouTube says it (`8 years ago`, `Streamed 4 years ago`) |
| `publishedAt` | string | Exact publish date and time (ISO 8601 with offset). Only with Full details and for single video URLs |
| `thumbnail` | string | Thumbnail image URL |
| `description` | string | Description: a short snippet in search results, the full text with Full details |
| `keywords` | array | Video tags (Full details only) |
| `category` | string | YouTube category (Full details only) |
| `likes` | integer | Like count (Full details only; null when the channel hides likes) |
| `commentCount` | integer | Comment count, rounded by YouTube (Full details only) |
| `isShort` | boolean | The video is a YouTube Short |
| `isLive` | boolean | The video is live right now |
| `badges` | array | Badges YouTube shows on search results (`CC`, `4K`, `New`) |
| `source` | string | Where the video came from: `search`, `channel`, `playlist` or `video` |
| `input` | string | The search query or URL this video came from |
| `position` | integer | Position within its search, channel tab or playlist (1 = first) |
| `playlistId` | string | Playlist ID (playlist inputs only) |
| `playlistTitle` | string | Playlist title (playlist inputs only) |
| `scrapedAt` | string | When the row was scraped, UTC ISO 8601 |

## Price

Pay per result: $0.50 per 1,000 videos on the Apify Free plan, less on paid plans. No subscription; Apify bills the run to the user's account.
- Full details: $1.00 per 1,000. One video enriched with its watch page: exact publish date, full description, keywords, category, likes, comment count and exact view count.

Store page, reviews and full documentation: [YouTube Videos Scraper](https://apify.com/carabain-digital/youtube-videos?fpr=4ijnom)

Guide with use cases, a tutorial and FAQ: [YouTube Videos Scraper on data.carabaindigital.com](https://data.carabaindigital.com/actors/youtube-videos/)
