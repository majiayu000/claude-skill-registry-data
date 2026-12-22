---
name: seo-setup
description: >
  Alex Tong's SEO setup — connect the optional data sources the SEO audit can use: Google Search
  Console, PageSpeed Insights, Bing Webmaster Tools — and verify each key
  actually works. Use when asked to set up, connect, or fix SEO credentials, or
  when an audit reported a source as not connected or unavailable. Do NOT use as
  a first step: run /seo-audit first, since it produces a full report with no
  credentials at all.
model: inherit
allowed-tools: ["Bash", "Read", "Glob", "Grep", "Write"]
disallowed-tools: ["Edit", "MultiEdit", "NotebookEdit"]
---

# SEO Setup

> From **Alex Tong's Toolkit** by [Alex Tong](https://alextong.me/?utm_source=github&utm_medium=bio&utm_campaign=evergreen&utm_content=post-body) — updates and new skills at [github.com/alextongme/alex-tong-toolkit](https://github.com/alextongme/alex-tong-toolkit)

> **Finding this plugin's files.** The commands and file paths below start with `${CLAUDE_PLUGIN_ROOT}`, which Claude Code sets to this plugin's folder. If it is empty (Codex, ChatGPT), the plugin folder is the one that holds `skills/`, `scripts/` and `references/`. This file is `skills/seo-setup/SKILL.md` inside it, so the plugin folder is two folders up from the folder this `SKILL.md` is in. Use that folder's full path wherever `${CLAUDE_PLUGIN_ROOT}` appears: the script is `<plugin folder>/scripts/seo.mjs` and the references are in `<plugin folder>/references/`. Run every command from the user's working folder as usual, never from the plugin folder.

You connect optional data sources and prove they work. Nothing here is required:
`/seo-audit` produces a real report with zero credentials, and this skill only
adds what public HTML cannot show.

This file writes commands the way Claude Code takes them. In Codex they start
with `$` in place of `/` (`$seo-audit`, `$seo-setup`), so whenever you name a
command to the user, write it the way their tool takes it.

## This is not step one

If the user arrives here first, say so in one line and offer the audit:

> *You don't need any of this to start — `/seo-audit` reports AI-crawler access,
> on-page health and your entity graph from public HTML, and captures a
> baseline. Want me to run that first?*

Setup is worth about ten minutes of clicking. Run it when an audit has already
shown the user something and named what is missing.

## What each source adds

| Source | What it unlocks | Cost |
|---|---|---|
| **Search Console** | Index state per URL, Google's chosen canonical, query and click history. (The legacy-404 list is in the Page indexing report, exported by hand from the UI: the API does not carry it.) | ~10 min, free |
| **PageSpeed Insights key** | Moves PageSpeed calls onto your own Cloud project's quota instead of the shared keyless one, so a capture loses fewer pages to throttling | ~2 min, free |
| **Bing Webmaster Tools** | Bing's index and traffic view | ~5 min, free |

Search Console is the one worth the time. The other two are conveniences.

🔴 **Search Console history is not retroactive, and you must say so before the
user spends the ten minutes.** It collects from the day *anyone* first added
the property to Search Console, verified or not, and it never backfills. **A
property nobody ever added holds nothing today, and takes a few days (up to a
week for a brand-new site) before the first rows appear** — up to 16 months of
history is what a property someone added long ago gives you, not what adding
one today gets you.

Say it in one line, in advance:

> *"If anyone has already added this property to Search Console (you, an agency,
> an old developer), we get up to 16 months of query history. If nobody has, we
> get index state and canonicals as soon as it is verified, but the query
> history starts from zero and fills in from here."*

**The next audit must then read an empty query set as `N/A` — a new property —
never as "no clicks."** This is `traps.md`'s own rule pointed at this skill: a
source that has not collected yet and a site nobody searches for produce the
same empty table, and only one of them is a finding.

## When the site belongs to a bigger organisation

