---
name: adr
description: Capture Architecture Decision Records. Detects decision moments, writes docs/adr/NNNN-title.md
  from a MADR-style template, and links the decision back to the code/PR. The template captures
  patterns and contracts but never the *why* — this fills that gap. Use when the moment a
  decision is made that a future maintainer would ask 'why' about — a technology chosen over
  an alternative, a boundary drawn, a constraint accepted. Also when reviewing a change whose
  rationale is not in the code.
metadata:
  short-description: Capture Architecture Decision Records
  generated-from: plugins/*/skills/adr
  argument-hint: '[<decision>] [--status <s>] [--supersede <NNNN>] [--amend <NNNN>] | --list
    [--status|--area|--need] | --find <topic>'
---
> Paths below are rooted at `${CODEX_HOME:-$HOME/.codex}/plugins/cache/kodflow/kodflow-review/0.0.0-red2d1503edb9`, where Codex installs this plugin. If that directory is missing, the plugin root is the directory two levels above this SKILL.md.


# /adr - Architecture Decision Records

the arguments

An ADR records a single significant decision: the context, the options weighed,
the choice, and the consequences. Code shows *what*; an ADR preserves *why* — so
six months later nobody re-litigates a settled trade-off or silently violates it.

## Parse Arguments

- **No args**: scan the current session/diff for an undocumented decision moment
  ("we went with X instead of Y", a new dependency, a layering choice, a protocol
  pick) and propose an ADR for it.
- **Free text**: the decision title/topic (e.g. `/adr use registry cache for buildkit`).
- **`--list [--status S] [--area A] [--need N]`**: read the header of every
  file, not the search index (which returns a few hits only):
  ```bash
  cd "$(git rev-parse --show-toplevel)" || exit
  find docs/adr -maxdepth 1 -name '[0-9]*.md' 2>/dev/null | sort | while IFS= read -r f; do printf '%s\t%s\n' "${f##*/}" "$(grep -m1 -iE '^[-*] +(\*\*)?Status' "$f")"; done
  ```
  An empty second column means the file writes its status another way (a
  `## Status` heading, for instance): read it. Read Date, Area and Need with the
  same `grep`, then filter.
- **`--find <topic>`**: `docs_search` with `all: true` and `limit: 20`, else the
  `kodflow-hooks` CLI, with `--all --limit 20`:
  ```bash
  KF=$(jq -r '.plugins | to_entries[] | select(.key | startswith("kodflow-hooks@")) | .value[0].installPath' \
    "${CLAUDE_CONFIG_DIR:-$HOME/.claude}/plugins/installed_plugins.json")/hooks/scripts/lib/kf_docs.py
  python3 -I "$KF" search "<topic>" --all --limit 20
  ```
  Say how many hits were asked for.
- **`--supersede <NNNN>`**: create a new ADR that supersedes ADR NNNN (the new
  one carries `Supersedes: NNNN`, the old one takes `superseded by <new>`).
- **`--amend <NNNN>`**: create a new ADR that amends ADR NNNN (the new one carries
  `Amends: NNNN`, the old one takes `amended by <new>` and stays in force).
- **`--status <proposed|accepted|rejected|deprecated|superseded|amended>`**: set
  status (default `accepted` when recording a decision already made).

An unknown flag prints this usage and stops.

## Location & numbering

- ADRs live in `docs/adr/` as **NNNN-kebab-title.md** (zero-padded 4-digit, e.g.
  `docs/adr/0007-buildkit-registry-cache.md` (example)).
- Next number = highest number on any branch + 1 (start at `0001`), so two
  branches do not take the same one. Resolve with the work tree and every local
  and remote branch as of the last fetch:
  ```bash
  cd "$(git rev-parse --show-toplevel)" || exit
  n=$({ ls docs/adr; git for-each-ref --format='%(refname)' refs/heads refs/remotes | while read -r r; do git ls-tree --name-only "$r" docs/adr/; done; } 2>/dev/null | sed -nE 's@^(.*/)?([0-9]{4})-.*@\2@p' | sort -n | tail -1)
  printf '%04d\n' "$((10#${n:-0} + 1))"
  ```
- `docs/adr/README.md` is updated only when the repository already has one;
  otherwise `--list` and the decision map serve as the index.

## Template (MADR-derived)

