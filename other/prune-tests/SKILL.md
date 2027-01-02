---
name: prune-tests
description: Remove unnecessary tests, extract logic buried in UI tests and simplify slow, flaky or redundant suites, including expensive fixtures and fixed waits.
argument-hint: "[path]"
---

## Context

Test files: !`out=$(git ls-files 2>/dev/null | grep -c -E '(\.(test|spec)\.[cm]?[jt]sx?|_test\.(go|py)|(^|/)test_[^/]*\.py|Tests?\.swift|Tests?\.kt)$'); echo "${out:-0}"`
Largest test folders: !`out=$(git ls-files 2>/dev/null | grep -E '(\.(test|spec)\.[cm]?[jt]sx?|_test\.(go|py)|(^|/)test_[^/]*\.py|Tests?\.swift|Tests?\.kt)$' | sed -E 's|/[^/]*$||' | sort | uniq -c | sort -rn | head -6); echo "${out:-(none)}"`
Test commands: !`out=$( { test -f package.json && jq -r '.scripts // {} | to_entries[] | select(.key | test("test|e2e|spec|check|verify")) | .key + ": " + .value' package.json 2>/dev/null; grep -E '^(test|e2e|check|verify|full)[A-Za-z_-]*:' Makefile 2>/dev/null; } | head -10); echo "${out:-(none)}"`
Fixed waits in tests: !`out=$(git grep -c -E 'waitForTimeout|time\.sleep|Thread\.sleep|Task\.sleep|[^a-zA-Z_]sleep\(|setTimeout\([^,]*, *[0-9]{3,}\)' -- '*test*' '*spec*' '*Tests*' 2>/dev/null | sort -t: -k2 -rn | head -6); echo "${out:-(none)}"`

## Instructions

**The one rule: every test left guards a behavior something relies on, at the lowest layer that can catch its regression, deterministically, and fails only when that behavior regresses.** A great pass shows which regressions the remaining tests catch; a smaller count alone proves nothing. Open [examples/pass.md](examples/pass.md) before reporting, and check the draft against [examples/rejected.md](examples/rejected.md).

### Process

1. **Set the scope and size it.** `$ARGUMENTS` is a path, defaulting to every test in the repository; a suite named in the ask limits it. Tell the user the size and a time estimate before starting, run `date` at the start of each step, and say when a step runs past twice its share.
   - For a review or plan, stop before editing, planting faults, or running mutating commands. Give one compact row per behavior (original test, disposition, surviving check, fault, expected failure), point out false passes in the original tests, and give the order of work once.
   - Check the filename count against runner discovery, which also finds inline tests, generated cases, and custom harnesses.
   - When the delay comes from unrelated tests being selected, report the selection as a separate cause.

2. **Measure a baseline before judging.** Run each suite in scope once with its runner's per-test durations (for Go, `go test -count=1 -json`, because cached results fake the time). Record the wall time, the test count, the twenty slowest tests, and any failure, classified as pre-existing or flaky. When a suite is too slow to run whole, take its durations from the repository's own timing files or its CI test-report artifacts, because CI run timestamps include queueing.

