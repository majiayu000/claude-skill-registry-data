---
name: skill-authoring
description: Use when creating or upgrading a skill in this repository, to author a specialized procedure with honest risk metadata, declarations upheld, a verification section and routing scenarios, and to test it before marking it stable.
metadata:
  id: core.skill-authoring
  title: Skill Authoring
  version: 1.0.0
  status: stable
  summary: Create or upgrade a skill as a tested procedure, with honest risk, upheld declarations, verification and routing scenarios, and admit it only on evidence.
  domains: core
  capabilities: skill-authoring, documentation, evaluation-design
  skill_type: procedure
  keywords: author a skill, create a skill, new skill, skill authoring, SKILL.md, skill metadata, routing scenarios, upgrade a skill, skill template
  inputs: skill-idea, existing-catalog, declarations
  outputs: skill-file, routing-scenarios, quality-report
  risk.level: low
  risk.confirmation: never
  compatible_harnesses: generic, claude-code, codex, cursor
  related_skills: core.risk-assessment, quality.retrospective
  upholds: D37, D38, D39, D42
  quality.maturity: production
  quality.test_status: scenario-tested
---
# Skill Authoring

A skill earns its place by doing something a general agent would not do as well without it. Write the procedure first, test that agents find it, and only then call it stable.

## When to Use

Use when adding a skill, upgrading a scaffold into a real skill, or changing what an existing skill tells an agent to do.

## Inputs

- The job the skill does, and two or three requests a user would type when they need it.
- The catalog: `pharaohs search "<intent>" --root .` shows overlapping skills.
- The declarations, to cite the ones the skill upholds.

## Procedure

1. Search the catalog for overlap. Upgrade an existing skill rather than adding a near-duplicate.
2. Create the file with `pharaohs create-skill <domain.slug>` so the front matter follows the Agent Skills layout.
3. Write the sections: When to Use, Inputs, Procedure (five or more concrete steps), Decision Points, Verification (three or more checks with a command or observable result), and Safety and Boundaries.
4. Set risk honestly: the level the skill's own words imply, and the confirmation it needs. Cite the declarations it upholds in `upholds`.
5. Write routing scenarios in `evaluation/skills/<id>.json`: at least three positive requests and three negative ones, written before measuring.
6. Run `pharaohs quality . --skill <id>` and `pharaohs validate .`. Fix the skill, not the scenarios, when a positive scenario fails.
7. Mark the skill stable only when the score is 80 or more with no issues. Add it to the canon if it belongs there, and run `pharaohs canon check`.

## Decision Points

- **A positive scenario does not route to the skill**: improve the description and keywords so they say what users say; do not reword the scenario to match.
- **The skill's words imply higher risk than declared**: raise the declared level; do not reword to hide the risk.
- **The skill copies text from another project**: rewrite it in this project's voice, and credit the idea in `THIRD_PARTY_NOTICES.md`.

## Verification

- `pharaohs quality . --skill <id>` reports a score of 80 or more and no issues.
- `pharaohs validate .` reports no errors for the skill.
- The scenario file has at least one positive and one negative request, and all of them pass.
- For a canon skill, `pharaohs canon check` exits 0.

## Safety and Boundaries

Never weaken or delete a scenario to make a skill pass (D38). Never claim a test status the scenarios do not support (D39). Keep SKILL.md under 500 lines and move long material into references loaded on demand.
