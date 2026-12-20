---
name: getting-found
description: "Step 8, after the site is live and any month after: submit the sitemap to Google and Bing, claim the free Google Business Profile, run the agent readiness scan, and fix what is worth fixing. Fires on 'why am I not on Google', 'get me found', 'search', 'SEO', or when the owner asks what to do next now the site is up."
---

# Getting found

The site is live and nobody knows it is there. This step is the small, honest set of things that actually help, done once and repeated whenever the owner wants. The owner types every password and clicks every Verify and Submit; you read the screen and say what is next.

It runs any time after step 5, best once the web address is settled, because every address given to Google here must be given again if it changes. If the owner wants their own domain, offer step 7 first in one sentence; if not, go ahead on the `pages.dev` address.

Browser mode: you open each page and read it. Narrated mode: the owner opens the same address, you give one step, and ask what the screen shows before the next.

## 1. Say what this is, before doing any of it

Owners arrive expecting what people who sell search promise. Set it straight in four or five sentences, unsoftened:

- A site this size can rank for their **business name**, and for **what they do plus where they are**, said the way a customer would say it. "Emergency plumber Chatswood" is reachable. "Plumber Sydney" is not.
- For a local trade, the **Google Business Profile is worth more than the website**, probably for the first year. It is the box with the map, phone button and reviews, and it is free. If they do one thing, it is that.
- **Search takes weeks, not days.** Submitting the sitemap tells Google the page exists; it does not decide where it ranks.
- **Nobody here is buying ads or paying for links.** That is outside the kit; say so and move on.

Then say what this step does: tell Google and Bing the page exists, claim the free listing, and measure how the page reads to an automated visitor. About half an hour, then a loop they can run any month.

## 2. Check what deploy already wrote

Everything below submits these:

- `site/sitemap.xml` exists, and it lists every page on the site and nothing else, each one a full address on the `Live URL` line's origin ending in a slash. Not `404.html`, and not a verification file.
- `site/robots.txt` ends with a `Sitemap:` line pointing at that `sitemap.xml`.
- Every page has a `<link rel="canonical">` at **its own** live address, matching its `og:url`, and the front page has a `<script type="application/ld+json">` block whose `url` matches.

If any is missing (the site predates this skill, or the domain step missed one), write them as section 5 of the `deploy` skill describes, run `node tools/check.mjs --fixes` and act on any open line, commit and push, and wait for Cloudflare to publish; everything below reads the live page.

## 3. Google Search Console

`https://search.google.com/search-console`. The owner signs in with the Google account they want this on, usually the one their business email is on. Say that choice out loud before they click.

1. **Add property**. Two kinds are offered. **URL prefix** is the one: it takes the full address including `https://`, and it is the only one that works on a `pages.dev` address. The **Domain** kind needs a DNS record; prefix is enough even then.
2. **Verify.** Several methods are listed. Take **HTML tag**: Google shows a line that looks like `<meta name="google-site-verification" content="…">`. Read the `content` value back, add the tag to the head of `site/index.html`, run `node tools/check.mjs`, commit "Verify with Google", and push. Then tell the owner Cloudflare is publishing, wait a minute, confirm the tag is on the live page, and only then have them click **Verify**. Verifying before it has published is the commonest failure; wait and click again.
   - If the tag method is unavailable or keeps failing, the **HTML file** method works the same way: download the file Google offers, put it in `site/` exactly as named, push, wait, verify.
   - Tell the owner the tag has to stay. Deleting it un-verifies them.
3. **Submit the sitemap.** Left menu, **Sitemaps**, type `sitemap.xml`, **Submit**. "Couldn't fetch" straight after submitting is normal; check again next session rather than fixing anything.
4. **Ask for the page to be looked at.** Paste the live address into the search box at the top, wait for the result, and click **Request indexing**. Do the same once for each other page (its own full address) and for each new page the day it goes live.

Say in one sentence what they now have: an email from Google if anything breaks, and a page showing what people typed to find them.

If the `Analytics:` line in `PROGRESS.md` says on, say once how the two fit: Search Console is **what people typed before they arrived**, for Google only; the visitor count is **what happened once they did**, from anywhere. Neither is whether the phone rang. If the line says declined or nothing, do not raise analytics here; `deploy` section 7 asked.

## 4. Bing Webmaster Tools

`https://www.bing.com/webmasters`. Bing also feeds Copilot and DuckDuckGo; ten minutes.

1. Sign in, then **Import your sites from Google Search Console** and authorise it. Everything comes across verified, sitemap included, and this step is finished.
2. If the import is not offered or the owner would rather not connect the two accounts, **Add site** manually, verify by the HTML meta tag exactly as in section 3, then **Sitemaps**, **Submit sitemap**, the full `https://…/sitemap.xml` address.

## 5. The Google Business Profile

`https://business.google.com`, same Google account as section 3.

- **They may already have one.** Search their business name and town first. An existing listing is claimed, not created: look for **Claim this business** or **Own this business?**.
- **Category** is the single most important field and the hardest to change later. One primary category matching what they do, in Google's own words, plus a few secondary ones, from the brief's services.
- **Address, or service area.** If they work out of a house, they choose "I deliver goods and services to my customers" and set a service area instead of showing an address. Check it against `## Never publish` in the brief before they type anything: a home address on a listing is public on a map, the one screen in the kit where it can leak by accident.
- **The website field** is their live address from `PROGRESS.md`. Phone number likewise, in the site's form.
- **Verification** is by video call, phone, email or postcard, as Google offers; a postcard takes a week or two. Nothing else waits on it.
- **Photos.** The owner's own pictures of their own work, never anything generated or stock presented as theirs.
- **Reviews.** Say the one true thing and stop: asking a happy customer to leave a review is the highest-value thing they can do for local search. Never write a review, never suggest offering anything in exchange for one.