3. **Judge every test on value and cost.** In a scratchpad ledger, write one row per test (or per describe block in a generated or table test): the behavior it guards, its value verdict, its cost verdict, and the disposition.
   - **Value.** Prune a test that depends on one of these:
     - The past: it asserts that removed code stays gone. Bringing code back is a decision, not a regression. When the absence is a contract (a secret, a license, a public export), assert it at the public surface instead.
     - Nothing: no code change can fail it, because it tests the platform, its own mock, or what the type system guarantees.
     - The implementation: it asserts private state, an internal call order no caller can observe, which helper ran, or an expected value computed by the same logic as the code.
     - Another test: it copies a behavior that test already guards. Name that test. Identical assertions can still guard distinct contracts, so compare the entry point and failure mode first.
   - **Contracts that read like implementation.** Keep an assertion whose failure a caller would see: a value equal to its own JSON round trip (it must survive serialization), a reference kept identical (consumers skip work on identity), the call count of a path the test name says must not run, a committed golden snapshot, or a secret's absence.
   - **Cost.** A valuable test can still be written at the wrong price:

     | Cost | Sign | Fix |
     | --- | --- | --- |
     | Wrong layer | An end-to-end or UI test proves logic a unit test can prove. It earns its launch only by crossing a boundary a lower test cannot: a real process, a terminal, native UI or an OS dialog, file watching, the network, or persistence across a restart. | Move the logic down. Keep one higher test for the wiring it crossed (a bridge, IPC, a route) unless another test already crosses it. |
     | Fixed wait | A sleep, a timeout that is waited out on the passing path, or a fake that never signals completion (a fake process whose `kill()` never emits `exit`). | Wait on the condition, or use a fake clock where the code under test owns the timer. Elapsed time that is itself the behavior (a debounce, an expiry, a grace period) keeps one test that drives it. Report a wait that stands for internal state nothing publishes as needing a seam, and never replace it with a shorter guess. |
     | Leftover state | The test passes only after another test, on a warm simulator, or in a shared folder. | Make it set up its own state. |
     | Repeated expensive fixture | An app launch, a real repository, or a database is rebuilt per test. | Copy an immutable template per test, and keep one test that builds the fixture from scratch. |
     | Multiplied cases | Generated cases repeat one rule. | Collapse them to one case per rule. |
     | Unchecked output | A screenshot is never compared, or a value is only printed. | Assert it, delete it, or report it when what it should assert is the owner's call. |

   - **UI assertions.** Replace incidental copy, CSS selectors, and component structure with the actual command, destination, or state. Keep specified copy, accessibility, focus, layout, and visual contracts at the cheapest layer that observes them.
   - **Disposition**, one of: `keep`, `delete <the test that still guards it, or why nothing must>`, `rewrite <the behavior it asserts instead>`, `move down <the layer and file>`, `fix cost <the wait, state, or fixture change>`, or `report <the behavior that needs the owner's decision>`.
   - **Past about fifty files**, split the ledger by folder across fresh subagents, each returning its rows and the count of files it read in full. Dispatch again any slice that skimmed, or report its area as partial, because a grep triage finds waits but cannot judge value. Merge the rows by behavior to find copies across folders, and check each row against the code, because reviewers misread contracts as implementation.

4. **Apply the ledger one behavior at a time,** and prove each replacement with step 6 before deleting the original. Remove helpers and production hooks that only retired tests used. Add only replacement coverage in this pass.

5. **Extract decisions buried in UI tests.** When a test simulates hooks, render cycles, or a full app to reach a decision, extract the smallest decision, including whether to accept or ignore a result, into production code that both the UI and the test use. Do not copy the algorithm into a test, which proves nothing about the product, or create a public API solely for tests.
   - For asynchronous state, replay competing events in both orders, including late success or failure after a switch, retry, or reset. Check the intermediate state too, because a later success can hide an earlier stale write.
   - Map every event that connects the UI to the decision to a surviving automated check. Exercise the real hook or component when lifecycle changes supply the inputs: for example, switch accounts through the hook, check that the old rows clear and the new request starts, then remove the account dependency and watch the check fail.

6. **Prove each survivor with a planted fault before deleting the original.** For every move, rewrite, cost fix, or duplicate removal, plant one production fault per distinct behavior in isolation, confirm the intended survivor fails for the right reason, restore the change, and confirm it passes.
   - A unit test cannot prove that its caller invokes it. For each boundary crossed, break the real event connection separately and watch the integration check fail.
   - A failing import, an unrelated timeout, or a test of a detached helper proves nothing. When proof is missing, withhold the deletion and report the gap.

7. **Rerun and compare.** Run step 2's suites with the same reporters, and the repository's own full ladder under `set -o pipefail`. Time before and after in two checkouts of the same base, run alternately, because wall time on a shared machine moves with its load.
   - Run every changed test several times through the runner's own repeat option (Playwright `--repeat-each`, Go `-count` with `-shuffle=on`, XCTest `-test-iterations`), alone, shuffled where the runner supports it, and with clean state.
   - When a negative assertion lost its fixed wait, it must still wait at least as long as the path that could misbehave; read that path's timing in the production code.
   - When a test depends on permissions, keychain entries, or other state outside the app folder, run it from both clean and previously used conditions on an isolated test identity or a clean simulator, or report the isolation as unverified. Restore every such state you changed.

8. **Stop the cause at write time,** because tests written the same way grow back after every pass.
   - For each cost pattern found three or more times that a match can catch (a sleep call, `waitForTimeout`, an end-to-end file for a module with no boundary), propose a check and a one-line admission rule for the AGENTS.md that covers it.
   - Lower the repository's own ratchets (wait counts, test budgets) to the new counts in the same pass.
   - Report any rule that orders a suite to run on every change, with its measured cost from step 2, for the owner to decide.

9. **Stop at an uncommitted tree and report**: the before and after table (tests, wall time per suite, slowest tests), the counts per disposition, each moved or deleted test with what still guards it, the behaviors found unguarded, the proposals from step 8, and anything not run.

### Rules

- Never weaken, skip, or delete a failing test to make verification pass; a failing test is a finding.
- Never add a retry, raise a timeout, or quarantine a test as a fix, because each hides the cost or the race instead of removing it.
