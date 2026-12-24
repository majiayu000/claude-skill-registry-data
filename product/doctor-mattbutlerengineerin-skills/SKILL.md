---
name: doctor
description: Use to check read-only whether the pipeline plugin is installed correctly here — skills, protocol, run artifacts, backlog grammar, or worktree hooks. Not next (where a run stands).
metadata:
  author: Matt Butler
---

# Doctor

Answer one question about the repo you are standing in: **is the
idea-to-prod plugin wired up correctly here?** Strictly read-only. Doctor
runs the checks that are already there and interprets what they say; it
never writes a file, never commits, and never opens an issue. Naming the
command to run is the end of its job.

## Process

Run the shipped read-only checker from the target repo root and surface its
output verbatim:

    python3 <this skill's directory>/../../tools/doctor.py [repo root]

Pass `--all-runs` to inspect completed runs too. The tool runs all four
Tier 0 checks below deterministically; stop and report any nonzero exit
or problem line without editing files.

### Tier 0 — plugin side (any repo)

1. **Every skill resolves.** Ask the harness for the installed skills and
   confirm the pipeline set is there: `next`, the stages (`idea`, `prd`,
   `ux-design`, `architect`, `decompose`, `implement`, `verify`, `review`,
   `ship`, `operate`), the maintenance entry `capture`, and the utility
   skills.

2. **The protocol is readable.** Read the pipeline protocol from the
   installed plugin (`docs/pipeline-protocol.md` two levels above this
   skill's base directory). Read the installed plugin's version too, from
   `.claude-plugin/plugin.json` two levels above this skill's base
   directory, and name it in the report above the summary
   (`plugin: idea-to-prod <version>`). Plugin caches (Claude Code,
   Antigravity, Codex) refresh only when that version moves, so a stale
   cache looks exactly like a current one until something names the
   number.

3. **Any run artifacts parse.** Walk the candidate run directories (`docs/`
   plus every `docs/features/*/` and `docs/fixes/*/`). Skip every run the
   protocol calls complete (a reached `release.md`, a populated
   `retro.md`, or a `summary.md` left by compaction) unless the user asks
   for every run, and say how
   many complete runs you skipped. For each artifact present in the runs
   left, check what the protocol requires: a frontmatter block that
   parses, a `stage:` matching the artifact, a `run:` in a legal form
   (`product`, `feature:<slug>`, `maintenance:<slug>`), a `date:`, plus
   the conditionals — `ux:` on a `prd.md`, `re-entry:` on a `defect.md`,
   and a `ux-reason:` whenever `ux: not-applicable`. Report which run you
   would orient to and what its next stage would be, so the user can check
   the answer against what they expect. If `docs/backlog.md` exists, check
   every line against the seed grammar.

   A repo with no artifacts at all is not a problem — it is a greenfield
   repo, and Idea is the honest answer.

4. **No linked worktree runs another checkout's hooks.** A linked
   worktree shares the main checkout's git config, so a `core.hooksPath`
   that is absolute and points outside the worktree (husky's
   `<main>/.husky/_` is the usual one) makes a branch that edits a hook
   run the main checkout's old hooks instead (#2057). Skip this when
   the directory is not a git repository or has no linked worktree.
   Otherwise read `git worktree list --porcelain`, and for each linked
   worktree read `git -C <worktree> config --get core.hooksPath`. Report
   each one whose value is absolute and not under that worktree, naming
   the worktree and the path. Fix: a per-worktree relative path, `git -C
   <worktree> config extensions.worktreeConfig true` then `git -C
   <worktree> config --worktree core.hooksPath <relative-dir>`. Print
   the commands; never run them.

### Report

5. One label-prefixed line per problem, each naming the fix, then a
   summary line:

       DOCTOR [tier 0]: docs/features/foo/prd.md has no ux: field — add `ux: required` or `ux: not-applicable` with `ux-reason:`
       doctor: 1 problem(s) — tier 0 1 problem(s)

   A clean install ends with exactly this line, word for word:

       doctor: 0 problem(s) — tier 0 ok

   A check that could not run is reported as not run, never as clean.

## Rules

- Read-only, without exception. Print the command; never run the one that
  writes.
- Degrade honestly. Name every check that did not run and why.
- Doctor never advances a run, never edits an artifact, and never fires
  from the router — it is a utility skill, invoked directly.
- Distinguish a broken install from a clean greenfield repo: an empty
  repo is a valid state.
