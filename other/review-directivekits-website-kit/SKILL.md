---
name: review
description: "Step 4: run the checker on site/ and fix every blocker, then look at the page, then trace every claim back to the brief. Fires when step 3 is ticked and step 4 is not, and again before any commit in update."
---

# Review

Checks first, taste second. Section 1 is a program and the gate: nothing goes live until it says so. Report every finding to the owner in plain words with the fix already applied, unless the fix changes what the page says, in which case ask.

## 1. The checker

Run it before anything else, and fix every blocker before you look at the page:

```
node tools/check.mjs --fixes
```

`--fixes` prints only what is open, one line each: `BLOCK|warn <check> [page selector line] <fix>`. Work through that list. (`--json` carries the same list as `fixes`, plus `ready`, `browserChecked` and `meta`.) Tell the owner in plain English, never check ids. Fix and re-run until the verdict reads `SITE READY`. A blocker is not a note. It can run alongside `html-validate` (below) in parallel.

`SITE READY (browser checks not run)` is easy to read as a pass. It means the half that renders the page never ran, so contrast, overflow, the photo slots and the sticky bar are unknown. It is NOT checked: not a pass, not a blocker. The **No browser** bullet clears it.

**When the `Build` line in `PROGRESS.md` says `astro`, build first.** `npm run build`, then the checker, which reads that line and checks `dist/`. A failed build is the first blocker to fix (`help` has the row). "Run the build first" from the checker means `dist/` is missing (it is not in git). On a static site the checker reads `site/`.

`tools/README.md` explains every check; the fix is nearly always in the message. Report in three or four lines what it found and what you changed.

- **No Node.** Stop and install it: `docs/getting-set-up.md` has the line for Windows and for Mac. GitHub's run happens after the site is public: a safety net, not the gate.
- **No browser.** `Playwright is not installed here` means the package: run `npm install` once in the kit folder. If the verdict still reads `SITE READY (browser checks not run)`, there is no browser to drive: `npx playwright install chromium` (about 150 MB, once). A machine with Chrome or Edge uses one of those instead. Until one works, those checks report as not run and the page has not been checked.
- **A check you think is wrong.** Say so, with the line it printed, and fix the page rather than the checker. If it really is the checker, tell the owner it will be reported, and mail `support@directivekits.com` with the line.

Four things the program cannot judge, which stay yours:

- **Every hit it reports, against the brief.** Check each against the brief before removing anything; a number matching the design's sample by coincidence is still theirs. Where a hit under "Sample details replaced" really is theirs (opening hours are the usual one), do not reword their true hours: write the value, exactly as the checker prints it, as a list item in `content/these-are-ours.local.md`. It is gitignored, passes that one value only, and is never for a name, phone, email or address the owner has not changed. The check reads the page, not comments in `styles.css` or the HTML, but take a sample name out of a comment anyway, because the file is public.
- **A photograph still carrying a location.** The checker names the file and warns; whether it matters is the owner's call and needs one question. A photo taken at a shop whose address is on the page gives nothing away; one taken at home, where the brief says the home address must never appear, gives that away to anyone who downloads it. Say which you think this is, and run `node tools/strip-exif.mjs <file>` on any they would rather not publish.
- **`og:url` and `og:image`.** Added by `deploy`; the checker only asks that they are full `https://` addresses once they exist.
- **An `<iframe>`.** Only if the brief asked for a map or a booking embed.

