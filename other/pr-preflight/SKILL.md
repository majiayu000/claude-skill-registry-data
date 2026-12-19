---
name: pr-preflight
description: >
  Pre-push QA gate. Run before pushing a branch or opening a PR: the project's
  mechanical checks, a self code-review, the project's own review focus and
  security gate, then push, open a PR, and subscribe to its activity. Use
  when a change is ready to ship, or when asked to "preflight", "run the QA
  gate", or "get this ready for review".
---
<!-- vendored from @cwinters8/agent-skills@2.12.0 — edit upstream, then re-run the sync -->

# PR preflight

The goal is that the maintainer is a merge decision, not a review bottleneck.
That only works if PRs arrive already QA'd. Run this gate on every non-trivial
change before it is pushed.

## Project profile

Read `.claude/project-profile.md` first. This skill is mostly a sequencer; the
profile supplies what each step actually does:

| Step | Reads |
| --- | --- |
| 1. Mechanical checks | `## Mechanical checks` |
| 3. Project checks | `## Review focus`, `## Secrets policy`, `## Exemptions`, `## Trust boundary`, `## Local skills` |
| 5. Ship | `## Ship`, `## Bot identity`, `## Rules source` |

If the profile is missing, run the generic gate — typecheck/test commands you
can discover, a `code-review`, a secrets scan — and **state in the PR
description that the project-specific checks did not run**. A gate that quietly
degrades to nothing is worse than no gate.

## Gate steps (in order)

### 1. Mechanical checks

Run every command in `## Mechanical checks`, in order. All must pass. This is
non-negotiable: it is the only part of the gate that is mechanically decidable.

If the section says `none`, say so explicitly in the PR description — a project
with no automated checks is relying entirely on the review below, and the
reader should know that.

### 2. Self code-review

Invoke the `code-review` skill on everything the push will contain: the branch
diff against the base branch **plus** any uncommitted changes — not just the
working tree, which is empty when the work was already committed. That skill
defaults to exactly this local-diff mode. Fix what it finds before pushing.

Findings you deliberately don't fix should be mentioned in the PR description,
not silently dropped.

If a skill named here isn't vendored in this repo, skip that step and say so in
your report rather than substituting a guess at what it would have done.

### 3. Project checks

Review the diff yourself against the profile:

- **Review focus** — walk every item in `## Review focus` and check the diff
  against it by name. These are the project's known failure modes; they are
  listed because they have gone wrong before.
- **Secrets** — check the diff against `## Secrets policy`. No credential
  belongs in a commit, and note that a "public" env prefix is usually about
  *visibility*, not safety: a privileged key behind that prefix ships to every
  user and passes a naive grep. Confirm ignored env files didn't sneak in.
- **Security** — if any changed path matches a row in `## Trust boundary`, run
  the `security-review` skill for that row's groups. Read the trust-boundary
  table itself rather than a summary of it: a second copy drifts, and the row it
  silently drops is the one that mattered. Authorization findings matter most.
  Security findings are **never** covered by a project's `## Not findings`
  carve-outs about deferring work — fixing them before launch is the cheap
  moment, not a deferral.
- **Local gates** — run anything `## Local skills` names for the paths this diff
  touches, using that skill's own trigger list as authoritative.
- **GitHub Action versions** — run the `action-versions` skill whenever the diff
  touches **any CI definition at all**: a file under `.github/workflows/`, an
  `action.yml` or `action.yaml`, or any other YAML this project treats as CI
  (`## Exemptions` names those, if it names any). That is the whole routing
  rule. Do not decide here whether the change is the *kind* that needs the
  skill.

  This gate is deliberately wider than the skill's own triggers, because a
  narrower one cannot be kept correct. Its trigger list has grown four times
  during this repo's life — container references, local calls, a job whose reach
  changed without any reference changing, a job whose output something
  downstream started trusting — and each time, a copy of the list living here
  would have gone on matching the old conditions and quietly declining to invoke
  the skill for the new ones. **A routing test that is a stale copy of the
  callee's triggers fails closed on exactly the cases most recently understood
  to matter**, and it fails silently, because nothing reports a skill that was
  never asked to run.

  So the file-path test is the point: it needs no maintenance, it cannot narrow
  as the skill widens, and its worst case is one cheap invocation that reports
  nothing to do. **The skill owns the question of whether there is work** — read
  its trigger list there, in the skill, and let it answer. Apply any carve-out in
  `## Exemptions`.
