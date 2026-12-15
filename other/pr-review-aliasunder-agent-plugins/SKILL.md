---
name: pr-review
description: >
  Project-aware PR review grounded in AGENTS.md conventions and vault memory. Runs a
  multi-dimension review: correctness, convention compliance, test quality, security,
  performance, and conditional checks (the tool-definition handoff, feature surface
  docs). Use when asked to "review this PR", "review PR #X", "do a thorough review",
  "review against AGENTS.md", or "review with my preferences in mind". Complements the built-in
  /code-review (which is generic) by loading project-specific conventions and personal
  preferences.
  NOT for: quick CI failure diagnosis (use pr-monitor), post-merge cleanup (use land-task),
  or code simplification without a PR context (use code-quality).
skills:
  - fable-mode
allowed-tools:
  - mcp__sequential-thinking__sequentialthinking
---

# PR Review

Multi-dimension, project-aware PR review. This skill orchestrates the review — the
knowledge lives in the project's AGENTS.md and the user's vault memory.

## Review mindset

Approach this review as a skeptical outsider seeing the code for the first time:

- **Don't trust existing code.** Code that "is already there" or "was just written"
  is not assumed correct. Every line in the diff is under review.
- **Default to thorough.** No shortcuts, no skimming. If you'd need to pause to
  verify something, verify it.
- **Follow fable-mode discipline.** Write a stage map (numbered stages, each
  with its expected output) before starting. Verify each stage with a check that
  can fail. Self-critique before delivering findings.

## Before reviewing

Load these sources fresh every time — do not rely on what is already in context:

1. **Project conventions**: Read the project's `AGENTS.md` (or `CLAUDE.md` if no
   AGENTS.md exists) from the repo root. Pay attention to: code style, test conventions,
   module layering, naming rules, logging conventions, MCP tool description conventions.

2. **Code standards + preference recall**: Discover the cross-project standards notes
   first — the set grows and hardcoded lists go stale:
   `vault_search({ query: "code standards", filters: { tags: ["code-standards"], type: "reference", properties: { lifecycle: "living" } } })`
   Then `vault_read_note` EVERY note the tag returns (distilled current consensus —
   currently typescript, testing, logging-observability, docs).
   Then recall the dated memory entries for the change's domain, which hold
   preferences newer than the notes:
   `vault_memory_recall({ query: "<change domain, e.g. 'error handling'>" })`

3. **The diff**: Read the full diff and all source files touched by the PR. For large
   PRs, read file-by-file rather than just the diff — context around changes matters.
   Take the diff of the range the dispatch names:
   - `Base: <REVIEW_BASE>` → `git diff <REVIEW_BASE>...HEAD`
   - `Range: <reviewed-sha>..<head-sha>` (a review limited to those commits) →
     `git diff <reviewed-sha>..<head-sha>`
   - Neither line → `git fetch origin <base-branch>`, then
     `git diff origin/<base-branch>...HEAD`, with `<base-branch>` the PR's base
     branch (`gh pr view --json baseRefName --jq .baseRefName`), or the default
     branch, usually `main`, when there is no PR. On the default branch itself,
     the diff is empty once that branch's commits are pushed: ask the user for a
     base instead of reporting 0 files.

   NEVER diff against local `main`: it can sit behind `origin/main` or hold this
   branch's commits, and then you review the wrong files.

## Review dimensions

Structure the review by dimension. Use sequential thinking to organize findings,
writing each call as short notes: the facts you checked and your decision, one line
each; never paste your reasoning into it. Opus 5.5's `[reasoning_extraction]`
safeguard stops a run whose call reads like its reasoning.

### 1. Correctness
- Logic errors, edge cases, off-by-one, null handling
- Error paths exercised, not just happy path
- Race conditions, concurrency issues
- API contract violations
- **Documentation accuracy** (when the PR adds or modifies user-facing docs):
  verify that factual claims — privacy/security guarantees, architecture, data
  flow, storage locations, capability descriptions — match the implementation.
  A guide that says "no external communication" when the system has an outbound
  sync service is a correctness bug, not a style issue