Then a second opinion on the markup: `npx --yes html-validate@11 "site/**/*.html"` (the repo's `.htmlvalidate.json` applies), or `"dist/**/*.html"` when the `Build` line says `astro`. Fix every error in the file you actually edit: with the generator on, the page under `src/`, never the built copy.

If the checker warns that `content/never-publish.local.md` has not been written, write it now: one line per value that must never appear on the page (the real home address, the personal mobile, the surname). The brief holds only the *kinds* under `## Never publish`, because it is committed to GitHub; the values existed only in the conversation in `discover`. Read the kinds out of the brief and **ask the owner for each value, now** — "the brief says the home address must never appear; what is it, so I can check for it every time?" — never reconstruct one from context. A wrong value is worse than no value: the check passes forever on a page carrying the real one. `discover` has the format and the sentence to say. Without it that check reports as not run forever.

## 2. On screen

Start the preview server (`docs/preview-server.md`), then open `http://localhost:<port>/`.

Browser mode:

- **Look pass**, as in AGENTS.md: `node tools/check.mjs --shots <dir>` (add `--design <folder>` for a design) saves each page at 390 and 1440, and again with a stand-in photo in every slot. Open the images and hold them against the design bar in `templates/README.md` and the design's own README. Fix what is off, then run it again. Two rounds at most, then tell the owner what is left. It never replaces the checker.
- Check the browser console shows no errors.
- Confirm the primary action is a link or button with readable text at every width.
- Check the page is not wider than the viewport at phone width (`document.documentElement.scrollWidth > window.innerWidth` must be false). Put the window back to desktop width when done.

Narrated mode: skip the look pass (no images), and there is no phone before deploy. Ask the owner to make the browser window as narrow as it goes and read back the first screen: heading, button text, anything cut off. Then ask them to click the main button, and the phone number if there is one, and say what happens. Section 1 covers the rest.

## 3. Traceable

Every fact on the page traces to `content/brief.md`, and the only way to know that is to write it down. Checking in your head is not checking: an assistant reading its own page believes it.

Read every page in order (`index.html`, each `<slug>/index.html`, then `404.html`) and build a table as you go: one row for every number, price, name, date, opening time, service, service area, claim, qualification and testimonial. Headings, lead-ins and the copyright line are yours to write and are not rows.

| On the page | Where | In the brief |
|---|---|---|
| $120, puncture or tube | /services/, jobs list | ## Pages, /services/, Facts, "Puncture or tube, $120" |
| 0433 815 720 | every page, footer | ## Contact, Priya |
| Open Saturday 8 to 12 | /, contact | ## Contact, hours **(assumed)** |
| Cargo bikes | /, services | **NOT IN BRIEF** |

Quote the page, not a paraphrase: "the prices" instead of "$120" has checked nothing. The third is the heading and enough of the line to land on it again — or `NOT IN BRIEF`, or the brief's line with `(assumed)` carried across where `discover` marked it as filled in and the owner never said. Both are a fact with nobody behind it.

Write the table to `content/traceable.md`, replacing whatever is there: a heading, today's date, the table, nothing else. It is private, never near `site/`; an update that changes one line re-traces that row.

Then the part that catches anything, in the conversation and not in the file. Before you report anything else in this section, put every `NOT IN BRIEF` row and every `(assumed)` row to the owner directly, named, as a question:

> Three things on the page I cannot trace back to anything you told me: cargo bikes as a service, the $190 beside it, and "over ten years between us". Did you say those and I have lost them, or did I put them there?

These pass every check in section 1. Act on the answer. True: it goes into the brief first and stays on the page. Not true: it comes off the page. Never the other way round, never quietly, never by deciding for them that it is probably fine.

A table with no `NOT IN BRIEF` and no `(assumed)` rows ends in one line: how many facts were traced, and that all landed. Testimonials appear only with permission recorded in the brief beside the words; a row whose brief line has no permission is a `NOT IN BRIEF` row.

On a site with more than one page, also read for: each page says something the others do not (the `## Pages` line made good; the checker's similarity warning is the mechanical half); the contact details, hours and phone are the same on every page, being copied chrome; and the 404 page still reads like this business: their name, their voice, a way to ring them.

Then the one decision the page is built around. The checker proved there is something to act on in the first screen and at the foot; it cannot know whether it is the right something. Read the `Primary action:` and `Other ways to reach us:` lines under `## Decisions`, then the page:

- The `Primary action:` is the button in the hero and the button at the end, in the owner's own words for it.
- Everything under `Other ways to reach us:` is where the brief says it went, and quieter: smaller, in the footer, or a plain link rather than a button.
- Nothing else has been promoted to a button. Filling a design is where a second big button appears, because the template had one.

A mismatch is a fix to the page, not the brief, unless the owner has changed their mind: then change the brief first and say so.

## 4. Design bar

The list under "The design bar" in `templates/README.md`, answered yes or no about the filled page, not the empty template: filling is where a design gets diluted. The first seven are the front page's; 8 and 9 are answered on each second page and the 404.

1. **One memorable thing.** The element under "The memorable thing" in the design's README is still there, and still the only loud thing.
2. **The hero has a visual.** With no photo, the designed shape, pattern or colour field is intact: not a bare heading on a blank background.
3. **Type carries personality.** Display size at least 2.5rem at desktop, at least four distinct sizes still in use, line lengths under 80 characters.
4. **Structure means something.** No rule, number, border or label left where the information it encoded has been deleted.
5. **Rhythm.** Section padding from the spacing scale, and no two adjacent sections sharing a background by accident after a deletion.
6. **Contact within reach.** The primary action is visible in the first screen at 375px and again at the end.
7. **States.** Hover and focus designed, not browser defaults; `prefers-reduced-motion` respected; at most one motion moment.
8. **A second page carries the memorable thing at a smaller scale.** Its title band is recognisably this design's, and the current page is marked in the nav in the design's own way, keyed on `aria-current="page"` rather than a browser default.
9. **The 404 is designed.** It opens on the title band in the business's own voice, gives the primary action and the way home, and would not embarrass them if a customer landed on it.

On a second page, **1** is the memorable thing at a smaller scale on the title band, not the full hero device again. **2** is the title band in place of the hero: a designed band with the `h1`, a lead and the primary action on a ground of its own, and the front page keeps the biggest words on the site. **6** is something to act on somewhere on the page; the header and footer carry the rest. The 404 is asked 9 and nothing about composition: one sentence and a button.

Then "Anti-patterns" in `templates/README.md`: none of them. A no is a fix, not a note, and the fix stays inside the template.

## Done when

The checker says `SITE READY`, with no parenthesis after it, sections 3 and 4 pass, section 2 turned up nothing you have not fixed, `content/traceable.md` holds today's table with no row left unanswered, and you have told the owner in three or four lines what was checked and fixed. Tick step 4 in `PROGRESS.md`, add a log line, commit `site`, `content/brief.md`, `content/traceable.md` and `PROGRESS.md` by name, and move to `deploy`.
