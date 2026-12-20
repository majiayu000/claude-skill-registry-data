---
name: build
description: "Step 3: turn content/brief.md into site/ (index.html, styles.css, images, favicon, robots.txt) and show the owner a preview. Fires when step 2 is ticked and step 3 is not, or when the owner wants the whole design redone."
---

# Build

Build the page from the approved brief, from one of the designs in `templates/`. Ship-ready means the owner would be happy for a customer to see it today; polish comes after launch.

## 1. Choose a design, and how to use it

Read the table at the top of `templates/README.md` and list `templates/` (a folder the table omits is the owner's own, with its own README). Match trade and tone to one and suggest it with the reason ("Bold Trade, because your customers ring you and it keeps the number on screen").

Show two or three at most. Browser mode: start the templates preview (`## Your tools` in AGENTS.md) and open `http://localhost:8790/<folder>/` for each. Narrated mode: give the addresses one at a time and ask what they see, or point them at the design gallery on the product website.

Three ways in; the owner picks one after seeing the designs:

1. **Fill one in.** The default and the fastest. Their content, accent changed, skipped sections deleted (section 3).
2. **Take one as inspiration.** Structure, section order and type scale stay; the look moves to their colours, a photo-led hero, their own shapes. Start from the folder, never an empty file.
3. **Rebuild the site they already have, in one of the designs.** Their wording from `## Existing website`, their photos, this design's structure; the old layout does not come across. Say plainly which old page became which section, as `discover` agreed.

"Start from scratch" means 2 or 3 with the closest design. Whichever way in, the page ships against the rules, design bar and anti-patterns in `templates/README.md` and every check in `review` (contrast, no horizontal scroll at 320px, both photo states). A different look after launch is `build` again from another design, not CSS edited into the page they have.

If there is a logo, sample its main colour for the accent. Record the choice under `## Decisions` at the bottom of `content/brief.md`, as three lines: `Template: <folder>`, `Approach: fill / inspiration / rebuild` and `Accent: <hex, and where it came from>`.

## 2. Images

Follow [images.md](images.md): every asset used ends up in `site/images/`, longest side 1600px or less, under 400 KB where possible. No logo means a text wordmark. In order: the owner's own photos from `content/assets/` (a photo saved off their old site is theirs; a stock photo it used is not); otherwise what the design ships with (the no-photo state is finished and stays; starter images stay too, with the standing `PROGRESS.md` line `placeholder images in use, replace with your own`, removed when the last is replaced); or, if they want something else, a generation prompt for their own image tool built from the design README's `## Images` section, its palette and its three mood words, or Unsplash or Pexels. The file then goes into `content/assets/` like any other photo of theirs.

The `AGENTS.md` hard rule holds: no generated or stock image is presented as the owner's real premises, team, product or work.

## 3. Fill the template

Read the chosen folder's `README.md` in full before touching `site/`. Then the seven steps from "Filling a template" in `templates/README.md`. On ways in 2 and 3 these still run first and the look moves afterwards:

1. Copy the folder's `index.html`, `styles.css`, `favicon.svg`, `apple-touch-icon.png` (the home-screen icon, redrawn in step 6) and `404.html` into `site/`, and, if the design carries one, its font file and licence text (the README names them). Add `site/robots.txt`, allow all. Delete `site/.gitkeep`. `404.html` is copied every time and filled from the brief in step 2; it keeps its root-relative links. `page/` is not copied (it is the sample the `pages` skill uses). **Its nav item goes with it**: in the copied `index.html` and `404.html`, delete the one anchor carrying `data-sample-page` (`page/` on the front page, `/page/` on the 404); left in, it is a broken link and `review` refuses to pass. Do not re-point it: a nav item is written the day its page exists, via `pages`.
2. Replace every piece of sample content with the brief's, section by section. Then grep `site/` for every row of that README's "Replace these" table: nothing may remain, except a value the owner says is already true of their business (real opening hours can match a sample's), which goes in `content/these-are-ours.local.md` as a list item, exactly as the row is written. `404.html` too: its `<title>`, meta description, Open Graph title and description, `h1` and the sentence under it are rewritten in the design's voice (what a visitor who mistyped should do next, and the way back to the front page). A 404 left as shipped blocks the review.
3. Delete any `data-optional` section the brief skips, and any nav link to it. Remove the attribute from the ones that stay. `data-sample-page` is never a section; its item went in step 1.
4. Set `--accent` (and `--accent-ink` if the README says so) from the logo or the brief. Do not change other tokens unless the README marks them safe. Keep the contrast floors: 4.5:1 for text, 3:1 for buttons. If their colour is too light, darken it until it clears and tell the owner in one sentence.
5. Photos: for each `data-photo` slot the brief can fill, resize and crop the photo to the slot's `data-aspect` per [images.md](images.md), add the `<img>` with width, height and real alt text, remove `is-empty`. Leave the rest empty. Never a placeholder.
6. Generate `favicon.svg` from the logo or the initial, in the accent colour, replacing the template's. Then run `node tools/social-card.mjs` last: it reads the built page and redraws `site/images/social-card.png` (1200 by 630, what shows when the link is sent) and `site/apple-touch-icon.png` (180 by 180, from the new favicon). Read what it prints: the promise drawn, the contrast measured, and the top-of-page colour against the `theme-color` in the head, which you change by hand if a token moved it.
7. Run the review skill, after sections 4 and 5; its design bar applies to the filled page.

**A rebuild builds the pages the old site needs, not just the front page.** On way in 3, read the address inventory `discover` recorded under `## Existing website`. The front page is built first, from the **fold** rows and the brief, and shown to the owner. Then each **keep** row becomes a page, one at a time, before the domain moves: `pages` section 4 is the whole procedure. Do not batch them or fill them from a template. The **fold** and **drop** rows become `_redirects` lines at deploy, and `deploy` publishes the whole set on the `pages.dev` address first so the owner sees it before their current site stops earning.

The template ships the head; fill it. `<title>` is the business name and the one-line promise, joined as the template joins them, under 60 characters; meta description 50 to 155 characters, from the promise; Open Graph title and description present. The `<h1>` is the one-line promise; the business name is in the top bar wordmark and `<title>`. The primary action appears in the hero and again as the final call to action; if its link is still `coming`, the hero button uses the next real contact method (`tel:` or `mailto:`), never `#` or an empty href. Contact details sit in the footer with `tel:` and `mailto:` links: a `tel:` href is digits only with the country code (`tel:+61400000001`), while the visible number keeps the spacing the brief uses. Lowercase filenames everywhere.

Links are relative and resolved from the page's own folder: the front page writes `images/hero.jpg`, `styles.css` and `#services`, and a page one folder down writes `../images/hero.jpg`, `../styles.css` and `../#services`. `404.html` alone writes root-relative links (`/styles.css`, `/#services`). Never a scheme (`http://`, `file://`) on anything inside the site, and every page link ends in a slash: `hot-water/`, never `hot-water`. Leave the canonical and `og:url` out: `deploy` writes them in section 5. Where the design's head marks the place with a comment, leave it.

If the owner asks for a contact form or online booking, give the `docs/enquiries.md` answer and record the choice under `## Decisions`.

Every fact on the page comes from `content/brief.md`; headings, short lead-ins and the copyright line are yours. Rewriting for rhythm is fine; adding facts is not. If the owner re-opens a settled exclusion (asking for the price list they told `discover` to leave out), ask which wins as `discover` does and record it under `## Decisions`.

## 4. Preview, look, fix

Read the page top to bottom before showing it. Serve `site/` as `docs/preview-server.md` says, confirm the `<title>` is this business, and reload after every edit. In the Claude desktop app, open it in the pane, replacing the progress board. After each reload say in one line what changed.

**Fix until clean.** Run the checker and `html-validate` together where you can. Work through `node tools/check.mjs --fixes` (or the `fixes` list in `--json`): one line per open blocker or warning, `BLOCK|warn <check> [page selector line] <fix>`. Fix each, rerun, stop when nothing is open. Tell the owner in plain English, never check ids. The `ready` and `browserChecked` fields matter: `SITE READY (browser checks not run)` means the layout and contrast were NOT checked, so say so and do not treat the page as clear.

**The look pass (browser mode, before the owner sees it).** Run `node tools/check.mjs --shots /tmp/shots` (add `--design <folder>` only to look at a design folder, never for the owner's site). It saves each page at 390 and 1440 pixels, and again with a stand-in photograph in every photo slot (`<page>-390.png`, `<page>-1440-photos.png`). Open the images against `templates/README.md` and the design's own README: overflow, tiny text, a hero that does not fit one phone screen, a missing image, a nav wrapping to two rows, a photo slot that looks wrong filled. Fix and look again. Two rounds at most, then stop and tell the owner what is left. The look pass never replaces the checker.

Narrated mode: no look pass. Tell the owner to open the preview address and read back the first screen (heading, button text, anything cut off), then make the window as narrow as it goes and read it back again. Overflow is the checker's measurement, not the owner's eyes.

The card drawn in step 6 stays in `site/images/`; `og:image` needs the live `https://` address, so `deploy` writes the tag. Tell the owner in one line that this card is what arrives when they first send the link. A real photograph beats the card; [images.md](images.md) says how.

## 5. Tune, do not redesign

Show the owner and ask one question: "What's the first thing you'd change?" Apply it inside the design: wording, accent, a photo in or out, a section deleted. Stop when they say it is good enough to go live; layout rework waits until after launch. An owner who wants none of the designs as they stand gets ways 2 and 3 from section 1.

## Done when

`site/` has the front page, the stylesheet, the favicon, `robots.txt` and `404.html`, plus any images and any pages a rebuild kept, both widths look right, the template and accent are recorded under `## Decisions` in the brief, and the owner has said it is good enough to go live. Tick step 3 in `PROGRESS.md`, add a log line, and move to `review`.