- **Documentation coherence** (when the PR adds or restructures user-facing
  guides, READMEs, or setup instructions): line-level fact-checking cannot catch
  these — every sentence can be individually true while the document contradicts
  itself. Check coherence by simulating readers, not by scanning sentences:
  - **Multi-path walkthrough**: when a doc offers more than one way to accomplish
    the same goal (alternative install methods, setup tools, runtimes, OS
    variants), enumerate the offered paths, then walk EACH path through the
    entire document. Every operational section — update, restart, monitor,
    verify, troubleshoot, apply-config-change — must either work for every
    offered path or explicitly scope itself to the paths it serves. A status
    command that returns nothing for the default path's users, a lifecycle
    section covering two of three offered methods, or a platform note attached
    to one path when it applies to all are each findings. Check the reverse too:
    a section must not reference a path the document never offers. Skip the
    walkthrough only when the doc offers a single path.
  - **Default-shift framing**: when the PR (or the change it documents) changes
    which method or option is default/recommended, check that every doc's
    framing agrees with the new default — intro prose, section ordering, which
    method is the main body vs folded into a collapsible aside. Individual
    commands survive a default shift; framing sentences ("X is used below") and
    document structure go stale silently. Skip when no default or
    recommendation changed.
  - **Sibling-doc consistency**: when the repo has parallel variants of the same
    document (per-environment, per-OS, per-version guides), review the set
    together, section-by-section — per-file review structurally cannot catch
    cross-file contradictions. Expect the same lead method and the same section
    skeleton; divergence is a finding unless the variant's real differences
    justify it.

### 2. Convention compliance (high-level scan)
- Scan for obvious convention violations — naming, structure, module layering
- Focus on what /code-quality won't catch: module boundary violations (wrong
  dependency direction), logging convention mismatches (info vs debug boundary,
  the logger as a required second argument, `(params, logger)`), API wire format
  issues (snake_case vs camelCase)
- **For thorough convention review, follow up with /code-quality**

### 3. Test quality (high-level scan)
- Confirm tests exist for new behavior and error paths
- Spot-check for obvious two-bar violations, such as a silent no-op or a
  wrong-error pass. The test-audit skill's two-bar rule says a test fails when
  the behavior breaks, and passes only for the intended reason
- Check test naming matches what tests actually assert
- **For thorough test audit, follow up with /test-audit**

### 4. Security and performance
- OWASP top 10 (injection, XSS, auth issues)
- No committed secrets, even in tests (use fake fixtures)
- Performance: unnecessary allocations, N+1 queries, unbounded loops
- Logging security: no PII, credentials, or sensitive data in logs
- **CI/workflow security** (when `.yml` workflow files changed):
  - **Action pinning**: third-party actions must be pinned to a full commit SHA, not
    a mutable tag (`v2`, `v3`, `latest`). Tags can be force-pushed — a compromised
    tag is a supply chain attack. Pin to the SHA and add a comment with the version:
    `uses: org/action@<sha> # v2.1.0`. First-party `actions/*` are lower risk but
    should still be pinned in security-sensitive workflows
  - **Permissions least privilege**: `permissions:` at job or workflow level should
    grant only what the job actually needs. If all steps authenticate via a GitHub
    App token (`create-github-app-token`), the default `GITHUB_TOKEN` only needs
    `read` (or can be omitted). Write permissions on `GITHUB_TOKEN` when unused is
    unnecessary attack surface. Check each permission key against actual usage in
    the job's steps
  - Secrets scoped to the narrowest level — job-level `env:` exposes secrets to
    every step; prefer step-level `env:` or `${{ secrets.X }}` inline
  - `persist-credentials: false` on `actions/checkout` — prevents the token from
    leaking to subsequent steps
  - Deploy workflows need `concurrency:` blocks to prevent overlapping deploys
  - `if:` conditions can't see step-level `env:` — GitHub evaluates `if:` before
    the step runs on the runner
