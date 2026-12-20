---
name: discover
description: "Step 2: interview the owner about their business and write content/brief.md. Fires when step 1 is ticked and step 2 is not, or when the owner wants to change what the site says about the business before it is built."
---

# Discover

Fill `content/brief.md` by interview. It is the single source of truth: nothing goes on the page that is not in here.

## First: do they already have a website?

Ask this first: "Do you already have a website, even an old one you never look at? What's the address?" Three answers:

- **No site.** Go to `## How to interview`; nothing else in this section applies.
- **A site they want replaced.** The short road: read it, draft the brief from it, then confirm rather than ask.
- **Not a website but where they live online** (a Facebook page, a directory listing, a booking page, Instagram). Read it the same way if you can reach it, but say plainly it stays where it is: the new page links to it.

Whatever the answer, fill `## Existing website` (above `## Pages` and `## Never publish`): the address on its own line, or `none`. Everything else in this section goes under it too.

### Read it, then draft the brief from it

Browser mode: open the address (the browser pane if you have one, otherwise fetch it) and read the home page in full, then any page named in the top bar. Narrated mode: ask the owner to read or paste you the wording, home page and contact details first, other pages only if they want them carried over.

Write what you found into the brief as a first draft under the headings it belongs to: what they do and their words for it, services, hours, phone, email, service area, About, published proof (reviews, years, licences, memberships), and what photos are on the site. Their wording, tightened. Put `(from your old site, check)` beside anything unsure.

Now interview to **confirm**, not to collect. Read each heading back as it stands and ask what has changed: "Your site says blocked drains, hot water and gas fitting, and open 7 to 5 weekdays. Still right?" Headings the old site is silent on are interviewed normally. Where a draft is one borrowed sentence (an About that never says who runs the business), ask the ordinary question anyway. A site you cannot reach (dead domain, login wall) is not a problem: say so in one sentence and interview from nothing.

### Keep and drop

Under `## Existing website`, record two lists in the owner's words:

- **Keep**: wording, claims, photos and links that carry over. Ask: "Anything on there you'd be annoyed to lose?"
- **Drop**: what they have outgrown (old prices, a stopped service, a partner who left). Ask.

