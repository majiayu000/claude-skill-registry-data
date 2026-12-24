---
name: code-review-eval-builder
description: "Turn a reviewed, merged pull request into a code-review eval case in every repository that should hold it: general-environments (packages/plugins/code-review), code_review_private, and the public code_review for public sources only. Use when the owner points at a pull request whose accepted review findings make a good test, e.g. 'add PR 812 as an eval case'."
---

# Add a code-review eval case from a pull request

A case is a merged PR where review bots raised findings that the owner accepted in a reply. The
miner in `code_review_private` (`targets.pr_cases`) turns those findings into the golden list the
judge grades against. That's how every existing case was made. `generator/add_case.py` here runs
the miner and writes the case wherever it belongs. This skill adds the review gates and PRs
around it. Never write a golden comment by hand.

**Input:** a PR as `owner/repo#N`, or `#N` for general-environments, plus an optional slug. The
default slug is `<key>-x<N>`, for example `ge-x812`. The source repo needs a row in
`packages/plugins/code-review/generator/sources.toml`. A repo without one is refused; adding the
row is a reviewed change.

## Where a case goes

| Source repo | general-environments | code_review_private | code_review (public) |
|---|---|---|---|
| general-environments (private) | yes | yes | **never** |
| a public repo | no (`generate.py` snapshots only this repo's history) | yes | yes |

`add_case.py publish` refuses general-environments and any repo GitHub reports as private.
General-environments' golden comments and code are never published.

## Steps

All work happens in worktrees: never write to a root checkout. `/tmp` is off limits. Below,
`ADD=$G/packages/plugins/code-review/generator/add_case.py` (an absolute path, so it runs from any
worktree), `P` is the private worktree and `G` is
the general-environments worktree.

1. **Worktrees.** In `code_review_private`, general-environments and, for a public source,
   `code_review`, fast-forward the root `main` to `origin/main`, then create a worktree on a branch
   `evals/case-<slug>` off it.
2. **Mine.** Run `python3 $ADD mine --pr N [--repo owner/repo] [--slug S] --private P`. It fetches the PR,
   drafts the case, lists the first review and keeps the accepted findings. Every run rereads the
   PR, so it picks up a new reply or a rules fix. If it reports the clone in
   `private/key/cases.private.toml` is missing, fix that path in the private branch.
3. **Ask the owner.** Show the printed golden list (id, severity, title) and wait for an explicit
   yes. If they drop an entry, the miner's verdict rules (`pr_rules.toml`) are wrong for it: fix
   the rule, not the output, and mine again. A PR with no accepted finding is refused.
4. **Write.** Run `python3 $ADD write --pr N [--repo owner/repo] [--slug S] --private P --ge G`. It registers
   the case in the private repo (`cases.toml`, the mapping, `intents/<slug>.md`), adds its
   rubric-bundle row, and for general-environments writes `generator/cases/<slug>/` in G.
5. **Regenerate and check, private.** In P, run `uv run python scripts/regenerate_evals.py` and
   then `uv run pytest tests/harbor`.
6. **Regenerate and check, general-environments.** In G, run
   `python3 packages/plugins/code-review/generator/generate.py`, then the plugin suite
   (`uv run pytest packages/plugins/code-review/tests`). That suite includes the staleness test.
7. **Prove the task.** Run Harbor's `oracle` and `nop` agents on
   `$P/evals/team-tasks/<slug>` (the private worktree's copy; a public source has no GE one) on beast, the build box, as the existing cases were validated. Oracle
   must score 1.0 and nop 0.0. Anything else means the case is broken: use the eval-builder
   `debug-trial` skill and do not open PRs.
8. **PRs.**
   - **Private:** commit the PR folder (`private/pr-cases/pr-N`), the registry, mapping, intent,
     bundle row and regenerated evals, then push and open the PR. Merge it yourself once it's
     green and its threads are answered (it's an ancillary repo).
   - **General-environments:** follow `CLAUDE.md`'s Git rules (one headless review, the gate,
     push, PR). The owner merges.
   - **Public** (public sources only): in a `code_review` worktree, run
     `python3 $ADD publish --pr N --repo owner/repo [--slug S] --private P --public <worktree>`, then
     `python3 <P>/scripts/sync_repo.py --check`. Commit, PR, and merge once green. Keep the merged
     branch on GitHub.
9. **Report.** Give the slug, the number of golden issues, the oracle and nop scores, and each PR.
