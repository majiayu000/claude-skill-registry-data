---
name: songlink-links
description: "Paste track or album URLs from Spotify, YouTube, Deezer, TIDAL or Amazon Music and get the matching links on other platforms from Songlink / Odesli, plus title, artist, artwork, ISRC, duration and release date. Optional Odesli API key for the full platform list. Runs the Apify Actor carabain-digital/songlink-links. Use for tasks like: Spotify track to Deezer, TIDAL and Amazon Music links; Spotify albums to links on other music platforms."
---

# Songlink Music Links, Spotify to Apple Music

Paste track or album URLs from Spotify, YouTube, Deezer, TIDAL or Amazon Music and get the matching links on other platforms from Songlink / Odesli, plus title, artist, artwork, ISRC, duration and release date. Optional Odesli API key for the full platform list.

Runs on Apify as the Actor [`carabain-digital/songlink-links`](https://apify.com/carabain-digital/songlink-links?fpr=4ijnom), billed per result to the user's own Apify account.

## Setup

The user needs an Apify API token in `APIFY_TOKEN` ([console.apify.com/settings/integrations](https://console.apify.com/settings/integrations)). No Apify account yet? [Sign up free](https://console.apify.com/sign-up?fpr=4ijnom): no credit card needed, and the Free plan includes $5 of credit every month, enough for about 10,000 music link sets with this Actor.

## Run it

Apify API, waits for the run and returns the items (up to 5 minutes; for bigger runs start it with `POST /v2/acts/carabain-digital~songlink-links/runs` and read the dataset afterwards):

```bash
curl -X POST 'https://api.apify.com/v2/acts/carabain-digital~songlink-links/run-sync-get-dataset-items' \
  -H "Authorization: Bearer $APIFY_TOKEN" -H 'Content-Type: application/json' \
  -d '{"urls": ["https://open.spotify.com/track/3n3Ppam7vgaVa1iaRUc9Lp", "https://www.youtube.com/watch?v=gGdGFtwCNBE", "https://www.deezer.com/track/953097"]}'
```

Python (`pip install apify-client`):

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("carabain-digital/songlink-links").call(run_input={'urls': ['https://open.spotify.com/track/3n3Ppam7vgaVa1iaRUc9Lp', 'https://www.youtube.com/watch?v=gGdGFtwCNBE', 'https://www.deezer.com/track/953097']})
items = client.dataset(run["defaultDatasetId"]).list_items().items
```

MCP: add the Apify MCP server with this Actor as a tool: `https://mcp.apify.com/?actors=carabain-digital/songlink-links`.

## Input

| Field | Type | Description |
|---|---|---|
| `urls` | array | Links to a song or album on a music platform, one per line. Examples: `https://open.spotify.com/track/3n3Ppam7vgaVa1iaRUc9Lp`, `https://www.youtube.com/watch?v=gGdGFtwCNBE`, `https://www.deezer.com/track/953097`, `https://listen.tidal.com/track/26794044`, `https://open.spotify.com/album/4OHNH3sDzIxnmUADXzv2kT`. Without an API key, Apple Music and iTunes links are not accepted by Songlink (use another platform's link for the same track). Up to 1000 per run; links Songlink does not know are skipped and logged. |
| `apiKey` | string | Your own key for the Odesli (Songlink) API, which Odesli gives out on request: email developers@song.link. Leave empty to use the free route, which returns the source link plus the platforms Odesli resolves publicly (Pandora, Deezer, Amazon Music, TIDAL, Napster, Yandex, Boomplay, Anghami and more). Example: `00000000-0000-0000-0000-000000000000`. |
| `country` | string | Two-letter country code of the store the links should open in, used only together with an API key. Example: `NL`. Without a key each link carries the country Songlink matched it in (`countries` field). Default: `"US"`. |
| `limit` | integer | Stop after this many resolved tracks or albums. Example: `50`. Leave empty to resolve every URL. |

## Examples

**Spotify track to Deezer, TIDAL and Amazon Music links**: Give a Spotify, YouTube and Deezer link of the same song and get its title, artist, artwork, ISRC, duration and the matching links on Deezer, TIDAL, Amazon Music, Pandora, Napster, Yandex, Boomplay and Anghami. Export to JSON, CSV or Excel.

```json
{
  "urls": [
    "https://open.spotify.com/track/3n3Ppam7vgaVa1iaRUc9Lp",
    "https://www.youtube.com/watch?v=gGdGFtwCNBE",
    "https://www.deezer.com/track/953097"
  ]
}
```

**Spotify albums to links on other music platforms**: Match Spotify album URLs to the same album on Deezer, TIDAL, Amazon Music, Napster, Yandex and more, with title, artist, cover art and release date. Paste your own album URLs to build a cross-platform catalog. Export to JSON, CSV or Excel.

```json
{
  "urls": [
    "https://open.spotify.com/album/4OHNH3sDzIxnmUADXzv2kT",
    "https://open.spotify.com/album/2noRn2Aes5aoNVsU6iWThc"
  ]
}
```

## Output

One dataset item per result. Main fields: `title`, `artist`, `type`, `isrc`, `spotify_url`, `apple_music_url`, `youtube_url`, `deezer_url`, `tidal_url`, `amazon_music_url`, `page_url`.

| Field | Type | Description |
|---|---|---|
| `id` | string | Stable ID, `songlink:<input platform>:<platform id>` |
| `input_url` | string | The URL you gave |
| `page_url` | string | The song.link page that shows every platform |
| `type` | string | `track` or `album` |
| `title` | string | Track or album title |
| `artist` | string | Artist name |
| `artwork_url` | string | Cover art URL |
| `artwork_width` | integer | Cover art width in pixels |
| `isrc` | string | ISRC of the track when the page shows it (tracks from Spotify, Deezer, TIDAL input) |
| `duration_ms` | integer | Track length in milliseconds |
| `release_date` | string | Release date, YYYY-MM-DD |
| `explicit` | boolean | Explicit flag when known |
| `source_platform` | string | Platform of the input URL |
| `platform_count` | integer | Number of platforms with a link |
| `links` | object | Platform key to URL, only the platforms that matched |
| `countries` | object | Platform key to the store country the link was matched in |
| `data_source` | string | `page` (free song.link page) or `api` (Odesli API key) |
| `scraped_at` | string | UTC time of the lookup |
| `spotify_url` | string | Link on spotify, null when not matched |
| `apple_music_url` | string | Link on appleMusic, null when not matched |
| `youtube_url` | string | Link on youtube, null when not matched |
| `youtube_music_url` | string | Link on youtubeMusic, null when not matched |
| `pandora_url` | string | Link on pandora, null when not matched |
| `deezer_url` | string | Link on deezer, null when not matched |
| `soundcloud_url` | string | Link on soundcloud, null when not matched |
| `amazon_music_url` | string | Link on amazonMusic, null when not matched |
| `tidal_url` | string | Link on tidal, null when not matched |
| `napster_url` | string | Link on napster, null when not matched |
| `yandex_url` | string | Link on yandex, null when not matched |
| `spinrilla_url` | string | Link on spinrilla, null when not matched |
| `audius_url` | string | Link on audius, null when not matched |
| `audiomack_url` | string | Link on audiomack, null when not matched |
| `boomplay_url` | string | Link on boomplay, null when not matched |
| `anghami_url` | string | Link on anghami, null when not matched |
| `bandcamp_url` | string | Link on bandcamp, null when not matched |
| `itunes_url` | string | Link on itunes, null when not matched |
| `amazon_store_url` | string | Link on amazonStore, null when not matched |
| `google_url` | string | Link on google, null when not matched |
| `google_store_url` | string | Link on googleStore, null when not matched |

## Price

Pay per result: $0.50 per 1,000 music link sets on the Apify Free plan, less on paid plans. No subscription; Apify bills the run to the user's account.

Store page, reviews and full documentation: [Songlink Music Links, Spotify to Apple Music](https://apify.com/carabain-digital/songlink-links?fpr=4ijnom)

Guide with use cases, a tutorial and FAQ: [Songlink Music Links, Spotify to Apple Music on data.carabaindigital.com](https://data.carabaindigital.com/actors/songlink-links/)
