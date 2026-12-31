---
name: testing-strategy
description: "Decide what to test at which level. Load before writing tests. Triggers: 写测试, 怎么测, 先写测试用例, 单元测试, 集成测试, 契约测试, 回归, 覆盖率, test cases first, E2E, mock, CI gate. Case documents → test-artifact-management."
---

# Testing Strategy

- Code/test changes require self-checks; invoke `code-review` automatically before completion.

## Quick Path

For a clear, low-risk change, follow these steps. Other work also follows *Workflow*.

1. **Look first.** Confirm the scope and the source of the acceptance criteria (see *Workflow*). If test cases (TCs) are given or the working directory has `.report-config.json`, must first read `references/structured-tc-input-translation.md`. Use the repository's own test wrapper. Search existing tests for the same function, endpoint or scenario, and extend what you find.
2. **Write the cases before the code.** One line per case: scenario, layer, assertion, data/dependency, command, expected current result, owner.
3. **See it fail.** Run the test, at the lowest layer that proves the risk, before the fix. It must fail because the behavior is missing, not because an import or fixture is broken.
4. **Implement and rerun.** Then break the behavior the test names, watch the test go RED, and restore the code safely (see *Assertions*).
5. **Run what the change affects.** A lane (set of checks) that the repository requires locally runs at its contract's moment once per candidate, not after each fix.
6. **Check the test.** This closeout checklist walk is required before review: the test asserts a result, not just that nothing threw; its name states the behavior and expected outcome; no branch in it decides whether or what it asserts; repeated setup sits in a named builder; inputs that exercise the same logic are parameterized.
7. **Report** the commands you ran, their results, and which case covers which scenario.

## Core Rules

**Cases first**

- **Test cases come before implementation and broad execution for behavior-changing work.** Write a compact test-case register first; expected current result is `fail`, `pass-existing`, `blocked`, `infra-error` or `gap`.
- **RED-before-implementation rule.** For bug fixes and user-visible, contract-visible or test-harness behavior, add or update at least one relevant case and run RED before implementation. If no harness can support it even after normal remediation, and only then, record the gap and the strongest alternative check. A bug fixed from its description, without its repro command and actual failing output, is unverified.
- Never delete, skip or weaken a failing test just to pass; route the failure through `defect-diagnosis`.
- When a fix corrects behavior, find the assertions that pin the old behavior in every layer and rewrite them in the same change.
- Derive primary coverage from the active requirement or acceptance source, with stable IDs. Code analysis may add risk scenarios; it must not define product-delivery completeness.

**What to test**

- Test behavior through the interface its callers use, not implementation trivia. Prioritize by risk, defect history, change frequency and manual-verification cost.
- Do not write change-detector tests: assertions that snapshot data expected to change (catalog entries, version literals, counts).
- High-risk workflows and authentication or account surfaces need more than the happy path: build a compact risk matrix and cover the triggered failure classes (`references/scenario-testing.md`).
- Plan scenarios from the caller journey, not as E2E by default. Each critical one gets an automated assertion at the lowest layer that proves it, plus a real-flow smoke test only for cross-boundary behavior. Built or installed deliverables need one smoke test through the published entry path.
- Exercise the production default: a test that sets an input which production leaves unset can hide a broken real path. If a helper keeps state, caches or shared resources, add a repeat-call check.
- Every fixed bug, incident or confirmed bad case joins a frozen regression set run on every release. An uncovered line is first a candidate for deletion, then for a test.

**Assertions**

- A passing test must assert the outcome; a click, a call or status 200 is not enough. For nondeterministic output, assert structure, invariants and bounds, not exact text.
- **Every property a test names is a claim, and each claim needs a mutation that makes the test fail**, whether in a function name, docstring, comment, title, parameter id or table label. For each one in a changed or renamed test: break it in the implementation → the test must go RED → restore and re-run. If you cannot name the mutation, add the assertion or rename the test.
  - Mutate in a disposable checkout, or with a guarded restore whose backup stays out of version control. Do not hand-edit a dirty worktree, and mutate only against isolated dependencies. Confirm the restore before trusting any later run.
  - A test that compares a constant with its own literal, or takes the expected value from the same source as the actual one, cannot catch a defect; replace it.
  - When the code under test deletes, overwrites or force-changes data, build the mutation check into the suite as a probe; the named assertion must be what fails, not just a non-zero exit (`references/run-killing-mutation-walk.md`).
  - For pinned documents, coverage runs in the reverse direction, artifact → pin: an unpinned obligation produces no signal in any walk and is silently deletable, so every sentence that states an obligation must name the pin that reds on its deletion (`references/run-killing-mutation-walk.md`).