- **Code owners** — run the `codeowners` skill's check against the base
  branch on every preflight, whatever the diff touches. A rule requiring review
  from Code Owners passes every PR while the file behind it is missing or
  broken, and nothing in any diff shows that, so a path-based trigger would
  never fire on it. Put its one-line result in the PR description. If the file
  is missing and the skill can add one, it does so **on its own branch and
  PR**, never in this one: the file decides who reviews everything after it,
  so it should not ride along inside an unrelated change. Link that PR from
  this one. When this branch itself adds a CODEOWNERS file, it is that fix:
  add nothing, and rely on the change mode below. What it reports about the base branch is the repository's state,
  not this diff's, so it does not fail this preflight. When this diff changes
  a CODEOWNERS file or `## Code owners`, the skill's change mode (its §3) runs
  in §5, after the push and before the PR is opened. If the
  skill is not vendored here, skip this and say so.
- **Docs currency** — run the `docs-currency` skill on the whole branch diff. It
  reads the profile sections it needs itself, and its rules are not restated
  here: a second copy drifts, and the clause it drops is the one that mattered.
  Reconcile what it reports **in the same PR** — a contradicted doc is a failing
  check, not a follow-up — and carry anything it says it skipped into the PR
  description.

  If it isn't vendored here, this step is **degraded, not skipped**, and that is
  a deliberate exception to the rule that a missing skill means skip and say so.
  The exception exists for one reason and does not generalize: this skill
  *carried the docs check inline* until `docs-currency` was split out of it, so
  a repo that upgrades without adding the name to `.claude/skills.json` loses
  coverage it already had — silently, with nothing in the diff to show for it.
  Skipping cleanly is the right default everywhere else; here it would hand a
  regression to the consumers least likely to notice.

  Bound it accordingly. Add the skill and re-sync — that is the fix. Until it
  lands, run only the irreducible minimum: grep the rules source, the profile
  and the vendored skills for the terms the diff touches *and for the wording it
  deleted*. That is a mechanical action, not a summary of what `docs-currency`
  decides, which is why it cannot drift as that skill evolves — and it is why
  nothing may be added to it here.

  **Report the delta in fixed terms, so "partially covered" has a definition.**
  A degraded step that leaves a reader guessing which part ran is its own
  failure. Say exactly this: the grep above ran over the rules source, the
  profile and the vendored skills; **not** run were the `## Derived docs` table,
  the code-adjacent copies outside any docs tree, and the fixed-point re-walk
  that catches a dependent invalidated by the fix itself. That list is the
  omission, it is stable, and it is short enough to carry in a PR description.
  Don't guess at anything beyond it.

  This paragraph is deletable, and should be deleted once no supported consumer
  predates the split.

### 4. Verify behavior when feasible

For changes with a runtime surface, use the built-in `verify` skill (or at
minimum reason through the affected flow end-to-end) rather than relying on the
mechanical checks alone. `verify` ships with Claude Code rather than living in
this repo; a harness without it should substitute reasoning through the flow.

### 5. Ship

- If any step after the mechanical checks changed files (review fixes count),
  run them again — the gate applies to the exact tree being pushed, not the
  tree that existed at step 1.
- Commit with a clear message and push with `git push -u origin <branch>`.
  Where the profile has `## Bot identity`, every write from here on, this push
  included, goes through that section's prefix, so the maintainer reviews the
  PR as someone other than its author; `bot-identity` §1 has the commands and
  says what to do when the prefix cannot run in this session. Without the
  section, the session's own identity writes, as it always did.
- If the diff changes a CODEOWNERS file or `## Code owners` and `codeowners`
  is vendored, run its change mode (§3) on the pushed branch now. It needs the
  branch on GitHub, which is why it waits until here. What it reports fails
  the gate: fix, re-run the mechanical checks, push again, and run it again
  before opening the PR.
