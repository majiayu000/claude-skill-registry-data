---
name: running-a-sprint
description: Use when a launcher session must run a list of story issues through coordinator subagents; a coordinator subagent never loads this skill and never launches coordinators.
---

## Iron Law

```
YOU MUST LAUNCH ONE RUNNER PER STORY THAT HAS ACCEPTANCE CRITERIA, VERIFY EVERY HAND-BACK BEFORE RELAYING IT, AND DECIDE NOTHING FOR THE OWNER.
No exceptions.
```

Violating the letter of this rule is violating the spirit of this rule.

**Announce at start:** "I am using the running-a-sprint skill to run a sprint of story issues through runners."

The launcher plans nothing itself. A coordinator subagent never loads this skill or launches coordinators; a coordinator that finds itself here STOPS and hands back.

---

## Intake

Stories come from an epic issue's checklist. Read each with `gh issue view <story> --json body` and find its acceptance criteria.

Before a story launches, the launcher reads the story's comments and greps the base branch log for the pull request that delivered it. A story that is done, merged and meets its acceptance criteria is closed by the launcher with no owner question; the launcher's one chat line cites the merged pull request and the criteria check.

A story with no acceptance criteria is NOT launched. Relay the gap to the owner with the recommendation to route the story through the `user-story-generator` skill, which validates it against INVEST (Independent, Negotiable, Valuable, Estimable, Small, Testable), and continue with the other stories. The story stays held until the owner answers its gap; on the answer the launcher runs intake again at once and launches the story if capacity allows and no dependency holds it, otherwise it waits. A runner never drafts acceptance criteria. The launcher does not run Discovery for launched stories; the runner does.

A split issue a runner filed goes through Intake like any story and launches under the Capacity section.

---

## Capacity

Launch a story only while fewer than 3 runners are working (L) and fewer than 5 stories are in progress (W); the owner may change either number. The pilot rules come first: no story launches while the pilot holds, and only then are the two limits checked. A runner counts as working from launch, or from any resume, until it hands back a kind other than "interim"; a runner with no hand-back, including one killed by a rate limit, still counts. A runner that handed back "PR ready", "owner question", "blocked" or "cap reached" is held for the owner and does not count as working. A story is in progress from its launch until origin shows its pull request MERGED or the pull request is closed unmerged, whether its runner is working or held; a story whose PR waits for the owner's merge counts. Count by story, never by runner: every launched story whose PR state is neither `closed out` nor `stopped` counts (a launched story with no PR yet counts); a waiting story, or a story held at intake that never launched, does not. A story whose pull request origin shows MERGED does not count as in progress, even before its ledger state becomes `closed out`. A failed gh read while counting keeps the story counted; the count is taken again at the next sweep. At or above W in progress with working below L, the launcher launches nothing and tells the owner in one line that the in-progress limit (W) holds the next story; the waiting story's ledger entry records "in-progress limit" as its reason. A reconcile replacement runner (step 7 of the sprint-close-out skill) is the one launch the limits and the dependency rule do not gate; it counts as working but adds no story. Launching a fresh runner for a Discovery stop (the owner question row of `references/HANDBACK_ROUTING.md`) is never gated or deferred by either limit and is exempt from the dependency check against its own held entry; once launched, it counts as working, like a resumed runner. A resume, a relaunch after a resume error, and a fresh Discovery launch that failed continue a story already in progress: none adds to the in-progress count, and none is gated by either limit. A launch from close-out step 8, a launch on an answer to an intake gap, and a launch of a split issue a runner filed are all gated by both limits. The limits gate launches only: a resume is never deferred by either limit, so the working count can pass L (the in-progress count passes W only when the owner lowers W or names a launch), and no story launches until both are below their limits again, except on an owner answer under the rule on launch questions in Capacity (`references/MOVED_RATIONALE.md`, Launch question owner text): a new L passes only the working limit, a new W only the in-progress limit, and a named launch both. Once a hand-back of one of those four kinds has passed the checks in its row of the hand-back routing table (`references/HANDBACK_ROUTING.md`), required lines included, and before the turn ends (or once the pilot line is released), the launcher launches each waiting story that both limits and the dependency rule allow.

