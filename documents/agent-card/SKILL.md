---
name: agent-card
description: Create or update the AGENT.md for the current Astropods agent project.
---

Create or update the `AGENT.md` for the current Astropods agent project, conforming to the agent card spec at https://docs.astropods.com/agent-card-spec.md.

## Steps

1. Check for `astropods.yml` in the project directory. This is the Astropods spec file that describes the project. If it is missing, this project needs to be migrated to Astropods first.

2. Fetch the spec from https://docs.astropods.com/agent-card-spec.md to make sure you are using the latest version before generating the required AGENT.md file.

3. Read the spec file to extract the agent name, integrations (for deriving known integration labels), and any existing `meta.description` or `meta.tags` to migrate. Those two fields were deprecated in spec v1.2 (§2.1, 'moved to Agent Card frontmatter') but are **still accepted by `ast spec validate` and read as a fallback** when no Agent Card is present — so migrating is a SHOULD, not a hard requirement, and an un-migrated spec still validates. Once their content has moved into the Agent Card frontmatter, delete them from `astropods.yml`. The whole `meta` block is deprecated; if removing those two leaves it empty or holding only `visibility`, drop the block. Then evaluate the agent name:
   - If the name is unclear, date-based, or otherwise not descriptive (e.g. a name derived from a date, an internal codename, or a generic placeholder), suggest a better name based on what the agent does.
   - If the name is not scoped to an organization (i.e. does not follow the `@org/name` pattern), ask the user whether it should be scoped and what organization prefix to use. Apply the scope once confirmed.
   - Update the `name` field in `astropods.yml` only after confirmation from the user.

4. Explore the project to understand what the agent does — read the spec file and collect all `build.context` paths declared across containers. Read source files within those directories to understand each container's role, logic, data sources, tools used, and processing pipeline.

5. Read any other source code and existing documentation to infer purpose, capabilities, and integrations not declared in the spec.

6. Write the `AGENT.md` to the project root (same level as `astropods.yml`) with:
   - YAML frontmatter: `description`, `tags`, `authors`, `capabilities`, `repository`, `integrations` (all optional per spec)
   - Markdown body: Overview, Usage, Limitations sections at minimum

## Constraints

- `description`: single sentence or short phrase, 200 characters or fewer
- `tags`: lowercase, letters/numbers/hyphens only, 10 at most
- `capabilities`: verb phrases, 100 characters or fewer each
- **These limits are hard.** `ast push` cuts a longer `description` or capability at the limit, often mid-word, and keeps only the first 10 tags. It warns (for example `AGENT.md: capabilities[0]: truncated to 100 characters`) but still pushes. Nothing checks `AGENT.md` before `ast push`, so count the characters in each of these fields before you finish, and shorten any entry over its limit.
- `integrations`: use known integration display names from the spec (e.g. GitHub, Slack, Jira) where applicable; arbitrary strings are allowed for unknowns
- `repository`: populate from the git remote URL. Use `github:org/repo` string shorthand when the agent is at the repo root. Use the object form (`type`, `url`, `directory`) when the agent lives in a subdirectory of the repo (e.g. a monorepo). Derive the subdirectory path relative to the repo root. Omit the field entirely if no git remote is configured.
- `authors`: omit entirely if you don't know who to credit. Include `account` on an entry only if the author's Astropods platform handle is known (this can be found using the Astropods CLI `ast whoami`).

## Body composition

The body is free-form GitHub-Flavored Markdown. Use the following patterns where they help the agent's story land:

- **Lead with a hook.** Open the body with a relatable problem statement or motivation, not a dry restatement of the frontmatter `description`. The description is for cards and sidebars; the body has room to evoke why the agent exists.

- **Show concrete examples.** For chat-driven agents, embed at least one literal example prompt in quotes — e.g. *Ask it "what did I save last week about CSS animations?"* Real-feeling examples beat abstract verb phrases.

- **Use bold inline labels in feature lists.** `- **Feature name** — short description` is far more scannable than plain bullets or full sentences.

- **Include a screenshot when there is a UI.** Use `![alt text](https://...)` inline. Images must be hosted at an external URL (e.g. `i.ibb.co`, `raw.githubusercontent.com`); relative repo paths usually do not render where the card is displayed.

- **Hero image and centered headline are permitted.** For agents with branding, the body MAY open with a small centered logo and project name before the Overview:

  ```html
  <div align="center">
    <img src="https://.../logo.png" alt="ProjectName" width="200">
  </div>
  <h1 align="center">project-name</h1>
  ```

  Skip if there is no logo, do not invent one unless asked or suggested.

## Deploy button

Optional guidance for a project's `README.md`, not the agent card — this skill writes `AGENT.md` and does not modify `README.md` unless asked.

You can add a **Deploy on Astropods** button near the top of a project's `README.md` (right under the H1). It takes a visitor to Astropods to deploy the agent in their own account:

```markdown
[![Deploy on Astropods](https://raw.githubusercontent.com/astropods/agents/latest/assets/deploy-button.svg)](https://astropods.com/deploy?repo=<owner>/<name>&path=<dir>)
```

- **`repo`:** the `owner/name` of the project's GitHub `origin` remote, without `.git`. Without a GitHub remote the button has nothing to deploy, so don't suggest it.
- **`path`:** the directory that holds `astropods.yml`, relative to the repository root (e.g. `agents/support`). Leave out `&path=` when `astropods.yml` is at the root.
- **The button builds from the repository's default branch**, so it works once `astropods.yml` is pushed there.
- **Which blueprint it deploys.** When a public blueprint is connected to this repository and path and has a successful build, visitors deploy that blueprint. Otherwise each visitor connects or forks the repository and builds it in their own account first. A blueprint published only with `ast blueprint push` is not found by repository. To connect the author's blueprint, run `ast blueprint connect` (CLI 0.40.0+) from the default branch, in the directory that holds `astropods.yml`, or use the blueprint's **Settings > Source** in Astropods. Ask first: connecting adds a push webhook to the repository and builds every push. To let people outside the account deploy it, the blueprint must be public. Ask before making it public with `ast blueprint set <name> --visibility public`.
- **Use the exact raw SVG URL shown above.** It renders the current button artwork without requiring future README edits.

Full reference: [Share a deploy link](https://docs.astropods.com/deploy-button.md).

## Notes

- If an `AGENT.md` already exists, update it rather than overwriting, preserving any existing body content the author wrote.
- Do not invent capabilities or integrations that are not evident from the code or config.
- Do not create a git branch by default. If the user explicitly asks for the work to land on a feature branch (e.g. `feat/agent-card`), create and switch to it before writing the file.
