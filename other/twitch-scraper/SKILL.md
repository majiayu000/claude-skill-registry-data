---
name: twitch-scraper
description: "Scrape Twitch without login: channel profiles with followers and live status, live streams of any category or the top list, top categories, clips and past videos (VODs) per channel. One row per channel, stream, game, clip or video. JSON, CSV, Excel. Runs the Apify Actor carabain-digital/twitch-scraper. Use for tasks like: Twitch channel profiles with followers and live status; Live streams of a Twitch category by viewers; Top Twitch streams and categories right now; Most viewed Twitch clips of a channel; Past broadcasts (VODs) of a Twitch channel."
---

# Twitch Scraper: Channels, Streams, Clips

Scrape Twitch without login: channel profiles with followers and live status, live streams of any category or the top list, top categories, clips and past videos (VODs) per channel. One row per channel, stream, game, clip or video. JSON, CSV, Excel.

Runs on Apify as the Actor [`carabain-digital/twitch-scraper`](https://apify.com/carabain-digital/twitch-scraper?fpr=4ijnom), billed per result to the user's own Apify account.

## Setup

The user needs an Apify API token in `APIFY_TOKEN` ([console.apify.com/settings/integrations](https://console.apify.com/settings/integrations)). No Apify account yet? [Sign up free](https://console.apify.com/sign-up?fpr=4ijnom): no credit card needed, and the Free plan includes $5 of credit every month, enough for about 2,777 channel, stream, category, clip or videos with this Actor.

## Run it

Apify API, waits for the run and returns the items (up to 5 minutes; for bigger runs start it with `POST /v2/acts/carabain-digital~twitch-scraper/runs` and read the dataset afterwards):

```bash
curl -X POST 'https://api.apify.com/v2/acts/carabain-digital~twitch-scraper/run-sync-get-dataset-items' \
  -H "Authorization: Bearer $APIFY_TOKEN" -H 'Content-Type: application/json' \
  -d '{"channels": ["shroud", "hasanabi", "jynxzi", "kaicenat"], "maxItems": 10}'
```

Python (`pip install apify-client`):

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("carabain-digital/twitch-scraper").call(run_input={'channels': ['shroud', 'hasanabi', 'jynxzi', 'kaicenat'], 'maxItems': 10})
items = client.dataset(run["defaultDatasetId"]).list_items().items
```

MCP: add the Apify MCP server with this Actor as a tool: `https://mcp.apify.com/?actors=carabain-digital/twitch-scraper`.

## Input

| Field | Type | Description |
|---|---|---|
| `channels` | array | Channel logins or twitch.tv links, one per line: `shroud`, `https://www.twitch.tv/hasanabi` or `https://www.twitch.tv/shroud/videos`. Each gives one channel row (followers, live status, current stream); a `/clips` or `/videos` link also adds that channel's clips or videos. |
| `categories` | array | Category names or directory links, one per line: `Just Chatting`, `League of Legends` or `https://www.twitch.tv/directory/category/fortnite`. Each returns the category's live streams by viewers. |
| `includeTopStreams` | boolean | Also return the most watched live streams on Twitch right now (all categories). Default: `false`. |
| `includeTopGames` | boolean | Also return the most watched categories (games) right now, with viewers, live channels and followers. Default: `false`. |
| `includeClips` | boolean | Add each channel's most viewed clips (up to 100) for the clip period below. Default: `false`. |
| `clipsPeriod` | string | Which clips count: the most viewed of this period. Example: `LAST_WEEK`. Values: `ALL_TIME`, `LAST_MONTH`, `LAST_WEEK`, `LAST_DAY`. Default: `"LAST_WEEK"`. |
| `includeVideos` | boolean | Add each channel's past broadcasts or highlights (up to 100 per video type), newest first or most viewed first. Default: `false`. |
| `videoType` | string | Which videos to return. Past broadcasts are the full VODs. Values: `ARCHIVE`, `HIGHLIGHT`, `UPLOAD`, `ALL`. Default: `"ARCHIVE"`. |
| `videoSort` | string | Order of the videos (and which 100 you get for channels with more). Values: `TIME`, `VIEWS`. Default: `"TIME"`. |
| `languages` | array | Optional broadcast language filter for live stream lists, as two-letter codes, one per line: `EN`, `DE`, `JA`. Empty means all languages. |
| `maxItems` | integer | Stops each list after this many rows: streams of a category, clips, videos, top streams, top categories (a channel's own row comes on top). Example: `100`. Twitch lists 30 streams per call, so above 30 the Actor merges its language lists (about 28 per language); clips, videos (per type) and top categories stop at 100. Default: `30`. |

## Examples

**Twitch channel profiles with followers and live status**: Followers, partner status, bio, last broadcast and the current stream of Twitch channels. Replace the logins with your own list.

```json
{
  "channels": [
    "shroud",
    "hasanabi",
    "jynxzi",
    "kaicenat"
  ],
  "maxItems": 10
}
```

**Live streams of a Twitch category by viewers**: Who is live in a category right now, with title, viewers, language, tags and start time. Prefilled with Just Chatting; set any category and a language.

```json
{
  "categories": [
    "Just Chatting"
  ],
  "maxItems": 100
}
```

**Top Twitch streams and categories right now**: The most watched live streams and categories on Twitch right now with viewers, followers and live channel counts. Schedule it to track the top.

```json
{
  "includeTopStreams": true,
  "includeTopGames": true,
  "maxItems": 30
}
```

**Most viewed Twitch clips of a channel**: The most viewed clips of Twitch channels for a period, with views, duration, curator, game and link. Replace the channels with your own.

```json
{
  "channels": [
    "shroud"
  ],
  "includeClips": true,
  "clipsPeriod": "LAST_MONTH",
  "maxItems": 100
}
```

**Past broadcasts (VODs) of a Twitch channel**: A channel's past broadcasts with title, views, length, game and publish date, newest first. Switch to most viewed or highlights in the input.

```json
{
  "channels": [
    "shroud"
  ],
  "includeVideos": true,
  "videoType": "ARCHIVE",
  "videoSort": "TIME",
  "maxItems": 100
}
```

## Output

One dataset item per result. Main fields: `type`, `title`, `displayName`, `gameName`, `viewers`, `followers`, `views`, `createdAt`, `url`.

| Field | Type | Description |
|---|---|---|
| `id` | string | Stable ID: `twitch:<type>:<id>` |
| `source` | string | Always `twitch` |
| `type` | string | `channel`, `stream`, `game`, `clip` or `video` |
| `url` | string | Link on twitch.tv (channel, stream = the channel, category, clip or video) |
| `title` | string | Stream title, clip title, video title or category name |
| `login` | string | Channel login (clips, videos and streams: the channel they belong to) |
| `displayName` | string | Channel display name |
| `channelId` | string | Twitch user id of the channel |
| `description` | string | Channel bio (channel rows) |
| `followers` | integer | Channel followers, or followers of a category (game rows) |
| `isPartner` | boolean | Twitch Partner (channel rows) |
| `isAffiliate` | boolean | Twitch Affiliate (channel rows) |
| `profileImageUrl` | string | Channel profile picture, 300 px |
| `bannerImageUrl` | string | Channel banner (channel rows) |
| `createdAt` | string | Channel rows: account creation. Clips and videos: when they were created or published |
| `lastBroadcastAt` | string | Start of the channel's last broadcast (channel rows) |
| `lastBroadcastTitle` | string | Title of that broadcast (channel rows) |
| `isLive` | boolean | Live right now (channel and stream rows) |
| `viewers` | integer | Current viewers of the live stream, or of the whole category (game rows) |
| `gameId` | string | Category id of the stream, clip or video |
| `gameName` | string | Category the stream, clip or video is in (offline channels: the last broadcast's) |
| `gameSlug` | string | Category slug, as in twitch.tv/directory/category/<slug> |
| `language` | string | Broadcast language of the stream, clip or video |
| `tags` | array | Stream tags (channel and stream rows) or category tags (game rows) |
| `startedAt` | string | When the live stream started |
| `thumbnailUrl` | string | Stream preview, clip or video thumbnail, or category box art |
| `durationSeconds` | integer | Clip or video length in seconds |
| `views` | integer | Clip or video view count |
| `curator` | string | Clip rows: display name of the viewer who made the clip |
| `curatorLogin` | string | Clip rows: that viewer's login |
| `videoType` | string | Video rows: `ARCHIVE` (past broadcast), `HIGHLIGHT` or `UPLOAD` |
| `broadcastersCount` | integer | Game rows: channels live in the category |
| `inputUrl` | string | The channel, category or list this row came from |
| `position` | integer | Position within that input |
| `scraped_at` | string | UTC time of the request |

## Price

Pay per result: $1.80 per 1,000 channel, stream, category, clip or videos on the Apify Free plan, less on paid plans. No subscription; Apify bills the run to the user's account.

Store page, reviews and full documentation: [Twitch Scraper: Channels, Streams, Clips](https://apify.com/carabain-digital/twitch-scraper?fpr=4ijnom)

Guide with use cases, a tutorial and FAQ: [Twitch Scraper: Channels, Streams, Clips on data.carabaindigital.com](https://data.carabaindigital.com/actors/twitch-scraper/)