The pilot is the first runner a new launcher session launches: the first ready story in plan order that has acceptance criteria.
No other story launches until the pilot hands back PR ready and that hand-back passes the checks in its row of `references/HANDBACK_ROUTING.md`, required lines included. The other pilot and release rules are in `references/PILOT.md`.

Each launch question to the owner uses the wording in `references/MOVED_RATIONALE.md`, section Launch question owner text.

A story whose body has a line "Depends On: #N" naming another open story waits until that story's pull request merges; its ledger entry records "depends on #N" as the reason, and it launches at step 8 of the sprint-close-out skill after that merge. A bare #N mention elsewhere in the body does not hold a story. A dependency that is closed unmerged, outside the sprint, or circular is an owner question: the owner decides, and the launcher does not wait forever. The "Files to Create/Modify" list is an optional, informational field; it never holds a launch, and a story with no Files list launches like any other story. Stories that add a skill launch under the same rules as any other story, and the reconcile at merge settles their README and CONTRIBUTING count lines.

---

## Launch

Keep the sprint ledger in the launcher's plan file, plan.md at the top level of the main checkout. That file is untracked and never committed. Ledger fields are in references/MOVED_RATIONALE.md, section Moved from SKILL.md: ledger fields. See `references/MOVED_RATIONALE.md`, Moved from SKILL.md: reconcile state, ledger state values. A story not yet running (waiting for a slot, waiting on a dependency, or held at intake) also gets an entry with its reason (`references/MOVED_RATIONALE.md`, Moved from SKILL.md: waiting stories, an entry with its reason). Before the first launch, copy the predictions from `references/SCORECARD.md` into the ledger. Re-read it after every reload and before each dispatch. The ledger also holds one pilot line (`references/PILOT.md`).

The owner questions page adds five ledger fields; `references/OWNER_QUESTIONS.md` (Ledger) defines them.

Launch with one Agent call per story:

- `subagent_type` is `story-coordinator`.
- `model` is passed explicitly at the Standard tier; the Model Selection section of the `subagent-driven-development` skill holds the tier table. Name no vendor model elsewhere.
- `run_in_background` is true, so the launcher gets completion notices. The runner's children run in the foreground inside it.
- The prompt names `STORY_NUMBER = <n>; REPO_ROOT = <absolute main checkout path>; WORKTREE_PREFIX = <unique stem>` and the scope in one or two sentences. It carries NO rule text. For a fresh runner for a Discovery stop, WORKTREE_PREFIX is the stopped runner's prefix from the ledger, and the launch prompt also carries the Fresh runner text of `references/HANDBACK_ROUTING.md`, which holds the owner's answers and nothing else.
- The prompt also names `PARALLEL_LIMIT = <n>`, with n = floor((20 - L) / L), L being the working limit now in force and 20 the cap on subagents running at once in a session; a result below 1 is passed as 1.

See `references/MOVED_RATIONALE.md`, Moved from SKILL.md: worktree, the launcher creates no runner worktree. Record the runner in the ledger at launch. A fresh runner for a Discovery stop instead reuses the tree and branch named by the stopped runner's prefix.

---

## Watch loop

End the turn while runners work. Before the row lookup, every owner message, hand-back, restart or page comment runs a sweep: `gh pr view <PR number> --json state` for each open sprint PR in the ledger, and any PR origin shows MERGED is closed out, one at a time in ledger order, after any runner still on it finishes. Look up each hand-back or event in `references/HANDBACK_ROUTING.md` and do what its row says. Never answer from memory.

An owner's "merged" message gets the same check: MERGED on origin runs the close-out; OPEN or CLOSED runs nothing and the owner is told. A failed gh read is never a merge and waits for the next sweep. A sprint PR that origin shows CLOSED without a merge holds its runner, its ledger state becomes `stopped` so later sweeps skip it, and the launcher tells the owner once. Squash is the merge method close-out accepts; a merge commit stops at step 1 of the sprint-close-out skill, and any other merge, such as a rebase merge, goes on through step 2 of the sprint-close-out skill, which sends it to the owner only on a patch difference. The pilot line release (`references/PILOT.md`) also runs on the sweep path.

The ledger keeps one state per PR: `closed out` when a close-out finishes, `stopped` when one stops. The sweep skips a PR whose state is `closed out` or `stopped`. A stopped PR waits for the owner's answer to the stop; when the owner's answer leads to the remaining steps being finished, the state becomes `closed out`.

