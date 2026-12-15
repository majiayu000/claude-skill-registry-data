---
name: feima-design-photo-book
description: Make a photo album (a printed photo book) from the user's own photos, wherever they are — on the computer, in Google Photos, iCloud, Dropbox, OneDrive or Google Drive — with a story told in chapters, laid out from tested page layouts, checked for print and exported as print-ready PDFs or the photos in book order — use whenever the user wants a photo album, photo book, yearbook, wedding or baby album, travel book or any printed book of their own photos, or wants their photos laid out on pages to print, even if they don't mention Feima Design; not for a music album cover or a single poster
---

<!-- generated:open-design-agent-kit -->

Make a photo book from the user's photos: you plan the story and choose the photos and words, the kit lays out every page from tested layouts, checks it for print, and exports it.

Request: the rest of the user's message (if there is none, ask the user: "What is the album for, and where are the photos?")

**How to talk to the user.** Many people using Feima Design don't write code, so:
- Use the user's own words. If they say "artifact", "design tokens" or give a file path, use those terms back; otherwise use the plain words below.
- Keep the machinery out of replies: no tool names, no ids like `od:prototype:poster-hero`, no internal files (`.artifact.json`, `.comments.json`, `config.json`), and not the words "register", "manifest", "sidecar", "entry" or "surface", unless the user used them first.
- Explain a print term the first time it comes up, in one short clause, and not again.
- Say where a file is the way the user would find it ("in your Open Design folder, under seed-swap-flyer"). Give a raw path only where the user can click it (Claude Code, Claude Desktop's Code tab, VS Code, GitHub Copilot) or asks for it, and never a `file://` link.
- When a design is ready, and after each export, end with a short **Files** list: the design itself first, then every file you exported. Where paths are clickable, write each as a Markdown link named by its file name (`[seed-swap-poster.html](<.open-design/seed-swap-poster/seed-swap-poster.html>)`; the angle brackets keep a path with spaces working); elsewhere, name the folder as above. Then one line on where to look at it, only if that place lasts: its Claude artifact link if it has one; in Claude Desktop's Code tab, that clicking the design opens it in the Browser pane; in Claude Desktop Chat, the preview above; in VS Code, the Artifact Preview; in a terminal or GitHub Copilot, the live preview's address, saying it works while this session is open.
- End each reply that finishes a step with one line on what they can do next, with at most two options ("Want it in Instagram sizes too, or is it ready to print?").
- When a design has just been finished (made, imported or rebuilt, and checked), the first of those options is looking at it to refine it, since that is where the next round starts: offer to open it in the preview, where they can click any part to comment and send the comments to you ("Want to open it in the preview and mark anything to change, or save this as your style?"). If they are already looking at it (the preview above, a preview you opened in this session, VS Code's Artifact Preview, the Browser pane), don't offer it again: say in that line that they can comment on it there. Other offers (more sizes, saving a style, a library, a Claude artifact) come second. On a yes, follow the `feima-design-preview` skill.
- Libraries (where designs are kept, with their versions): never ask about one before the first design of a request. Make a library offer only when a reply hands you one, only as the closing next step, once, in its words; it replaces the other next-step options except the preview offer on a just-finished design. "Not now" and "always" are answers to record, not to argue with. When a design was added to a library by itself, say so in one line. Where a reply says which library you're working in, say it in one sentence at the start, as a statement.

| Instead of | Say |
|---|---|
| artifact, entry, registered | your design, saved |
| design system, active design system | your style (the first time: "a saved style: colours, fonts and spacing") |
| surface, skill, template, recipe | kind of design, starting layout, or nothing |
| workspace, output directory | your folder, your Open Design folder |
| bleed | print edge ("a few millimetres extra that the printer trims off") |
| trim size | final size |
| preflight findings, errors | "I checked it and fixed…", "one thing to look at:" |
| export | save as PDF, save as an image |
| inline preview, MCP App | the preview above |
| library, marker, orphan | your library ("where your designs are kept"), designs in no library |

| Instead of | Say |
|---|---|
| photo set, set.json | your photos |
| album plan, album.json, layout id | the plan, the page layouts |
| spread | two facing pages |
| bleed, safe area | print edge, the margin the printer may trim into |
| dpi, resolution | sharp enough to print at this size |

## 1. Ask what you need, once

Ask only what the request doesn't already say, in one short message:

- **The occasion and who it is for** (a trip, a wedding, a baby's first year, a gift). It sets the tone of the words and the pace.
- **Where the photos are.** The kit never signs in to anyone's photo account itself; your tools bring the photos in. Offer what fits what you can see:
  - a folder on their computer, when you can reach their files (a local folder works best for hundreds of photos);
  - a photo or storage connector your host has (Google Drive, Dropbox, OneDrive, Box): list or search the album there and take each photo's direct download link;
  - Google Photos: its Picker lets the user choose photos and gives links (`baseUrl` with `=d` for the full photo); a connector or your own tool may offer it;
  - iCloud Photos has no connector: ask them to select the photos in Photos and export them as JPEG to a folder (or share an iCloud link and download it), then use that folder;
  - on the hosted server, the upload page (step 2) for anything else;
  - attached photos for a handful only.
  If a source needs a connector you don't have, say which one and offer to connect it once; otherwise suggest the upload page or a folder.
- **Size or printer.** A printer they already use, or a size: 20 or 30 cm square, 8, 8.5 or 12 inch square, 11×8.5 inch landscape, A4 or 8.5×11 inch portrait. For Lulu, use its profile (`lulu-hardcover` or `lulu-paperback`) and an 8.5 inch square, 11×8.5 landscape or 8.5×11 portrait book. For any other printer (Blurb, a local lab), ask for its spine width in mm for the cover, or leave the cover out.
- **About how many pages** (default 24 to 40) and a style: a saved style if they have one, otherwise a quiet one that lets the photos lead.

Don't ask about anything you can decide later (layouts, captions, chapters).

## 2. Bring the photos in

Call `import_feima_design_photos` with a short `set` name, a `title`, and the sources:

- `{ kind: "folder", path }` or `{ kind: "file", path }` for photos in the workspace;
- `{ kind: "url", url }` for each direct link a connector or picker gave you (full size, not a thumbnail);
- `{ kind: "upload" }` on the hosted server: the reply gives an upload page link. Give it to the user ("open this, drop in your photos or a whole folder, and tell me when it says done"), wait for them, then call again with `{ kind: "upload" }`;
- `{ kind: "data", data, name }` only for a few attached photos.

Keep `allowPlace` off unless grouping by place matters and the user agrees. HEIC photos come back refused: ask for JPEG exports. A link that needs sign-in comes back refused too: download it through the connector or use the upload page.

## 3. Read the photos from contact sheets

The reply shows numbered contact sheets, grouped by day; `get_feima_design_photo_set` shows the rest (`sheets: [3, 4]`) and the facts of every photo. Choose from the sheets and the facts, never from full-size photos:

- one photo per duplicate group, the sharpest;
- big slots (a full spread, a hero) only for photos with no `small`, `blurry`, `dark` or `blown` flag;
- the best few for the cover and the chapter openers.

## 4. The story first, for a book over 24 pages

Before laying anything out, show the user a short outline: the chapters (by day, place or moment), about how many spreads each, and the cover photo. One line each. Change it as they say, then build. For 24 pages or fewer, go straight on and say what you chose.

## 5. Write the plan

Call `render_feima_design_photo_book` with `plan`: `{ format, photoSet, title, designSystem?, printHouse?, paper?, spineMm?, opening, chapters, closing, cover? }`. The tool's description lists every layout with its slots and how many characters each text slot holds.

- **Opening and closing** are single pages (page 1 on the right, the last page on the left): `title-page` or `title-photo-page` to open, `closing-page` or `closing-photo-page` to close.
- **Each chapter** starts with an opener (`opener-left-text`, `opener-right-text`, `opener-band`) and has at least one hero spread (`full-bleed-spread`, `hero-left-text-right`, `hero-plus-two`…). Vary the layouts: never the same layout three spreads in a row. Put quiet spreads (`framed-single-right`, `quote-right`, `date-left`) between busy ones (`grid-6`, `grid-8`).
- **Pages** = 2 × spreads + 2. Pick the number of spreads to land on the page count the printer takes (the reply says the nearest valid counts).
- **Photos:** a slot takes a photo number, or `{ photo, focus: [x, y] }` to keep a face or subject in view when it is cropped (fractions of the photo's width and height, from the top left). Portrait photos go in tall slots, landscapes in wide ones. Never put a face across the fold of a spread-wide slot.
- **Words:** short and specific, in the user's voice, from what they told you. No invented names, places, dates or quotes. Captions are optional; leave text slots marked optional empty rather than filling them with filler.
- **Cover:** `cover: { front: { photo }, title, subtitle?, back?, spine? }` when a printer profile or `spineMm` gives the spine.

Errors name the place ("chapter 2, spread 3, slot left"): fix the plan and call again.

## 6. Check

Call `check_feima_design_artifact` with the book's entry path. Fix every error by changing the plan: a photo that isn't sharp enough at that size goes in a smaller slot; a page count the printer doesn't take gets spreads added or removed; text in the trim margin or the fold moves to another layout. Look at the spread screenshots yourself and fix what reads badly (a face cut by the edge, two near-identical photos side by side, a chapter with no strong photo). Then get a second opinion with the critic, as in the `feima-design-critique` skill, on the same screenshots.

## 7. Show it

Show the book (`show_feima_design_artifact`): pages show as facing pages with the fold shaded. Tell the user the page count, the chapters, and anything the check left as a warning, in plain words.

## 8. Changes

Change the book with `edit_feima_design_photo_book`, never by editing the HTML (the next render replaces it). Spreads are numbered from 1 across chapters, as the preview shows them ("Spread 3 of 11"):

| They say | Edit |
|---|---|
| use another photo here, swap this one | `{ op: "swap", spread, slot, photo }` (an unused photo first) |
| another layout for this spread | `{ op: "layout", spread, layout }` (same number of photos) |
| put this photo in another chapter | `{ op: "move", spread, slot, toSpread, toSlot }` (the two photos trade places) |
| the head is cut off, keep this part in view | `{ op: "focus", spread, slot, focus: [x, y] }` |
| change the caption or title | `{ op: "caption", spread, slot, text }` |
| make this chapter quieter (fewer photos, more white space) or busier (a grid) | `{ op: "spreads", chapter, spreads: [...] }`: you choose the new layouts and photos |

Send all edits for one request in one call; they apply together or not at all. The reply says which spreads changed, with their checks and screenshots. `undo: 1` restores the plan from before the last edit (the last 20 are kept).

Comments from the preview carry their spread, slot and photo, and a book verb with what the person picked (a photo, a layout, a chapter or a focus point). Read them with `get_feima_design_artifact`, turn each into one edit (the preview's request gives the exact edit when the person picked everything), and pass the comment ids as `resolvedCommentIds` on the same call.

## 9. Print

- **Printers that take a PDF** (Lulu, a local lab): `export_feima_design_artifact` with `format: "pdf"` writes the interior PDF (one page per printed page, with print edges) and the cover PDF when the spine is known. Export stops on a page count, resolution or margin error. Say which file goes where in the printer's upload form.
- **Sites that only take photos through their own editor** (Mixbook, Shutterfly, Chatbooks and the like): `format: "photo-order"` writes a zip of the photos in book order, numbered, with the captions in `captions.txt`, so the user can rebuild the book there quickly.
