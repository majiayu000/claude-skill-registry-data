---
name: open-pr
description: Load BEFORE running gh pr create or any edit of a PR title or body.
---

# open-pr

## Step 0 — the gate

A PR delivers **one completed, nameable component**. Before anything below: (1) name the component from durable state — branch name, spec serial, memo queue item, `T<NNNN>` topic; cannot name it → stop, report the branch ready-or-not instead. (2) Confirm the component is complete — topic `resolved`, or `partial` with the remainder registered. (3) The word — `zcrypto-marco`'s by delegation in the multi-session setup, the user's explicit say-so for a single attended session; a `/zcrypto-auto-exec` run opens at item completion. A green commit is not a reason; a different component is not a reason to reuse this PR. The ban on a second PR is on the one that follows the merge: a change that lands while the branch is open is a commit on it, not a follow-up. The one case a second component rides an open PR is an owner-directed fold-in, named under `## Changes` with the owner's word — never under `## Out of scope`.

**The rider that is not a second component.** A follow-up whose trigger would name a file this PR ALREADY touches is done here, not registered: the reader is in those files, and a topic saying "next time someone is here" written by someone who is here is satisfied the moment it is filed. Both halves bind — the file must be one this branch has opened, and the work must be cheap BECAUSE you are already there. Anything needing its own design decision, its own spec, or a file this branch has not touched stays a topic and the one-component rule holds. Name the rider under `## Changes`; it needs no separate word.

**The last step before the first push, after the branch's reads and their folds, is two runs, launched together in the background and both read before the push** — a change after them is only the fix of a case one of them failed. Each holds its `consumers.sh --tests` list first, `T="$(…)" || exit`, and runs `pytest` over `$T`: a bare `$(…)` in the pytest line hands pytest no argument on an empty keep, which is the whole suite.

1. **The consumer union of the branch's changed files, once** — every test `infra/scripts/consumers.sh --tests <path>` lists for `git diff --name-only develop...HEAD`, tree walkers included, the files that are not `--tests --direct` readers under `-m "not slow"` (`tests/slow-cases.txt`) — with its result lines put in the body's test plan: per-commit runs take only the direct readers, so this run is the branch's one look at the walkers before CI.
1. **Where the branch reaches the data-gated family, on the checkout holding the datasets, the data files `infra/scripts/consumers.sh --tests --direct <changed paths>` lists and the data files the diff adds or changes — never the whole family, which is the nightly `zcrypto-data-gated-tests.timer`'s run, and never a replay: `-k 'not test_every_record_past_47_replays_at_head'` deselects every record's and reading's, the nightly replaying them all.** A record or reading the branch lands is replayed once, in the task that lands it. The family is `grep -lzP '(?m)^pytestmark = (?s:.*?)pytest\.mark\.data\b' tests/test_*.py`; the branch reaches it when it changes one of those files or a path one of them imports or invokes. CI skips the family, as does any worktree the datasets were not linked into, so read the skip count: an all-skipped green is not a pass.

**A draft is not a delivery.** `.github/workflows/test-suite.yml` fires on `pull_request` alone, so a branch with no PR runs no CI at all and its author pays for the whole suite by hand. Open the PR as a draft (`gh pr create --draft`) at the branch's first green commit: CI then runs the suite on every push, and GitHub refuses to merge a draft, so nothing leaves early. The three conditions above are read at the undraft, not at the create; the body and Step 4's change-index row are written with the draft, except the `Read before push by:` line, which names a read that has not happened yet and is written at the undraft.

## Title (iteration PRs)

GitHub PRs that ship an iteration's work use this exact shape:

```
feat(<scope>): iter-<N> — <short description>
```

- `<scope>` is the snake_case component name (e.g. `cli`), or `config` / `build` if cross-cutting — the component, not the iteration tag.
- `<N>` uses the abbreviated tag `iter-<N>` (e.g. `iter-9`), not spelled out as `iteration 9`.
- Em-dash `—` separates the iteration tag from the description.
- Description mirrors the spec's goal sentence.

