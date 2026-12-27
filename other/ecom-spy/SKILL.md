---
name: ecom-spy
description: >-
  Ad Spy. Reverse engineers a store's marketing from public sources only. Reads the store's
  public homepage for its announcement bar, offers (buy 2 get 1, % off, free-shipping
  thresholds), price points, tracking pixels and apps, records the ads you find in the Meta
  Ad Library and TikTok's ad libraries, and reports the hooks, channel share, offer and
  posting cadence. Use when the user says "spy on this store", "how do they market it",
  "reverse engineer their ads", "what hooks are they using", "what apps does this store use",
  or after /ecom-scout picks a store.
argument-hint: "[fetch URL | add-ad SLUG | report SLUG | parse FILE | list]"
---

# ecom-spy

The Ad Spy takes a store apart from the outside: what it says on its homepage, which offers
it runs, which pixels and apps it loads, and which ads it runs on Meta and TikTok. The output
is a pattern to learn from. The user's store gets its own words, photos and brand
(`/ecom-copy`, `/ecom-ads`, `/ecom-build`).

`${CLAUDE_SKILL_DIR}` below is this skill's folder (where this SKILL.md lives).

```bash
python3 "${CLAUDE_SKILL_DIR}/spy.py" fetch https://store.example [--store "Name"]
python3 "${CLAUDE_SKILL_DIR}/spy.py" parse saved.html --url https://store.example   # saved from a browser
python3 "${CLAUDE_SKILL_DIR}/spy.py" add-ad SLUG --link URL --hook "..." --format "ugc 9s" \
    --first-seen 2026-11-20 [--last-seen 2026-12-05] [--platform meta] [--creator @name]
python3 "${CLAUDE_SKILL_DIR}/spy.py" report SLUG
python3 "${CLAUDE_SKILL_DIR}/spy.py" list
```

Every command takes `--dir` (default `store`), `--today YYYY-MM-DD` and `--json`.

## What it reads and writes

| file | what |
| --- | --- |
| `store/teardown/<slug>.json` | store, url, fetched, platform, offers, announcement, pixels, apps, price_points, ads, hooks, channels, summary, text_sample |
| `store/cache/spy/` | the homepage, kept 24 hours |

`text_sample` keeps the store's own phrases so `/ecom-build`'s sweep can prove the user's site
does not reuse them. It is for comparison only. Never put those phrases on the user's site.

## Step 1: read the homepage

Run `fetch`. One request for robots.txt, one for the homepage, the same page any visitor gets.
It detects:

- the **platform** (Shopify, WooCommerce, BigCommerce, Wix, Squarespace, Webflow),
- the **announcement bar** (elements named announcement, promo-bar, top-bar),
- **offers** in the visible text: buy X get Y, N% off, free shipping over $X, free shipping,
  spend $X, bundle and save, subscribe and save, free gift,
- **price points**: the standalone prices on the page,
- **pixels** by their script signatures (Meta Pixel, TikTok Pixel, Google tag, Google Tag
  Manager, Pinterest, Snap, Microsoft UET and Clarity, Reddit, X, Criteo, AdRoll, Hotjar,
  PostHog) and, on Shopify, the store's web pixel list,
- **apps**: Klaviyo, Attentive, Postscript, Judge.me, Loox, Yotpo, Okendo, Rebuy, Recharge,
  Ordergroove, Smile.io, Gorgias, Intelligems, Afterpay, Klarna, Shop Pay and more.

A pixel shows where a store can measure ads. It does not prove spend. On a 401, 403, 429 or a
CAPTCHA page the tool stops. Then, if the user wants, open the page in their own browser with
Claude in Chrome, save it, and run `parse` on the saved file.

## Step 2: record the ads

Open the public ad libraries and search the store's name:

1. **Meta Ad Library**: `https://www.facebook.com/ads/library/` (all ads, the store's page).
2. **TikTok Creative Center Top Ads**: `https://ads.tiktok.com/business/creativecenter/`. A
   curated set of top-performing ads, not every ad.
3. **TikTok ad library**: `https://library.tiktok.com/ads`.

For each ad worth noting, `add-ad` with its link, the hook (the first line said or shown, word for
word), the format (`ugc 9s`, `carousel`, `voiceover 15s`) and the first-seen date the library
shows. Add `--last-seen` when the ad has stopped. Ten to twenty ads is plenty. Never invent an ad.

## Step 3: report

`report SLUG` lists the hooks (repeats first, then the longest running), the share of recorded
ads per platform, the formats, how many new ads appeared in the last 28 days, and the longest
running ad. An ad that keeps running usually pays. It is not proof. The report is saved back into
the teardown (`hooks`, `channels`, `summary`) for `/ecom-ads` and `/ecom-build`.

## Worked example (real output, 6 December 2026)

Example data: Lumora is an invented store from the reel's story. `lumora-home.example.html` in
this folder is a page written for this example, and the eight ads use example links.

```
python3 spy.py parse lumora-home.example.html --url https://lumora.example --store Lumora

Lumora  https://lumora.example  read 2026-12-06 -> store/teardown/lumora.json
  Platform: shopify
  Announcement bar: FREE SHIPPING ON ORDERS OVER $50 | BUY 2, GET 1 FREE: TODAY ONLY
  Offers on the homepage: free shipping over $50.00, buy 2 get 1 free, bundle, 10% off
  Price points: $49.00 to $98.00 (3 distinct)
  Pixels: Meta Pixel, TikTok Pixel (can measure ads on meta, tiktok)
  Apps: Klaviyo (email, SMS), Loox (reviews), Rebuy (upsells)
```

After eight `add-ad` calls, `report lumora`:

```
  Ads recorded: 8; channel share tiktok 62.5%, meta 37.5%
  Top hook: "POV: your room at 6pm"
  Cadence: 7 new ads in the last 28 days (1.8 a week)
  Longest running: "POV: your room at 6pm", 56 days

  hooks (repeats first, then longest running):
    3x   56 days  POV: your room at 6pm
    2x   27 days  TikTok made me buy it
    2x   11 days  my girlfriend's favorite gift
    1x    4 days  the lamp that fixed my bedroom
```

Read it like this: the store leads with a free-shipping threshold and a buy 2 get 1 bundle,
measures ads on Meta and TikTok, and its longest running hook is a point-of-view room shot.
The user's version gets its own hook in that shape, its own offer and its own words.

## What it never does

- It never reads anything that is not public, never logs in, and never uses the user's ad
  accounts to look at someone else's data.
- It never works around a 401, 403, 429 or CAPTCHA (no other user agents, no proxies, no retries).
- It never copies text, images, logos, reviews or ads into the user's store. Hooks are studied
  for their shape; `/ecom-ads` writes new ones.
- It never invents an ad, a view count or a spend figure.

## Fine print

- Ad libraries show what is running, not what is profitable. Channel share here is the share
  of the ads you recorded, not of the store's budget.
- Script signatures change. A missing pixel can mean it loads later or through a tag manager.
- Not affiliated with Meta, TikTok, Shopify or any app named here. Names are used only to say
  what the data shows.
