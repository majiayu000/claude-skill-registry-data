---
name: magnet-launch
description: Gets an open source repository found by contributors and users - GitHub topics, description and social preview, discovery listings (goodfirstissue.dev, Up For Grabs, CodeTriage, awesome lists), launch posts for Show HN, Reddit, dev.to, Product Hunt, LinkedIn and X written in the maintainer's voice, maintainer perk programs (free AI tools, hosting, monitoring) and funding. Use when asked how to get more stars, promote or launch an open source project, get listed on good-first-issue sites, write a launch post, or find free credits and programs for open source maintainers.
license: MIT
metadata:
  author: Priyanshu Doshi
  repo: https://github.com/Priyanshu-byte-coder/contributor-magnet
---

# Magnet launch

A contributor-ready repo nobody sees gets no contributors. Discovery comes from three places: GitHub itself, listings that newcomers browse, and posts where developers hang out.

## Run it

1. **Fix GitHub discovery first** (free, permanent):
   - Description: one line, what it does and for whom. No emoji soup.
   - Topics: 5–15, mixing language, framework, domain and `good-first-issue`/`hacktoberfest` where honest. `gh repo edit --add-topic x,y,z`.
   - Homepage URL and a social preview image (Settings → Social preview, 1280×640). The audit's `card.svg` is a fine start for a dev tool; a product screenshot is better for an app.
   - Exact labels `good first issue` / `help wanted` on real issues. That's what GitHub's `/contribute` page and recommendations read.
2. **Get listed** (one PR each, see [references/launch.md](references/launch.md)): goodfirstissue.dev (needs 3+ beginner issues and 10+ contributors), Up For Grabs, CodeTriage, awesome-for-beginners, For Good First Issue (social impact projects), and the awesome-list for the project's ecosystem.
3. **Prepare one launch** around something real: first release, a milestone, a demo video, a program acceptance. Draft posts per channel with the templates in the reference, in the maintainer's voice. Lead with what it does and a visual; ask for contributors with a specific link (`/contribute` or the good-first-issue query).
4. **Apply for perks and funding** that fit the project's stage (lists in the reference and in `magnet-programs/references/programs.md`). Draft the answers from real numbers; the maintainer submits.
5. **Measure:** stars, traffic (Insights → Traffic: referrers show which post worked), new contributors per month. Repeat what worked.

## Don't

- Don't buy stars, trade stars, or use star-for-star groups. GitHub removes fake stars and flags the repo, and it poisons every metric you'll use later.
- Don't post the same text everywhere on the same day. Each community has its own norms; Show HN and Reddit punish marketing tone.
- Don't gate anything on starring.
- Don't post on the maintainer's behalf without them reviewing every word.