## Body

Open PRs using the template at `.github/pull_request_template.md`. Because `gh pr create --body "…"` **bypasses** that template, when you create a PR with `--body` you must mirror the same structure by hand.

**Required, in order:**

1. `## Summary` — one or two sentences mirroring the spec's goal.
2. `## Spec / Plan` — links to the `docs/specs/…` and `docs/plans/…` that produced the PR (`N/A — <reason>` if there was none).
3. `Read before push by: Claude Opus at <sha>` (or `Claude Fable`) — one line naming the agent that read the branch before push, a different agent from the author, and the tip it read; `merge-pr`'s gate refuses a line that is not at the floor or not at the PR head; the heads it admits past the named tip are `head_is_the_read`'s in `infra/scripts/merge-gate.py`. The reads a branch owes are what `uv run python infra/scripts/launch-read.py reads --repo . --base develop --tip HEAD --branch <name>` prints:
   - `none` — no line.
   - `pre-review` — the `pre-review` workflow over `develop..HEAD`; the line names its grader at the tip it read, or after a fold at the head `fold-check.py` passed.
   - `pre-review review` — the `pre-review`, then the `review` workflow over `develop..HEAD` once the branch is complete; on a PR touching a path `merge-gate.py --fable-paths` prints, the review runs on Fable, and an Opus read there takes a second line directly below this one, `Fable floor substituted by Opus: <reason>`, its reason a real one.

   A review that leaves a Critical or Important standing is followed by its fixes, each its own commit, and the fix range takes `pre-review` then `re-review` before the push that carries it, at most twice, a message repair being a fix range. A review that leaves none standing is the branch's last read: a Minor is dropped in the body with its reason, or folded, and the fold range takes one `pre-review` whose tip the line then names — on a `--fable-paths` PR with the substitution line, the fold its reason. A pre-review's findings are folded once, a fold of its ship texts alone proven by `infra/scripts/fold-check.py` in place of a second pre-review. A guard that a second read finds missing a shape goes to the owner as a scope question before a third widening. Each read is launched with the arguments `infra/scripts/launch-read.py args` prints, and its ledger row is appended by running the `append` command the read returns — after a `review` or `re-review`, once its returned `refutation` is written to the returned `refutationPath`.
4. `## Guidance changes` — what `git log develop..HEAD --format='%h %s' | grep '^[0-9a-f]* claude('` prints, verbatim, one commit per line, and below it what `git log develop..HEAD --format='%h %s' -- .claude/hooks | grep -v '^[0-9a-f]* claude('` prints, a hook's commit being typed as code; omitted when both print nothing.
5. the flexible middle (below).

**Flexible middle:** after the lines above, add whatever sections fit the change — a *menu, not a mandate*: `## Changes`, `## Test plan`, `## Migration / compatibility`, `## Risks`, `## Screenshots`, `## Out of scope`, `## Follow-ups`. Scale to complexity and mirror the spec — a trivial PR may add none, a large one several. Each mutation probe's command and verdict line are kept in `.tmp/reads/<slug>/probes.md`, under the commit whose guard it proves, where the branch's reads re-run them, and `## Test plan` is pasted from that file; no commit is made to record one. Every `## Changes` bullet is derived from the file-scoped diff at write time — `git diff <base> <tip> -- <path>` — never from a working summary of the branch; and a body claim about the branch names the class it covers, never a count, because the count is false the moment the next commit lands under it. **`## Follow-ups` and `## Out of scope` may only reference registered `T<NNNN>` open topics (or state an explicit drop), or carry an ask for a topic put to the owner in this PR, which resolves — registered or dropped — before the merge** — a PR description is never re-read after merge, so it must never be a deferred action's only home.

## The deferral sweep — before every create or body edit

