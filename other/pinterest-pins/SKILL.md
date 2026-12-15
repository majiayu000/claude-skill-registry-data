---
name: pinterest-pins
description: "Scrape Pinterest pins (pinterest.com) by search keyword, board URL or profile: pin title, description, image, outbound link, saves, reactions, video, author and board. No login, no browser. Export to JSON, CSV or Excel. Runs the Apify Actor carabain-digital/pinterest-pins. Use for tasks like: Kitchen design pins from Pinterest; Export all pins of a Pinterest board."
---

# Pinterest Pins Scraper

Scrape Pinterest pins (pinterest.com) by search keyword, board URL or profile: pin title, description, image, outbound link, saves, reactions, video, author and board. No login, no browser. Export to JSON, CSV or Excel.

Runs on Apify as the Actor [`carabain-digital/pinterest-pins`](https://apify.com/carabain-digital/pinterest-pins?fpr=4ijnom), billed per result to the user's own Apify account.

## Setup

The user needs an Apify API token in `APIFY_TOKEN` ([console.apify.com/settings/integrations](https://console.apify.com/settings/integrations)). No Apify account yet? [Sign up free](https://console.apify.com/sign-up?fpr=4ijnom): no credit card needed, and the Free plan includes $5 of credit every month, enough for about 14,705 pins with this Actor.

## Run it

Apify API, waits for the run and returns the items (up to 5 minutes; for bigger runs start it with `POST /v2/acts/carabain-digital~pinterest-pins/runs` and read the dataset afterwards):

```bash
curl -X POST 'https://api.apify.com/v2/acts/carabain-digital~pinterest-pins/run-sync-get-dataset-items' \
  -H "Authorization: Bearer $APIFY_TOKEN" -H 'Content-Type: application/json' \
  -d '{"keywords": ["kitchen design"], "limit": 200}'
```

Python (`pip install apify-client`):

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("carabain-digital/pinterest-pins").call(run_input={'keywords': ['kitchen design'], 'limit': 200})
items = client.dataset(run["defaultDatasetId"]).list_items().items
```

MCP: add the Apify MCP server with this Actor as a tool: `https://mcp.apify.com/?actors=carabain-digital/pinterest-pins`.

## Input

| Field | Type | Description |
|---|---|---|
| `keywords` | array | Search Pinterest pins for each keyword and collect the results. Example: `kitchen design`, `wedding dress`, `vegan dinner`. |
| `startUrls` | array | Pinterest URLs copied from the browser. A board (`https://www.pinterest.com/bedbathbeyond/bedroom/`) gives all its pins, a profile (`https://www.pinterest.com/bedbathbeyond/`) the pins that user created, a search page (`https://www.pinterest.com/search/pins/?q=diy crafts`) the same as a keyword. Used in addition to the keywords. Format: `[{"url": "https://..."}]`. |
| `limit` | integer | Stop after this many pins in total, over all keywords and URLs. Example: `100`. Default: `100`. |

## Examples

**Kitchen design pins from Pinterest**: Scrape Pinterest (pinterest.com) pins for a search keyword: title, description, image, outbound link, saves, reactions, author and board. Swap the keyword for your niche, schedule it and export to JSON, CSV or Excel.

```json
{
  "keywords": [
    "kitchen design"
  ],
  "limit": 200
}
```

**Export all pins of a Pinterest board**: Export every pin of a Pinterest board or profile (pinterest.com): image URL, title, description, outbound link, saves, author. Paste board or profile URLs and download JSON, CSV or Excel.

```json
{
  "startUrls": [
    {
      "url": "https://www.pinterest.com/bedbathbeyond/bedroom/"
    }
  ],
  "limit": 150
}
```

## Output

One dataset item per result. Main fields: `image_url`, `title`, `author_username`, `saves`, `reactions`, `domain`, `found_by`, `url`.

| Field | Type | Description |
|---|---|---|
| `id` | string | Stable pin ID, `pinterest:<pin id>`. Pins found by search or on a board carry an anonymised `e1_...` id |
| `source` | string | Always `pinterest` |
| `url` | string | Pin page on pinterest.com |
| `title` | string | Pin title, null when the pin has none |
| `description` | string | Pin description (the caption the pinner wrote), null when empty |
| `alt_text` | string | Image description (Pinterest's alt text for the picture) |
| `image_url` | string | Full-size image URL (`originals`) |
| `image_width` | integer | Width of the full-size image in pixels |
| `image_height` | integer | Height of the full-size image in pixels |
| `thumbnail_url` | string | Small 236 px wide image URL |
| `is_video` | boolean | True for video pins |
| `video_url` | string | Largest video file URL of a video pin, otherwise null |
| `link` | string | Outbound link the pin points to (the product or article page), null when there is none |
| `domain` | string | Domain of the outbound link, for example `etsy.com` |
| `saves` | integer | Number of saves. Filled for profile and board pins and for most of them; null for pins found by search (Pinterest does not show it there) |
| `reactions` | integer | Number of reactions on the pin (0 when none) |
| `comments` | integer | Number of comments. Only filled when the source returns it, otherwise null |
| `author_username` | string | Username of the pinner |
| `author_name` | string | Display name of the pinner |
| `author_url` | string | Profile page of the pinner |
| `author_followers` | integer | Follower count of the pinner. Filled for search and profile pins, null for board pins |
| `author_verified` | boolean | True when the pinner is a verified merchant or identity |
| `board_name` | string | Name of the board the pin is saved on |
| `board_url` | string | Board page on pinterest.com |
| `created_at` | string | When the pin was created, UTC ISO 8601. Null for board pins |
| `is_promoted` | boolean | True for promoted (ad) pins |
| `found_by` | string | The keyword, profile username or `username/board` this pin came from |
| `scraped_at` | string | When this item was scraped, UTC ISO 8601 |

## Price

Pay per result: $0.34 per 1,000 pins on the Apify Free plan, less on paid plans. No subscription; Apify bills the run to the user's account.

Store page, reviews and full documentation: [Pinterest Pins Scraper](https://apify.com/carabain-digital/pinterest-pins?fpr=4ijnom)

Guide with use cases, a tutorial and FAQ: [Pinterest Pins Scraper on data.carabaindigital.com](https://data.carabaindigital.com/actors/pinterest-pins/)
