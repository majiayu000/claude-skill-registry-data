---
name: update
description: 'The forever workflow: change wording, hours, prices, photos, services or colours on a live site, preview, commit, push, confirm live. Also installs a pack the owner has dropped into the project. Fires when step 5 is ticked and the owner asks for any change, however small.'
---

# Update

The site is live. Every change follows the same short loop so the owner learns it by repetition.

1. **What and where.** Ask what they want changed if unclear. Find it in `site/index.html` (or another page's `index.html`, `styles.css`, or `content/assets/` for a new photo). With more than one page, say which page before editing and check whether it is on more than one: a phone number, an opening hour, a nav item, anything in the top bar or footer lives in every page's file and is changed in all of them in the same edit. With the generator on (`Build` line says `astro`) the top bar and footer live in `src/layouts/Base.astro`, a page's words in its file under `src/pages/`, and nothing in `site/` or `dist/` is edited by hand. A business fact (hours, phone, a new service) updates `content/brief.md` too. If it re-opens something under **Never publish**, ask which wins as `discover` does and record the answer under `## Decisions`. Photos promised earlier: the owner drops them into `content/assets/` and says so, then the build skill's image step fills the empty slots. Changes stay inside the template as `templates/README.md` and the template's own README allow: wording, the accent, a photo in or out, a section deleted. A different look after launch is `build` again, never CSS edited into a new design. A **new page** (menu, gallery, privacy policy, page per service) goes to the `pages` skill, which comes back here for the last three steps.
2. **Smallest edit.** Change that, nothing else. A new photo goes through the build skill's image step.
3. **Preview.** Start the preview server per `docs/preview-server.md` (with `astro`, the `preview-astro-windows` or `preview-astro-mac` launch configuration, `npm run dev`, port 8787, rebuilds as you edit) and open `http://localhost:<port>/`. Reload, read the changed section, say in one line what changed and where to look. If the change shows (layout, colour, photo, a longer line), do the look pass from AGENTS.md on that page: `node tools/check.mjs --shots <dir>`, open the images against the design's rules, fix, look again; two rounds at most, then say what is left. Narrated mode: skip the look pass; ask them to open the address and read back the part that changed.
4. **Check.** With `Build` saying `astro`, `npm run build` first and fix a failed build before anything else; the checker then reads `dist/`. Then `node tools/check.mjs` (`html-validate` can run alongside). `SITE READY` and you carry on; any blocker and you work through `node tools/check.mjs --fixes`, rerun, and commit nothing until it reads `SITE READY`.. Even a one-word change can break a page at 320px. Fixes are applied quietly unless they change what the page says; tell the owner in plain English, never check ids.

   Then the one-row version of `review` section 3. Did this change put a number, price, name, hour or claim on the page? If so, only a fact the owner gave in this conversation is allowed: find its line in `content/brief.md`, and if none, ask. Update or add its row in `content/traceable.md`, leave the rest alone. A change that touched no fact (a colour, a heading, a better photo) says so in three words and moves on.

   If the checker cannot run at all, this change stops there, as in `deploy`. No Node: install it from `docs/getting-set-up.md`. `SITE READY (browser checks not run)` means NOT checked: Playwright is missing or has no browser, so contrast, overflow and photo slots went unmeasured on a page you just edited; `review`'s **No browser** bullet has the two commands that clear it. If the owner would rather go ahead, that is their call, but a decision and not a shrug: say which checks did not run and what each covers, and write it under `## Decisions` in the brief with the date.
5. **Save.** Only once step 4 is clean, the build included. Say what will change in one sentence, wait for yes, then `git add` the named files, `git commit -m "<what changed, in the owner's words>"`, `git push`.
6. **Live.** Name the host from the `Host` line in `PROGRESS.md`, never one they are not on: "Cloudflare is publishing it now, about a minute. Here's the link." After a minute open the live URL from `PROGRESS.md`, read it, confirm the change is there. Narrated mode: the owner opens it and tells you.

If step 5 is not ticked, the site is built but not live: run steps 1 to 5, skip 6, and say the change goes live with the first deploy.

**Once the change they came for is live, and only then, look at the `Last refresh` line in `PROGRESS.md`.** If it is empty, missing, or more than about three months old, offer once, in one sentence: "while we are here, want me to give the whole site a once-over? Five minutes", and run `refresh` if they say yes. Never twice in a session; on a no, drop it.

A seasonal closure is this loop: "we're closed over Christmas" is a line near the hours, on every page that carries them, checked and pushed like a price. Set the reminder for the day it comes down when you put it up, and say the Google Business Profile has its own holiday setting that customers see more often than the website. `refresh` section 2 is where closures get noticed in advance.

Tick step 6 in `PROGRESS.md` only once a change has been seen on the live address, in the next commit after that.

## Approving a change on a phone

Optional. An alternative to the laptop preview in steps 3 and 5 for an owner who is away from their laptop or would rather approve on their phone. It needs three things: the `Host` line in `PROGRESS.md` says Cloudflare Pages, the site is deployed from the owner's GitHub repository (a drag-and-drop upload has no Git connection and no previews), and `gh` is installed and signed in. If any is missing, say so plainly: the laptop preview is the way, or send screenshots from `node tools/check.mjs --shots <dir>`. Do not improvise another route.

1. Run steps 1 to 4 as normal, the checker reaching `SITE READY`.
2. Instead of step 5: create a branch (`git switch -c preview/<short-name>`), `git add` the named files, commit there, and `git push -u origin preview/<short-name>`. Say what will change and wait for yes first, as in step 5. Never force-push.
3. `gh pr create` from that branch into the live branch, with a one-line title in the owner's words.
4. Cloudflare Pages builds its own preview address for every pull request that comes from the owner's own repository ([preview deployments](https://developers.cloudflare.com/pages/configuration/preview-deployments/)). It takes a minute or two. Find the link in the pull request's checks or comments (`gh pr checks <n>`, `gh pr view <n> --comments`), open it yourself and confirm the change is there, then send it. The owner opens it on their phone and never needs to open GitHub.
5. Before sending, say this plainly: a preview address is not listed anywhere, but it is not password-protected either, so anyone who has the link can open it. Do not use this route for a change that shows something they would not put on the live site. Nothing from `content/never-publish.local.md` goes into a preview, ever.
6. Changes wanted: edit on the same branch, run step 4 again, commit, push; the preview updates. Approved: `gh pr merge <n> --squash`, `git switch` back to the live branch and `git pull`, then step 6 as normal and confirm on the live address. Not wanted: `gh pr close <n>`, leave the live site as it was, and ask whether to drop the branch and the change.

## Installing a pack

A pack is a folder the owner has dropped into the project, usually `packs/<name>/`, containing a `SKILL.md`. When they say they have added one:

1. Read its `SKILL.md`; say what it adds, in one sentence, before installing.
2. Copy the whole folder to `.agents/skills/<name>/` and `.claude/skills/<name>/`. Both copies, always.
3. Add a line under `## Packs` in `PROGRESS.md`: the pack name and today's date.
4. `git add` the named folders and `PROGRESS.md`, commit "Add the <name> pack", push.
5. Tell the owner the pack is in and what to say to start it. It reads `content/brief.md`, so it will not re-ask what they have answered.

## Done when

The change is visible on the live URL and the owner has seen it.
