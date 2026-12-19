---
name: issue-intake
description: >-
  Single front door for every code-change request: a reported bug, a ticket, "this is broken", "fix this", "let's build X", "add a page/endpoint", "raise an issue", "is this already known". Use before any branch, edit or ticket exists. Reads the ask, asks the owner every blocking open point once in plain words, sizes the work (S/M/L), checks the issue tracker and open PRs for duplicates, runs a short idea phase (research, candidate approaches, attack, cheap test) for tasks with a design choice, then routes to bugfix-loop, module-loop, plan-contract plus the builders, or straight to a builder. Also use mid-task when about to state a root cause, create a ticket, hit a prerequisite refactor, find a second problem, or find the work needs more than one PR. Plan words ("plan", "explain", "what do you think") get an answer, not a branch.
---

# Issue Intake

Every code-change request enters here; code is the last step. "Owner" is the person who
asked and decides scope. "Tracker" is your issue tracker (Linear, Jira, GitHub Issues, ...).

## Rules at the top

1. Question or plan words ("plan", "explain", "what do you think", "how would you...")
   = answer or plan and stop. No branch, no ticket, no code.
2. Ask first: one batched plain-words question for every plan-changing open point, before
   deep investigation. Later questions only for facts not knowable up front.
3. Anything touching queries, endpoints, permissions, migrations, deletes or renames: at least M.
4. No causal sentence ships unverified (Gate 3).
5. Security, tenant-isolation and data-loss finds are never parked and never built without
   the owner's yes for that specific find (section 5a).
6. Owner-facing text is plain words: what changed for the user, the mechanism not the
   vocabulary, no identifiers unless asked. Too tangled for a paragraph: ask whether to
   build a visual explainer; never build one unprompted.

Run the sections in order: ask, size, duplicates, idea phase, root cause, ticket, workspace, route.

## 1. Read, then ask first

Quick read only: the ask in the owner's words (message, ticket, PM text) and the obvious
code it points at; no planning yet. List every open point that would change the plan
(role or tenant that sees it, expected value, scope edges, UI vs API, whether it ever
worked, prerequisite refactor, which repo owns a rule). Ask them in **one batched
question** (your agent's ask-user tool if it has one), each option explained in a
sentence, recommended default first. Do not ask what the code can answer. Quote PM or
ticket requirements back in it to confirm; unconfirmed requirements are not plan input.
Nothing blocks: say the reading in two lines and go on.

## 2. Size

| Size | Shape | Path |
|---|---|---|
| S | Obvious 1-3 file change, no design choice, nothing from rule 3 | Straight to the builder; investigation still happens |
| M | One repo or a clear contract, a design choice or any item from rule 3 | `plan-contract`, then builders |
| L | Several repos, new feature area, shape unsettled, or more than one PR | Idea phase, `plan-contract` with the contradictions pass, builders |

State the size and why in one line. When unsure, take the bigger one.

## 3. Duplicate check (Gate 1)

Before a ticket or code, search the tracker (all states including Done/Canceled, not just
yours) and every affected repo's PRs (all states), with 2-3 keyword sets (symptom,
surface, likely code noun):

```bash
gh pr list --repo <owner>/<repo> --state all --search "<keywords>" --limit 20
```

- Open ticket or PR: link it, ask whether to take it over. No second ticket.
- Closed or merged PR: read its diff; say whether it regressed or never covered this case
  (best hit: "fixed once, then reverted"). This changes the fix.
- Nothing: note what was searched in the ticket's technical comment.
- Looks already fixed on the default branch: ask once, citing the fixing commit or PR. A
  PR that only mentions the ticket is a lead: confirm each point in code.
- Tracker quota or rate-limit error: stop writing tickets, no retry loop, note it in PR body.

## 4. Idea phase (M/L and any design choice)

Default, unasked, for new features, redesigns, M/L work and non-obvious bugfixes. S skips
it, except a quick doc check on an unfamiliar or recently changed API.

1. **Research.** Web-search conventional builds and similar solutions; official docs
   first, matched to the pinned versions in your lockfile / manifest. Search problem
   classes, not repo facts. Noisy output goes to a read-only agent.
2. **2-4 candidates.** At least one from research, at least one that drops the premise
   ("do we need this at all", "reuse X instead").
3. **Attack.** Six-thinking-hats lens (facts, feelings, risks, benefits, alternatives,
   synthesis) or fresh critic agents: risks, contradictions, substitutes.
4. **Cheap test.** Spike, run against real code or data, prototype, existing tests. Never
   commit to an untested idea when a five-minute check exists.
5. **Pick.** Best wins, combining allowed. Say why it won and what lost; record in the
   plan's Decisions. An owner's choice goes in the batched ask (or one follow-up if it only surfaced in this phase).

Shape still only an idea: optional brainstorming skill (e.g. `superpowers:brainstorming`).
The reuse audit happens once, in `plan-contract` step 1; S tasks grep for an existing helper.

## 5. Root cause needs `verify-claim` (Gate 3)

