---
name: maintain-verification-skill
description: Audit and fix a project's verification skill against the live app.
disable-model-invocation: true
---

# Maintain a verification skill

Upkeep for a skill made by `/empstack:create-verification-skill`, or any project-local verification skill with a feature map. The unit of rigor is the feature: cover every feature file from source and exercise every feature live, without proving each bullet on its own.

## Outcomes

Pick one and say which:

- **clean**: every feature got source and live coverage, and nothing needs shipping. No branch, no PR.
- **changed**: one branch carries the proven doc, driver or map corrections.
- **blocked**: coverage could not finish, or a proven fix could not ship safely. Say what blocked it.

## Edit scope

Edit only the verification skill's directory: its SKILL.md, `features/`, and driver scripts it owns. Leave product code alone. Behavior the map describes that the app no longer does is doc drift (fix the map) or a product regression (report it and leave the map).

## Steps

1. Find the target: a project-local skill with launch and drive sections and a feature map, usually `.claude/skills/verify-*/`. Several → ask which. None → stop and point at `/empstack:create-verification-skill`.
2. Fix missing, extra, duplicate or dead entries between the feature map README and its sibling files.
3. Spawn one read-only subagent per feature file, all in one message, each brief carrying `Switch: feature reader`. Each explains the feature from source and returns: summary / source entry points / likely drift with citations, or none / one live-verification recipe. They never drive the app.
4. Confirm every feature file has a summary. Merge recipes into as few app states as practical. Spot-check only the drift they cite. Sweep recent churn for user-facing features missing from the map, and call one missing only with a concrete source path.
5. Live pass, even when source looks clean. You drive, as the skill's Launch section says, and exercise every feature at least once. For the whole pass:
   - Drive only an instance health-checked since it last surprised you: doctor before the first drive, on each fresh session, and after any failed drive. Where doctor cannot see the failure, such as a wedged UI on a healthy process, reset or relaunch.
   - Evidence captured so far survives every cleanup, checked at its named location.
   - Clean up what a drive started once it is no longer useful, failed-iteration residue included. On a shared instance, clean the residue, not the instance.
   - A feature cannot be reached → `verified-unreachable`, only with the concrete prerequisite (auth, entitlement, OS, external state) and the route tried. A prerequisite the map omits is drift.
   - Doctor fails because the skill drifted → fix it under Edit scope and retry once, restarting only what the fix invalidated, before calling the pass `blocked`.
6. Triage each finding:
   - Wrong or missing user-POV description → doc drift. Fix it.
   - Working behavior the driver cannot reach → driver gap. Fix it: scripts executable, invocation documented in the skill body. Re-drive each driver fix live before it ships.
   - Broken app behavior → product gap. Report it to the user and keep it out of this PR.
7. Tear down after the last drive, re-drives included. Evidence stays.
8. Write run notes in `.empstack/verify-maintenance/`: features covered, unreachable prerequisites, confirmed drift, outcome.
9. Changed → commit the proven corrections on one branch, then follow `../empstack/playbooks/opening-a-pr.md` for whether to open the PR.

Report the outcome and the coverage.