- When only X is allowed, assert that the observed surface equals the allowed set, not that known-bad values are absent; keep valid cases that closely resemble forbidden ones, and report which dimensions of the oracle the run crossed (`references/design-closed-contract-oracles.md`).
- When the same contract has two implementations or paths, prefer differential tests over a golden snapshot per path; cap any known-difference list with an asserted size.

**Doubles and data**

- **Start from the real dependency, on isolated test-owned resources.** Use a test double only for what is expensive, nondeterministic, unsafe, privileged or unavailable. Prefer a fake, and check the resulting state; verify calls only when the call is the contract. Use an integration test where a double would hide a contract, transaction, serialization, permission, data-shape or runtime failure.
- Default tests are fast, deterministic and offline: no real credentials, live services or long sleeps. Tests that reach live infrastructure, models or external APIs are marked as integration, E2E or drill, and do not replace lower-layer assertions.
- Before a test or check writes, seeds or changes tracked files, read `references/test-data-and-determinism.md` (Test-owned files).

**Evidence and completion**

- Do not answer "tests are complete" from command output alone. Map each important scenario to a written case or a `blocked`, `live-only`, `product gap`, `infra-error` or `not applicable` row.
- Judge coverage by what command runs a test, its dependencies, assertion strength and whether failure blocks delivery, not by file counts or names. Tests that only log, sleep, use random or live data, call live models or sit behind non-blocking CI prove nothing; tests that depend on fixed DB, cache or network state are only medium evidence. Evidence about an agent's output observes the world, not its self-report.
- Benchmarks, smoke scripts, click-throughs, scaffold or grep checks, compile-only gates and generated starter tests never replace assertion-based tests. If the repository has nothing else, add a small deterministic framework and focused tests now.
- Leave the wider matrix to CI only if verified blocking jobs cover it; otherwise run the missing gate or mark the work incomplete. Reuse a green result only for the same recorded tree. "Skip CI" reduces the ceremony, not the rigor.
- UI that calls APIs needs more than one layer; mocked component tests must not be treated as proof that runtime integration works. A browser smoke test asserts visible outcomes; UI evidence covers design quality, not only DOM presence.
- A discovery command that finds nothing does not make a browser, device or E2E layer unavailable (`references/e2e-real-flow-testing.md`). If a blocking runtime layer really is, delivery is not complete: use `pre-runtime-test-ready` only when code, lower-layer tests and builds are done and a named owner must finish the runtime gate, otherwise `blocked`. Do not describe such work as done, fixed, merge-ready, or release-ready.
- A contract-visible change is not ready for an MR/PR or a merge until its test matrix is executed, or each missing layer is marked unavailable with reason and residual risk.

## Load When

| Before acting on | Read |
| --- | --- |
| A claim to conform to an external contract you do not own (needs one real sample produced by that side); API, protobuf, RPC, DB, cache, queue or cross-repo field changes; proving something is not emitted; an enforcement gate re-routed through another layer | `references/integration-contract-testing.md` |
| Comparing a checked-in copy of vendored contract content with a manifest, digest or source: the checklist is the gate | `references/vendored-contract-drift-checklist.md` |
| A new or ported hook, guard or validator: loading it proves installation, not enforcement | `references/verify-enforcement-mechanisms.md` |
| CI gates, flaky tests, provider fault injection, report-only QA, the fixed words for verdicts; conditional skips, which can leave a test file that no CI job runs | `references/ci-fixtures-and-flake-control.md` |
| For every runtime-visible UI/UX slice, load the canonical sequence before Phase 0 and after producer and client execution | `../product-ui-ux-design/references/delivery-contract.md`, `references/client-runtime-test-matrices.md`, `references/entry-rule-details.md` |
| Client API surfaces, mobile, mini-program, terminal or device runtime, streams, queued or scheduled jobs: before assigning layers and before calling runtime evidence unavailable | `references/client-runtime-test-matrices.md` |
| Browser or real-flow E2E. Before a scripted live runtime turn, invoke the repository's input preflight | `references/e2e-real-flow-testing.md` |
| Risk matrices; a pipeline of several modules, services or model stages, which needs module-, chain- and product-level acceptance | `references/scenario-testing.md` |
| Performance, load, security, accessibility, migration or other specialized tests | `references/non-functional-specialized-scenarios.md` |
| Batch jobs, streams, scheduled jobs, backfills, replay; a team testing standard, which a family of standards for more than one stack must include | `references/data-and-workflow-testing.md`; `references/rd-testing-standard-template.md` |
| Test naming, smells, builders, porting; unit and table tests; fixtures, property tests, fuzzing; wrappers, runners; fitness functions | `references/test-code-authoring-patterns.md`, `references/unit-testing.md`, `references/test-data-and-determinism.md`, `references/test-topology-and-commands.md`, `references/fitness-functions.md` |
| Full wording of a shortened rule; rule sources | `references/entry-rule-details.md`, `references/source-evidence-map.md` |

