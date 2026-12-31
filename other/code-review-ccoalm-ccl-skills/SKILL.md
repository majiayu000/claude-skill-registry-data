---
name: code-review
description: "Have another AI model review your diff after code or test changes. Triggers: second opinion, challenge, 第二意见, 找茬, 唱反调, 单独问 Claude. Worth doing → product-rd-workflow."
---

# Code Review

After changing code or executable tests, invoke this skill automatically before completion or landing handoff; follow `references/development-completion.md`. An independent model of another family reviews the change here; it never takes over the implementation. You supply the family that wrote the change, so same-family reviewers are excluded.

## Pick The Lane

| Work | Run |
| --- | --- |
| Daily development: any code or executable-test change, or a plan or design decision (architecture, economics, information architecture) written in the diff, without a high-risk shape | `scripts/review_diff.py`, review then challenge (next section) |
| The skill-extraction lane, its high-risk changes included | `skill-extraction-workflow/scripts/extraction_review_gate.sh`, which runs `review_diff.py` on the local host with the client order from `CODE_REVIEW_CLIENT_ORDER` |
| Other high-risk work: a `feature-risk-router` tag, or one of its [objective high-risk change shapes](../feature-risk-router/SKILL.md) such as auth, billing, deletion or migration, tagged or not | `scripts/review_gate.sh --stage release`, with `--risk-tag` set to a name from `feature-risk-router` (deletion is `write-finality`, moving or migrating data is `data-migration`; pass every one that applies). The stage is what guarantees release depth and a challenge: `release-ops`, `api-contract`, `ai-output` and unknown tags are accepted without raising either. First load `references/packet-gate-and-consult.md` and `references/staged-review-contract.md`; the two-pass budget below does not apply, the continuation checkpoint in `references/development-completion.md` does |
| Close a tracked `review_gate.sh` chain after a pass or source-refuted findings | `scripts/review_gate.sh --mode complete`, under the same two references; it calls no reviewer and grants no merge authority |
| One bounded question for Claude, with no diff or plan to review | `scripts/claude_consult.py`. First load `references/packet-gate-and-consult.md`; the answer is advisory, always exits `2`, and never satisfies a review, challenge or landing gate |

"Challenge", "poke holes", "try to break it" and "adversarial" mean challenge mode: try to break the change by finding production failure paths. Size never picks the lane: a one-line fix with a high-risk shape still goes to `scripts/review_gate.sh`; any other one-line fix uses the daily lane as it is, with no plan file, chain or extra ceremony. Read-only, status and design-only work owes no implementation review. An explicit user instruction to skip review is recorded as `skipped`, never `passed`.

## Daily Review

Before the first pass, finish your own deep self-review (every changed branch and failure path, privacy, authority, data loss), get the affected tests green, and commit the candidate so a later pass can name it.

```bash
R="${CODE_REVIEW_SKILL_DIR:?set it to the directory of this SKILL.md}/scripts/review_diff.py"   # not the repository under review
# 1. review
python3 "$R" --cwd "$PWD" --mode review --implementer-family claude --base origin/main \
  --intent "<requester's own words, then what the change does>"
# 2. verify each finding, fix the real ones, test, commit; then challenge the fixed candidate
python3 "$R" --cwd "$PWD" --mode challenge --implementer-family claude --base origin/main \
  --intent "<same>" --focus "<riskiest surface, and any new one the fixes touched>"
# 3. only if something changed after the challenge: batch every fix, commit, one delta pass
python3 "$R" --cwd "$PWD" --mode review --implementer-family claude --base <challenged commit> \
  --intent "<same>" --focus "<the findings these fixes answer, verbatim>"
```

- `--implementer-family` is the family that wrote the change (`claude`, `codex`, `gemini`, `kimi`, `deepseek`, ...), and `--base` is the branch the change will land on. The runner picks the reviewer and replaces an unavailable one, so do not choose one yourself.
- The user's [config](references/review-agents.md) sets host, order, models and own agents. `--host orca` shows the reviewer in Orca, but the pull-request reminder counts only a `--host local` result. Pass `--allow NAME` only after the user agreed to it for this review.
- If the change deliberately departs from a rule in the repository's own contract files, name the rule and the reason in `--intent`.
- Reviewer attempts may take up to 40 minutes (`--total-timeout`, 2400 seconds); selection, teardown and the receipt come on top. Run it in the background, or set the host's command limit at least 120 seconds above that.
- Result files go under the git directory. Keep an `--out` file outside the worktree until the last pass, or the next reviewer reads it as part of the change.

| Exit | Status | Next |
| --- | --- | --- |
| `0` | `passed` | go on to the next pass, or finish |
| `1` | `findings`, one `[P0-3] title — path:line` each | dispose of each finding, below |
| `2` | `inconclusive`, or no result | not a pass: follow the `next:` line on stderr, fix the cause and rerun that pass |

