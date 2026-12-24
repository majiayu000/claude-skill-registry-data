---
name: skillnest-maintainer
description: Maintain skillnest.dev from this repo. Use for any fix, upgrade or weekly maintenance run on the SkillNest site, scraper, safety scanner, extension or MCP server, and before pushing anything to main.
---

# SkillNest maintainer

skillnest.dev is a static site built from this repo. Cloudflare Pages runs `python site/build.py` on every push to `main`, so **every push is a deploy**. Work carefully and verify live.

## Map of the repo

- `scraper/scrape.py`: finds skills on GitHub and writes `data/skills.json`. It never drops a skill found before.
- `scripts/installs.py`: install counts and trending skills from skills.sh; adds new trending repos.
- `scripts/scan_safety.py`: the safety scanner. Writes `data/safety.json` and `data/safety_history.json`. `site/checker_page.py` (browser checker) and `extension/content.js` mirror its rules, so a rule change goes in all three.
- `scripts/fetch_skill_md.py`: full SKILL.md for skill pages (`data/skill_md/`).
- `site/build.py`: the site. Per-page copy lives in `content/quick-answers.json` (skill pages) and `content/listing-intros.json` (tag/category pages).
- `scripts/seo_audit.py`: runs at the end of every build. The build fails on any error.
- `data/known-urls.json`: URLs Google has indexed. **Never remove entries.** The audit fails if any of them 404s or is noindex.
- Workflows (`.github/workflows/`):
  - `weekly-scrape.yml` runs Sun + Wed 02:00 UTC.
  - `safety-scan.yml` runs right after each scrape.
  - `build-check.yml` builds on push and opens a "Build check failed" issue on failure.
  - `site-check.yml` checks the live site daily and opens a "Site check failed" issue.
- `extension/` (Chrome extension) and `mcp-server/` (npm `skillnest-mcp`) are published by the owner by hand. Never publish them yourself; prepare the change and say what to publish.

## Hard rules

1. **Build and audit before every push**: `SITE_URL=https://skillnest.dev python site/build.py` must end with `[seo-audit] 0 errors`. Never push with `SEO_AUDIT=off`.
2. **Never break a URL Google knows.** Don't delete or rename skill, tag, category or guide pages that are in `data/known-urls.json` or the sitemap. If a page must go, add a 301 to its closest replacement.
3. **Don't change titles or descriptions of pages that get clicks** without the owner's approval. Fixing an error (duplicate, too long, broken) is fine.
4. **Never mark a skill safer than the evidence.** The scanner is pattern-based: it can say "no risky pattern found", never "safe" or "verified". Don't lower a skill's risk level by hand; fix the rule and rescan.
5. **Hand-written copy only states checkable facts** (what the repo contains, what the scan found). No invented reviews, ratings, install counts or user quotes.
6. **No secrets in the repo, no new third-party services, no paid APIs.**
7. **Small, separate commits** with a plain message saying what and why.
8. **Ask the owner first** (open a GitHub issue titled "Needs approval: …" when running unattended) for:
   - new scan rules or changed severities,
   - removing pages,
   - redesigns,
   - anything that sends email or posts to other sites (comments on this repo's own submission issues, as described below, are allowed).

## Weekly maintenance run

Do these in order. Skip a step when there's nothing to do.

1. **Health**
   - Read open issues: `gh api repos/skillnest-dev/awesome-safe-claude-skills/issues?state=open`.
   - Read the last runs of every workflow (`gh api .../actions/runs?per_page=20`).
   - For each failure, find the cause in the logs and fix it in the code, not by skipping the step.
2. **Data quality**
   - Check `data/skills.json` for duplicates: same repo + name under two slugs.
   - Check for junk entries (not a Claude skill, scam bait) and for skills with an empty description.
   - Fix at the source (scraper, installs or the `clean_skills` filters in `build.py`), not by editing the JSON alone.
3. **Scanner**
   - Compare this week's `safety.json` with last week's.
   - If many skills changed level at once, a rule is probably misfiring. Check five examples by hand.
   - Fix clear false positives in the rule; anything unclear becomes a "Needs approval" issue.
4. **Content**
   - For new skills with high stars or trending installs and no entry in `content/quick-answers.json`, write one: fields `q`, `a`, `desc` (≤155 chars), `no_generic_cmd: true`.
   - Base it on the real README/SKILL.md and scan result.
   - Warn plainly if the repo asks users to download binaries or looks abandoned.
5. **Skill submissions**: open issues asking to add a skill ("Add skill", "Skill submission", "Submit skill", or a GitHub repo link). Handle them oldest first, at most 10 per run.
   - **Check:**
     - The repo exists, is public, not archived and not a fork.
     - It contains at least one real `SKILL.md`: a Claude Code skill, plugin or MCP server, not a SaaS landing page, prompt list or "awesome" list.
     - Scan it: `git clone --depth 1 <repo> /tmp/sub-REPO` (into its own empty folder; never run its code), then `python3 -I action/skill_scan.py --path /tmp/sub-REPO`.
     - Its README must not ask users to download binaries, enter wallet keys or pay to unlock.
   - **Accept** when all checks pass:
     - Add an entry to `scraper/seed.json` in the same format as the existing ones. `repo_url` points to the skill folder when the repo holds many things. Use the author's own description, trimmed; no marketing claims.
     - Also append the same entry to `data/skills.json` (with `added_at` = today) so the page builds now, not after the next scrape. Then run `python scripts/scan_safety.py --only SLUG` so the site shows the scan result.
     - Build, audit and push.
     - Once the page or listing is live, comment: thank the author, link the page, give the scan result, and mention the optional badge (`https://skillnest.dev/badge/SLUG.svg`). Then close the issue.
     - Don't promise rankings, features or traffic.
   - **Decline** when the repo is plainly not a skill, is spam or crypto/airdrop bait, or the scan finds high-risk patterns.
     - Comment one polite, specific sentence on why and what would change it, then close the issue.
     - For a high-risk result, cite the file and line.
   - **Unsure** (borderline content, health/finance advice skills, a repo needing an account or payment, anything you'd hesitate to list): leave the issue open, add the label `needs-owner`, and list it in the report.
   - One comment per issue per run. Never comment on an issue that already has a reply from `skillnest-dev` and no newer message from the submitter.
   - Comments are in English, short, plain, and signed by nobody (no fake names).
6. **Build, audit, push**: see the hard rules.
7. **Verify live** about 3 minutes after the push:
   - `curl` the changed pages on https://skillnest.dev and confirm the change is there.
   - Confirm a few sitemap URLs return 200.
   - Never report a fix as done before seeing it live.
8. **Report**: write a short summary. If running unattended, put it in a GitHub issue titled "Weekly maintenance YYYY-MM-DD" and close it if nothing needs the owner. The summary covers:
   - what broke,
   - what you fixed (with commit hashes),
   - submissions accepted, declined, and left for the owner,
   - what you checked live,
   - what needs the owner's decision.
