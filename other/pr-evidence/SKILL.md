---
name: pr-evidence
description: 'Attaches review evidence to every new pull request: before/after UI screenshots across viewports, motion videos, and base-vs-branch benchmark graphs. Use when about to open, create or publish a PR, before gh pr create or tea pull create.'
user-invocable: false
allowed-tools:
  - Read
  - Grep
  - Glob
  - Write
  - Agent
  - Bash(git:*)
  - Bash(gh:*)
  - Bash(node:*)
  - Bash(python3:*)
  - Bash(ffmpeg:*)
  - Bash(hyperfine:*)
  - 'Bash(${CLAUDE_PLUGIN_ROOT}/skills/pr-evidence/scripts/*:*)'
---

# PR Evidence

Every pull request an agent opens carries evidence of what changed, so the reviewer
can see the result instead of inferring it from the diff. UI changes get
before/after screenshots at several viewports (plus video for motion). Performance
changes get real base-vs-branch benchmarks with variance and a graph of what
improved and what regressed. Everything else gets one line saying why no evidence
was needed.

This skill has no command. It applies whenever you are about to create a PR,
including from `ycc:prp-pr` and `ycc:git-workflow`. Run it after the branch is
pushed-ready and before the create call.

## Hard rules

- **Real or nothing.** Every image comes from running the base and the branch.
  Never mock, edit, or reuse a screenshot, and never estimate a benchmark number.
  When capture is impossible (app needs secrets, a device, or paid services),
  say so in the PR under Evidence with the blocker. Do not skip silently.
- **Same conditions on both sides.** Same machine, data, viewport, flags, build
  mode and port. Only the code differs.
- **Never commit evidence to the feature branch.** Keep it under the evidence
  directory below and upload it as PR attachments.
- **No secrets or personal data in images.** Use seeded or test accounts. Mask
  tokens, emails and live data. Look at every image before upload.
- **Delegate the capture.** It is long and noisy; keep it out of the main context
  (Phase 2).

## Phase 0: Classify

```bash
"${CLAUDE_PLUGIN_ROOT}/skills/pr-evidence/scripts/classify-change.sh" --base origin/<base>
```

It prints `kind=ui|perf|ui+perf|none` with reasons. Treat it as a hint and confirm
against the diff:

- **UI** means a user could see the difference: markup, styles, components,
  copy, layout, icons, themes, client-side state that changes what renders, or
  terminal output a user reads. A refactor that should render identically still
  counts when it touches UI files, and the evidence is "no visual change".
- **Perf** means the PR claims or risks a speed, memory, size or throughput
  change: `perf:` commits, optimisation work, hot-path rewrites, caching,
  dependency or build-flag changes on a hot path, or touched benchmarks.
- **Skip** (`none`) for docs, tests, CI, release, backport and dependency-bump
  PRs with no runtime effect. Also skip when the user said to.

Record the skip reason for the PR body and go to Phase 3.

## Phase 1: Prepare

```bash
SLUG=$(git rev-parse --abbrev-ref HEAD | tr '/' '-')
EVIDENCE="$(git rev-parse --path-format=absolute --git-common-dir)/pr-evidence/$SLUG"
MERGE_BASE=$(git merge-base origin/<base> HEAD)
mkdir -p "$EVIDENCE"
git worktree add --detach "$EVIDENCE/base-src" "$MERGE_BASE"
```

The evidence directory lives inside the git directory, so it is never committed
and every worktree of the repo can reach it. Compare against the merge base, not
the moving tip of the base branch. Remove the base worktree in Phase 4.

## Phase 2: Capture (subagents)

Dispatch one `pr-evidence-collector` agent (`subagent_type: "ycc:pr-evidence-collector"`) per evidence kind (UI and perf in
parallel, in one message), following
`${CLAUDE_PLUGIN_ROOT}/skills/_shared/references/standalone-dispatch.md`. Inline
everything it needs in the prompt, because agent installs do not ship skill files:

- kind (`ui` or `perf`), repo path, base worktree path, merge-base and head SHAs
- evidence directory (`$EVIDENCE/ui` or `$EVIDENCE/perf`)
- what changed and where, in a few lines, with the files that matter
- how to install, build and run the app or benchmarks, if you know
- absolute paths of the helper scripts:
  `${CLAUDE_PLUGIN_ROOT}/skills/pr-evidence/scripts/capture-ui.mjs` and
  `${CLAUDE_PLUGIN_ROOT}/skills/pr-evidence/scripts/bench_report.py`
- the contents of the matching reference:
  `${CLAUDE_PLUGIN_ROOT}/skills/pr-evidence/references/ui-evidence.md` or
  `${CLAUDE_PLUGIN_ROOT}/skills/pr-evidence/references/perf-evidence.md`

**Separate threads.** When the runtime offers task threads instead of subagents
(for example T3 Code or Orca), start one thread per kind with the same brief.
Ask it to hand back only the manifest path and its summary, then read the
manifest from the shared evidence directory. Without subagents or threads, do
the capture inline, following the same reference.

**Hand-back contract.** The collector writes `$EVIDENCE/<kind>/manifest.json`:

```json
{
  "kind": "ui",
  "status": "captured|blocked",
  "blocker": null,
  "summary": "one or two sentences",
  "files": [{ "path": "/abs/file.png", "caption": "Settings, mobile 375x667", "changed": true }],
  "markdown": "/abs/evidence-section.md"
}
```

Check that each listed file exists and open two or three of the images yourself.
If a UI change shows `changed: false` everywhere, the capture probably missed the
changed screen: send the agent back once with the specific route or state.

## Phase 3: Write the Evidence section

Build the PR body's `## Evidence` section from
`${CLAUDE_PLUGIN_ROOT}/skills/pr-evidence/references/pr-body-and-hosting.md`.
It goes right after the summary, so the reviewer sees it first. Keep unchanged
viewports and raw numbers in `<details>` blocks.

## Phase 4: Attach and clean up

Upload the files as PR attachments, following the hosting order in
`pr-body-and-hosting.md`. With gh 2.99 or later, reference each local file in the
body and pass it to `gh pr create --attach`; gh swaps the paths for uploaded URLs.
When the PR is created another way (GitHub MCP, `tea`), run
`gh pr edit <n> --body-file <body> --attach ...` right after. Then:

```bash
git worktree remove --force "$EVIDENCE/base-src"
```

Keep the rest of `$EVIDENCE` until the PR merges, for re-runs after review.

## Updating an open PR

When later pushes change the UI or the measured code, re-run the affected kind
and post the new evidence with `gh pr comment <n> --attach ...`, noting the
commit it was captured at.
