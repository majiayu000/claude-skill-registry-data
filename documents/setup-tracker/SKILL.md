---
name: setup-tracker
description: Tell empstack which issue tracker this repo uses and where its domain docs live, once per repo.
disable-model-invocation: true
---

# Set up the tracker

Write the per-repo files that the Decomposition and Wayfinder playbooks and ticket-driven builds read: an `## Agent skills` block, `docs/agents/issue-tracker.md` and `docs/agents/domain.md`.

## Explore

- `git remote -v`: GitHub, GitLab, or no remote.
- `CLAUDE.md` and `AGENTS.md` at the root, and any `## Agent skills` section in them.
- `GLOSSARY.md`, `GLOSSARY-MAP.md`, `docs/adr/`, any `src/*/docs/adr/`.
- `docs/agents/`: this skill's earlier output.
- `.scratch/`: a local markdown tracker already in use.
- Bounded contexts, in the DDD sense. Almost every repo has just one.

## Ask

Lead each question with the recommended answer, so the user can accept it in a word. Skip a question exploration already settled.

1. Propose the issue tracker from the remote.
   - GitHub → GitHub, with `gh`.
   - GitLab → GitLab, with `glab`.
   - No remote → local markdown under `.scratch/<feature>/`.
   - Another tracker (Jira, Linear) → have the user say how it does each operation in [issue-tracker-github.md](./issue-tracker-github.md), and ask for any they leave out.
2. For GitHub or GitLab, check that `gh repo view` or `glab repo view` prints the project from this directory. If not, stop and say what is missing.
3. Take single-context domain docs (one `GLOSSARY.md` and `docs/adr/` at the root) without asking. If exploration found several bounded contexts, offer multi-context instead: a root `GLOSSARY-MAP.md` pointing to per-context glossaries.

## Confirm

Show drafts of the `## Agent skills` block, `docs/agents/issue-tracker.md` and `docs/agents/domain.md`, and let the user edit them before you write.

## Write

1. Write this block into `CLAUDE.md` if it exists, else `AGENTS.md`, else a new `CLAUDE.md`. Update an existing `## Agent skills` block in place and leave the surrounding sections alone.

   ```markdown
   ## Agent skills

   ### Issue tracker

   [one line on where issues are tracked]. See `docs/agents/issue-tracker.md`.

   ### Domain docs

   [single-context or multi-context]. See `docs/agents/domain.md`.
   ```

   - GitLab → end the `### Issue tracker` summary with: "Write merge request (MR) descriptions per empstack's Opening a PR playbook."
2. Write the two docs from the seeds in this folder: [issue-tracker-github.md](./issue-tracker-github.md), [issue-tracker-gitlab.md](./issue-tracker-gitlab.md), [issue-tracker-local.md](./issue-tracker-local.md) and [domain.md](./domain.md).
   - Another tracker → write `docs/agents/issue-tracker.md` from the user's description, keeping every heading and bold label of the GitHub seed and replacing its commands.
   - A doc is already there → add only the headings and labels it lacks, ask the user only about those, and keep its hand edits.

## Done

Say which files were written, that they can be edited by hand, and that a rerun switches trackers or adds a newer seed's sections to an existing doc.
