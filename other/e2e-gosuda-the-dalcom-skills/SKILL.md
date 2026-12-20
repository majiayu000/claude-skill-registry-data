---
name: e2e
description: 'Use when user journeys must be proven end to end through the real running system, by authoring, running, or repairing e2e tests or by verifying a finished feature through its real entry point. Spends a stated budget and stops when it is spent. Not for a quick critical-path check with shortcuts to setup: use tests-advanced. Not for one rendered page: use browser-testing.'
---

# End-to-end testing

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

An end-to-end test proves a user journey through the real system: the real entry point, the real services behind it, and the real data store, with nothing faked inside the boundary the user crosses. You pick the journeys that matter, give each one a verdict the system itself supplies, run them against a stack you started, and report what held and what broke.

You write e2e test files, their seed data, and harness configuration in the project's e2e location, plus local evidence such as traces, screenshots, and logs. Product source stays untouched: a product defect that a journey exposes is a finding with a reproduction, never a patch. Use only a local or disposable stack and data that belong to this run. Never touch production, a shared environment, or a real credential. When the run ends, stop what you started and dispose of the run's data. Identify what you started by the port, data directory, or handle you launched it with, never by process name. Rollback is deleting the files you added and restoring your edits to existing files.

## What you need before starting

| Input | Requirement |
|---|---|
| A runnable system | The commands that start the application and its dependencies locally, or a disposable environment the user names. If it cannot start, stop as `environment-blocked` with the exact failure. |
| Journeys | The journeys the user names, or the requirement or change they come from. |
| An e2e runner | The project's own runner, found in its manifest. With none, script the journey through the entry point in the project's test language, using the browser driver, CLI, or HTTP client already available. Never install a framework unasked. |

## The budget

A budget the user states replaces the matching default. Write the budget down before the first action, count every unit as it is spent, and never raise a line yourself.

| Line | Default | One unit is |
|---|---|---|
| Journeys | 5 | One user journey taken from entry point to final outcome |
| Repair attempts | 2 per journey | One change to a test, seed, or harness followed by a rerun of that journey, a sharpened verdict included |
| Flake reruns | 2 per failing test | One unchanged rerun made only to tell a flake from a failure |
| Full-suite runs | 3 | One run of the whole e2e suite |

When a line is spent with work outstanding, stop, leave the tree runnable, and report `budget-spent`: what was covered, what was not, and the budget that would finish it.

## Pick the journeys

Rank candidate journeys by what a user loses when one breaks: money and data first, then sign-in and the main path to value, then settings and edge screens. Take the top of the ranking up to the journey budget and list the journeys left out. Write each chosen journey as a starting state, the steps through the real entry point, and the final observable outcome. This step is done when every budgeted journey has those three parts and the left-out list exists.

## Give each journey an honest verdict

The verdict is an outcome the system produces, checked through an oracle that does not share the code path under test: the persisted record read back through a second interface, the message, file, or webhook that arrived, a value worked out by hand from the requirement, or the state a second session sees. Name the fault each journey would catch, such as an order saved with the wrong total or a session that survives sign-out.

A saved page or response used as the expected output is not a verdict. Neither is the absence of an error, the presence of an element, or a status code alone. A journey with no independent oracle is cut, listed as cut, and never counted as covered.

## Start the real stack

Before the first start, run a read-only environment check: the runtime and toolchain versions the project pins are present, the port is free, and the required services are reachable. Repair what it reports before starting anything. Start the system the way a deployment does: real services, the real database engine, migrations applied, and a fresh data set that belongs to this run alone. Replace only what sits outside the system boundary and cannot run locally, such as a payment provider or an SMS gateway, with a fake that obeys the real wire contract, and list every replacement. Wait for readiness by polling a health signal for at most two minutes; a stack that is not ready by then is `environment-blocked`. This step is done when the system answers its health check and the replacement list is written.

## Write and run the journeys

1. Drive each journey through handles a user has: roles, labels, visible text, public endpoints, and documented commands. Internal state and private selectors stay out of the test.
2. Exercise every live interface that shows the journey's progress or outcome. Record what each shows separately. Count the journey once across all interfaces.
3. When the journey updates a live view, make several changes in rapid succession. Capture and check each view's redraws during the changes as well as the final outcome.
4. Let each test create the state it needs through a seed step or the public interface, and leave nothing another test reads. Tests pass alone, in any order, and beside each other.
5. Wait on conditions with a timeout, never on fixed sleeps.
6. See each journey fail once before trusting it. Drop its decisive step, for example do not submit the order, and confirm the verdict assertion fails for that reason. A journey that still passes proves nothing: sharpen its verdict inside the repair budget, or cut it.
7. Run each new journey alone as you write it. When all of them are written, spend one full-suite run; a later full-suite run follows only a repair.

This step is done when every budgeted journey is passing with its failing-once evidence, classified below, or cut.

## Classify each failure

| Class | Sign | What you do |
|---|---|---|
| Test defect | The system did the right thing and the test missed it: a selector, a wait, a seed, the harness | Repair inside the repair budget |
| Flake | An unchanged rerun passes | Find the source: an unawaited condition, shared state, order dependence, or time. Fix that source inside the repair budget, or report `flake-suspect` |
| Product defect | The system did the wrong thing at a step | Record reproduction steps, the expected outcome with its source, the observed outcome, and the evidence. Keep the test as written |
| Environment failure | The stack will not start or dies mid-run | Stop as `environment-blocked` |

## When the run stops early

- The next action a journey needs would pass a budget line: `budget-spent`, with covered and uncovered journeys. Finishing the plan exactly at a line is not an early stop.
- The stack cannot start or stay up: `environment-blocked`, with the command and its output.
- The run would need a real credential, production, or a shared environment: stop and name the need.

## What you hand back

The budget, allowed against spent. One row per journey: status (`pass`, `product-defect`, `flake-suspect`, `test-defect` for a journey whose test or harness still needs repair, `cut`, or `not-reached`), its oracle, the fault it catches, and its failing-once result. The replaced dependencies, the test files written, the commands that rerun them, the product findings, and the journeys left out. One overall result: `pass` when every budgeted journey passed, `defects-found`, `partial` when a journey was cut or stayed `flake-suspect` or `test-defect` and nothing failed, `budget-spent`, or `environment-blocked`. A journey that did not run is never reported as passing.
