---
name: refresh
description: "Step 9, any month after the site is live: read the site against the business as it is now and say what is worth doing, including nothing. Covers holiday and seasonal hours, the visitor numbers in plain words, prices and services that have moved, photos that no longer match, the domain's renewal date and links that have gone dead. Fires on 'how are we doing', 'is anyone visiting', 'what should I update', 'anything need doing', 'we're closed over Christmas', or when the Last refresh line in PROGRESS.md is months old."
---

# Refresh

The site is live and the business has carried on without it. This step is the check-in: read the site against the business as it is today, and tell the owner the two or three things worth doing.

Most months there is nothing, and this step exists to be able to say so. The discipline is subtraction: look for the thing that is now **wrong**, not the thing that could be **better**.

It runs any time after step 5, and is also right when they come back for one reason (Christmas hours, a price rise, a dropped service): the rest of the check costs five minutes on top.

## 1. Read first, ask second

Before you say anything, without troubling the owner (independent reads; run in parallel where supported):

- `PROGRESS.md`: the `Live URL`, `Host`, `Analytics` and `Last refresh` lines, `## Pages`, and the `## Log`.
- `content/brief.md`: all of it, and especially `## Contact` for the hours, `## Services`, `## Closures` and `## Decisions`.
- `git log --oneline -20` and `git log -1 --format=%cs`: what has changed on the site and when it last changed.
- The live page itself, at the `Live URL`. Not the local copy: the two differ if a push never landed.

**A site built before this step existed will have neither an `Analytics` nor a `Last refresh` line**. Say nothing to the owner: add both lines under `Project:` (`Analytics: _not yet_`, `Last refresh: _not yet_`), add step 9 to the list at the bottom, and carry on. A missing `Last refresh` means "never"; a missing `Analytics` is a question nobody has asked yet (section 3).

Open with one sentence in their words — "last change was the June prices, four months ago, and the site has been up eleven months". What follows is your checklist, not their agenda; do not read it out.

## 2. The calendar, first and every time

First because customers notice it: a cafe shut for two weeks with "Open 7 days" on the site is worse than an out-of-date price.

Read `## Closures` in the brief.

**If it is empty, fill it now.** The one question worth asking on a first refresh:

> Are there times of year you close, or change your hours? Christmas and New Year, Easter, a winter break, school holidays, a quiet month?

Write what they say under `## Closures`, with dates or the rule ("closed from Christmas Eve to the first Monday in January"). "None, we are open the same all year" is a real answer and gets written down too, so next year you know somebody was asked.

**If it is filled, compare today's date with it.** If a closure is within about six weeks, raise it now in one sentence, last year's dates as the suggestion: "Christmas is five weeks off; last year you shut from the 24th to the 2nd. Same again?"

Then say how it goes on the page, preferring the smaller version:

- A short line near the hours — "Closed 24 December to 2 January" — on every page that carries the hours (normally all, via the footer), as `<p class="notice" data-expires="2027-01-02">`. `data-expires` is the **last day** the notice should still show, as `YYYY-MM-DD`; the checker blocks once it has passed, or when it cannot be read.
- The same closure as a `specialOpeningHoursSpecification` entry in the `LocalBusiness` JSON-LD, with the same `validFrom` and `validThrough`. `docs/hours-and-closures.md` has the snippets and the whole routine; follow it rather than improvising.
- Where the closure is the whole story for a week, a line at the top of the front page. Take it down afterwards, the part that gets forgotten: put the date it comes down in the `## Log` line and in the calendar reminder in section 8. When the closure has passed, the notice and the JSON-LD entry both come down.
- The Google Business Profile has its own special-hours setting, seen more than the website by local customers; a closure on the site and not the listing is half a job. The owner updates holiday hours there themselves, and on Yelp, Bing Places or Apple Business Connect only if they have those listings. It is a `getting-found` job and the owner does the clicking; offer to walk it.

"We'll sort that out in December" is a correct answer. Write the date in the reminder and move on.

## 3. What the numbers say, if there are numbers

Three cases, and the `Analytics` line in `PROGRESS.md` says which.

**On.** Open the dashboard and read them back, as below. `docs/analytics.md` has what the numbers are, where they live and what they cannot tell anybody.

**Declined.** Skip this section and never re-open it.

**Nothing on the line, and nothing under `## Decisions` either.** They have never been asked. Offer once, at the end of the check-in, in two sentences: it is free on their host, sets no cookie so the site still needs no banner, and counts arrivals rather than people. `deploy` section 7 is the procedure, and a no goes on the line the same way a yes does.

Read the numbers back in three or four sentences, whole numbers, no percentages, no arrows:

> About sixty people landed on the site last month, up from forty. Most came from Google, a handful from the Facebook post in October. Nearly everyone was on a phone. The busiest day was the Tuesday after you put the prices up.

Four honest limits:

- **Small numbers are noisy.** Forty to sixty is a normal month, not growth. Do not call a change under about a third a change, or three months a trend.
- **It cannot tell you who.** No cookies; a returning person is counted again. It was built not to say whether a particular person visited.
- **It cannot tell you whether the phone rang.** Ask: "has anyone said they found you online?"
- **Nothing here is a target.** No change to the site should be made to move the count.

When the numbers say something, it is usually: nearly everyone is on a phone (open the live site on theirs); a page nobody reaches is unlinked or unwanted (a question for `pages`); or an unexpected referrer, a place worth being, worth them knowing about.

## 4. The things only the owner knows

A few short questions, asked once, taken at their word:

- **Prices.** Say how old they are rather than asking whether they are right: "the page says $95 for a call-out, and that has been there since March." Rates raised and the site not changed is the commonest fault.
- **Services.** Is everything on the page still something they do? A missing new one goes to `pages` or `update` depending on whether it needs its own address.
- **Hours and phone.** Compare with the Google Business Profile, if there is one; they drift because the listing gets updated on a phone in the moment. Make them agree.
- **Photographs.** Still the business? A different van, a refitted shop, a person who has left. Ask straight; owners look past their own photos.
- **Anything at all changed?** A qualification, an award, a second person, a move, a new area. Ask last and leave the silence; the useful answer usually turns up there.

Everything they say that is a fact about the business goes into `content/brief.md` as well as onto the page, so the next session works from something true.

## 5. The two dates nothing else watches

Both are cheap, both are annual, and both are expensive to get wrong.

- **The domain.** If the owner has their own, `YOUR-SITE.md` and the `Domain:` line under `## Decisions` record the registrar and renewal date. If that is inside three months, say so: check the card on the registrar account still works and auto-renew is on. A lapsed domain takes the website and the email with it.
- **The kit.** `KIT-VERSION` against `https://directivekits.com/kits/website/version.json`. Mention a newer one in one line at the end; run `update-kit` only if they want it.

## 6. The mechanical checks

Last, because they are cheapest. Independent; parallel where supported.

1. `node tools/check.mjs --fixes` on the site as it stands, with `npm run build` first when the `Build` line says `astro`. Silence plus `SITE READY` is the usual result. Any `BLOCK` line means something was published that should not have been: fix it before anything else here. A `notice-expiry` block is a closure notice whose `data-expires` has passed: take it down, or move the date if the closure was extended, and clear the matching JSON-LD entry (a `special-hours-expiry` warning). `SITE READY (browser checks not run)` means those checks did not run, not that they passed. The list is yours to act on; tell the owner in plain English, never the check ids.
2. **Links that leave the site.** Collect every `href` in `site/` starting with `http` (a Facebook page, a booking service, a supplier) and see what answers. A 404, or somebody else's site now, is a one-line fix; slow is not a fault. Skip the site's own pages: `tools/check.mjs` does that better.
3. **The live page against the local one.** Open the `Live URL` and confirm it shows what `site/` says. They differ if the host's build failed (a red cross on GitHub, the previous version live). The **red cross on GitHub** and **Cloudflare deployment "Failed"** rows in `help` are the fix.

## 7. Say it in one short list

Four or five lines for the owner: each a thing that is wrong now and what it would take to fix, nothing else:

> Three things, none of them urgent:
> - The call-out price on the page is $95 and you told me in June it is $110.
> - Christmas is five weeks off and the site still says open 7 days.
> - The link to your old Facebook page goes nowhere.
>
> Everything else checks out. About sixty people landed on the site last month, mostly from Google, mostly on phones. Your domain renews in March and auto-renew is on.

And where the answer is nothing, say that, in full, and do not pad it:

> Nothing needs doing. The prices are the ones you gave me in June, the hours are right, the site is loading, and the domain is paid until March. About forty people came by last month, same as the month before. I'd leave it.

Then stop. No improvements nobody asked for, no page to add, no rewrite of copy that is working. If they want more, `pages` and `update` are there.

## 8. Do the one or two, and set the next reminder

Anything the owner picks goes through `update`: smallest edit, preview, `node tools/check.mjs`, say what will change, commit in their words, push, see it live. A new page goes to `pages` first, which decides whether it wants its own address before anything is written.

**The kit cannot remind anybody of anything**, so the reminder is the owner's own calendar, set while they are still here:

- If the `Last refresh` line was empty, this is the first check-in and the reminder from `deploy` section 9 either never got set or did not work. Set it now: their phone or email calendar, repeating, a date they will actually be at a desk.
- If a closure is coming, that gets its own one-off reminder for the week before, and a second one for the day after `data-expires`, when the notice and its JSON-LD entry come down. Nothing runs by itself, so the checker only says so the next time somebody checks the site.
- If the domain renews inside six months, a one-off reminder two weeks before that date.

Say what to do when the reminder goes off: open the website folder in the assistant and say **"how are we doing"**. Repeat it every time.

## 9. Record it

Two writes:

- `PROGRESS.md`: today's date on the `Last refresh` line, and a `## Log` line saying what was found and what was done. Tick step 9 the first time this runs; it does not untick and it is not a step that finishes.
- `content/brief.md`: anything the owner said that is a fact about the business — new prices, a dropped service, the closure dates — in the section it belongs to, with the `(assumed)` marker off because they just said it. `## Closures` if section 2 filled it in.

## Done when

The owner has heard the short list, or heard that there is nothing, and knows which one it was. Anything they chose is live and they have seen it. `Last refresh` carries today's date, the brief carries anything new they said, and a reminder exists for the next one.

## How this gets started

Three things bring an owner back, most reliable first:

1. **A reason of their own** (a price rise, a new phone number, Christmas). Do the thing they came for first, then offer in one sentence: "while we are here, want me to give the site a once-over? Five minutes."
2. **The calendar reminder they set themselves**, at deploy or at the end of this step. The kit cannot see whether it was set or fires.
3. **The `Last refresh` line**, in front of you at every session start. If it is more than about three months old, or empty on a site live longer than that, say so once, in one line, at a natural pause: never before you have answered what they came for, never twice in a session.

If a date has gone by and nothing happened, nothing is broken. Pick it up where it is.