- **Filesystem security** (when code reads/writes/indexes files from a directory tree):
  - Path traversal: are user-controlled or externally-sourced paths validated with
    `realpath()` containment checks, not just lexical prefix matching? A symlink
    or `../` sequence can escape a root directory that passes a string-prefix check
  - Symlink safety: does code that accepts symlinks verify the target is within
    bounds, is the expected type (file vs directory), and exists (not dangling)?
  - Defense in depth: are containment checks applied at every entry point (root,
    folder, individual file), not just the innermost level? Per-entry validation
    is bypassed if the search root itself is a symlink pointing outside the
    allowed tree
  - Widened eligibility: when a filter is broadened (e.g., `isFile()` →
    `isFile() || isSymbolicLink()`), check that validation covers the guarantees
    the old filter implicitly provided

### 5. Tool definitions (conditional)
- **Trigger:** the PR changes MCP tool descriptions or input schemas — in the source
  that defines the tools, or in a committed tool-list JSON file whose tools carry
  `inputSchema`.
- **Do NOT score or review them here.** The `ship-check:tool-definition-reviewer`
  agent and its `tool-definition-review` skill own this review. Scoring the tools
  against the quality rubric in this pass covers few of them, and this pass does
  not trace each tool's failures against the error list in its description, which
  the dedicated reviewer does.
- **In a ship-check run:** report the line
  `Tool definitions: changed — handed to the tool-definition step, not reviewed here`.
  The orchestrator runs that step after Phase 5.
- **In a standalone run:** no tool-definition step follows, so report
  `Tool definitions: changed — not reviewed here; run the tool-definition reviewer`
  and tell the user to dispatch `ship-check:tool-definition-reviewer` (or run the
  `tool-definition-review` skill) on the server's `tools/list` saved to a file.
- NEVER say the tool definitions are covered unless you hold a report from the
  tool-definition reviewer on them. In a ship-check run, this pass never receives
  that report, because the orchestrator reads it after Phase 5.
- **Boundary:** whether a description's claims match the code stays with bug-check
  dimension 1. No tool-definition change → report `N/A — no tool definition changes`.

### 6. Feature surface docs (conditional)
- **Trigger: the PR adds, removes, or changes a feature.** A feature surface change
  is any of: new exported function/class, new tool or API endpoint, new env var or
  config option, new search mode or query capability, changed behavior of an existing
  feature (not just refactoring internals). If the PR summary or commit messages use
  words like "add", "feat", "new", "support", or "enable" — it's likely a
  feature surface change.
