---
name: once-and-only-once
description: "Run a whole-repository campaign so every decision is written once and every behavior is tested once, kept that way, with the slow paths measured and made faster without changing behavior, and the bugs found on the way fixed and counted. Use for requests to remove duplicated code or logic, make sure nothing is tested twice, or make a repository smaller and faster without losing features (\"cut 20% of the code\", \"make it 100x faster\"). Reviews contract by contract (API, RPC, CLI command) from the API down, with lanes of agents, and every finding carries formal evidence: a test that fails before and passes after, or a mutant the old tests miss."
---

# Once and only once

The goal: no duplicated logic, no behavior tested in more than one place, kept that way, and the
slow paths people wait on faster, with no change in what the code does. A copy is also one feature
handled in different ways in different places (three saves that each check a policy their own way,
one not at all). Making them one counts as a copy removed even when no line goes.

- Progress is **bugs fixed, copies merged, overlapping tests merged**. Report those.
- Size is aspirational and decides nothing. No change is made or judged to reach a line count. Do
  not report line counts unless asked. The first real slice of this campaign found five bugs and
  ended 250 lines longer: the review pays for what it finds.
- A feature goes only by the owner's call, never to shrink the tree.
- Not candidates: code that holds a security or isolation boundary, egress control, sealing or
  encryption, or the durability of stored data. Their tests stay.

## Sibling skills

Install them from the same marketplace. This skill decides what to look at and what counts; they
do the work.

| Work | Skill (path in spin-stack/skills) |
|---|---|
| Question 7 below, and replacing hand-rolled code with the stdlib | `kiss-yagni-review` (`plugins/kiss-yagni-review/skills/kiss-yagni-review/SKILL.md`) |
| A merge or delete that touches production code only, tests unchanged as the oracle. Use its oracle discipline, not its line objective | `code-to-zero` (`plugins/code-to-zero/skills/code-to-zero/SKILL.md`) |
| Question 8: the per-test ledger (R/F/C/D), keepers, preservation review | `test-audit`, campaign mode (`plugins/test-audit/skills/test-audit/CAMPAIGN.md`) |
| A slow test suite or package | `test-performance` (`plugins/test-performance/skills/test-performance/SKILL.md`) |
| A slow CI gate, tests run twice across lanes | `gha-optimize` (`plugins/gha-optimize/skills/gha-optimize/SKILL.md`) |

## Before the first slice

1. Open one campaign issue: the goal above, a checklist of slices, and the measures. Every PR says
   `Part of #N`. Make the campaign tracker ([references/tracker.md](references/tracker.md)) and
   link it from the issue.
2. Stop growth before removing anything. A CI check compares the branch with main per area,
   production and tests apart, and fails when an area grows unless a commit carries a
   `Grows: <area> <code|tests> <lines> <why>` trailer. Without it, what is removed comes back
   within weeks. No file of ceilings: every PR would conflict on it.
3. Make mutation testing run over a diff, as a gate if the repository allows it.
4. Map each contract to the code it reaches (call graph from each handler) and list the code no
   contract reaches: workers, sweeps, start-up. That second list gets its own slices, read from the
   worker down.
5. Name a metric and measure a baseline per slow path (p50 and p90 from real runs, not one run). No
   overall multiplier.

Do not run a model over one function at a time. Calibrated against a known simplification pass, it
proposed 2 of 60 real removals: the excess lives between functions, and removing it means editing
the callers. Text clone detectors also miss most of it, since two functions that do the same thing
are rarely written alike.

## Slices

