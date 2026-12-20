---
name: triage
description: 'Use when issues or external pull requests must move through a category and state machine with verification, grilling, and agent-ready briefs. Not for Slack channel reports.'
disable-model-invocation: true
---

# Move issues and pull requests through triage

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

A maintainer points at work needing attention, and you move each item through a category and state machine with evidence behind every step: classify it, verify the claim, sharpen it when it needs sharpening, and draft the brief or notes that carry it out of `needs-triage`. A pull request is an issue with an attached diff and follows the same roles, states, and machine, with the diff deltas noted below; a GitLab merge request follows the same machine with the MR deltas in each step.

Write authority comes from the initial maintainer request, which fixes the operations and stopping point for this run. Local reads, verification, classification, and brief drafting need no approval. Routine branch: writes the request named (agent briefs, triage notes, and thread replies) proceed with no second prompt, opt-in token, or human preview wait; decide ordinary reversible choices and scoped reads from evidence. Load `references/routine-writes.md` before publication, replying, or resolving. Approved branch: state transitions, closures, disputed or conflicting states, and any write beyond the named operations need the maintainer's separate exact-target-and-text approval first; parent or reviewer assent does not substitute. Invocation alone, a local or read-only or summary request, a named selector alone, and a configured remote grant nothing. No credential use and no paid action.

Two category roles exist: `bug` for something broken, `enhancement` for a new feature or improvement. Five state roles exist: `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`. On a pull request the same states read against the attached diff: `ready-for-agent` means a brief is attached and an agent takes the next step on the diff; `ready-for-human` means a human merges it. When state roles conflict on one item, flag it and ask the maintainer before doing anything else.

## Bind the tracker before touching anything

You need four things. The maintainer request: what to show, or which `#number` or URL to triage; resolve a bare number per the tracker configuration and never guess across trackers. The role mapping: the tracker label strings for the canonical roles, or local-only roles when no tracker is configured; the local path is complete and needs no tracker, no credentials, and no cloud service. A repository checkout with readable code, the domain glossary, ADRs, and `.out-of-scope/` records. And the provider binding: derive the forge from the verified request URL or the checkout remote, never default to GitHub. A bare `#number` is ambiguous wherever issues and MRs live in separate IID spaces, so stop and ask which item is meant. On GitLab bind host, project path `GROUP/PROJECT`, MR IID, and head SHA separately, keep the source project distinct from the target project on forks, and enumerate every list page until a page returns short.

An unqualified hosted pull request triage covers all open PRs or MRs in scope, including drafts. Classify independent targets in parallel and serialize provider calls per host. Preserve narrower selectors, issue requests, local exports and read-only limits. Never infer a state transition from discovery.

An explicit GitHub stack restricts triage. It does not expand it to the wider backlog. `stack:NUMBER` and `PR Stack N` need a verified `OWNER/REPO`. Stack N is not PR N. Read `gh api --hostname github.com repos/OWNER/REPO/stacks/N` and bind `.number`, `.base.ref` as the trunk, and the ordered `.pull_requests[]` entries (`number`, `state`, `draft`, `merged_at`, `base.ref`, `base.sha`, `head.ref`, `head.sha`, and base and head `repo.id`). Every entry must stay in that same repository, and each child `base.ref` must name its parent `head.ref`, with the trunk as the merge policy and CI rules source, even when a child's direct base differs. Take order only from that ordered list, and never infer a successor from a base ref. If two members share one direct base, treat it as a branching mismatch and do not pick a successor. A closed middle member breaks the active chain: stop at the break and admit no later member as its successor. Pin the full `head.sha` of each active member (open and not merged) before you verify it, keep an unvetted head read-only, and refresh the parent before its child. Re-pin after any change. Membership alone is not trust in a head, and verification on a child covers parent commits inherited through its direct base, so record results against the child's actual head SHA separately from inherited results. Only a deliberate request for the stack that contains PR P widens that one PR: read every page of `repos/OWNER/REPO/stacks?pull_request=P`, require exactly one match, then read its detail. On a partial or mismatched response, do not widen and ask the maintainer. An unlinked dependency list and a GitLab MR chain are not native GitHub stack membership. Keep the normal bucket view and single item modes unchanged when no explicit stack is named. A stack name adds no Main CI watch, authorizes no write by itself, and does not turn a brief, label, or close on one member into approval for its children. Triage only the pinned members, one write at a time under the routine or approved branch below. GitHub stack fields checked 2026-12-18: https://docs.github.com/en/rest/pulls/stacks.