Sweep the draft body for deferral language — *follow-up, later, once/when X, deferred, out of scope, known imprecision, registered* — and resolve **every hit in the same edit**: an existing `T<NNNN>` reference, a new topic via `topic-ops`, or an explicit drop. Writing the caveat is not registering it; a claim that something "is registered" is checked by grep, not trusted. Its mirror image: every `T<NNNN>` the body reports resolved, partial or archived is checked against `git diff develop...HEAD --name-only | grep T<NNNN>` — a status claim the diff does not carry is a false claim about durable state, the same way "is registered" is.

## Creating the PR — four steps

Steps 1 and 2 refuse before anything reaches GitHub; Step 4's row is committed before Step 3's create and checked after it, and neither is finished without the other. **A branch that made or heard a decision on a phase's subject and carries no decisions-log entry stops here** and writes it (`iteration-closeout`); written after the read, it takes a read of its own (Body item 3). Step 0's gate is read at the undraft, so a draft takes these four steps at the branch's first green commit and the gate again when it is undrafted.

**Step 1 — the title check.** A title longer than 72 characters is refused: `docs/reference/change-index.md`'s title cell IS the title, capped at 72 by `tests/test_change_index.py`, so a longer one either loses its tail or fails the guard. Measure it, never eyeball it — and the measurement and the create never share a Bash call: branch on the number in the script, or read it in one call and act in the next, because a number printed above a `gh pr create` line gates nothing. A title carrying a path-shaped token — a repo root `cli/`, `tests/`, `infra/`, `docs/`, `.claude/`, or `word/word.ext` — writes its `/` as `-` (`tests/test_change_index.py::test_no_cell_carries_a_path_shaped_token` is the grammar); a bare `long/flat` is not a path and keeps its slash:

```bash
TITLE='feat(<scope>): iter-<N> — <short description>'
N=$(printf '%s' "$TITLE" | wc -m); [ "$N" -le 72 ] || { echo "REFUSE: title is $N chars, cap is 72"; exit 1; }
```

**Step 2 — the serial refusal.** If the branch name or the title carries `iter-<N>`, that number must be the change index's highest `iter` **plus one**, or the index must already hold this PR's own row (a body edit on a PR that has one). Anything else means the serial was improvised rather than minted:

```bash
TITLE='feat(<scope>): iter-<N> — <short description>'   # Step 1's title again: a fresh shell per call
HIGHEST=$(grep '^[|] #' docs/reference/change-index.md | cut -d'|' -f5 | grep -oE 'iter-[0-9]{3}' | sort -u | tail -1)
NEXT=$(printf 'iter-%03d' $((10#${HIGHEST#iter-} + 1)))
MINE=$(printf '%s\n%s' "$(git branch --show-current)" "$TITLE" | grep -oE '\biter-[0-9]{1,3}\b' | head -1)
[ -z "$MINE" ] || [ "$(printf 'iter-%03d' $((10#${MINE#iter-})))" = "$NEXT" ] || grep -q "^| #<PR number> " docs/reference/change-index.md \
  || { echo "REFUSE: the branch or title says $MINE, the index's highest is $HIGHEST, so the mint is $NEXT"; exit 1; }
```

The refusal is the branch above, in the same call as the measurement and never in the call that creates: it prints both numbers — the one in the branch or title, and the index's highest — so the mint can be corrected before the PR exists; the `grep` arm is the body edit on a PR that already has its row. A serial is minted when the branch is cut, from this same `HIGHEST`; nothing else mints one.

**Step 3 — `gh pr create`.** `--draft` unless the branch is already complete and has the word; the PR number comes back in the URL it prints either way, and keep it. The turn does not end at the PR number: start the CI watch in the same turn — one backgrounded command re-reading the `Full test suite` check-run of the pushed sha with a per-call `timeout`, its terminal branch matched case-insensitively against the raw value, never a lowercase guess — and it ends at that run's conclusion, exiting non-zero on anything but success so the exit code carries the verdict, not only the echoed line; `merge-gate.py <n>` waits for the undraft.