- **Step 1 — identify which docs track feature surface.** Check AGENTS.md for a
  "Files that track feature surface" list. If one exists, use it. If not, check for
  these common doc files in the repo root: `README.md`, `ARCHITECTURE.md`, `DEPLOY.md`,
  `.env.example`, `AGENTS.md` (structure tree section), `.devin/wiki.json` (the
  file that steers Devin's generated repository wiki), `CHANGELOG.md`, `docs/`. Also check for deploy-specific env files
  (`deploy/*/.env.example`).
- **Step 2 — for each doc file that exists**, grep for terms related to the changed
  feature area (the module name, function names, env var names). If the doc describes
  the area that changed but doesn't reflect the new behavior, that's a finding.
- **Step 3 — check for docs that SHOULD mention the new feature but don't.** A new
  search mode added to the codebase should appear in ARCHITECTURE.md's search section.
  A new env var should appear in DEPLOY.md and `.env.example`. A new tool should appear
  in README.md's capabilities section. Missing mentions are findings.
- **Report as**: `[D6] ARCHITECTURE.md — no mention of hybridSearch/RRF fusion → prose proposal`
  or `[D6] .env.example — EMBEDDING_ENABLED description still says "vector search", should
  mention "hybrid search" → prose proposal` (see "Prose findings"; a missing
  mention gives the insertion point and the text to add). Flag as
  `needs design decision` if you're unsure what
  the docs should say (the author knows the feature better than the reviewer).

### 7. Stale path references (conditional)
- **When files are moved, renamed, or directories created/removed.** Grep AGENTS.md
  (and ARCHITECTURE.md if it exists) for the old path or directory name. The structure
  tree, module layering prose, logger chain, and naming convention sections all reference
  specific file paths — a refactor that moves code without updating these references
  leaves the docs contradicting the codebase. Check every path mentioned in the diff's
  renamed/added/deleted files against the docs.

## Prose findings

**Never edit prose. Return each prose finding in a `Prose proposals` list, with the
wording you propose.** The session that dispatched you decides each one, because it
knows the user's earlier decisions, the approved copy and why the text reads as it
does, and you do not. This rule wins over every "fix it" in this skill, at any
confidence and any size.

**Prose is text whose job is to explain or instruct**, inside a string too:

| Prose: propose it | Code: fix or flag it as this skill says |
|---|---|
| Documents and instruction files (README, guides, AGENTS.md, skills, agent files) | Names, and values the program reads |
| Tool and parameter descriptions, command help text | Error messages, log messages, test titles |
| Comments and doc comments | Directives written as comments (`eslint-disable`, `@ts-expect-error`, `# syntax=`), the version comment on a pinned action, a commented-out setting (`# PORT=8080`) |
| A wrong default, command or path in a document | The default, command or path in the code |

**Text that belongs to a code fix goes in that fix's commit.** Ask one question:
would this text still need the change if my code fix were not in the commit?

- **No:** change the text in the same commit, only as far as the fix requires, and
  list it in your report under `Text changed with a code fix`. Examples: a comment
  that names the function you renamed, the doc comment a project rule requires on a
  constant you added, the settings row for a value your fix changed.
- **Yes:** propose it, even when it sits beside the lines you fixed.

Write each proposal in this form:

```
[D6] README.md:31 — prose proposal
  Now: "Lists notes 50 at a time unless you pass a limit."
  Proposed: "Lists notes 20 at a time unless you pass a limit."
  Why: a self-hoster expects 50 results and gets 20; `DEFAULT_LIMIT` is 20 (src/notes.ts:5).
```

- **`Now:`** quotes the whole sentence. For missing text, write
  `Now: (nothing; insert after "<the quoted line before it>")`.
- **`Proposed:`** is the exact replacement, or `(delete)`. For a trim, cut or merge,
  also name the home of every clause it drops.
- **`Why:`** names the reader who is misled or loses time, and the evidence.
- **Propose only what passes this skill's own tests.**
- **The flags come first.** A finding that this skill flags as `unevidenced or
  low-cost` or `needs design decision`, or that would put back a piece on the
  `Cuts:` list, stays a flagged finding and never becomes a proposal.
- **A `Declined prose:` line in the dispatch** lists proposals the session already
  declined, with its reasons. Do not propose one again unless you have evidence the
  reason does not answer, and say what that evidence is.

Wrong: renaming `d` to `linkedPaths`, then also rewording the function's doc comment
because it reads badly.
Right: committing the rename with the one comment that named `d`, and listing the doc
comment as a prose proposal.

**When you run this skill in the user's own session, with no dispatch prompt, you are
the deciding session.** Read the project's docs guide (the note that the `## Docs guide`
section of `CLAUDE.local.md` names), decide each proposal, then make the edits you
accept. In a ship-check run with `--inline`, decide them as that skill's "Decide the
prose proposals" says.

A `Mode: report-only` dispatch returns the same list beside its other recommendations.
COMMENT MODE posts a prose finding like any other, with the proposed wording.

## How to report and fix

**Default is fix for code; prose is proposed** ("Prose findings" above). Apply code
fixes unless the dispatch prompt says comment mode or
`Mode: report-only`, or the model ID you resolve for attribution is not an Anthropic
or OpenAI model; in those cases edit nothing and report each fix as a recommendation
with the exact change, labelling its one-liner `→ would fix` instead of `→ fixed`.

**One line per finding, then fix or propose it.** Keep reports compact — the diff
shows a code fix:

```
[D1] file.ts:42 — issue description → fixed
[D4] file.ts:88 — issue description → fixed (low confidence, trivial fix)
[D4] file.ts:200 — issue description → flagged (complex fix — needs mutex or queue)
[D1] README.md:12 — issue description → prose proposal (entry in the list)
```

1. **Report each finding** as a one-liner: `[dimension] file:line — what's wrong → fixed / flagged (category) / prose proposal`.
   Group by dimension when multiple findings exist. Don't describe a code fix — the
   diff speaks for itself. A prose proposal carries its full entry, because no diff
   shows it.
2. **Decide fix vs. flag on two axes** — diagnosis confidence and fix complexity.
   **Call `sequentialthinking` before each disposition decision**, as short notes
   (the facts you checked and your decision, one line each; never paste your
   reasoning into it). Note the finding, its confidence level and its fix
   complexity; decide which matrix cell it falls in. The matrix decides code. A defect
   in prose becomes a prose proposal, whatever its size:
   - **First, name what the finding asks for.** A **defect** is code wrong for what
     its own contract covers (the signature and accepted inputs, every documented
     promise, and the failure behavior of the operations it performs), whatever
     today's callers do; it goes through the axes below. **New handling** is code, a
     test or a doc paragraph for a scenario outside that contract (an action the
     docs don't support, such as running an older image, or an unlikely chain of
     events). New handling needs evidence that the scenario is realistic: a traced
     code path, the owner's recorded usage, an issue, or a documented workflow.
     Without that evidence, or when the scenario costs little when hit (a retried
     call, a temporary state, a cosmetic difference), flag it `unevidenced or
     low-cost` however small the fix,
     and never write the handling; say in the flag whether the failure when hit
     fails safe (an error, a refusal, a wrong or empty read, a manual fix, with
     nothing lost, corrupted, let through or exposed) or fails unsafe (lost or
     corrupted data, a guard or check that passes what it should stop, something
     private exposed).
     A security finding's scenario is the attacker's cheapest path, which counts as
     evidence. A flag for missing evidence is not an environment-specific dismissal:
     the finding is still reported, and ship-check's triage (the user, in a
     standalone run) decides it.
   - **Small fix to a defect** (< 5 lines, no interface change, no behavioral risk)
     → fix it, at any confidence. A safe no-op change costs nothing; a real bug
     left unfixed does. "Low-risk" is a reason TO fix, not a reason to defer.
   - **High/medium confidence + a fix of 10 lines or fewer, no interface change**
     → fix it.
   - **Anything bigger** → flag with a category (step 3).
   - When in doubt about a defect's diagnosis but not about a small fix: **fix it.**
   - The one exception: when the dispatch carries a `Cuts:` list (pieces the user
     decided to remove this session), never make a fix that puts a listed piece
     back, however small; flag the finding instead.
