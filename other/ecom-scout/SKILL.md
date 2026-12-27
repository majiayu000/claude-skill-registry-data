---
name: ecom-scout
description: >-
  Store Scout. Finds the ecom stores and products that are taking off right now and ranks
  them. Collects public evidence for each one (the post or ad with the views, active ads in
  the Meta Ad Library and TikTok's ad library, the day it first showed up, the price), scores
  it 0 to 100 with a formula anyone can read, and reads a store's public Shopify catalogue
  for product count, prices and launch dates. Use when the user says "find viral stores",
  "what's selling right now", "find me a winning product", "scout this store", "is this store
  new", or on a weekly schedule.
argument-hint: "[add | score | show | inspect URL]"
---

# ecom-scout

The Store Scout keeps one ranked list of stores and products that are taking off, each
with links that prove it. It finds and ranks. It never copies a store: the next skills study
what a store does in public (`/ecom-spy`), source a similar product from a real supplier
(`/ecom-source`) and build the user's own brand (`/ecom-build`).

`${CLAUDE_SKILL_DIR}` below is this skill's folder (where this SKILL.md lives).

```bash
python3 "${CLAUDE_SKILL_DIR}/scout.py" add --store "..." --url https://... --product "..." \
    --views 41200000 --views-source https://... --ad-count 148 --first-seen 2026-10-11 --price 49 \
    [--est-revenue 612000 --revenue-source https://...] [--note "..."] [--replace]
python3 "${CLAUDE_SKILL_DIR}/scout.py" score              # score, write back, ranked table
python3 "${CLAUDE_SKILL_DIR}/scout.py" inspect https://... # the store's public catalogue
python3 "${CLAUDE_SKILL_DIR}/scout.py" show               # the list as it is
```

Every command takes `--dir` (default `store`), `--today YYYY-MM-DD` and `--json`.

## What it reads and writes

| file | what |
| --- | --- |
| `store/viral.json` | the candidates, their evidence and scores (try it with `viral.example.json` in this folder) |
| `store/config.json` | `niche.price_band` (default `[20, 80]`), `niche.avoid`, `niche.keywords` |
| `store/cache/scout/` | robots.txt, products.json and sitemap answers, kept 24 hours |

## Step 1: find candidates

Search with the user's `niche.keywords` and open every page you cite:

1. **TikTok and Instagram.** Search the keywords plus "TikTok made me buy it", "found it on
   TikTok", "amazon finds". Note the post's view count and its URL. That URL is `--views-source`.
2. **Meta Ad Library** (`https://www.facebook.com/ads/library/`). Search the store's page name,
   set "All ads", count the active ads, and note the earliest "Started running on" date.
3. **TikTok's ad libraries.** Creative Center Top Ads
   (`https://ads.tiktok.com/business/creativecenter/`) is a curated set of top ads, not every
   ad. The TikTok ad library (`https://library.tiktok.com/ads`) covers more.
4. **The store itself.** Its price, then `inspect` (step 2).

Rules:

- Every candidate needs `--views-source`: the URL of a public post or ad you opened.
- `--est-revenue` only when someone published a figure or a third-party tool shows an
  estimate, with `--revenue-source`. Never guess one. Unknown stays null and scores 0.
- A page that answers 403, a login wall or a CAPTCHA is closed to automated reading. Read it in
  the user's own browser with Claude in Chrome if they want, or skip it.

## Step 2: inspect the store

```bash
python3 "${CLAUDE_SKILL_DIR}/scout.py" inspect https://store.example
```

It reads robots.txt first, then Shopify's public `/products.json` (up to 4 pages of 250), or
`/sitemap.xml` when there is no products.json. It prints the product count, the price range and
median, the share of products with a compare-at price, sold-out products, the earliest and newest
product dates and how many products were added in the last 90 days. On a 401, 403 or 429 it stops
and says so. If the store is on viral.json, the numbers are saved on that candidate (`catalog`).
A product's `created_at` is a good `--first-seen` when no earlier ad or post exists.

## Step 3: score

The score is the sum of these points, kept between 0 and 100:

| signal | points |
| --- | --- |
| views of the post or ad | 10M or more +30, 1M +22, 250K +15, 50K +8, any +3 |
| first seen | 30 days or less +20, 60 +15, 90 +10, 180 +5, older or unknown 0 |
| active ads | 100 or more +20, 50 +15, 20 +10, 5 +5 |
| price | inside `niche.price_band` +15, within 25% outside it +7 |
| est monthly revenue | $250K or more +15, $100K +12, $25K +8, any +4, unknown 0 |
| on `niche.avoid` | -25 and flagged |

Many live ads usually means the ads pay for themselves. It is not proof. The table lists what
is missing under "to fill".

## Worked example (real output, 6 December 2026)

Example data: the five stores in `viral.example.json` are invented for the reel's story (Lumora
and its Sunset Lamp), with `.example` addresses. `score --today 2026-12-06` with the example
config:

```
   #  score  store         product                     views   ads  first seen     price
   1     95  Lumora        Sunset Lamp                 41.2M   148  2026-10-11    $49.00
   2     85  Pawsy         Self-cleaning pet brush     28.7M    96  2026-09-20    $34.00
   3     77  Frostie       Ice face roller             19.4M    61  2026-08-30    $29.00
   4     72  Driftly       Cloud slides                16.9M    40  2026-07-15    $39.00
   5     55  Nestbloom     Mini waffle maker           12.3M    22  2026-06-01    $24.00

  1. Lumora, Sunset Lamp  https://lumora.example
       +30 views 41.2M
       +15 first seen 56 days ago
       +20 148 active ads
       +15 price $49.00 (band $20.00-$80.00)
       +15 est revenue $612K/mo
```

Nestbloom has no revenue source, so it shows `to fill: est_monthly_revenue` and scores 0 there.
Say that plainly. Hand the top store to `/ecom-spy`.

`inspect` on a real Shopify store prints lines like these (from the test fixture: 8 products
cut from a public products.json fetched 6 December 2026):

```
  status: ok
  products: 8 (16 variants)
  prices: $14.99 to $119.99, median $45.50
  with a compare-at price: 25.0%   sold out: 1
  earliest product: 2013-11-04   newest: 2026-11-12   added in the last 90 days: 4
  requests: 2
```

## On a schedule

Weekly (Claude Code scheduled tasks, or `/loop`): search step 1 again, `add --replace` what
changed, `inspect` the top three, `score`, and a short summary with every source link.

## What it never does

- It never invents views, ads, dates, prices or revenue, and never cites a page it did not open.
- It never logs in, never pays for a spy tool on the user's behalf, and never works around a
  401, 403, 429 or CAPTCHA (no other user agents, no proxies, no retries).
- It never copies a store. A candidate is a market signal, not a template.

## Fine print

- A score ranks attention. It does not predict sales. Not financial advice.
- View counts and ad counts change by the hour. Open the source again before you act.
- Shopify can turn products.json off for a store. Then `inspect` falls back to the sitemap or
  says unknown.
- Not affiliated with Shopify, Meta, TikTok or any store. Names are used only to say where the
  data comes from.