```bash
SHA=$(git rev-parse HEAD)   # the pushed head; a later push restarts the watch on its sha
# Bounded at 40 reads, ~30 min: `gh` writes an error body to stdout, which matches no state,
# so an unbounded `until` on a revoked token or a wrong sha sleeps and re-reads forever.
for i in $(seq 1 40); do R=$(timeout 40 gh api "repos/zhaow-de/zcrypto-kraken/commits/$SHA/check-runs" --jq '.check_runs[] | select(.name == "Full test suite") | "\(.status) \(.conclusion // "")"'); [[ "${R,,}" == completed* ]] && break; sleep 45; done; echo "${R:-no reading}"; [[ "${R,,}" == *success* ]]
```

**Step 4 — the change-index row, written before Step 3 creates the PR.** Parse the keys — iterations `\biter-(\d{1,3})\b` from the branch name and the PR title only, since a `## Spec / Plan` sentence naming an earlier iteration as its precedent is a cross-reference, not a delivery; spec serials `\b\d{5}\b`, topics `\bT\d{4}\b` matched case-insensitively (`(?i)` — a branch spells it `t0189`) and written with an upper-case `T`, from the branch name, the title and the body's `## Spec / Plan` section — and a topic the PR only **registers** is not a key: it is a cross-reference like the iteration above, recorded by `docs/open-topics/README.md`, and a row claiming it says the index delivered what it only filed. If **at least one** key is present, append one row to `docs/reference/change-index.md` and commit it on the branch before the branch's read and its push, so the read covers it and CI runs once: the number is the repository's last issue or PR number plus one, `gh api 'repos/zhaow-de/zcrypto-kraken/issues?state=all&per_page=1&sort=created&direction=desc' --jq '.[0].number'`, and the date today's UTC date. After Step 3, the number it printed and the PR's `createdAt` are compared with the row; a mismatch takes one row-fix commit, the head the gate admits:

```
| #<PR number> | <the PR's creation date, UTC> | <title, at most 72 chars> | <iters> | <specs> | <topics> |
```

Iterations are zero-padded to three digits (`iter-007`), several keys of one kind are comma-separated, and a kind with no key is an em dash `—`. Rows stay sorted by PR number ascending, and **no cell may hold a file path** — a spec is its bare serial `00034`, never `docs/specs/00034-…`. No key of any kind ⇒ no row, and a topic the PR only registers is no key — except in the BRANCH NAME, which always takes a row, even when the PR delivered none of it and every cell is an em dash: `tests/test_change_index.py::test_every_keyed_merge_on_develop_has_a_row` reads the branch name and fires only on the merge, so this PR's CI is green without the row and develop goes red after it. The registration-only PR is exactly this case. **A row already present is re-derived, not left**: every guard that checks a row AGAINST its pull request matches the PR number alone, and the cell guards read shape — the title cap, the path-shaped token — never correspondence, so a retitle or a newly minted key silently leaves the cells describing the pull request as it was when the row was written. Then re-read the file and confirm the row is there before reporting the PR open.

## Editing a PR body

A title edit and a `## Spec / Plan` edit both re-derive Step 4's change-index row — they are two of the three sources its keys come from.

`gh pr edit --body/--title` **silently no-ops** in this repo (a Projects-classic GraphQL deprecation aborts the mutation while exiting 0). Update via REST instead, and always verify the edit persisted — never trust the exit code:

```bash
gh api repos/zhaow-de/zcrypto-kraken/pulls/<N> -X PATCH --input body.json   # {"body": "..."}
gh pr view <N> --json body -q .body | head   # confirm the new content is live
```

A stale body matters: `merge-pr`'s gate reads its read line.

## Target branch

Feature and iteration PRs target **`develop`**; release PRs are the `release` skill's.