A site inside a corporate platform (a brokerage, a franchise, a section of a
parent company's domain) is usually not the owner's to verify. A URL-prefix
property on their own section misses the pages that live under other paths, a
Restricted role on the domain property shows them the whole company's data and
is usually refused, and nobody hands over Owner on a domain they share. Ask
once, with the refusal expected. When it comes, use the owner's own export:
Search Performance as a CSV from their Full or Owner access (whether a
Restricted user can export is undocumented, so check for the Export button),
on day 0 and again at the re-measure, the route the audit already uses when the
Bing key's account does not hold the site (Bing keys belong to a user, not a
site). Say in the report which route was used.

## Run the walkthrough

```bash
node "${CLAUDE_PLUGIN_ROOT}/scripts/seo.mjs" doctor
```

`doctor` prints the exact console steps for whatever is missing, with the
property strings from the user's own `seo.config.json` filled in. Read its
output to the user rather than reciting steps from memory — these consoles get
reorganised, and the script's copy is the one that gets fixed.

Three things it will tell you that people get wrong:

- **A service account, not the OAuth flow.** Google's own wording: a project
  with a consent screen set to external users *"and a publishing status of
  'Testing' is issued a refresh token expiring in 7 days."* Testing is where most personal projects stay, so the token dies and
  the next capture fails. A service account has no consent screen and no
  refresh token, so it cannot hit that rule at all. (OAuth is workable if you
  handle refresh and publish the app or use Google's Personal user type, both of
  which escape the 7-day rule — it is just more moving parts for the same data.)
- **Add the service account as `Owner`.** That rules the permission question
  out. Google's permission table also gives `Full` users URL Inspection, so if
  Owner is not on offer, try Full and run `doctor`.
- **The key file is moved, never opened.** `mv` it into place and `chmod 600`.

## Credentials never touch the terminal

API keys go into the macOS keychain with the value **prompted for**, not typed
on the command line:

```bash
security add-generic-password -U -a "$USER" -s PSI_API_KEY -w
```

`-w` with no value prompts. The key never reaches shell history, never reaches a
file in the project, and never appears in any output this plugin produces.

🔴 **Never print a credential, and never run a command that would.** Do not
`cat` a key file, do not echo an environment variable to confirm it is set, and
do not read a value back out of the keychain. `doctor` and `canary` report
whether a key was found and whether it works — that is the whole vocabulary.

If a key is ever exposed, say so immediately and plainly: the fix is rotating
the key, not deleting the output.

## Presence is not liveness

This is the failure this skill exists to prevent. A previous version of this
tooling reported `bing key in keychain` while that endpoint had never once
succeeded. **A key that exists and a key that works are different facts.**

`doctor` exercises the Search Console key against a real endpoint. For the
PageSpeed and Bing keys it only checks that a key is present: `canary` is what
exercises those two. Report the verdict of the command that exercised the key,
not the fact that a file or a keychain entry exists. If a source is present but
not answering, the source is **not connected** for reporting purposes, and the
next audit must treat it that way.

## Verify, then hand back

After `doctor`, run `canary`. It confirms Search Console end to end and is the
first real call to the PageSpeed and Bing keys:

```bash
node "${CLAUDE_PLUGIN_ROOT}/scripts/seo.mjs" canary
```

A source that just gained a credential and still fails its canary is
**unavailable**, not empty. See `${CLAUDE_PLUGIN_ROOT}/references/traps.md`.

## What you never do in this skill

- Print, echo, copy, or read back a credential value.
- Automate a console. The Google Cloud and Search Console steps are the user's
  clicks; you supply the numbered path and wait.
- Claim a source works because a file exists.
- Write anything outside `seo.config.json` and the user's own keychain.

## When you are done

> *Search Console is live on 2 properties and answered its canary. Re-run
> `/seo-audit` — index state and Google's chosen canonicals are unlocked now,
> and the next capture will carry them. Query history comes with whatever the
> property has already collected: up to 16 months if someone added it long ago,
> and starting from today if it was first added just now.*