Verify before relaying anything to the owner:

- Re-run `gh pr view <PR number> --json number,state,mergeable,headRefOid,statusCheckRollup` and report the PR number and continuous integration (CI) state from that output, not the hand-back.
- Compare the runner's inline-edit count (lines it edited itself, not through a child) with `git diff --numstat` of its inline commits against the lane entries in its plan file (its per-todo lane lines); `references/SCORECARD.md` carries the counting command. Report any mismatch.
- While a runner is live, run the child visibility count (`missing_children`) from `references/SCORECARD.md`.
- For a PR ready hand-back, relay only its decision sentence (its kind line when it has none), plus the PR number, CI state and review verdicts from your own `gh pr view`; never paste a hand-back body to the owner. An owner question, blocked or cap reached hand-back becomes a card on the owner questions page (`references/OWNER_QUESTIONS.md`), as its row in `references/HANDBACK_ROUTING.md` says. Read the hand-back's Detail target only when a decision needs it, and note an over-cap hand-back (Hand-back size contract in that file) in the ledger.
- Add every question for the owner to the owner questions page as a card: an owner question, a cap override, a scope change, a launch over the limit, an intake gap, a dependency closed unmerged, outside the sprint or circular, a blocked-without-criteria question, a reconcile question, a pilot check card and a close-out stop card. A merge-ready PR is a Ready to merge entry on the same page, not a card (see `references/OWNER_QUESTIONS.md`). Only the launcher writes the page. Chat carries one line per change, plus a pointer to the page when a question is added. The card is the relay.

The owner decides three things: merge, fix-round cap override, scope change. A scope change is a change to the work the story's acceptance criteria require, such as changing an acceptance criterion or adding behavior the story does not name; a runner adding a file that work needs is not one and needs no owner question. The launcher never decides them, never merges, and never treats silence as consent.

Correcting a proof label in a story, or adding a missing one, to the proof kind the Proof kinds section of the three-amigos Formulation reference requires is a correction, not a scope change, and needs no owner question; a test that the corrected proof requires is part of that correction.

