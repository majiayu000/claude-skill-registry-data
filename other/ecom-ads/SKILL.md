---
name: ecom-ads
description: >-
  Ad Maker. Builds a hook bank for your product, turns a hook into a 9:16
  TikTok, Reels or Shorts script with a timed shot list, and lints ads and
  creator posts before anything runs: missing or buried #ad disclosure,
  unclear tags like #sp or #collab, claims you cannot prove, and lines copied
  from the stores you studied. Nothing goes live until you say yes, and you
  launch it in your own ad account. Use when the user says "make me an ad",
  "write TikTok hooks", "script a UGC video", "brief a creator", "check this
  caption", or "is this disclosed right".
argument-hint: "[hooks --write | script --hook h1 [--paid --creator NAME] | lint --file F [--paid] | approve SLUG --yes \"...\"]"
---

# ecom-ads

The Ad Maker writes your ads from your own product and your own offer. It
studies the angles in the market (from /ecom-spy) and never reuses their
words or their videos. It drafts; you film, you approve, you launch.

`${CLAUDE_SKILL_DIR}` below is this skill's folder (where this SKILL.md lives).

```bash
python3 "${CLAUDE_SKILL_DIR}/ads.py" hooks --write                    # -> store/ads/hooks.json
python3 "${CLAUDE_SKILL_DIR}/ads.py" script --hook h1 [--seconds 15]  # your own ad
python3 "${CLAUDE_SKILL_DIR}/ads.py" script --hook h1 --creator "Sam" --paid   # a creator's post
python3 "${CLAUDE_SKILL_DIR}/ads.py" lint --file caption.txt --paid   # or --text "...", or --script SLUG
python3 "${CLAUDE_SKILL_DIR}/ads.py" approve SLUG --yes "yes, run ad SLUG"
```

Every command takes `--dir` (default `store`), `--json` and `--today YYYY-MM-DD`.
`script` and `lint` exit 2 when there is an ERROR.

## What it reads and writes

| file | what |
| --- | --- |
| `store/product.json` | name, price, bundle, `copy.subhead`, `copy.bullets` (the demo shots), evidence |
| `store/brand.json` | `domain` for the call to action (/ecom-build) |
| `store/teardown/*.json` | `hooks`, `ads[].hook`, `text_sample` from /ecom-spy: shown as "seen in your market", checked for copying |
| `store/ads/hooks.json` | `hooks --write` |
| `store/ads/<slug>.json`, `.md` | `script` writes the draft; `approve` records the yes |
| `../ecom-copy/copy_lint.py` | the claims lint, loaded from the sibling folder (install the whole pack) |

## The rules

- **Disclosure.** A paid, gifted or affiliate post needs a clear "Ad",
  "#ad", "Sponsored" or "Paid partnership" at the start of the caption. In a
  video it must be both on screen and said out loud. "#sp", "#spon",
  "#collab", "#ambassador", "#thanks", "#partner" and "#gifted" alone are
  not enough, and a "#ad" after other hashtags at the end is easy to miss
  (WARN). Sources: FTC "Disclosures 101 for Social Media Influencers"
  (https://www.ftc.gov/business-guidance/resources/disclosures-101-social-media-influencers),
  "FTC's Endorsement Guides: What People Are Asking"
  (https://www.ftc.gov/business-guidance/resources/ftcs-endorsement-guides-what-people-are-asking),
  16 CFR Part 255 (https://www.ecfr.gov/current/title-16/chapter-I/subchapter-B/part-255).
  Use the platform's paid-partnership label too.
- **Claims.** Everything /ecom-copy checks: fake scarcity, fake countdowns,
  reviews and sold counts you do not have, fake "was" prices, health and
  safety claims.
- **Copying.** Any run of 5 or more words shared with a studied store's hook
  or text, or its name: ERROR.
- **Truthful hooks.** A hook with a "needs" note (for example "I used it
  every day for a week") is only allowed when that is true.

## Script shape

9:16, 1080 x 1920, default 15 seconds (6 to 60). Beats scale with length:
hook (0-2 s, the product already working in the first frame, no logo intro),
setup, demo (your bullets as close-ups with hands in frame), offer (only a
real bundle from product.json), call to action (your domain). With `--paid`
or `--creator` the first beat starts with "Ad" on screen and spoken, and the
caption starts with "#ad". Keep text in the middle of the frame: the app's
caption and buttons cover the bottom and the right edge.

## Steps

1. Run `hooks --write`. Show the user the bank and the market hooks side by
   side. Explain the angle each market hook uses, never its words.
2. Let the user pick one, or write their own line, and run `script`.
3. Lint passes? Hand them the `.md` shot list to film with their own sample,
   or to send to a creator with `--paid --creator NAME`.
4. After filming, lint the real caption: `lint --file caption.txt --paid`.
5. Ask for the yes in the exact words the tool prints. Run `approve` with
   their words. They launch it in their own Meta, TikTok or Google account.

## Example

Example data (Goldhour and Lumora are invented stores from the reel's story).
`script --hook h1 --creator Sam --paid`, real output, shortened:

```
| 0.0-2.0 s | hook | the Sunset Lamp already doing its thing in the first frame, ... | Ad: Watch what the Sunset Lamp does in five seconds | Ad. Watch what the Sunset Lamp does in five seconds |
| 2.0-5.0 s | setup | wide: where it lives (shelf, desk, room) | A small lamp that throws a round glow ... |
| 5.0-6.6 s | demo | close-up, hands in frame: Throws a round sunset glow about 1 m wide ... |
| 9.9-12.9 s | offer | the product boxed, or the set if there is a bundle | Buy 2, get 1 free | Buy 2, get 1 free |
| 12.9-15.0 s | cta | the product on, your logo text, the link | goldhour.co | Get it at goldhour.co. |

Caption: #ad Watch what the Sunset Lamp does in five seconds goldhour.co
lint: PASS. 0 errors, 0 warnings.
Wrote store/ads/sunset-lamp-h1 (.json and .md). Status draft: nothing is posted. ... the yes line is: "yes, run ad sunset-lamp-h1"
```

A creator caption that borrowed the studied store's ad line and buried the tag:

```
WARN  disclosure the disclosure comes late (after 78 characters / other hashtags): "#ad"
      fix: move it to the very start
ERROR copying    copies 8 words from Lumora: "this lamp turned my bedroom into a sunset"
      fix: write your own line
caption-late.txt: FAIL. 1 error, 1 warning.
```

## What it never does

- Never posts, boosts or launches an ad, and never pays for one. `approve`
  only records the user's yes; the user launches it themselves.
- Never reuses another store's video, photos, sound or words.
- Never writes fake testimonials or makes a creator say what they did not
  experience.
- Never types passwords, card numbers or ad-account keys.

## Fine print

Not legal advice. FTC pages checked 2026-12-06; platforms and other countries
add their own rules. The creator is responsible for their own disclosure too,
and so are you as the brand.
