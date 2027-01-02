---
name: pr-review
description: "Advanced multi-agent review of the current PR changes: lens reviewers (correctness, design, security, tests, docs, simplification) over the branch diff against main, with batched adversarial verification and the QA severity rubric. Use when the user asks to review the PR, the branch or the diff, asks for an advanced or thorough review of the current changes, or asks to check the branch before pushing or merging. Do not use for a quick single-pass review, or for a PR that is not checked out."
---

# PR Review

Verified quality review of the current PR changes. This skill is the diff-scoped counterpart of the `qa` family: it reviews only what the branch changes relative to `main`, but with the same machinery (fan-out reviewers, batched adversarial verification, the QA severity rubric) instead of a single-pass read.

Relationship to other tooling:

- The `qa` family reviews the repo as it stands and only reports. This skill reviews the PR diff and can apply fixes after the report, on explicit instruction.
- Lighter single-pass diff reviews exist. Use this skill when the user wants depth or verification.
- The gates the `profile` manifest lists, the project profile's Deterministic gates section, and the CI workflows are deterministic gates. Never report what they enforce (chassis exclusion rule).

## Chassis required

Take the folder this skill was loaded from and make it an absolute path. The agent's working directory is the project, so a bare relative path does not resolve. Read `../qa/SKILL.md` from that folder FIRST. The sibling spokes are `../qa-<dimension>/SKILL.md`. In the commands and prompts below, `{skills}` is the absolute path of the folder that holds this skill and its siblings. The following sections apply verbatim to this skill:

- **Ground rules**: the exclusion rule, the simplicity rule, the severity rubric, and the finding JSON format.
- **Scope**: paths in the project profile's Scope section are out of scope. Changed files under them are listed in the report as not reviewed, never given findings.
- **Orchestration** rules 1 to 3: batch the verifiers, checkpoint after Review, size review units by lines.
- **Verification rules**, including the stricter pass-or-refute test for simplification categories.

This file defines only what is diff-specific: the manifest, the scoping rules, the lenses, the workflow, and the report. The `qa` incremental and KNOWN machinery does not apply here; every run reviews the full diff fresh.

## Arguments

`pr-review [base] [--report] [--fix]`

- `base`: base ref to diff against. Default `main`, falling back to `origin/main` if `main` does not resolve.
- `--report`: also write the report to `reviews/<YYYY-MM-DD>-pr-review-<branch-slug>.md`. Default is chat output only.
- `--fix`: after presenting the report, apply the surviving high and medium findings to the working tree. Without this flag, never edit anything; present the report and the next-steps options instead.

## Phase 0: diff manifest (`DIFF_MANIFEST`)

```bash
base=main
git rev-parse --verify --quiet "$base" >/dev/null || base=origin/main
mb=$(git merge-base "$base" HEAD)
echo "BRANCH $(git rev-parse --abbrev-ref HEAD) | BASE $base | MERGE_BASE $mb | HEAD $(git rev-parse --short HEAD)"
git diff --stat "$mb"
git diff --name-status "$mb"
git status --porcelain=v1 | sed -n 's/^?? /UNTRACKED /p'
cat reviews/accepted.md 2>/dev/null || echo "(no reviews/accepted.md yet)"
python3 {skills}/qa/scripts/qa_manifest.py profile || echo "(no manifest output; using the CI workflows and convention files)"
cat .claude/qa-profile.md 2>/dev/null || echo "(no .claude/qa-profile.md; using manifests and convention files)"
python3 {skills}/qa/scripts/qa_manifest.py patterns || echo "(no pattern inventory; judge patterns from the files read, and say so in the report)"
# Only when the project profile (.claude/qa-profile.md) has a Front end section; <source root> is the front-end source root it names:
python3 {skills}/qa-ui/scripts/qa_ui_manifest.py ts-patterns --frontend-src <source root> || echo "(no front-end pattern inventory; judge front-end patterns from the files read, and say so in the report)"
```

Read the convention files the manifest lists. Every reviewer and verifier prompt receives `GATES` and `PROJECT_CONTRACT`, as in the hub's Phase 0. The design lens also receives the `patterns` output as `PATTERN_INVENTORY`, and the `ts-patterns` output, when it ran, as `TS_PATTERN_INVENTORY`. Both manifests read the files in the working tree, so their counts include the sites the diff adds.

The diff runs against the working tree (`git diff "$mb"`, not `"$mb"..HEAD`), so uncommitted edits are in scope; untracked files count as added. Keep the accepted-finding IDs for report synthesis.