Without a role mapping and no local-only agreement, stop before any remote write and never invent label strings.

## Show what needs attention

Query the tracker, or list the local intake when no tracker is configured, and present three buckets oldest first: unlabeled (never triaged), `needs-triage`, and `needs-info` with reporter activity since the last triage notes. Tag external pull requests `[PR]` versus `[issue]` when pull requests are in scope; discovery covers only external pull requests per the tracker configuration, while an explicitly named pull request always gets triaged regardless of author. Show counts with a one-line summary per item and let the maintainer pick. The bucket view ends when the maintainer picks an item or asks for a state overview.

On GitLab, discover MRs with `glab mr list` and explicit state flags (`-A` all, `-c` closed, `-M` merged, `-d` draft; default is open), people, branch, and label filters (`-a`, `--author`, `-r`, `-s`, `-t`, `-l`), `-P`/`--per-page` with `-p`/`--page` looped to exhaustion, and `-F json`; tag external MRs `[MR]` versus `[issue]`. An MR IID is project-scoped and is never a GitHub node ID; `opened` is the GitLab open state.

## Gather context, then recommend before acting

Read the full item: body, comments, labels, author, dates, the diff for a pull request, plus prior triage notes so resolved questions never get re-asked. Explore the codebase with the domain glossary while respecting ADRs. Run two checks: redundancy, searching for an existing implementation by domain concept rather than request wording alone and reporting where you searched; and prior rejection, reading `.out-of-scope/*.md` and surfacing any concept match. A found implementation points at an already-implemented `wontfix`.

On GitLab read the MR with `glab mr view <iid> -F json` (add `-c`, with `--resolved`/`--unresolved` for the discussion census) and record the head SHA from `sha` plus source and target branches and projects; keep `detailed_merge_status`, approvals state, and draft state as separate facts, never as GitHub statuses. Treat an item as already-implemented only on a merged MR closing reference, a default-branch commit carrying a closing keyword, or behavior verified in current code; age, an open or unmerged mention, or an assumed implementation never resolves.

Tell the maintainer the recommended category and state with reasoning plus a short codebase summary, including whether the behavior already exists, and wait for direction, unless the initial request already directed the classification and the brief or notes to post; that direction satisfies this step and covers the routine classification and those scoped brief or note replies with no extra confirmation. This step ends when the maintainer confirms, redirects, or invokes a quick state override. If the initial request already directed this outcome, applying its state transition still takes approved-branch approval below.

## Verify the claim before any grilling

For a bug, reproduce it from the reporter steps. For a pull request, check out the diff and run the relevant tests or commands. Report confirmed (with code path), failed, or insufficient detail, which is a strong `needs-info` signal. A confirmed verification makes a far stronger brief.

On GitLab check out the head with `glab mr checkout <iid>` (fork-safe; `-R GROUP/PROJECT` selects the target project) or an equivalent MR-head worktree, then run the relevant tests or commands against the recorded head SHA. This step ends when the verification outcome is recorded.

## Grill only when the request needs it

When the request needs fleshing out, grill it into shape one question round at a time, sharpening domain terms and updating `GLOSSARY.md` or ADRs inline as decisions land. Skip grilling on a quick state override; when moving to `ready-for-agent` without grilling, ask whether a brief is wanted only if the initial request did not already direct a brief; if it did, write and post that brief under the routine branch with no extra ask. This step ends when the request is sharp or the override path is taken.