A slice is a group of contracts that move the same state ("bring a workspace up and put it
down", not "the workspace service"). It ends where another slice's state begins. One reader reads
the slice whole: the contract, every path under it, and every test over it, from the API down.
Documents are not evidence of what the code should do. The contract, its callers and what runs
are.

Cut the whole repository into slices from the contract map, and make every slice's sheet in the
tracker, before anyone reads the first one. The slices are not found one at a time.

## Order of work

The campaign runs in three phases. A phase starts when the one before it ends.

1. **Review every slice.** Read each slice with the eight questions and write all its rows: the
   verdict, the evidence on main, the urgency. No code changes in this phase. Readers work in
   parallel, one slice each, and write probes and failing tests, not fixes. A bug gets its issue
   when it is found.
2. **Ask every question at once.** Collect every `Awaiting decision` row from all the sheets: a
   delete a person could notice, two copies that disagree with nothing to say which one is right,
   an urgency the owner may rank otherwise. Send them to the owner in one message, grouped by
   slice, each with its row ID and its evidence. Write each answer and its date in the row's
   Finding. The first fix waits until every question has its answer.
3. **Fix by urgency.** One queue over all the slices: every `Critical` row first, then `High`,
   `Medium`, `Low`. Within one urgency, `fix` comes before `merge` and `merge` before `delete`,
   then the lower slice number goes first. Each lane takes the first row whose files no other lane
   holds. A merge or a delete also waits for the growth check and the mutation gate from "Before
   the first slice".

One exception: a `Critical` row with a test that fails on main is fixed as soon as it is found,
in any phase. Every other row waits for its phase and its turn.

A finding made while fixing gets its row and its urgency, and joins the queue at its place. A new
question goes on its row as `Awaiting decision` and the lanes go on with other rows. Ask the open
questions together in one message, not one at a time as they come.

## Urgency

Each row gets an urgency when it is written, from its evidence, not from how hard the change is.

| Urgency | When |
|---|---|
| Critical | A user can hit it today, and it loses or corrupts data, crosses a security or isolation boundary, or answers wrong on a common path |
| High | A bug that needs a rarer condition, or a row other rows wait on |
| Medium | Copies that differ where no test has shown a bug yet, or a slow path people wait on |
| Low | Copies that agree, tests merged, a delete |

A `leave` row and a setup step have no urgency. The owner may change an urgency in phase 2; the
row's Finding says so, with the date.

## The eight questions

For each contract, in order. An answer without evidence (file and line, a caller, a run) is not an
answer.

1. **Who calls it, and what do they count on?** A field, option or procedure nobody sends or reads
   is a delete candidate.
2. **Does every path keep the same promise?** List what it answers and when, path by path.
3. **Is a decision written more than once?** List the copies and compare them. A difference
   between copies is a suspected bug and gets a test before anything is merged.
4. **Who finishes the work once the caller has gone, or the process has?**
5. **What is held while something slow happens?** A transaction, a lock, a loop others wait in.
6. **When it is undone, how does it know the thing is its own?** Two callers that read the same
   row are the test.
7. **What would a reader remove?** Run `kiss-yagni-review` over the slice.
8. **What does each test decide that no other does?** Same setup and same act is one test. A
   decision over values is a table. Run the `test-audit` campaign ledger over the slice's tests.

## Verdicts and evidence

One row per finding on the slice's sheet in the tracker; the slice's issue links to it:

| Verdict | Needs | Ships as |
|---|---|---|
| fix | a test that fails on main and passes after, each run twice | its own PR; it may grow, and `Grows:` says why |
| merge | the copies listed, each difference decided; mutation over what it touched | a PR with one copy left |
| delete | no caller in any client, job or end-to-end test, and the owner's yes if a person could see it go | a PR that only deletes |
| leave | one sentence saying why | nothing; it is not asked again |

- Write the failing test against the contract as it exists on main. A test that calls an API the
  fix adds cannot run before the fix, so it shows nothing. Record each as shown, not runnable
  before, or passes before (not shown).
- A dropped or merged test needs a probe: break the code it covered and show a kept test fails.
- Mutation runs end with 0 survived and 0 inconclusive. An inconclusive mutant is a hang, and it
  usually means a test leaks a resource (an open transaction that blocks the pool's close, an
  unbounded wait). Fix the leak; do not exempt the mutant.
- Prefer checks built on types or the call graph to structural tests that match text. Probes fool
  text matching.

A slice is reviewed when every contract in it has its row, the ones left included. It is done
when every row is closed and its bugs are fixed or filed.

## Faster

A slow path is its own slice, with the metric and baseline from before the first slice.

- Find what limits it before changing anything: a profile or a trace of a real run, not a guess.
  A number nobody can explain is not a result.
- Change only that limit, then measure again with the same method and the same runs. Report the
  new p50 and p90 against the baseline.
- A speedup that changes what the code answers is a bug, not a speedup. The path's tests and its
  mutation run stay green.
- Hold the gain: a benchmark or a budget in CI, so the path does not slow down again.

## Lanes

- Parallel agents on disjoint areas, each in its own worktree from main, pulling from one queue
  file ordered by urgency (see "Order of work"). Each lane ends in small ready PRs, one theme each.
- Authorization, isolation or security boundaries, and storage durability get an independent
  adversarial reviewer: a fresh agent given the code and the diff, not the lane's conclusions,
  that runs probes. Review again when the fixes after review are substantial.
- Reviewers keep finding the same three things. Look for them first: assertions made vacuous by a
  fixture change, text-matching structural tests a probe fools, and bugs next to the diff that
  were there before. File the last as issues.

## Bugs found on the way

- Open an issue with its evidence first. Fix it in its turn in the queue, and count it.
- A flake gets a root cause. Rerun once; if it fails again or recurs, file it.
- Read the full job log and artifacts before diagnosing. Summaries hide the real failure: a test
  binary that panicked reported as "no test failed", a lint error buried in warnings.

## Landing

- A watcher re-surfaces every PR that stays red, not only the ones that changed.
- A stale base where force-push is not allowed becomes a new branch from main with the commits
  cherry-picked, and a replacement PR that closes the old one.
- Take main the way the repository requires. Where merge commits are refused, this overrides the
  `test-audit` campaign's advice to merge main.
- Merge only when the gate and the required reviews are green, and only if the operator lets
  agents merge.

## Long runs

Worktrees and build caches fill the disk. Remove the worktree and branch of each merged PR, and
prune build-cache entries older than a day.

## Report

The report is the tracker ([references/tracker.md](references/tracker.md)), so each item can be
followed to its close. Keep it current as rows move, and end each step with its link and what
changed. The review phase ends with the open rows counted by urgency and the list of questions.

Overall: bugs fixed, copies merged, overlapping tests merged, and each slow path's metric against
its baseline. Lines only when asked.