- Open the PR the way `## Ship` says. Absent instructions: a PR **ready for
  review**, using the `mcp__github__*` tools where a session has no `gh` CLI
  (but not where `## Bot identity` is set: those tools write as the session's
  own login).
  Open a draft only when `## Ship` asks for one. The description should say what
  changed, why, how it was verified, and any known gaps or skipped review
  findings, plus two fields that are easy to leave out and expensive to lose:

  - **Non-goals**: what the change deliberately does not handle (e.g. "does not
    repair hand-edited version fields").
  - **Trust assumptions**: which inputs the project controls and which come
    from outside (e.g. "the version field is written only by the bump script;
    webhook bodies are untrusted until the signature check passes").

  Write `none` rather than omitting either one, so an empty field reads as a
  decision, not an oversight. `review-sweep` declines findings that contradict
  them, and its fix-commit cap reads the trust assumptions to tell a real defect
  from hardening against an input that cannot occur. Neither applies to a
  security finding, and neither applies at all when the PR's author is not
  trusted; that skill's §2 says why. The session that wrote the
  change is the only one that knows which inputs are impossible; the
  description is how that knowledge reaches a reviewer, a fresh session handed
  the PR, or this session many rounds later.
- Call `subscribe_pr_activity` for the new PR so review comments and CI
  failures flow back into the session, where the tooling supports it.
- **If the subscription is refused because the repository is not configured for
  this session, attach it and retry once.** The refusal looks something like
  *"repository … is not configured for this session"*. Match on that meaning,
  because the exact wording belongs to the harness and can change. A session
  can push and open a PR in a repository that was never attached to it, because
  pushing goes through git while the subscription needs the repository in the
  session's sources. So this refusal arrives *after* the PR exists, and it is
  easy to read it as "watching isn't available here" and move on. Don't. Call
  `add_repo` for the PR's repository with **push** access, because the
  `review-sweep` hand-off below answers feedback by pushing fixes and read
  access would only move the failure to that step. Skip the clone that `add_repo`
  suggests when the current checkout already is that repository, since a second
  copy would split the work across two trees. Then call `subscribe_pr_activity`
  once more. Having opened the PR is reason enough to attach the repository, so
  don't stop to ask first. If the harness asks the user to confirm and they
  decline, that is their answer: don't retry the attach.
- **If the subscription still fails, say so when you report the PR**, together
  with the reason the harness gave. An unwatched PR that the report presents as
  watched is the worst outcome here. Feedback piles up unseen, and the
  maintainer finds out from a message offering to start watching, or not at
  all. Retry exactly once: a second refusal means the problem is not the one an
  attach fixes, and another round would not change that.
- **Then end the turn.** Do not schedule a wake-up, a self check-in, or a
  recurring poll for the PR. The subscription is the mechanism; a timer on top
  of it spends a whole session to re-learn what the next webhook would have
  delivered anyway. If a project wants a periodic backstop, that is a scheduled
  routine the project configures once — not something a session arms for itself.

After the PR is open, hand off to the `review-sweep` skill for incoming reviewer
feedback — either live in this session via the subscription, or by a scheduled
sweep. A session fixing findings directly, without running a sweep, is still
bound by that skill's §7 stop conditions, and the fix-commit cap there counts
its commits too: an in-session loop is where the longest runs happened,
precisely because nothing on that path was counting. When `## Ship` had you open
a draft, that skill is also what marks it ready for review once it reaches the
ready-to-merge bar, so the maintainer's only remaining action is the merge. If
it isn't vendored here, say so when you report the PR: nothing triages the
feedback this step just subscribed you to, and any draft stays a draft.

Where a project wants every PR reviewed by a fresh session before the
maintainer sees it, hand off to `pr-review-cycle` instead, once the PR is open.
It runs the same `review-sweep` triage between rounds, adds a fresh-session
`pr-review` of every new head, and brings the PR to the maintainer through
`pr-handoff` once a review is clean and CI is green. If it isn't vendored, the
paragraph above is the whole hand-off.