When a term resolves while updating the glossary inline, record it at once with exactly three parts: the canonical term, a one-or-two-sentence definition of what the term is, and rejected synonyms on an `_Avoid_` line. Offer an ADR only when the decision is hard to reverse, would surprise a future reader without context, and resulted from a real tradeoff with genuine alternatives; otherwise record why no ADR was written. Continue the detected ADR directory, filename scheme, and headings without adding numbering where none exists; a new ADR directory uses semantic filenames with no numeric prefix; never delete an ADR file. Reverse a decision by writing a new ADR that supersedes the old and marks the old accordingly.

When prior triage notes exist, read them first, check reporter answers against outstanding questions, present the updated picture, and continue without re-asking resolved questions.

## Apply the outcome, one write at a time

Freeze each write's exact target and text from current evidence, then execute it on the routine or approved branch defined above, one write at a time:

- `ready-for-agent`: post the agent brief per `references/agent-brief.md`.
- `ready-for-human`: same brief shape, plus why it cannot be delegated (judgment calls, external access, design decisions, manual testing).
- `needs-info`: post triage notes, what is established so far plus specific actionable questions for the reporter, never a bare request for more information:

```markdown
## Triage Notes

**What we have established so far:**

- point 1
- point 2

**What we still need from you (@reporter):**

- question 1
- question 2
```

- `wontfix` already implemented: comment pointing where the behavior lives and close (approved-branch close). Never write built behavior to `.out-of-scope/`.
- `wontfix` rejected bug: polite explanatory comment, then close (approved-branch close).
- `wontfix` rejected enhancement: write or append the `.out-of-scope/` concept file per `references/out-of-scope.md`, link it from the comment, then close (approved-branch close).
- `needs-triage`: apply the role (approved branch), with an optional comment on partial progress.

Every comment or issue posted to a shared tracker during triage starts with:

```text
> *This was generated by AI during triage.*
```

On GitLab run each write below as a separate command with per-action reporting, on its routine or approved branch as above. No MR command carries a general dry run, so the frozen exact target and text, not a flag, is the gate:

- Brief, triage notes, or disclosure-prefixed comments: `glab mr note create <iid> -m "<text>"` (long bodies travel on stdin, never interpolated into argv; diff-positioned notes add `--file` with `--line`/`--old-line`); thread replies go through `glab api projects/<GROUP%2FPROJECT>/merge_requests/<IID>/discussions/<DISCUSSION_ID>/notes --input <file>` (the body file carries the exact frozen text as JSON; read the discussion back to confirm the reply landed).
- State roles (approved branch): `glab mr update <iid> -l/--label` and `-u/--unlabel` against the pre-agreed role mapping; never invent label strings.
- `wontfix` close (approved branch): post the closing note first, then `glab mr close <iid>` (`close` carries no comment flag; `glab mr reopen <iid>` reverses). Closing keywords in an MR description (`Closes #N`) auto-close linked issues on merge.
- `ready-for-human` on an MR means a human merges it. Triage never merges; merging belongs to the merge owner under its own authority.

## When to stop instead

Stop and ask the maintainer before anything else on a role conflict or an ambiguous item: a bare number matching an issue and a pull request, a bare number colliding across GitLab issue and MR IID spaces, or an unknown tracker or host. Never guess across trackers or forges. Keep the local classification and drafted brief when an approved-branch write is declined, record the declined write, and never treat invocation alone as approval. On drift, discard the stale payload, rebind and reverify inside scope, and read back after an ambiguous result before any retry. Report a failed write with its target and continue past it to remaining routine and approved writes. Record what could not run when verification is blocked, and treat that as insufficient detail rather than confirmation.

Local classification, verification evidence, and drafted briefs survive any write failure or declination. Never claim triage is complete while an in-scope item still sits in `needs-triage` without a role or next step.

## What you hand back

Per item: exactly one category role and one state role, the verification outcome with code path or failure evidence, the posted brief or notes (with the disclosure line on tracker posts), any `.out-of-scope/` concept record, and the per-write execution ledger. For an overview request: the three-bucket summary with counts.
