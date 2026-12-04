---
name: process-audit
description: Monthly audit that HQ's policies, processes, skills, personas, GitHub workflows and Claude routines line up — nothing missing, orphaned or contradictory — and that content in skills which belongs in policies or processes is moved there.
context: fork
agent: auditor
---

# Process audit

Carries out the Process audit entry in `processes/monthly.md`, against `policies/skills.md`. Whether the
policies themselves are right is `/policy-review`'s; here they are the yardstick.

## 1. Run the checks

1. `mise run check-hq` (or `node site/scripts/check-hq.mjs`): docs, skills, personas and workflows, both ways.
2. List the routines with the `Claude_Code_Remote` connector in a cloud routine, or `RemoteTrigger` `list` in a local
   session. Save each response to a file outside the repos (it holds every prompt in full), then
   `node site/scripts/audit-routines.mjs <file>...`, which compares them with the cadence entries.
   - The list is cut short at about 20, and its cursor has been ignored before (2026-11-29). When the script says
     INCOMPLETE, `get` any routine whose id you know and pass those files too. What's still not seen goes in the issue
     as "not seen", never as missing or as fine.
   - If routines can't be listed at all, say so in the issue and do the rest.

## 2. Read for what scripts can't see

For every cadence entry, read its skill in full beside the entry and the policies it touches:

- **Divergence**: timing, scope, output or report visibility that differ; a bullet in the entry no step covers;
  substantial work the entry doesn't mention or another process owns; a `description` that no longer fits; a
  skill's rule that contradicts a policy or `AGENTS.md`.
- **Content in the wrong home**: apply the table and the test in `policies/skills.md`, line by line. For each
  passage to move: where from, where to, and what's left behind (a link, or nothing).
- **Policies no skill carries out**, and personas whose brief and `team.md` entry disagree.

Start with files changed since the last audit (`git log --since=<date> -- policies processes .claude AGENTS.md team.md`).
Read the rest too, but a skill unchanged since it was last found clean needs only a skim.

## 3. Act

- **PRs on `hq`**, review requested from the maintainer, one theme each:
  - `process-audit/YYYY-MM`: drift where it's clear which side is right, dead references.
  - `process-audit/YYYY-MM-<skill>`: content moved out of a skill. **At most three skills a run**, those with the most to
    move first, so each can be reviewed properly. Move wording as it stands; change a rule only by
    asking in the issue. Check that the skill still works on its own links: an agent that reads only
    the skill and what it links to must be able to do the job.
- **One hq issue**, labels `alignment` + `org`, title `org: process audit decisions, <Month YYYY>`, for what only the
  maintainer can do: routine changes (give the exact change), and which side is right where it isn't clear. None
  if there's nothing. Link the PRs.
- Before either, read the last audit's issue and PRs: carry out what was approved, and don't raise again what was
  declined.
- Finish with how many entries, skills, workflows and routines were checked, how many weren't seen, and which
  skills are next in line to slim down.