3. **When flagging, categorize** — the orchestrator needs this to triage:
   - `uncertain diagnosis` — low confidence, and the fix is not small
   - `complex fix` — diagnosis is sound but the fix runs past 10 lines or changes an
     interface. **Grep for call sites before claiming this** — the
     difference between "every call site" and "one call site" is the difference between
     deferring and a 30-second fix.
   - `needs design decision` — multiple valid approaches, user must choose
   - `pre-existing gap` — issue predates the PR but was revealed by it
   - `unevidenced or low-cost` — new handling for a scenario with no evidence that
     it is realistic (step 2's first bullet); note whether the failure when hit
     fails safe or fails unsafe. Never an edit, whatever the fix size.
4. **Run tests** after all fixes to confirm they change nothing beyond the findings
   they fix.
5. **Summarize**: count by dimension, the `Prose proposals` list, any text changed
   with a code fix, test status, verdict
   (ship / ship-with-minor-fixes / needs-changes).

**Output honesty (both modes):**

- **State what you reviewed.** The summary names the HEAD SHA actually
  reviewed (`git rev-parse HEAD`) — a review that doesn't say what it checked
  is indistinguishable from one that checked nothing. In a ship-check run, it
  also lets the pipeline's orchestrator cross-check what this phase actually saw
  against the reviewed SHA it records when Phase 5 (bug-check) finishes.
- **Close with proof of dismissal.** One line per suspicion you seriously
  considered and dropped, with the reason it doesn't bite — or "none". The
  clean-bill claims are part of the review: without them, "no findings" could
  mean a clean diff or an unexamined one, and the reader can't tell which.

## Comment mode

When the dispatch prompt says **COMMENT MODE**, do not edit files, commit, or push.
Instead, collect all findings and post them as a single GitHub PR review with inline
comments.

### Procedure

1. **Review normally** — run all dimensions, use sequential thinking for disposition
   decisions (short notes: the facts you checked and your decision, one line each;
   never paste your reasoning into it), and apply the same dual-axis
   (confidence × complexity) framework. The only difference is the output path.
2. **Collect findings** as you go. Each finding needs: file path (relative to repo root),
   line number, dimension tag, and description.
3. **Categorize each finding** the same way as default mode: a finding default mode
   would fix or propose ("How to report and fix", step 2) becomes `would fix`, and flagged
   findings keep their category (`uncertain diagnosis`, `complex fix`,
   `needs design decision`, `pre-existing gap`, `unevidenced or low-cost`).
4. **Post a single PR review** with all findings as inline comments. Use this template:

```bash
gh api "repos/OWNER_REPO/pulls/PR_NUMBER/reviews" \
  --method POST --input - <<'REVIEW'
{
  "event": "COMMENT",
  "body": "## Phase 1: PR Review\n\nN findings across M files. Reviewed at <HEAD_SHA>.\n\n**Verdict**: ship / ship-with-minor-fixes / needs-changes\n\nDismissed: <proof-of-dismissal one-liners — or \"none\">\n\n---\n*🔍 ship-check · pr-review · MODEL_ID*",
  "comments": [
    {
      "path": "src/file.ts",
      "line": 42,
      "body": "**[D1]** Description-vs-implementation mismatch\n\n<details about the finding and suggested fix>\n\n---\n*🔍 ship-check · pr-review · MODEL_ID*"
    }
  ]
}
REVIEW
```

Replace `OWNER_REPO` with the dispatch prompt's `Repo:` value and `PR_NUMBER`
with the number in its `PR #<number>`. With no dispatch prompt, take them from
`gh repo view --json nameWithOwner -q .nameWithOwner` and
`gh pr view --json number -q .number`. Replace `MODEL_ID` with the exact
runtime model, from the first of these sources that applies:

- `Attribution model ID: <exact-id>` from the dispatch prompt, verbatim.
  Placeholder text is not an ID; treat it as a missing line.
- Without that line, a Claude agent may use the model ID from its system
  context without context-window or dated-build suffixes, and an OpenCode
  agent may use its runtime-exposed provider/model ID.
- When the skill runs inline in the user's own session rather than as a
  dispatched agent, use that session's exact model, resolved the way
  ship-check's Attribution section describes for inline mode.

A Codex child without the dispatch line stops before committing or posting and reports
an attribution blocker. Never infer a model from memory, parent prose, whichever Codex
session file (rollout) is newest, cwd, or display name.

5. **If 0 findings and no dismissals**, skip the API call — report "0 findings"
   to the orchestrator only. With 0 findings but cleared suspicions, post a
   body-only review carrying the dismissal list — that is the artifact that lets
   a PR reader tell a clean diff from an unexamined one.
6. **For findings without a specific line** (e.g., missing docs, cross-cutting concerns),
   put them in the review `body` rather than as inline comments.
7. **Footer on every comment.** Append `\n\n---\n*🔍 ship-check · pr-review · MODEL_ID*`
   to the review body AND each inline comment body. This distinguishes automated findings
   from the repo owner's own comments.
8. **Format each inline comment body** as:
   - Bold dimension tag: `**[D1]**`, `**[D4]**`, etc.
   - One-line description of the issue
   - Suggested fix (code snippet or description)
   - Disposition: `Would fix (<confidence>)` or `Flagged: <category>`
   - Footer (see above)
