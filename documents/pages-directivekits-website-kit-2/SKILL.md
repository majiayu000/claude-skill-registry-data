---
name: pages
description: 'The site needs more than the one page: "add a page", "a menu page", "a page for each service", "a gallery", "a privacy policy", "terms and conditions", "a second location", "we had a news page", "can we have an about page". Runs any time after step 5, and inside the build when an existing site is being rebuilt. Decides first whether it wants its own address at all, then adds it in the same design.'
---

# Pages

Runs after step 5, or inside `build` whenever `discover` recorded a page beyond the front one (new site or rebuild). A new site's front page is built without the nav item and gains it here. Read `content/brief.md` first; never re-ask what is in it.

## 1. Does this need its own address?

A page earns its own address with **its own search intent** (people type that thing, not the business name), **a legal reason to exist**, **direct traffic** (an address saved, printed or linked to), or **a job a visitor does only there**. Otherwise a home-page section is enough.

Say which you think it is and why, in two sentences, and let the owner decide. Fastest test: **"Tell me a few things that are true of this page and not of the rest of the site."** Easy answers: a page; the same sentences with one word changed, a section. The checker warns when two pages' words are half the same (Google's doorway test). Record the decision under `## Decisions` with the reason.

## 2. What they usually ask for

- **About, Contact, Services, Why us.** Sections, almost always.
- **A menu or a price list.** A page, as HTML. A PDF may sit beside it as a download, never as the nav target (the checker blocks a nav item ending in `.pdf`).
- **A gallery.** A page of the owner's own photos, sized per `build`'s `images.md`, real alt text on each, `loading="lazy"` on everything below the first screen and nothing in it.
- **A page per service.** A page where that service has its own intent and content (prices, process, photographs, questions); otherwise a line in the services section. One at a time, each written properly, never a batch spun from one template.
- **A page per suburb.** Section 3 first.
- **A second location.** A real second premises (own address, hours, phone) gets a page and its own `LocalBusiness` block, the only case with two.
- **Privacy, terms.** Pages; section 7.
- **News or a blog.** The first honest sign the generator is worth it (section 6). Unless they will post monthly, link to wherever they already post.
- **A booking page, a shop, a form.** The page links out; give the `docs/enquiries.md` answer.

## 3. The one hard rule

No page is written to rank for a place the business is not at, and no page carries a block of place names. Google's spam policy names "blocks of text that list cities and regions that a web page is trying to rank for"; the price is a manual action against the whole site, which the owner cannot see or undo by editing.

Offer instead: a truthful service-area line in a sentence ("We cover the northern beaches, Manly to Palm Beach"), a page for a suburb they genuinely work in that carries genuinely local content (jobs done there, a local problem, travel time, a local price), and `areaServed` in the structured data (right for a business with no shopfront).

Say it as a cost: fifteen near-identical suburb pages is the fastest way to lose existing rankings, and the checker blocks place-name blocks anywhere. Offer the service-area line.

## 4. Adding a page

1. **Record it in the brief** under `## Pages`, before building: the slug, `Purpose:` for what the page is for, `Carries:` for the kinds of thing on it, `Facts:` for every one of those things written out, and the date. `Carries:` is the promise ("a price on each of the six jobs"); `Facts:` pays for it: each price, item, opening time, qualification, in the owner's words. A `Carries:` promising numbers with none under it is what this step stops: an invented price looks real. If `discover` has not collected them, ask now, before a file is copied; if the owner must look them up, write `coming: the price list` and build the page the day it arrives. An older brief lacks the heading: add it above `## Never publish`, and `## Pages` in `PROGRESS.md` after `## Packs`.
2. **Copy the design's sample second page** (design: the `Template:` line under `## Decisions`): `templates/<design>/page/index.html` to `site/<slug>/index.html`, fill it per that design's README under **Second page**: the title band in place of the hero, two to four of the design's own sections, the same header and footer as every other page. Read that README's **Type** table before writing copy: the checker measures against it, and it is outside the **Second page** section. The `<title>`, meta description and Open Graph title and description are this page's own; no two pages share them. Keep the head, top bar and footer as they are apart from the page's nav item. A design with no `page/` folder is built by hand: head, header and footer copied from `site/index.html`, the hero replaced by the README's title band, two to four of its section styles after it, the kit's `id`s once each.
3. **Links are relative, resolved from this page's own folder.** One folder down: `../styles.css`, `../favicon.svg`, `../images/…`, `../#services`, `../` for home, `./` for itself. A bare `#services` on a page without that id is a dead link; the checker blocks it. Every page link ends in a slash: `about/`, never `about`.
4. **The nav, on every page.** Same items, same order everywhere; each page's own item carries `aria-current="page"` with the design's current-page style. Five top-level items is the target (the nav stays visible on a phone); the checker warns at six and harder at eight, and the footer nav carries the rest. Header and footer are copied by hand into every page; the checker warns on drift.
5. **Where the page takes over a home-page section**, leave a summary on the home page with the section's `id` still on it and a link to the new page. Not a deletion, and not the same words twice. The `id` stays because an old `/#services` link never reaches the server, so no redirect can catch it.
6. **`site/404.html`** if it is not there yet (`build` writes it from the design; not optional). Its links are root-relative (`/styles.css`, `/#services`), because a host serves it at whatever depth the missing address had.
7. **The address goes in the head and the sitemap.** Once `Live URL` is in `PROGRESS.md`, every page carries its own canonical and `og:url`, and `site/sitemap.xml` lists every content page and nothing else: not the 404, not a verification file, no `<priority>` and no `<changefreq>`. Section 5 of `deploy` writes those; same job for one more page.
8. **`_redirects` only when a published address has moved**, every line with an explicit status code. A line without one is a 301 on Netlify and a 302 on Cloudflare Pages. Nothing else writes to that file.
9. **Preview, check, save.** Serve `site/` (`docs/preview-server.md`), open `http://localhost:8787/<slug>/`, read it top to bottom. Then `node tools/check.mjs --fixes` (every page, only what is open): work through it until nothing is `BLOCK`, and take the `warn` lines to the owner in plain words, never as check ids. `SITE READY (browser checks not run)` means the layout was not checked.
   **Look at it** (browser mode with image reading): `node tools/check.mjs --shots /tmp/shots` saves each page at 390 and 1440, with and without stand-in photos. Open the new page's images, hold them against `templates/README.md` and the design's README, fix what is off; two rounds at most, then say what is left. In narrated mode, skip this: the owner opens the page and reads back what they see; rely on the checker.
   Then section 3 of `review` for this page: trace every fact to the brief, add its rows to `content/traceable.md`, and put anything `NOT IN BRIEF` to the owner before it goes anywhere. Then the `update` loop: preview, check, commit, push, see it live.
