---
name: ecom-build
description: >-
  Site Builder. Builds your own store as a fast static site from your own
  brand.json and product.json: a modern product page with gallery, bundle
  options, a Stripe Payment Link button, an honest delivery promise, FAQ and
  real policy pages, plus PostHog analytics if you add your key. A clean-room
  sweep checks it never reuses the studied store's name, text, photos, logo
  or reviews. Nothing goes live until you say yes. Use when the user says
  "build my store", "rebuild their site for my brand", "make my product
  page", "add my Stripe link", "add PostHog", or "is my site ready".
argument-hint: "[init | render | sweep | check | approve --yes \"yes, publish DOMAIN\"]"
---

# ecom-build

"Rebuild their website" here means: rebuild what the store DOES (one hero
product, a bundle offer, a clear delivery promise, a short FAQ, one big buy
button) for YOUR brand. It never fetches their site. It only reads your own
files, and `sweep` proves the result shares no text, name, logo or photos
with the stores you studied.

`${CLAUDE_SKILL_DIR}` below is this skill's folder (where this SKILL.md lives).

```bash
python3 "${CLAUDE_SKILL_DIR}/build.py" init --tagline "..." [--palette sunset|ink|sage|ocean] [--accent "#B4441B"]
python3 "${CLAUDE_SKILL_DIR}/build.py" render        # -> store/site/
python3 "${CLAUDE_SKILL_DIR}/build.py" sweep         # clean-room check
python3 "${CLAUDE_SKILL_DIR}/build.py" check         # everything that must be true to go live
python3 "${CLAUDE_SKILL_DIR}/build.py" approve --yes "yes, publish goldhour.co"
```

Every command takes `--dir` (default `store`), `--json` and `--today YYYY-MM-DD`.

## What it reads and writes

| file | what |
| --- | --- |
| `store/config.json` | `store.name`, `store.domain`, `store.currency`, `ship.supplier_lead_days`, `ship.transit_days`, `ship.free_shipping_over`, `growth.posthog_host`; defaults if missing: `store.returns_days` 30, `store.email` "" (check fails until set), `growth.posthog_key` "" (no analytics) |
| `store/brand.json` | `init` writes it: name, domain, colors, fonts, tagline, logo_text, email |
| `store/product.json` | name, price, `payment_link`, `bundle` (+ `bundle.payment_link`), `copy` (/ecom-copy), `images`, `specs`, `reviews`, `compare_at` + `price_history` (/ecom-price) |
| `store/teardown/*.json` | the studied stores (/ecom-spy): name, url, `text_sample`, announcement, offers, hooks |
| `store/site/` | `render` writes index, product, thanks, shipping, returns, privacy, terms and contact pages, style.css, images/ |
| `store/site/launch.json` | `approve` records the yes, the date and a hash of the files |

## What the product page shows

Announcement bar, header, photo gallery, title, a star rating ONLY when
`reviews` holds real reviews, the price, a crossed-out compare-at ONLY when
/ecom-price passed it (16 CFR 233.1), the bundle as a second option with
"Best value" only when its per-unit price really is lower, the buy button,
secure checkout / delivery / returns, your bullets, details, specs, FAQ,
reviews (real ones only) and a footer with the policy pages. Bullets, FAQ
answers and details that still say TODO are left out, and `check` blocks
publishing while any TODO remains. Fonts are system fonts, so the page makes no font
requests. Button text is white or ink, whichever has the higher contrast.

## Setup the user does (Claude never does it for them)

1. **Photos.** Their own, of their own sample, saved in `store/images/` and
   listed in product.json `images` (`{"src": "images/lamp-1.jpg", "alt": "..."}`).
   Remote URLs are refused.