Edge cases:

- **Empty diff**: no changed files against the merge-base. Say so, suggest `qa` for a repo-state review, and stop.
- **On main**: HEAD is `main` and there is no branch diff. Ask the user for a base ref or a commit range, suggest `qa` for a review of the repository as it stands, and stop.
- **Large diff**: if the diff exceeds roughly 2000 lines, split each lens into per-file-group jobs so no reviewer reads more than ~2000 lines (chassis orchestration rule 3). Label the jobs `<lens>:<group>`.

## Diff-scoping rules (every reviewer)

1. A finding must cite at least one changed line, or be a direct consequence of the change. An unchanged caller broken by a changed signature qualifies; cite both sides.
2. Read context freely (surrounding code, callers of changed symbols, sibling components, the paired tests), but report only on the diff. Callers of every changed public function or class must actually be read, not assumed.
3. Pre-existing defects in unchanged code are not findings. If reviewers notice a cluster of them, the report carries at most one line suggesting a `qa` run for that area.
4. `dimension` in the finding JSON is the lens name below.

## Lenses

One reviewer per lens. Each reviewer prompt starts with:

```text
You are the {lens} reviewer for a PR review.
Read {skills}/qa/SKILL.md "Ground rules" first and return findings in its JSON schema.
Apply the diff-scoping rules: findings must anchor on a changed line or a direct consequence of one.
MERGE_BASE: {mb} | CHANGED FILES: {relevant subset of DIFF_MANIFEST}
Run `git diff {mb} -- <files>` yourself to read the hunks. Cite file:line.
At most 8 findings, highest value first.
```

Fill `{skills}` into every prompt, because a reviewer does not inherit the folder. The project profile, when it exists, goes into every prompt too.

Then the lens charter:

### correctness

Read `{skills}/qa-source/SKILL.md` for the `error-handling` and `contradiction` category definitions, then hunt for:

- Logic errors and edge cases the change introduces: empty inputs, missing keys or fields, off-by-one on bounds, wrong comparison or filter conditions.
- `error-handling` findings on changed code.
- `contradiction` findings on changed code (severity high: false claims, data-contract violations).
- Regressions: changed behavior or signatures that unchanged callers or configuration still depend on.

### design

Read `{skills}/qa-design/SKILL.md` for the layering contract and the category definitions, then apply `dependency-direction`, `base-leakage`, `composition-violation`, and `needless-abstraction` to the changed modules. When the diff touches one of several parallel components, check the change against its siblings for divergence in naming, structure, or tagging. The layering contract is how SOLID is judged here; do not raise generic SOLID findings detached from it. These four categories judge Python modules: apply only `pattern-consistency` to changed files under the front-end source root.

Then read the Pattern consistency section of `{skills}/qa/SKILL.md`, and apply `pattern-consistency` with `PATTERN_INVENTORY` and the profile's Patterns section. For changed files under the front-end source root, use `TS_PATTERN_INVENTORY` in place of `PATTERN_INVENTORY`. Judge them by the rules that the Patterns per stack section of `{skills}/qa-ui/SKILL.md` gives front-end reviewers. Flag a second pattern in the diff that adds it, because each later diff can add more sites to it, and each site is one more to move. Flag:

- Changed code that brings a second pattern into a concern the package handles one way.
- Changed code that adds sites to a pattern other than the kept pattern (the hub's Which pattern is kept).
- A diff that moves some sites of a concern to a new pattern and leaves others. List the sites left behind.

Run `git grep` at `{mb}` to confirm that a pattern is new. When step 3 of Which pattern is kept (the pattern most modules use) decides, count the modules at `{mb}` with `git grep`, not in `PATTERN_INVENTORY` or `TS_PATTERN_INVENTORY`, because the inventories include the sites the diff adds.

A diff that moves every site of a concern to one pattern is not a finding, unless the profile's Patterns section or the convention files name another pattern. Write the suggestion as the hub's Severity and finding format says, and add one site of the kept pattern as an example.

### security

No spoke exists for this lens; the charter is self-contained. Check the changed files for:

- Secrets, credentials, or tokens in code, config, logs, or error messages.
- Command or subprocess injection, and path traversal on user-supplied or config-supplied paths.
- Unsafe deserialization (pickle, `yaml.load` without a safe loader).
- Race conditions and check-then-act patterns on files or shared state.
- Unbounded loops, unbounded memory on data paths, missing timeouts on network calls.

State both exploitability and impact in the evidence. Severity high when exploitable, medium otherwise.

### tests

Read `{skills}/qa-tests/SKILL.md` for the category definitions, then:

- Code -> test direction of `bidirectional`: changed or new src branches (error paths, gating, dispatch) with no test exercising them.
- New or changed tests judged under `vacuous-assertion`, `near-duplicate`, `over-built-test`, and `ad-hoc-duplication`.
- Test rules in the project profile's Conventions section.

### docs

Read `{skills}/qa-docstrings/SKILL.md` for the category definitions, then:

- `signature-drift`, `false-claim`, `section-placement`, and `misleading-example` on changed symbols and changed docstrings.
- Changed docs pages checked against the changed code they describe: stale commands, stale flags, stale file paths, broken relative links the linkchecker cannot see until the next build.
- Surface drift: a public symbol, CLI command, or justfile recipe the diff adds, renames, or removes, with no matching update in `docs/`, `mkdocs.yml` nav, or the API reference.

### simplification

Read `{skills}/qa-source/SKILL.md` for the `needless-complexity`, `duplication`, and `comment-altitude` category definitions, then apply them to changed code only (`comment-altitude` only to comment blocks the diff adds or edits). Also flag code the change orphans: helpers, config fields, fixtures, or docs sections whose last user the diff removes. All chassis simplification rules apply: named concrete replacement, countable reduction, net deletion.

## Orchestration

Invoking this skill is the user's explicit opt-in to multi-agent orchestration. Use the Workflow tool when it exists. Without it, run the same structure with the sub-agents the agent has, with the same prompts and schemas, still batching the verifiers. With no sub-agents, run each reviewer and verifier one at a time in this session. The report's `Run mode` field states which way it ran.

Build the lens jobs in the main loop from `DIFF_MANIFEST` (each lens gets only the file subset it reviews; every lens gets the src changes, `design` also gets changed files under the front-end source root, `tests` also gets changed tests, `docs` also gets changed docs and config). Pass them via `args`. Adapt the hub's Workflow script:

- `name` is `pr-review`, and the phases are Review and Verify. Drop the Consistency phase.
- Review runs `args.lensJobs`, with the label `review:<lens>`.
- The checkpoint file is `reviews/.pr-review-checkpoint.json`.

`args.verifyRules` is a string, because `args` holds JSON values only. It holds the chassis verification rules plus one diff-specific rule: the verifier reads the cited diff hunk and roughly 40 lines of surrounding context first, escalating to the full file or the callers only when the window cannot settle the claim. A finding that anchors on no changed line and no consequence of one is refuted on scoping grounds regardless of whether its claim is true.

If the run halts before the report: recover from `reviews/.pr-review-checkpoint.json`, mark every finding UNVERIFIED, state which lenses did not complete, and delete the checkpoint once the report is written.

## Report

Classify surviving findings against `reviews/accepted.md` with the hub's Phase 4 `ACCEPTED` rule, which also matches on file and claim slug, because a lens name is not a QA dimension. Matches are suppressed from the main list and counted in an appendix line. Then present in chat:

```markdown
## PR review: <branch> vs <base>

Files: N changed (+A/-D) | Findings: X high, Y medium, Z low | Refuted in verification: R
Not reviewed: <out-of-scope paths if any> | Accepted-suppressed: A
Run mode: <Workflow tool | sub-agents | one at a time in the session>

### High / ### Medium / ### Low
- **[file:line](link)** (lens/category) Claim. Evidence. Suggestion.

### Clean
Lenses with no surviving findings, and anything not covered (for example a lens skipped because no file matched). When the `patterns` or `ts-patterns` manifest failed, say that `pattern-consistency` was judged without that inventory.
```

Use clickable `[file.py:42](src/file.py#L42)` references. With `--report`, also write the same content to `reviews/<YYYY-MM-DD>-pr-review-<branch-slug>.md` with a header carrying branch, base, merge-base, and HEAD sha.

Then next steps. Without `--fix`, offer and wait:

1. Fix all surviving findings.
2. Fix high and medium only.
3. Fix specific findings by ID.
4. No changes.

Never edit before the user chooses. With `--fix`, the flag is the confirmation: apply the surviving high and medium findings after presenting the report, re-run `just check` equivalents on the touched files if a recipe exists, and summarize what changed. Low findings are never auto-applied. Do not create OpenSpec changes and do not edit `reviews/accepted.md`; point the user to the `openspec-propose` skill for findings worth clustering into a change.
