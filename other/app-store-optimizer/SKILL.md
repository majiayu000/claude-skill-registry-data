---
name: app-store-optimizer
description: Optimizes Apple App Store and Google Play listings (keywords, title, subtitle, descriptions, screenshot captions, review replies). Use when asked to improve an app store listing, ASO, app keywords or screenshots, or reply to app reviews.
---

# App Store Optimizer 📱

Rank for the right searches, and turn page visitors into installs.

## 1. Inputs

The app, its category, target users, core features, competitors (3–5 apps), current listing text (or a `store-listing*.md` / `fastlane/metadata` in the repo), current ratings and reviews, and the target countries and languages.

## 2. Keyword research

Look at competitors' titles and subtitles, App Store and Play search suggestions (the user pastes them or a tool fetches them), and review language (the words real users use).
Score each keyword on relevance (1–5), estimated competition and intent. Pick a **primary** keyword and 10–20 secondary ones.

## 3. Metadata (count the characters and show the counts)

| Field | Apple App Store | Google Play |
|---|---|---|
| Title / App name | ≤ 30 chars | ≤ 30 chars |
| Subtitle | ≤ 30 chars | — |
| Short description | — | ≤ 80 chars |
| Keyword field | ≤ 100 chars, comma-separated, no spaces, no repeats of title words | — |
| Description | ≤ 4000 (not indexed for search, written for conversion) | ≤ 4000 (indexed: use keywords naturally) |
| Promotional text | ≤ 170 (updatable without release) | — |

Write 3 options for the title, subtitle and short description. Never stuff competitor brand names (it breaks store guidelines).

**Count Google Play fields with the script, not by eye.** Put each option on its own line under its header, run it, and rewrite every `OVER` line:

```bash
python3 scripts/copy_limits.py listing.txt    # exit 1 if anything is over a limit
```

```text
[google-play.title]
Budget Planner: Money Tracker
[google-play.short-description]
Track spending, plan a monthly budget and see where your money goes.
[google-play.full-description]
The whole description, blank lines included.
```

Existing `fastlane/metadata/android/<locale>/{title,short_description,full_description}.txt` files map to these three headers, so every locale can be checked in one file. The script does not check Apple's fields (Apple's help pages could not be verified when it was written): count those and tell the user App Store Connect shows the live limit. Sources: [references/sources.md](references/sources.md).

## 4. Screenshots and video

- The first 2–3 screenshots decide most installs. Each one gets **one benefit-led caption** of 5 words or fewer, in large text.
- Order: core value → top feature → social proof or result → differentiators. Provide captions and layout notes for each.
- Preview video script (15–30 seconds): the app in use within the first 3 seconds, no long logo intro.

## 5. Ratings and reviews

Ask for a rating at a **happy moment** (after a success), using the native prompt APIs (SKStoreReviewController, Play In-App Review). Write reply templates for reviews: thank specifically, fix or explain, and invite them back. Mine the reviews for keywords and bugs.

## 6. Localize and test

Localize the metadata for the top markets (not just translate it; do keyword research per locale). A/B test with Apple Product Page Optimization and Google Play store listing experiments, changing **one element at a time**.

## Rules

- No fake reviews, incentivised ratings or misleading claims. Follow the App Store Review Guidelines and Google Play policies.
- Update listings only through the user's own access (App Store Connect, Play Console, fastlane) and after their confirmation.
