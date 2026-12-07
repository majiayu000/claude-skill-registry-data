---
name: magnet-programs
description: Finds and prepares the open source contribution programs a project can join, from the maintainer's side - 50+ programs including GSSoC, Hacktoberfest, GSoC, SWoC, WOCS, SSoC, KWoC, Outreachy, ESoC, C4GT, OSPP, LFX and GHC Open Source Day - with how a project gets in, current windows, size and stipends, plus always-on listings, bounty platforms, maintainer perks and funding. Plans a year with no dead season, writes project-admin applications, and sets up program labels, points and opt-in tracking. Use when asked which open source programs to join, how to apply as a project admin or mentor org, how to prepare a repo for Hacktoberfest/GSSoC/GSoC or a winter/summer of code, or how to keep contributors coming after a program ends.
license: MIT
metadata:
  author: Priyanshu Doshi
  repo: https://github.com/Priyanshu-byte-coder/contributor-magnet
---

# Magnet programs

Programs are the biggest single lever for contributors: hundreds of first-timers can arrive in a few weeks. They're also the biggest risk: when a program ends with nothing after it, new contributions drop to almost zero.

The full list, sorted by how a *project* gets in, is in [references/programs.md](references/programs.md). How to run one well is in [references/playbook.md](references/playbook.md).

## Run it

1. **Check today's date** and read `references/programs.md`. Dates there were researched on 2026-12-03 and change every season: before recommending a program, open its official link and confirm the current window. If you can't verify it, say so.
2. **Fit the project.** Ask or infer:
   - Eligibility: any public repo (open-call programs), an org that can fund interns (Outreachy, ESoC), a foundation project (LFX, Season of KDE), digital public good (C4GT), a woman or non-binary core maintainer (GHC Open Source Day).
   - Capacity: how many PRs a week can the maintainers review? GSSoC-sized programs bring hundreds; a solo maintainer should pick a medium program or cap claims hard.
   - Audience: India-based seasonal programs bring many students and first-timers; paid programs bring fewer, stronger contributors.
3. **Recommend a calendar**, not one program: what's open now, what's next, and how to chain them so there's no dead season (the chain is in `programs.md`). Say what each needs from the maintainer and by when.
4. **Help apply.** Draft the project-admin or org application from the real repo: what it does, stack, number and kind of open issues, mentors available, past contributor numbers, and why it suits newcomers. Short and specific beats long and generic. The maintainer submits it.
5. **Prepare the repo** before the start date, using the playbook checklist: issue backlog (`magnet-issues`), claim cap and idle-claim bots (`magnet-bots`), program tracker (`install.mjs --program ...`), CONTRIBUTING section and PR-template checkbox (`magnet-setup`), README note (`magnet-readme`).
6. **Plan the end** on day one: what follows, how participants will be thanked, and what gets removed (labels, workflow, checkbox) when it closes.

## Hacktoberfest changed in 2026

Since 2026, Hacktoberfest no longer rewards pull requests; it moved to open source AI and in-person Fests after maintainers burned out on spam PRs. The `hacktoberfest` topic still works as discovery (~147k repos carry it), but don't expect a PR wave from it. Don't tell contributors their October PRs earn Hacktoberfest rewards unless the current rules say so.

## Don't

- Don't promise a program's dates, stipends or acceptance without checking the official page.
- Don't join a big program without the claim cap, idle-claim bot and a review plan in place. The flood arrives in the first 48 hours.
- Don't label every PR as a program PR. Make it opt-in; not every contributor is a participant.
- Don't leave dead program automation and labels after the program ends.
