---
name: nzlive
description: Builds, adapts, checks and packs small web pages and mini apps that open inside a NotZ note with NZLive. Use this skill whenever the user mentions NZLive, NotZ web pages, a "page inside my note" or a ZIP for NotZ, and also when they want a personal mini app or tracker for their phone notes (trip plan, workout log, budget, recipe, reading list, habit board, packing list) and NotZ is where it will live. Also use it to fix a ZIP that NotZ rejected, or a page that looks broken, sits under the NotZ bar or loses its data in NZLive.
---

# nzlive

NZLive opens a web page from a card in NotZ, a notes app for iPhone, iPad and the web. The user gives NotZ one ZIP. The page then works like a tiny private app: it opens full screen, runs offline and remembers what the user did.

The page runs in a locked-down viewer. Most pages that work in a normal browser tab need small changes to work here, and many failures are silent: a `confirm()` that always says no, a picture that never appears. The rules below are the ones that cause those failures.

## Choose the task

- **Create** a page from the user's content. For "NotZ için seyahat listesi yap", start with the trip example and keep labels, dates and units consistent with the user's language.
- **Update** an existing page in a working copy. Inspect its saved keys and item IDs before editing. Preserve them when labels change. If the data structure changes, load older values and migrate without overwriting unrecognized data. Keep the original ZIP intact.
- **Repair** a rejected ZIP using the troubleshooting section first. Make the smallest fix that addresses the reported problem. Preserve the layout and content unless the user requests a redesign.

## Workflow

1. **Settle what the page is for.** One page, one job. If the request is clear, start building. If something essential is missing (the trip dates, the exercises), ask for it in one short message. Use the user's real content, and write the page in the user's language.
2. **Pick a starting point.** Look through `references/examples.md`. If one of the six finished apps in `assets/examples/` is close to the request, copy it and rework it: swap the content, the pictures, the colors and the typeface until it belongs to this user. If none is close, copy `assets/starter/`, a bare working skeleton with the storage code in place, and design the page from there.
3. **Check and pack it** from the directory containing this SKILL.md. Put the output ZIP outside the page folder so repeated builds cannot include earlier archives:
   ```bash
   python scripts/check_nzlive.py path/to/page-folder --zip page-name.zip
   # or, with Node 18+
   node scripts/nzlive-tool.mjs pack path/to/page-folder page-name.zip
   ```
   Both apply the same limits as NotZ and warn about things that break in the viewer. Use whichever runtime you have. Fix every error, and fix each warning unless you know why it is harmless.
4. **Look at it** at 390 × 844 if you have a browser. Tap every control, reload, and confirm the state came back.
5. **Verify the final archive.** Run `python scripts/check_nzlive.py page-name.zip` or `node scripts/nzlive-tool.mjs validate page-name.zip`. If you changed a file during preview, rebuild the ZIP first. For updates, verify a saved item still loads after the change.
6. **Hand it over** with the steps under "Tell the user". State which checks ran and flag any untested interactions. A passing archive check alone does not confirm behavior inside NotZ.

If you can run neither, go through `references/runtime.md` by hand and zip the files so that `index.html` is at the top of the archive. If you cannot create a ZIP at all, give the user the files and tell them to select the files themselves, not the folder around them, and compress those.

## What NotZ accepts

| Rule | Limit |
|---|---|
| Format | One `.zip` with `index.html` at its root |
| ZIP size | 2 MiB |
| Unpacked size | 3 MiB, at most 64 entries (folders count) |
| File types | html, css, js, mjs, json, csv, tsv, txt, png, jpg, gif, webp, avif, svg, woff, woff2 |
| Saved data | 256 KiB per person per page |

Other file types are dropped without a message, including mp3, mp4, ttf, otf and ico. Pictures are what usually break the size limit, so resize photos to about 1000 px wide and save them as webp at quality 70 to 80.

Keep scripts and images in the ZIP. Avoid remote imports, external fetch calls, encoded scripts and tracking beacons. NotZ screens packages before storage. Outside styles and fonts may load over HTTPS from `cdn.jsdelivr.net`, `unpkg.com`, `cdnjs.cloudflare.com`, `cdn.tailwindcss.com`, `fonts.googleapis.com` and `fonts.gstatic.com`. Prefer to put them in the ZIP anyway: a page that needs a CDN shows up broken on a plane.

## Write plain HTML, CSS and JavaScript

A single `app.js` loaded with a normal `<script src="app.js"></script>` always works. These do not:

- **Local module imports.** `import { x } from './utils.js'` fails, because each script is handed to the page separately and has no address of its own. Put the code in one classic script, or bundle it first.
- **`eval` and `new Function`.** They are blocked, which rules out Alpine's standard build and Vue templates compiled in the browser. Use plain JavaScript, or a precompiled build.
- **Source projects.** React, Vite or TypeScript projects have to be built first. Pack the static output, with relative paths.
- **`@import` between your own CSS files.** Link each stylesheet from the HTML.

## Save state in localStorage, one key per thing

`localStorage` is the only storage that works. IndexedDB and cookies throw errors. NotZ saves what the page writes, syncs it to the user's devices and restores it the next time the page opens.

Give each item its own key instead of keeping everything in one JSON blob:

```js
// Good: two people can tick different items without erasing each other
localStorage.setItem('done:passport', '1');

// Risky: the last person to save replaces everyone else's changes
localStorage.setItem('state', JSON.stringify(everything));
```

This matters because pages can be shared. In collaborative mode NotZ merges changes key by key, and shows key names in the activity list, so readable names like `done:passport` help there too.

- Save when something changes. For text fields, wait until typing pauses.
- Read with a fallback, so the first open works with no saved data.
- Keep key names the same when you make a new version. The user can update the page in place and keep their data, but only if the names still match.
- Do not put passwords, API keys or anything secret in the page. Everyone it is shared with receives the files.

## Nothing leaves the page

The viewer has no network access apart from the CDNs above. There are no API calls, no analytics, no web images, no embeds, no maps and no video or audio files. If the user asks for live data such as weather or prices, say that NZLive cannot fetch it, then offer the version that works: data they type in, or data you put in the ZIP.

Put data in a `.json` or `.csv` file and read it with `fetch('data/plan.json')`. `XMLHttpRequest` does not work.

Links between the HTML files in the ZIP work and get a back button. Links to other websites are turned off, so write the address as text if the user needs it.

## Replace what the viewer turns off

| Instead of | Use |
|---|---|
| `alert`, `confirm`, `prompt` | An inline message, an undo button, a `<dialog>` or a form in the page |
| Showing a picture from a `blob:` URL | `canvas.toDataURL()` or a file in the ZIP |
| `history.pushState` routers | Show and hide sections, `#hash` links, or separate HTML files |
| Clipboard, downloads, `window.open` | Show the text so the user can select it |
| Location, camera, notifications | Manual input |

## Design for a phone held in one hand

The page fills the whole screen, behind the status bar and the home indicator, and NotZ floats its own Back and Close bar at the bottom center. The safe-area values can read as zero inside the viewer, so leave the room yourself:

- Keep text and controls out of the top 60 px. A background color or a photo can run up there.
- End the page with at least 110 px of empty space, so the last item can scroll clear of the bar. The bar is 62 px tall and shrinks to 42 px once the user touches the page. Put a fixed bottom bar of your own at `bottom: calc(92px + env(safe-area-inset-bottom))`.
- Design at 390 px wide, then give the content a `max-width` so it also reads well in NotZ on the web.
- Make tap targets at least 44 px, and inputs at least 16 px text so iPhone does not zoom in.
- Set a background color on `body`. The default is white.
- The card in the note shows the top 240 px of `index.html` as a still preview. Make that part look like a cover: a title or a picture, with no loading text and no empty band.

Give the page a look that belongs to its subject. A trip plan, a gym log and a recipe should not look like the same template with other words in it. Pick one strong idea, whether that is a color, a typeface or a way of showing progress, and keep the rest quiet.

Pictures do more for these pages than any other element. Ask the user for their own photos when the page is about their trip, their food or their people, and use an image tool if you have one. Crop each picture to the size it is shown at, about twice the CSS pixels, and save it as webp. Leave a picture out instead of shipping a gray placeholder.

## Tell the user

Give them the ZIP and these steps, in their language:

1. In NotZ, open the folder where the page should live.
2. Tap the NZLive button next to the new note button and choose the ZIP.
3. The page appears as a card. Tap it to open.

Mention that adding NZLive pages needs NotZ+ Pro. If they are replacing an earlier version, tell them to use Update on the open page, which keeps their saved data.

## When NotZ rejects the ZIP or the page misbehaves

Run a check script on the ZIP first. `references/runtime.md` lists each message NotZ shows with its cause, and describes the viewer in detail. Read it when something works in a browser but not in NZLive.