```markdown
# NNNN. <Title — the decision, not the problem>

- Status: <proposed | accepted | rejected | deprecated | superseded by NNNN | amended by NNNN>
- Date: <YYYY-MM-DD>
- Area: <tag[, tag]> (from docs/adr/areas.txt when it exists)
- Need: <decision | constraint | incident | convention | record>
- Supersedes: <NNNN[, NNNN]> (omit when none)
- Amends: <NNNN[, NNNN]> (omit when none)
- Deciders: <who>
- Related: <PR/issue links, related ADRs>

## Context

What forces are at play — technical, business, constraints. The problem being
solved and why it matters now. Cite the code/area affected.

## Decision

The choice, stated in active voice: "We will …". Be specific and falsifiable.

## Options considered

1. **<Chosen>** — why it wins.
2. **<Alternative>** — why rejected (the trade-off, not a strawman).
3. **<Alternative>** — why rejected.

## Consequences

- Positive: what gets better / unlocked.
- Negative / cost: what we accept (debt, lock-in, perf, complexity).
- Follow-ups: migrations, fitness functions, things to revisit.

## Revisit when

<the measurable fact that would reopen this: a version, a volume, a date; omit for `record`>
```

## Header contract

`Status`, `Date`, `Area` and `Need` are required, as `- Key: value` or
`- **Key**: value` bullets. `Need` is one of: `decision` (a choice between
options), `constraint` (a rule to follow), `incident` (a defect and its rule),
`convention` (process or tooling), `record` (history with no active effect).
`Supersedes` and `Amends` are what the decision map draws; a mention under
`Related` is not read. `Area` tags come from `docs/adr/areas.txt` when the repository has one. The
kodflow-hooks hook refuses a new ADR without a valid `Area` and `Need`
(`KODFLOW_ADR_LINT=off|warn|strict`); check by hand with
`python3 -I "$(dirname "$KF")/adr_lint.py" --check docs/adr` at the root of the
repository (`KF` located as under `--find`).
Existing ADRs are not backfilled by this skill.

## Workflow

1. **Resolve the decision.** From args or by scanning the session/diff. If
   nothing rises to the bar of "significant + not obvious from code", say so and
   stop — do not manufacture ADRs for trivia.
2. **Search before writing**: `--find` on the decision's nouns. An accepted ADR,
   or an amended one read with its amendment, that says otherwise means
   supersede or amend, never a second accepted ADR; one that says the same means
   stop and cite it, unless `--amend` names it: an amendment may add a
   consequence or a mitigation to a decision that does not change.
3. **Pick the number** (see Location & numbering) and compose
   `docs/adr/NNNN-<slug>.md` from the template, every section filled. Convert
   relative dates to absolute (today). Steps 3 to 5 only compose; the files are
   written in step 6.
4. **Supersede or amend** (`--supersede`, `--amend`): the old ADR's status
   becomes `superseded by NNNN` or `amended by NNNN`; the new ADR carries
   `Supersedes: NNNN` or `Amends: NNNN`.
5. **Link.** A row in `docs/adr/README.md`, only when the repository has one.
   When `Need` is `constraint`, or the Decision holds a MUST or MUST NOT, propose
   `the /project skill with the arguments "--constraint \"<rule>\""` so
   the ledger holds it with a verifier, and put its `C-NNN` under Related.
6. **Deliver.** Show the full ADR and the other lines that change. If the main thread may
   not write in this repository (kodflow-hooks refuses with `[motif:root]`, or
   the session context says that code in a repository goes to a subagent, in
   whatever language), do not retry. Hand the exact text, the file name, the
   header line to change in the superseded or amended ADR, the README row when
   there is one, and the branch to the running
   subagent of the epic (SendMessage), or dispatch one mechanical worker
   (`model: "sonnet"`, `effort: "low"`) with its own worktree. The ADR goes in
   the pull request of the change it explains; only a decision with no change
   under way gets its own. Otherwise write directly, on a branch. The body of
   the commit or of the pull request names the ADR number.

## Integration

- **`kodflow-workflow:plan`**: when a plan settles a non-obvious architectural trade-off, it
  emits a `Suggested next step: /adr <decision>` so the *why* is captured before
  implementation, not lost.
- **Pull requests**: a PR that changes architecture (new dependency, layering,
  public contract, protocol) should carry a matching ADR; run `/adr` if none
  exists. ADRs are committed with the change.
- **`kodflow-review:debug`**: an architecture-checkpoint conclusion ("the bug was a wrong
  abstraction") is a decision worth an ADR.

## Bar for "significant" (when to write one)

Write an ADR when the decision: introduces/removes a dependency or service;
changes a public API / wire format / schema; picks an architectural pattern
(hexagonal, CQRS, event-sourcing…); sets a cross-cutting convention; accepts a
notable trade-off (perf vs simplicity, build-time vs image-size). Do NOT write
one for routine implementation choices fully evident from the code.

## Notes

- Plain-markdown KB, greppable, diffable. `--find` uses `docs_search` or
  `kf_docs.py` of kodflow-hooks; without them, search the titles and the text of
  `docs/adr/` with Grep.
- Keep each ADR immutable once `accepted` — change a decision by superseding,
  never by rewriting history.