2. **Stripe.** They create a Stripe account, a product and one Payment Link
   per option in the Stripe Dashboard, and paste the links
   (`https://buy.stripe.com/...`) into product.json. Test links (`test_`) work
   for a preview but `check` blocks publishing with them. Set each link's
   confirmation to redirect to `https://DOMAIN/thanks.html`. Payment Links
   cost nothing extra on standard pricing (https://stripe.com/pricing,
   checked 2026-12-06). The page passes `utm_*` from its own address and the
   visitor's PostHog id as `client_reference_id`
   (https://docs.stripe.com/payment-links/url-parameters).
3. **PostHog (optional, free to start).** Their project API key (`phc_...`)
   in `growth.posthog_key`. The site loads PostHog's own snippet
   (https://posthog.com/docs/libraries/js, checked 2026-12-06) and sends
   `product_viewed`, `checkout_clicked` and `order_completed`, the funnel
   /ecom-growth reads.

## Steps

1. `init` with the user's name, domain and tagline. It refuses a studied store's name.
2. Check product.json has a price (/ecom-price), copy (/ecom-copy) and photos.
3. `render`, then open `store/site/product.html` in the browser and look at
   it with the user, on desktop and on a phone width.
4. `sweep`. On FAIL, rewrite the flagged lines in /ecom-copy and render again.
5. `check`. Fix every ERROR. Read the WARN lines to the user.
6. When `check` says READY, ask for the yes in the exact words it prints.
   Run `approve --yes` with their words, word for word.
7. They upload `store/site/` to their host (Netlify, Vercel, Cloudflare
   Pages, GitHub Pages) and point their domain at it. Claude can walk them
   through it; they press the buttons and type their own passwords.

## Example

Example data from the reel's invented story: Goldhour (your store), Sunset
Lamp, $49, a teardown of the invented viral store Lumora, and illustrations
drawn for this repo standing in for real photos. Real output:

```
Wrote store/brand.json: Goldhour (goldhour.co), palette sunset, button text #FFFFFF on #B4441B (contrast 5.6:1).
Built 12 files in store/site
  compare-at $89.00: HIDDEN (no record that you ever sold it at $89.00 yourself: ...)
  rating: hidden (no real reviews yet)
  checkout one: a TEST link: create the live one before you publish
  checkout bundle: a TEST link: create the live one before you publish
  analytics: PostHog snippet on every page, host https://us.i.posthog.com, events product_viewed, checkout_clicked, order_completed
SWEEP PASS: 8 pages against 1 teardown (Lumora), runs of 6+ words
```

`check` then says NOT READY with 2 errors (the two test links), OK for sweep,
images, copy and contact, and WARN that the policy pages are templates and
that PostHog may need a consent banner for EU and UK visitors. With live links
it prints `READY. Nothing is published until you say exactly: "yes, publish goldhour.co"`.
"ok ship it" is refused.

If the subhead had kept the teardown's line, sweep fails (exit 2):

```
SWEEP FAIL: 8 pages against 1 teardown (Lumora), runs of 6+ words
  FAIL index.html     phrase  13 words shared with their public text: "turn any room into golden hour with the lamp that broke the internet" (Lumora)
  FAIL product.html   phrase  13 words shared with their public text: "turn any room into golden hour with the lamp that broke the internet" (Lumora)
```

The store's name, its domain, or an image file named after it fail the same way.

## What it never does

- Never fetches, copies or hotlinks another store's text, photos, logo,
  reviews or design files. Matching an offer structure (buy 2, get 1) is fine.
- Never shows stars, review counts or a "was" price that is not real.
- Never publishes, deploys or points a domain. `approve` records the yes; the
  user uploads the folder.
- Never creates the Stripe or PostHog account, and never types a password,
  card number or secret key. The Payment Link and the `phc_` key are meant to
  be public; a Stripe secret key never goes in any file.

## Fine print

The policy pages are plain-language templates, not legal advice: read them,
make them yours, have them checked. Sales tax and VAT: ask your own
accountant. Stripe and PostHog are third-party services with their own terms
and prices (PostHog is free to start; check its pricing). Not affiliated with
Stripe, PostHog or any store named in a teardown.