### Yelp and Bing Places, the same details

Offer this once the Business Profile is done; it is optional, and the owner can decline either. Yelp has been licensing reviews, photos and business details to OpenAI for ChatGPT (Axios, 23 July 2026), and Bing feeds Copilot and DuckDuckGo. The modest reason to do it: when the business name, address or service area, phone, hours and website read the same everywhere, people and assistants see one consistent business. Promise nothing about rankings, recommendations or being cited.

- **Yelp:** the owner searches for the business at `https://biz.yelp.com` and claims the listing, or creates it if there is none.
- **Bing Places:** `https://www.bingplaces.com`. It can import from the Google Business Profile, which is quicker and keeps the two the same. Verification is Bing's own, by phone, email or postcard.
- The owner does both, signed in as themselves. Same rules as Google: no home address if they work from home (use a service area, checked against `## Never publish` first), only their own photos, and never write a review or offer anything in exchange for one.
- Then read the Google Business Profile, Yelp, Bing Places and the site side by side: name, address or service area, phone, hours, website. Fix any that differ, on the listing or, if the site is the one that is wrong, through `update`.

## 6. How the page reads to an automated visitor

More traffic is an assistant reading the page for somebody. A free scan:

```
npx --yes is-agentic@1.0.1 <domain>
```

The domain is their live address without the `https://`. Add `--json` to read numbers rather than layout. It is free, needs no account, and runs against the live site, so publish first.

Keep the version pinned: unpinned `npx` runs whatever was published that morning. A newer version is a kit update.

Before you run it, say in one sentence that it is the first thing in the kit that is somebody else's tool: a free scan from `is-agentic.com`, published on npm by Vercel Labs, reading only what any visitor can see. Be accurate rather than reassuring: `npx` downloads the command into npm's own cache (nothing is added to their folder or `site/`, but the copy stays in the cache), and the command is a small client that asks `is-agentic.com` to look at the address, so the pin fixes the program and not the scoring behind it. Judge the report; the number is not a fact. If they would rather not, skip it; nothing below depends on it.

Read back **the two or three things worth doing, and ignore the rest.** The score is a reading, not a target.

Judge each recommendation against the page and this kit:

- Anything about the page saying clearly what the business does, where, and how to contact it is worth acting on, and is usually a one-line copy change in `update`.
- Anything about structured data is worth checking against the block deploy wrote, and is worth adding only where the brief already holds the fact. Never invent a fact to satisfy a scanner.
- Anything asking for **more pages** goes to the `pages` skill, and the honest answer is not a count: it is whether the page it wants has its own search intent, its own reason to exist and something true to say that the rest of the site does not. Where it does, add it, one at a time. Where it does not, say so: pages made to satisfy a scanner are what Google's doorway rule is about. An API, a feed or a framework: say what it would cost, per AGENTS.md.
- Anything that cannot be checked against something true goes nowhere.

Do the ones worth doing through `update`.

## 7. Record it

Under `## Decisions` in `content/brief.md`, one line:

```
Getting found: Search Console verified <date>, method <tag/file>; Bing <imported/added>
<date>; Google Business Profile <claimed and verified / awaiting postcard / declined>;
Yelp <claimed / created / declined>; Bing Places <imported / created / declined>
```

A log line in `PROGRESS.md` too, naming the date and which are done. Tick step 8 only when sections 3, 4 and 5 have each been done or deliberately declined (Yelp and Bing Places are offered, never required); "awaiting verification" still counts as done, because the waiting is Google's.

## 8. The search half of the loop, any month after

This never finishes. The general check-in is the `refresh` skill, where "how are we doing" lands; it calls this section when the question is about Google. Run these steps on their own when the owner asks about search, and as part of `refresh` otherwise; twenty minutes.

1. **What changed.** Read `PROGRESS.md`, including `## Pages`, and the recent commits. Anything that changed on the site (services, hours, phone, domain) must match the Business Profile (and Yelp and Bing Places, if the owner has them), and a Christmas or Easter closure goes on the listing's special-hours setting too. A page added since last time needs three small things: it is in `sitemap.xml`, it is linked from at least one other page, and it has been through **Request indexing** once. The checker catches the first two; the third is a minute in Search Console.
2. **What Google says.** Search Console, **Performance**: what people actually typed, and whether the page is being shown at all. **Pages**: whether it is indexed. Read back two or three real search terms; "that is not what we call it" is a copy change worth making.
3. **What the scan says now.** `npx --yes is-agentic@1.0.1 <domain>` at the same pin, judged as in section 6.
4. **Fix one or two things.** Through `update`, in the owner's words.
5. **Say what you did not do, and why.** "Nothing needs changing" is a real answer; busywork on a working page makes a site worse.

Two honest notes: a page not showing up after a month usually has words that do not match what customers search for; and a business with no Business Profile and no reviews will not out-rank one with both.

## Done when

The sitemap is submitted to Google and to Bing, the Business Profile is claimed or deliberately declined, the scan has been run and read back, anything worth fixing has gone through `update` and is live, and the brief and `PROGRESS.md` record what was done. Tell the owner in three or four lines what exists now, what to expect and when, and that saying "how are we doing on Google" any month runs the loop again. "How are we doing" alone is the wider check-in in `refresh`; mention it in the same breath.
