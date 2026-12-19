---
name: verify-deploy
description: Use when a deploy to staging, a preview environment or production has just finished, before saying a change is live or working there; also for "check staging", "is it working on staging", "smoke test the deploy", or when the owner says something broke after a deploy. A green pipeline proves the image shipped, not that pages load.
---

# Verify deploy

A green deploy run proves the new build is running. It does not prove a user
can load a page, sign in, or use the thing that changed. This skill opens the
deployed site in a real headless browser, the way a user would, and reports
what broke before anyone says "live".

Done means: every listed page passed, the changed behaviour was exercised on
the deployed site, and anything not checked is named as unchecked.

## Configure for your project

Keep these in the project's agent instructions file (`CLAUDE.md`, `AGENTS.md`)
under a "Deploy check" heading. If they are missing, do not stop: take the
deployed URL from the deploy run's output or the repo's deploy config, run the
steps below on the home page, the sign-in page and the changed pages, and in
the same report ask the owner once to confirm the URL and a standing list (your
best guess as the default), offering to save it.

| Setting | Example |
|---|---|
| Deployed URL per environment | `staging: https://staging.example.com` |
| Standing pages (5 to 10 that matter most, signed in) | `/,/dashboard,/settings,/billing` |
| Sign-in path | `/signin` |
| Session file (outside the repo) | `~/.config/verify-deploy/staging.example.com.json` |
| Known noise to ignore (regex) | `googletagmanager|sentry` |

**Session file.** The owner creates it once and again when it expires. You never
handle the password. Ask them to run this, sign in by hand, then close the window:

```bash
mkdir -p ~/.config/verify-deploy && chmod 700 ~/.config/verify-deploy
npx playwright codegen --save-storage=$HOME/.config/verify-deploy/<host>.json <deployed URL><sign-in path>
```

The file holds a live session: keep it out of every repo and every log.

## Steps

1. **Confirm what is deployed.** Read the deploy run now (not from memory): it
   passed and its commit is the one you merged. If not, stop: that is the
   failure to report.
2. **Pick the pages.** The standing pages, plus every page the shipped change
   touches (read the diff: routes, components and the pages that render them,
   endpoints and the pages that call them).
3. **Run the page sweep** from the project root (it uses the project's
   Playwright; the script prints what to install if there is none):

   ```bash
   node <this skill>/scripts/check.mjs --url <deployed URL> --paths /,/settings \
     --storage <session file> --signin <sign-in path> \
     [--ignore '<noise regex>']
   ```

   Paths and the sign-in path are relative to the URL, so a URL with a base path
   (`https://host/app/`) checks `/app/...`. Each page fails on: an error status,
   a JavaScript error, a console error, a failed or 4xx/5xx request, a near-empty
   page, a bounce to sign-in, or landing on another site (an external sign-in).
   Screenshots go to a fresh temp folder (printed per page), never the repo;
   pass `--out` only with a folder outside every repo. Exit 0
   means all passed; 1 means a page failed; 2 means bad input.
   Open the screenshots of any page that failed and of every changed page.
4. **Exercise the change itself.** The sweep only loads pages. With your
   browser tool, do on the deployed site what the change is for: the
   reporter's exact steps for a bug, the main path of a feature. On staging
   you may create test data; remove it afterwards. On production, read-only:
   no creates, edits or deletes unless the owner asked for that exact action.
5. **On a failure, loop back.** Reproduce it, find the cause, fix it on a branch
   and open the PR. Then offer the redeploy in one sentence; never roll back,
   redeploy or touch production config without the owner's typed word. A failure you did not
   cause (it fails on the previous deploy too) is reported as pre-existing,
   not fixed silently.
6. **Report.** One line per page (pass or the first problem), one line for the
   changed behaviour, the screenshot folder, and an explicit "unchecked" list.

## When the session is missing or expired

The script reports "redirected to sign-in". Run the signed-out pages anyway,
give the owner the codegen command above, and report the signed-in pages as
unchecked. Do not say "live and working" while any page is unchecked.

## Rationalizations

| Thought | Reality |
|---|---|
| "The deploy is green and the commit matches, so it's live." | That proves the build shipped. Users hit pages, not builds. |
| "I checked the changed page, that's enough." | Shared layouts, auth and API changes break pages the diff never names. The standing pages catch that. |
| "I'll just mark it unchecked." | Unchecked is honest, but it is a last resort when the session is missing, not a shortcut. |
| "It's a console error, the page still renders." | Report it. The owner decides it is noise and it goes in the ignore regex. |
| "The flake will pass on retry." | Run once more. If it fails twice, it is a finding. If it passes, say it failed once. |