The review, the challenge and at most one delta pass are the whole budget for one change. It is not a permission request: run them yourself, in the same turn, and finish without asking. A fix made after the review is covered by the challenge. After the challenge, do not call a reviewer again for documentation, changelog or comment edits that govern no agent or runtime behavior, or for an update that only integrates the target and leaves your patch unchanged; load `references/development-completion.md` for the exact tests, for a test-only change, and before you open, update or report a pull request whose candidate moved after its last pass. New behavior or scope added after the challenge is a new change with its own review and challenge.

**Dispose of every finding yourself.** Trace it to the actual call path first. Then fix it with a test that fails before and passes after, refute it from the source, or defer it with a reason, and list each one in the report. A confirmed P0 or P1 stays blocking until such a fix or refutation exists or the user waives it; deferral never clears it. Pre-existing issues and optional suggestions do not widen the task. Do not rerun a review only to obtain zero findings.

## Waiting

Never treat a timeout, silence, or empty output as approval or "no findings": the final status must say `inconclusive` with the timeout reason so downstream review or merge state cannot treat the missing lane as approval.

- A live host handle such as `session_id` or `cell_id`, or a background task, means the same command is still running: poll that exact handle to terminal exit, and never start a replacement/fallback while its process is live. Several quiet minutes are normal.
- Outer timeouts must cover the mode's worst case and must never kill the wrapper and then treat the killed output as success. For `review_gate.sh` and consult, non-zero exit without valid JSON remains inconclusive/manual-review-required, never as success.
- If that handle is lost, the lane is infrastructure-inconclusive/manual-review-required and no replacement or fallback may be started or credited; process listings and wrapper artifacts are diagnostic only.
- A stopped reviewer lane does not stop safe independent work, and does not authorize completion.

On a timeout or an authentication or host-path failure in `review_gate.sh` or consult, load `references/timeout-auth-and-capabilities.md`. Never replace a runner with a raw `claude -p`, `codex exec` or other provider command.

## Diff Confidentiality And Data Egress

A reviewer of another model family receives the change, and on the daily lane it can read the checkout, so the review crosses a new egress boundary on the primary lane, not only on a fallback. Before the first pass, apply the operator's data-egress, provider and residency policy (owned by `../llm-inference-integration` and the `../product-rd-workflow` artifact-egress gate). If the change, `--intent` or `--focus` carries live credentials or tokens, customer PII or regulated content, scrub those values or keep the review in-boundary with a reviewer of the same provider or residency. `review_diff.py` does not scan for secrets; the scan in `review_gate.sh` catches machine-detectable credentials only. Ordinary source code is fine to send.

For diffs over roughly 2,000 changed lines or 50 files, split by file group or risk class and cover every part. One broad run over a huge diff is not complete.

## Reporting Back

In the final work summary, include:

- whether review ran, which reviewer answered, and the mode: review, challenge, complete, or consult
- command scope: what the pass was run against, not the full prompt
- result: blocking findings, no blocking findings, or inconclusive; if skipped or inconclusive, the exact reason
- each finding with its disposition, and the fixes made because of the review
- the reviewed identity: the commit each pass covered, or **required** whenever the reviewed content includes staged, unstaged, untracked, or generated files, a hash of the exact diff reviewed. A result holds only for that content; an edit, rebase, amend or new commit voids it unless `references/development-completion.md` exempts the change
- if `recurring_findings_design_check` fired, the `keep`/`delete`/`narrow`/`replace` decision, what it recurred across, and who ratified it
- for a host-yielded execution, the handle type, opaque host transcript/tool-call reference, and terminal exit status; if the handle was lost, record that infrastructure-inconclusive state, diagnostic artifacts, and that fallback was unavailable; never persist a credential-like raw handle in shared evidence

A successful exit is not approval by itself: read the findings. Free-text praise such as "LGTM", partial output or a missing verdict is not a result. A review never grants merge, publish or deploy.

## Reference Loading

- `references/development-completion.md` — reuse and exemption tests, the pull-request walk, the high-risk continuation checkpoint, reporting a skip.
- `references/diff-first-runner.md` — `review_diff.py` reviewer selection, `--snapshot`, Orca and live transcripts, every `reason_code`. Load when a daily run does something the lines above do not explain.
- `references/packet-gate-and-consult.md` — `review_gate.sh` plans, owners, packet composition, harness boundary, client routing, output schema, and consult rules. Load before running either script.
- `references/staged-review-contract.md` — review-plan schema, stage concerns, high-risk depth, prompt layers, challenge budget. Load before `review_gate.sh`.
- `references/wording-only-review.md` — the proof-bound wording-only single review. Load when claiming it.
- `references/manual-invocation-and-prompts.md` — runnable `review_gate.sh`, `--review-harness` and consult command recipes, manual flag layout, and prompt templates; raw CLI shapes must never substitute for the gate wrapper.
- `references/timeout-auth-and-capabilities.md` — wait-policy timing, the auth-recovery procedure, per-mode tool flags, CLI capability notes. Load on a timeout or auth failure, or when maintaining which CLI flags the wrappers use.
- `references/client-routing.md` — `review_gate.sh` client order, family exclusion, egress and client boundaries. Load when running or diagnosing its review/challenge routing.