Photos on their own site are theirs: they save them into `content/assets/`. Anything from elsewhere (a stock photo the old builder used, a manufacturer's product shot) does not come across.

### If the old site has more than one page: the address inventory

Replacing five indexed addresses with one drops addresses customers have saved and Google has ranked. Before anything is built, decide what happens to every address the old site publishes (ten minutes).

Find every published address:

- The top bar and the footer on the home page, then the nav on each page you reach.
- `<address>/sitemap.xml`, and the `Sitemap:` line at the end of `<address>/robots.txt` if there is one.
- Search Console, if they have it: **Pages**, then **Indexed**, the only list showing what Google knows. The owner opens it and reads it out or exports it.
- Ask: "Is there an address you give people, or one that is printed on something?" A booking page or price list often has an address nobody links to.

Mark each address with them, one of three:

- **Keep as a page.** Own search intent, a legal reason, direct traffic, or a job done there and nowhere else. Built as a page in the new design, at the same address where that still makes sense.
- **Fold into a section.** About, Contact, Why us and a thin page per service are nearly always this.
- **Drop.** A stopped service, a news page last touched in 2019. No redirect: there is nowhere honest to send anyone.

Record it under `## Existing website` as a table:

```
| Old address | What happens | Where it goes |
|---|---|---|
| /services/hot-water/ | keep as a page | /hot-water/ |
| /about/ | fold into a section | /#about, 301 |
| /news/ | drop | nothing replaces it, let it 404 |
```

Later: **keep** pages exist on the day the domain moves, built one at a time by `pages` inside the build. Every **fold** gets a line in `site/_redirects` with an explicit `301` to where its content went, fragment and all. Every **drop** returns 404. Nothing is redirected to the home page wholesale.

Say aloud: the new site goes live first on its free `pages.dev` address with the agreed pages while their current site keeps earning. The domain moves only when they have looked at the whole set and said yes (`deploy` does the move, `getting-found` the Search Console side).

If a keep page is a **second real premises** with its own address, hours and phone, write "second premises" into that row: the build gives it its own structured-data block and the checker looks for exactly that. Anything with its own address that is not part of the site (booking page, online shop, another service's form) stays where it is and the site links to it. Fewer pages than the inventory is their call and usually right; more waits for `pages` after launch (section 1 of it asks whether each earns its address).

## Then: the one thing

Before any facts, settle what the website is for. Ask it as a decision, not a field:

> When someone lands on this page and you have done everything right, what do they do? Not a list. The one thing.

Push once; the first answer is usually a list in disguise:

- If they name two or three, say so plainly and make them choose: "Call, email and the booking page are all fine things to have. One of them gets the big button at the top and the big button at the bottom. Which one earns the phone call you actually want?"
- Something the page cannot do (form, booking, payment): `docs/enquiries.md` is the answer; the primary action becomes the link out to the service they choose.
- Something they cannot service (phone never answered, unread inbox): ask now, "Who answers that, and how quickly?"

Then say what happens to the others: a footer line, a smaller link beside the main button, or a sentence in the contact section, for each.

Write both under `## Decisions` in the brief, as two lines:

```
Primary action: ring the office on 02 9000 0000, because that is how every job
they have ever won has started
Other ways to reach us: email in the footer, the booking page linked from the
services section
```

Fill `## Primary action` with the label and the link or number; the `## Decisions` line is the reasoning, so nothing later quietly promotes something else.

If they cannot decide, take the one their customers already use and say it is one update to change.

## How to interview

- One question at a time, in the order of the brief's headings, written in as soon as agreed. Where a heading carries an old-site draft, read it back and ask what has changed.
- The business name, once agreed, goes into the `Business` line of `PROGRESS.md` as well as the brief.
- Reflect answers back in their own words, tightened. "So: 'Same-day emergency plumbing across the northern suburbs, no call-out fee.' Shall I use that?"
- **Mark anything you filled in yourself, every time**, even when confident (a sixth service beside the other five, a Saturday morning, a sentence rounding out a two-word About): put `(assumed)` at the end of the line. It comes off when the owner confirms the line. `review` reads these markers back off the page, so an assumption that survives is asked about again, not published as theirs.
- When they stall, offer two or three examples from their trade.
- Skipping is allowed. Write `_skipped_` under the heading and move on; the build skill leaves that section out.
- Contact: hours on a line of their own, never inside the phone line. "None, on purpose" is a real answer for hours or a phone number; record it as written.
- If "Who it's for" and "The problem" draw the same answer, take it once and write it under both. If "How it works" does not fit the business (a cafe, say), offer to skip it or reframe it as what happens when a customer walks in or orders.
- Proof needs permission. For every testimonial, ask "Are you happy for their name and words to be public?" and record the answer beside it. A review already published on their own site still gets asked: it is going somewhere new.
- Ask the exclusions question explicitly: "Is there anything that must NOT appear on the website?" Home address, a personal mobile, prices, competitor comments. Under **Never publish**, record the *kind* of thing ("home address"), never the value itself, so the brief holds nothing sensitive. When a kind collides with something already meant to appear (their own surname in About, the business phone line), ask which wins and record the exception beside the kind ("surnames, except the owner's own in About"). If they cannot decide there and then, write "asked for, not yet decided" beside the kind and settle it under `## Decisions` before the page goes live.
- Then write the real values into `content/never-publish.local.md` (below), this session.
- With an old site this matters more: the home address, a retired mobile, old prices and a former partner's name are usually still on it. Say plainly that nothing on the old site carries over unless it is in this brief.
- Assets: ask for the logo and photos, confirm they are in `content/assets/`, list them with `ls`. Large files and SVG logos are fine. HEIC is fine on a Mac; on Windows build will ask for a JPEG, so say so now if you see `.HEIC`. Photos "on my phone" or "coming later" are normal: record the file names under **Brand** as `coming: hero-shopfront.jpg`, say the site will be built with empty photo slots (the designs are made for it) and the photos added as an update. A link they will send later (booking page, online form) is recorded `coming: link` beside the item.
- Leave the final `## Decisions` heading alone: build, deploy and domain write to it, and packs read it.

## Last: anything that needs a page of its own

The site is one page unless there is a reason for a second, which usually turns up in this interview (prices, menu, gallery, a service that is really a different business). Collect what goes on that page now. Ask once, after the facts are in:

> Is there anything a customer would go looking for on its own, a price list, a menu, a gallery, one of your services? Everything else goes on the one page.

A page earns its own address when people search for that thing rather than the business name, for a legal reason, when the address is already written down, or for a job done there and nowhere else (`pages` section 1 is the long version). "Nothing" and "not yet" are common, right answers, and end the section.

**If they name one, collect what goes on it now.** A brief promising "a price for each one" with no prices leaves build to stop and ask weeks later or invent plausible numbers. Nothing may be invented, so the numbers come from the owner.

Two or three questions per page:

- What is on it that is not on the front page, in their words.
- Then the facts themselves, one at a time, written down as they say them: **every price, if it is a price list. Every item and what it costs, if it is a menu. Each service's own detail, if it is a page per service.** Read the list back when it is done.
- What the facts do not cover, which customers ring about: the call-out fee, what is included, the exclusion, the "from" in "from $95".

Write it under `## Pages`, one block per page:

```
### /services/
Purpose: the prices are why people ring, and why the ones who don't, don't.
Carries: the six jobs, a price on each, and what the price does not cover.
Facts:
- Puncture or tube, $120, done at the door
- Gears and brakes service, $160, booked in, a part may have to come in
- E-bike check, $190; battery faults go back to the dealer, not us
- Call-out included within 10km of Brunswick, $25 beyond that
Added: 2026-09-13
```

`Carries:` is the promise and `Facts:` pays for it. Never write a `Carries:` line naming a kind of fact with no facts under it.

If the numbers are not to hand, record `coming: the price list` and say: the front page goes ahead now, the numbers page is built the day they arrive, nothing is made up between.

Two extra pages is the limit for one sitting; the rest wait for `pages` after launch. Leave `## Pages` in `PROGRESS.md` alone: it lists pages that exist.

## The never-publish file

The brief records kinds because it is committed to GitHub, but only values can be checked. So values live in `content/never-publish.local.md`, in `.gitignore`, never leaving their laptop. Write it as soon as the exclusions question is answered, one markdown list item per value:

```
# Never publish

Real values, for the checker. This file is in .gitignore: it stays on this
laptop, it is never committed and it never goes to GitHub.

- 12 Marsden Street Parramatta NSW 2150
- 0412 345 678
- Whitfield
```

One value per line, as it would appear if it slipped onto the page. A phone number goes in with the owner's spacing; the checker also tries it with spaces and brackets removed. Where an exception was agreed ("surnames, except the owner's own in About"), put only the value that must never appear, or the check fires on the page working as intended.

Tell the owner in a sentence: this one file holds the real details so the kit can check for them every time the site changes, and it is the only file in the project that stays off GitHub. `review` greps the whole folder for every value; without the file that check reports as not run, which looks like a pass.

If they would rather not write the values down, that is their call: say the check stops after today, and record it under `## Decisions`.

## Before they say yes

Read the brief back in two parts. First the facts, briskly, heading by heading. Then, separately and slowly, every unconfirmed line (`(assumed)`, `(from your old site, check)`, `coming:`), one at a time, as a question about those lines only.

> Three things in here you didn't actually tell me, I filled them in. That you do cargo bikes. That Saturday is 8 to 12. That there's ten years between the two of you. Any of those wrong?

Confirmed lines lose their marker there and then; wrong ones come out. Anything they are unsure of keeps the marker, and `review` asks again before it goes live.

## Done when

Every heading in `content/brief.md` has content or `_skipped_`, `## Existing website` holds the address or `none` (and, where there was a site, **Keep** and **Drop**, and the address inventory table where it had more than one page), `## Decisions` holds the `Primary action:` and `Other ways to reach us:` lines, `## Pages` holds a block with a `Facts:` list for every page beyond the front one that has been agreed (or `coming:` where the facts are still to come), **Never publish** has been asked and `content/never-publish.local.md` written (or the owner's refusal recorded), every line still marked `(assumed)` has been put to the owner one at a time, and you have read the whole brief back and the owner has said yes. Tick step 2 in `PROGRESS.md`, add a log line, and move to `build`.
