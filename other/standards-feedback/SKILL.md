---
name: standards-feedback
description: "Turn recurring PR review findings into permanent improvements to Komputa Practice: house skills, Copier template checks, or guards. Use when asked to feed a finding back into standards. Not for reviewing code itself."
metadata:
  author: "Komputa"
  version: "1.1"
---

# Standards feedback

A finding that a house rule should have prevented is a defect in the
standards, not only in the code. Fix it where it starts, so the next repo and
the next agent do not repeat it.

## 1. List the findings

Take them from the operator's review, the PR's review comments, the fix
rounds, and the gate and CI failures of the change. One line each: what was
wrong, and the file and line where it shows.

## 2. Sort each finding

Read the house skills that cover it (`house-architecture`, the language's
`house-*`, `house-otel`, `house-delivery`, `house-shell`), the repo's
`AGENTS.md` (or `CLAUDE.md`), and `docs/enforcement-matrix.md` plus
`gates/gates.json` (7 active PreToolUse guards). Checking the enforcement matrix
first prevents duplicating an existing check or reviving a retired PreToolUse
gate (such as `block-test-weakening` or `block-branch-name`, where branch naming
lives at commit/CI in `scripts/check-branch-name.sh` rather than a PreToolUse
hook). Then put each finding in exactly one row.

| Kind | Sign | Where the fix goes |
|---|---|---|
| Project | Only this repo's facts or choices are wrong | A fix or an issue in the repo. No standards change |
| Missing | No rule covers it | A rule in the house skill, in `komputa-practice` `skills/` |
| Unclear or contradicting | Two rules disagree, or one reads two ways | One rule, reworded, in `komputa-practice` `skills/`; delete the other wording |
| Too deep | The rule is only in a `references/` file, or worded for one kind of caller | Move it into `SKILL.md`, worded for every caller (`skills/CONVENTIONS.md`) |
| Not enforced | The rule exists, the agent read it, and broke it anyway | A machine check at the highest layer of the quality funnel: a template build/lint/gate check (`template/`), a CI check, or a shared PreToolUse guard (`gates/gates.json`) across Antigravity (`adapters/antigravity/`), Pi (`adapters/pi/`), and Claude Code (`~/.claude/hooks/`) |
| Missing input | The rule needs a fact the repo never declared (for example the project profile) | A question in the template (`copier.yml`) and a line in the seeded `AGENTS.md` / `CLAUDE.md` |

Prefer a machine check to more words (`rules/working-rules.md`, "The quality
funnel"). A rule that a tool can enforce gets the check, and the prose rule
either names it or is removed if the mistake can no longer happen. More text is
the fix only when no tool can check it.

## 3. Propose, then open the PRs

Show the operator one table: each finding, its kind, the change, and the repo.
Say which findings are project only, so nothing silently changes the
standards. Then open one PR per repo, on a branch from `main`, through the
repo's forge CLI named in its `AGENTS.md` / `CLAUDE.md`:

- `komputa-practice` `skills/`: the house skill wording. Each rule complete on
  its own, with no framework assumptions (`skills/CONVENTIONS.md`).
- `komputa-practice` `template/` or `gates/`: the check or guard, with a test
  that fails on the mistake and passes on the fix, plus the matching update to
  `docs/enforcement-matrix.md` and `site/` in the same PR. Keep the repo's own
  rendered copy in step, and run `scripts/playbooks.py` if `process/playbooks.toml`
  or `process/skills.toml` changed.

Each PR's "Why" names the repo and the finding that showed the gap. Merge it
when its checks are green and nothing on it is open, unless the operator said
not to.

## 4. Close the loop

After the merge:

1. Pull `main` in `komputa-practice`.
2. If guards, adapters, or working rules changed, check live drift with
   `gates/check-live.sh` and sync the installed clients with
   `scripts/install.sh --agent antigravity --apply` (and `--agent pi` /
   `--agent claude` or `--agent all` for peer clients).
3. Sync skills (`skillshare sync` when used) and run `copier update` in the
   repo that showed the gap, so the guard holds there too.
4. Tell any agent still working in that repo what changed.

## Which repo owns what

`komputa-practice` holds the working rules (`rules/working-rules.md`), the
enforcement map (`docs/enforcement-matrix.md`), the 7 active PreToolUse guards
(`gates/gates.json`) and client adapters (`adapters/antigravity/` primary,
`adapters/pi/` and Claude Code hooks as peers), the house skills (`skills/`),
and the Copier project template (`template/`). A repo's `AGENTS.md` / `CLAUDE.md`
holds its own facts. `site/explanation/how-it-fits.md` is the map.
