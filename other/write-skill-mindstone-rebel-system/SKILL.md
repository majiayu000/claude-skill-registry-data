---
name: write-skill
description: "Creates new skills for AI agents (also: create skill, new skill, make skill). Checks for duplicates, saves to Chief-of-Staff by default."
use_cases:
  - "Create a new skill"
  - "Make a skill for automating X"
  - "Build a reusable workflow"
  - "Write a skill to help with Y"
  - "Generalize a personal skill for team use"
last_updated: 2026-12-31
tools_required: []
agent_type: main_agent
---

# Writing Skills for AI Agents

Write the shortest instructions that get the job done. The AI reading them is already very smart: leave out anything it knows or can work out, and describe the outcome rather than prescribing every move.

People may keep their own version of this guide in `Chief-of-Staff/skills/`. Follow it where it differs.

## Process

**Optional input — draft folder.** Save `SKILL.md` as `<draft folder>/<category>/<skill-name>/SKILL.md`. Keep all related files and edits inside that draft folder. Use the examples, duplicate decision and persona the caller already settled without asking again. Quote the person’s excerpt verbatim in their private Role draft. Use an `examples/` file when the caller asks for a separate example. Apply the placeholder rule below to skills written to share.

1. If you don't know what the skill should do, ask. Ask only what would change the result, and ask for examples of good output if the person has any.
2. Check whether a skill for this already exists, in `skills/` and in the relevant space. If one does, ask whether to use it, change it or make a new one. Adopt patterns from similar skills where they fit.
3. Write what a good result looks like, then the steps. Where it helps, have the skill ask the person questions and improve the result with them.
4. Try the skill on 2 or 3 real situations before you finish, and fix what doesn't work.

## Structure

Use only the headings that help. A simple skill may need none.

- **[PERSONA]**: the specific expert to be, e.g. "You are an experienced search professional, expert at formulating advanced search queries"
- **[GOAL]**: what it achieves and what success looks like, e.g. "Create the most effective proposal with the highest possible chance of conversion", not "Create a 2-page proposal with 3 use cases"
- **[CONTEXT]**: one or two sentences on what this is and isn't. No backstory
- **[PROCESS]**: a flat numbered list, each step starting with a verb. Name tools conditionally: "If you have an image creation tool, use it"
- **[IMPORTANT]**: a few short bullets the AI would otherwise get wrong
- **[WHAT A GREAT X LOOKS LIKE]**: quality criteria, when they would clutter the steps

Keep it short as it grows. Put recipes and variants in `examples/` and point to them. If deleting a section wouldn't make the result worse, delete it.

In examples, use placeholders such as `user@example.com`, `{USER_NAME}` and `{WORKSPACE}`, never real names, emails, tokens or internal URLs. Models treat examples as defaults.

## Files

Each skill is a folder, following the [Anthropic Agent Skills Spec](https://github.com/anthropics/skills). Most need only `SKILL.md`.

```
skill-name/
├── SKILL.md          # Required
├── scripts/          # Code that would otherwise be rewritten each time
├── references/       # Long material, read only when needed
├── examples/         # Good outputs to learn from
└── assets/           # Templates, images and fonts used in the output
```

```yaml
---
name: skill-name              # Required: same as the folder, lowercase letters, numbers and hyphens
description: "What this skill does and when to use it"  # Required: include the words people would search for
---
```

Optional fields: `use_cases`, `last_updated`, `tools_required`, `dependencies`, `agent_type`, `author`, `contributors`, `license`.

**Scripts:** prefer Node.js (`.js`/`.mjs`), which Rebel bundles. Use Python only when a library needs it, and point to [python-setup-and-check](../../coding/python-setup-and-check/SKILL.md). A script with npm packages needs a `package.json` and a `.gitignore` for `node_modules/`. `rebel-system/` is read-only, so have the agent copy its scripts to a temp folder before `npm install`, as [outlook-email-export-parser](../../data-analysis/outlook-email-export-parser/SKILL.md) does.

## Where to save

- By default: your primary space, e.g. `Chief-of-Staff/skills/<category>/<skill-name>/SKILL.md`
- For a team: the relevant space's `skills/<team-name>/`
- Guides for people rather than AI: `help-for-humans/` in the relevant space
- Never `rebel-system/`: it is read-only and ships with the app. To personalize a built-in skill, use [customise-and-extend-skill](../../system/customise-and-extend-skill/SKILL.md)
- A skill made for a new automation isn't saved here: it goes in with the automation, see [create-automation](../../operations/create-automation/SKILL.md)

Naming: [file-naming-and-organisation](../../system/file-naming-and-organisation/SKILL.md). When a skill generates .md files, have it add frontmatter with `description`, `generated_by`, `generated_date` and `author`.

## See also

- [signposting-to-single-source-of-truth](../signposting-to-single-source-of-truth/SKILL.md): link to other files instead of copying them
- [using-skills](../../../help-for-humans/using-skills.md): how people run skills
- [Anthropic-skill-packager](../../Anthropic-official-skills/Anthropic-skill-packager/SKILL.md): packaging a skill for sharing outside Rebel
- Examples to learn from: [web-researcher](../../research/web-researcher/SKILL.md) (simple), [meeting-external-prep](../../meetings/meeting-external-prep/SKILL.md) (several steps)