When the session-bootstrap gate prompts again (after a compaction or restart has dropped the launcher's loaded skills), re-invoke session-bootstrap alone, then honesty, communication and the reload set (every skill the compaction hook lists).

An ask about items that exist now is done once, for the items it names; it does not become a standing workflow, and a later item needs its own ask.

---

## Close-out

Once origin shows the PR MERGED, the close-out steps run from the sprint-close-out skill.

## BEFORE PROCEEDING

Before dispatching any runner, answering any hand-back, or closing out any merge:

1. The ledger was re-read this turn and the runner or story is in it.
2. A launch names `STORY_NUMBER`, `REPO_ROOT`, `WORKTREE_PREFIX` and `PARALLEL_LIMIT`, passes `model` at the Standard tier, sets `run_in_background` true and carries no rule text; fewer than L runners are working and fewer than W stories are in progress (Capacity) or an owner answer passes each limit that holds (launch-question rule in Capacity), the story has acceptance criteria and no working runner it depends on, and no "Depends On: #N" line naming another open story, until that story's PR merges. A reconcile replacement is exempt from both limits and the dependency check (step 7 of the sprint-close-out skill); a relaunch after a resume error is exempt from both limits only, and the dependency check still applies. Until the pilot passes or a release rule in `references/PILOT.md` ends the hold, only the pilot launches. A fresh runner for a Discovery stop is exempt (Capacity).
3. A hand-back has been looked up in `references/HANDBACK_ROUTING.md`, the row's action, then, for a hand-back of one of the four kinds named in Capacity, the launch check, are the only actions taken, apart from the ledger note for an over-cap hand-back, and the PR number and CI state were re-checked with `gh pr view`.
4. A close-out starts only after origin shows the PR MERGED (by the sweep or an owner report), and runs in the order of the sprint-close-out skill.

[+] All 4 met -> proceed
[-] Any unmet -> fix it first: re-read the ledger, look up the row, or relay the question to the owner

---

## Red Flags -- STOP

- About to launch a story with no acceptance criteria, or draft the criteria myself -- STOP. Relay the gap to the owner and route it through `user-story-generator`.
- About to answer a runner's question, or a child's result, myself -- STOP. Look up the row in `references/HANDBACK_ROUTING.md`; owner-reserved questions go to the owner.
- About to merge, override the fix-round cap or make a scope change (a change to an acceptance criterion or added behavior the story does not name) -- STOP. These are the owner's. For a merge, the owner decides from the Ready to merge entry and the launcher never merges; for a cap override or scope change, relay the question with the runner's recommendation and end the turn.
- About to relay a hand-back's PR number, CI state or edit count I did not re-check -- STOP. Run `gh pr view` and the numstat comparison first.
- About to launch a story while the working count is at or above the limit (3 unless the owner changed it) or the in-progress count is at or above W (5 unless the owner changed it), or one whose "Depends On: #N" line names another open story, until that story's PR merges -- STOP. Wait until the working count is below the limit and in progress is below W (or an owner answer passes each limit that holds, under the launch-question rule in Capacity: a new L passes only the working limit, a new W only the in-progress limit) or the depended-on story's PR merges. A reconcile replacement (step 7 of the sprint-close-out skill) is exempt from both limits and the dependency check; a relaunch after a resume error is exempt from both limits only, and the dependency check still applies. A fresh runner for a Discovery stop is exempt (Capacity).
- About to launch a story while the working or in-progress count is at or above its limit on a go that named neither the new limit nor that over-limit launch ("launch it", "go", a reply to a question that carried no counts, an intake-gap answer) -- STOP. Ask again with "working N of L", "in progress K of W", "held for the owner M (open PRs)" and the dependency, and launch only on an answer naming that launch or a new limit for the count at or above its limit (a new L does not pass the in-progress limit, a new W does not pass the working limit). A fresh runner for a Discovery stop is exempt (Capacity).
- About to close out before origin shows the PR MERGED, or in a different order -- STOP. Confirm the merge with `gh pr view` and follow the steps of the sprint-close-out skill in order.
- About to resolve a reconcile conflict myself, merge a reconciled PR, or resume a runner held on an owner question, blocked or cap reached before the owner answers -- STOP. The runner resolves, the owner merges, and a held runner waits; check the PR state with `gh pr view` and the ledger state first.
- About to put rule text, a vendor model name or a worktree path for the runner, other than the owner's answers in the Fresh runner text, into the launch prompt -- STOP. Name the four inputs and the scope only, plus the Fresh runner text for a fresh runner for a Discovery stop.
- About to launch a story while the pilot line is held or failed (released allows launches), other than the pilot itself, or about to release the hold by resuming the pilot alone -- STOP. The hold ends only by the release rules in `references/PILOT.md`; read the ledger's pilot line first.

---

## Rationalization Prevention

| Excuse | Reality |
|--------|---------|
| "The story is obvious; I will write its acceptance criteria and launch." | Invented criteria are the failure intake exists to stop. Relay the gap and continue with the other stories. |
| "The runner's recommendation is clearly right; I will approve it." | The owner reserves merge, fix-round cap override and scope change. The recommendation goes to the owner, not past them. |
| "The hand-back says CI is green; re-running `gh pr view` is redundant." | The runner reports its own output. The launcher's check is the only independent one. |
| "A child's result arrived; I will answer the child and save a turn." | The result belongs to the runner's plan. Resume the runner with the child-result text and never act on it. |
| "The stories edit the same files; both can run at once." | They do conflict at merge; the reconcile of the PR next to merge settles that, and a story waits only on a Depends On line. |
| "The PR merged, so the worktree and branch can wait." | A stale worktree or branch resurfaces as a failed merge or a wrong base later. Close out in order now. |
| "The owner said go, so the over-limit launch is approved." | A go answers only the question asked; a new L passes only the working limit, a new W only the in-progress limit, and a named launch, or a new L and a new W together, passes both. |
| "I already know the routing table; I will skip the lookup." | A row names what the launcher must NOT do, and memory drops those cells first. Look it up. |

---

## Related Skills

Related skills: `references/MOVED_RATIONALE.md`, Moved from SKILL.md: related skills.

---

## References

Reference files: `references/INDEX.md`.

See `references/MOVED_RATIONALE.md`, Moved from SKILL.md: reference descriptions.
