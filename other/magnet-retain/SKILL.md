---
name: magnet-retain
description: Keeps open source contributors coming back after their first PR and after a program ends - monthly contributor shoutouts with first-timers called out and ready-to-post LinkedIn/X text, a contributor ladder from first PR to triager to maintainer, seasons and milestones, recognition in the README and releases, and a plan for the post-program cliff. Use when asked how to retain contributors, thank or recognise them, grow maintainers from contributors, recover activity after Hacktoberfest/GSSoC or another program, or when a repo's contributors make one PR and disappear.
license: MIT
metadata:
  author: Priyanshu Doshi
  repo: https://github.com/Priyanshu-byte-coder/contributor-magnet
---

# Magnet retain

Getting a first PR is the easy part. Most contributors make one and never return, and a program's crowd leaves the day it ends. People come back when they're **seen**, when there's a **next step** that fits them, and when there's a **reason to come back now**.

## Run it

1. **Measure where it leaks.** From the repo's history: how many contributors made exactly one merged PR, how many made 2+, how long between first and second, and activity by month (look for a cliff after programs). A quick read:
   ```bash
   git log --format='%ad|%ae' --date=format:%Y-%m --reverse | awk -F'|' '!seen[$2]++{c[$1]++} END{for(m in c) print m, c[m]}' | sort
   ```
   That's first-time committers per month. Look for a wave during a program and a gap after it.
2. **Turn on recognition** (cheapest, biggest effect), from [references/retention.md](references/retention.md):
   - the monthly shoutout workflow (`magnet-bots`, `--only shoutout`), which drafts the post as an issue on the 1st;
   - a contributors wall in the README (`magnet-readme`);
   - names in release notes ("New contributors" is built into GitHub's generated notes).
3. **Build the ladder.** Write a short `GOVERNANCE.md` or CONTRIBUTING section: what earns triage rights, review rights, and maintainer status. Invite the first people up it. A ladder nobody climbs is decoration.
4. **Give a reason to return now:** a monthly season or theme, milestone posts, a "help wanted" issue sent personally to someone whose last PR was good.
5. **Plan the post-program month** before the program ends (see `magnet-programs` playbook): the next program, the thank-you post, personal invitations to the top participants.

## Don't

- Don't feature maintainers, their friends, or bots in shoutouts. Keep an exclude list; credibility depends on fair picks.
- Don't rank people by raw PR count alone during a points program; it rewards splitting work. Mention quality and first-timers.
- Don't promise roles, swag, internships or certificates you won't deliver.