## Workflow

Before any edit, write down the scenario/risk matrix, the test-case register, the task split, the expected failing test or evidence gap, the verification commands and the stop conditions. This applies to work that is multi-layer, user-visible, contract-visible, flaky, release-blocking, unclear or high-risk, and to bug regressions and branch/MR work. A simple low-risk single-test addition can use a short inline plan.

Settle these two points first:

- **Acceptance source**, for behavior-changing product delivery. Record `acceptance-source lookup: found <artifact/section>` or `acceptance-source lookup: absent <locations checked>`. Found: keep the complete point-ID set and its decisions; TCs may refine but never silently narrow them. Then resolve the TCs, or record their absence as a coverage gap, per `references/structured-tc-input-translation.md`. Absent: functional completeness is blocked; get an acceptance inventory from `product-rd-workflow`, not cases generated from the code. An exemption claimed at entry (docs-only, refactor, mechanical) skips this; the reviewer confirms or rejects it at closeout.
- **Scope.** Take it from the request, a current task artifact, or a UI/UX Design brief with a stable slice/surface, consumers, owners and criterion IDs. A current, resolvable Design brief or accepted scope artifact is evidence, not inference; stale conversation is not. Otherwise inspect the repository contract and diff. Ask one concrete question only when two or more plausible scopes remain and choosing among them would materially change the test plan, and wait for the answer.

1. **Discover the test topology**: guidance, wrappers, markers.
2. **Name the behavior to prove** and the risk if it is wrong. Consider role, entry path, data state, permission, dependency health, device, locale, network and recovery. For API, RPC and boundary changes record the contract definition first; missing owner or boundary evidence is an `open coverage gap`, not a pass.
3. **Choose the lowest sufficient layer**: unit, component/API/contract, architecture/static, integration, then E2E only for critical journeys. For high risk, prove each triggered failure class there, then add one drill or real-flow smoke test for the most expensive one.
4. **Define the data**: small fixtures named by scenario.
5. **Define the assertions**: the user- or caller-visible result, plus persisted state or events. In E2E, also capture console errors and failed requests.
6. **Place it in CI**: fast, integration, scenario or release gate, each with a failure owner.

## Skill Routing

- The stack's `*-dev` skill owns test mechanics. Node runner, mock, fake-timer, stream, child-process and packaged-artifact verification must use `nodejs-service-dev`; type checks and type tests must use `typescript-dev`; LLM, agent and RAG evals, prompt or model regression checks and inference observability use `llm-inference-integration`.
- Use `terminal-cli-dev` for terminal interface contract, PTY/ANSI/keyboard rendering, and full-screen TUI testing.
- Start with `defect-diagnosis` when a test fails, flakes or reproduces a bug, and with `product-rd-workflow` when testing is part of an end-to-end delivery plan.
- `product-ui-ux-design` owns design acceptance criteria and the design verdict. Testing confirms every affected client wrote its canonical pre-edit `client_entry` and complete client-record member; anything missing, stale or changed after the run fails closed.
- Use `test-artifact-management` only for a structured TC document, cases written from a source, or the test report. "写测试用例" / "write test cases" about test code, CI coverage or mocks stays here.