Before a cause goes into a ticket, comment, PR body or message, run `verify-claim`: strip
authorship, restate as a bare sentence, re-derive from source. Tag `[V]` with the receipt
(file:line or decisive command line) or `[I]` with what would check it.

## 5a. Security find triage (before any branch)

For every security, access or tenant-isolation find (audit, scan, sibling check, agent
report, old session note). A verifier's HOLDS proves the code fact, not that it matters.
Answer each with a receipt from the default branch this turn:

1. **Live?** Route mounted and reachable (router include, prefix, nothing shadowing it)?
   Unmounted or dead code: not a fix, say so.
2. **Offered?** Does the product offer it today (frontend screen or call, product docs,
   real rows)? Backend-only code with no use is a cleanup question. Unclear: ask the owner.
3. **Who and what?** Which role, to whom, what breaks for a real user (one plain line).
   "Any member could, in theory" with no real victim is low.
4. **Caveats carried?** Copy every verifier caveat ("part X is WRONG", "NOT CHECKED")
   into the ask and any builder brief.

Any no or unknown: a question to the owner at once, not a PR. All yes: surface at once with the
four answers in plain words; build only on the owner's yes (unless this exact find was
approved this session). Own ticket, before the branch, once triage says live and offered
or the owner says yes. Each further find from a sibling check or scan: own triage, own yes.

## 6. Ticket (Gate 4)

Work that gets a PR gets a tracker ticket first (not trivial in-session tweaks). **Body:**
plain words: what the person did, what happened, what should have happened; no file,
function or library names. **First comment:** the technical note: cause with tag and
receipt, file and line, duplicate-search result, prior PRs touching it.

## 7. Workspace (Gate 5)

Per repo: `git status` (stash unknown changes) -> default branch -> pull fresh -> create a
git worktree -> branch inside it. One repo per branch: two repos, two branches, two PRs.

## 8. Route

| Request | Goes to |
|---|---|
| Bug that is a tracker ticket | `bugfix-loop` |
| UI page/module redesign, restyle, or responsive/mobile | `module-loop` |
| M/L build | `plan-contract`, then `backend-feature-builder` / `frontend-feature-builder` |
| S change | The matching builder directly |
| Script, infra, docs only | Plain careful editing: think first, surgical diff |

Builders and loops run `../_shared/build-pipeline.md`; do not write code here when a
builder or implementer does it.

**Domain skills.** Specialist domain (3D, motion, visual design, code-health audits): read
`../_shared/skill-routing.md`, pick the matching rows, name those skills in the plan and
every builder brief. A pure audit ask ("what should we refactor", "review my UI") routes
straight to the audit skill; no branch until a fix is chosen.

**Repo and build order (frontend + backend).** Separate branches, worktrees and PRs.
Backend lands first when the frontend consumes a new field or endpoint; say the order out
loud ("backend first: new export endpoint; then frontend wires the button"). Unclear which
repo owns a rule: ask. When the backend half goes first, the frontend half starts from the backend contract as merged or PR-approved,
per the owner. Once both are built, check the contract field by field (types, endpoint,
role shape).

**PR stack and merge order (Gate 6).** More than one PR: announce the merge order before
opening anything and make it visible in GitHub. Same repo, dependent slices: a real stack
(stacking tool or manual base branches), bottom rebased onto the fresh default branch
before submitting, merged bottom-up, never the middle first. Cross-repo: independent PRs,
the order in every PR body ("merges after <link>") and on the ticket.

**Refactor prerequisite (Gate 7).** Restructuring code you were not asked to touch is a
plan decision: put it in the batched question (what, what stays fragile without it, how
big). Found mid-build: the builder stops and reports; it may be the one question that
reaches the owner before the PR. Never bundle a refactor into a fix PR quietly; never
ship a workaround you believe is wrong without saying so.

## 9. Discovery during build (Gate 8): classify in one line
- **In-scope miss**: fix it and continue.
- **Trivial, same code you are editing**: fix, own commit.
- **Unrelated**: new tracker ticket (format in section 6), listed to the owner at the end, never in the PR body.
- **Changes a decision**: stop and ask.
- **Security, tenant isolation, data loss**: section 5a, immediately.

The final plain summary names what was found late and why the plan missed it.

## 10. PR claims

After a PR opens, a fresh agent given only the PR URL audits its body against its diff
(`verify-claim`, or a post-PR claim-review hook); do not pre-review. `WRONG` -> fix the
body or the PR. `UNKNOWN` on a process claim -> run it and quote the summary line, or
delete the sentence. Unclaimed hunks -> missing body line, or the diff carries something
that belongs elsewhere; say which. Behaviour changes run `doc-sync` (the build pipeline
owns when).

## Red flags

- Editing before searching the tracker and PRs; "the cause is..." with no receipt this turn.
- PR with no ticket; second PR with no stated merge order; stacking on an unrebased bottom.
- "Cleaning up while I'm here"; "also noticed..." in a PR body.
- Writing implementation code yourself instead of routing.
- A security fix built without the 5a answers and the owner's yes; "the verifier said
  HOLDS" used as proof it matters.
- Planning or branching on plan words; asking the owner one question at a time.