10. **Tell Google it exists**, only if `getting-found` has run: Search Console, paste the new address, **Request indexing**, once.

## 5. What to say before the first page

Say this before the first page is written; it is what the owner is agreeing to:

The header and footer now live in two files instead of one, so every nav change is a change to every page. The checker warns on drift, but someone still makes each change. Fine at five pages; at six files of chrome it is not, and the generator is one session away and can be undone.

Then the page, and the decision line in the brief.

## 6. When the generator is worth it

Worth raising on any of: more than about five service pages, a news page they will really keep, a chrome change needed in six files, repeating content (locations, team, case studies) that one data file and layout would replace, or the owner wanting it.

Propose it with its cost; the owner decides. Read `docs/generators.md` before offering; record the choice as a `Build:` line under `## Decisions` in the brief and on the `Build` line of `PROGRESS.md` (a file existing selects nothing). Never on the first page.

## 7. Privacy and terms

The one place where you research on the owner's behalf rather than ask. Work it out once, and again only when a relevant fact changes. Read the brief for the country, business kind and what the site collects, fetch the regulator's guidance (the **Privacy and terms** row in `docs/platforms.md`), and say in plain words whether a privacy page is required, what it must contain and what happens without one. Give the owner the address you read it on.

That row covers Australia, the UK, the EU, New Zealand, Canada and California. Another country: the national data-protection authority's own government site, never a law firm's or policy-generator's summary. Write the address you used into the decision line with the date. If you cannot reach anything official, say so and take the safe default below rather than drafting from memory: an invented privacy policy is worse than none, because it reads as advice and has none behind it.

Draft it from what the site really does, not a template; write down what you were unsure of.

Then say, every time, in your own words: **this is a legal document, I am not a lawyer, and you should have it looked at before it goes live.** Terms pages work the same way; an informational site usually has no general requirement for one, but it matters once the site sells, takes bookings, or promises service.

Worked example; check it against the regulator's page on the day, do not quote it as current:

- **Australia.** The OAIC says a small business, meaning annual turnover of A$3 million or less, is mostly outside the Privacy Act. But regardless of turnover it covers a **health service provider of any kind** (the trap for this audience: physiotherapists, dentists, psychologists, gyms keeping health records), a business trading in personal information, a Commonwealth contractor, a residential tenancy database operator and others the OAIC lists. Where it applies, the policy has to say what kinds of personal information are collected and held, how, why, how somebody sees and corrects theirs, how to complain, and whether anything goes overseas.
- **Everywhere else.** Other countries differ and some are stricter (the EU has no turnover threshold). Where you cannot find the local rule, say so and take a privacy page as the safe default: the site collects a phone number and email whatever the law says.

Never tell the owner they are exempt: state the threshold and the exceptions, say which you think this is, and let them decide. If a form is added later, `docs/enquiries.md` says what changes and the page needs another look.

## 8. Taking a page away

Delete the file; the address returns 404 (Google treats 404 and 410 alike).

Add a `_redirects` line with an explicit `301` only when the content moved somewhere a visitor would want. Do not redirect everything to the home page (Google reads it as a soft 404).

Take it out of the sitemap and every page's nav in the same commit, then run the checker, which finds any link still pointing at it.

## Done when

The page is at its own address in the same design, the nav on every page carries it with `aria-current` on its own, the brief records it under `## Pages` and the reasoning under `## Decisions`, `node tools/check.mjs` says `SITE READY`, and the owner has seen it live. Add a `## Pages` line (slug, date) and a log line in `PROGRESS.md`.
