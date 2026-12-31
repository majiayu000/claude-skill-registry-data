---
name: test-artifact-management
description: "Manage test-case documents and HTML test reports. Triggers: TC, 写测试用例文档, 结构化测试用例, 根据需求或代码生成用例, 测试报告. Executable tests → testing-strategy."
---

# Test Artifact Management

This skill turns a **source** (a requirements document, a design, code, an API contract or a bug report) into **structured test cases**, keeps them up to date, and shows in **one report** what was tested and whether the version can be released.

| File, in the folder of the unit | What it is | Who writes it |
|---|---|---|
| `test/cases/all.md` | The case file: every test case, in Markdown tables. The only source of truth for the cases | People and agents. Scripts only read it |
| `test/cases/test-matrix.md` | The plan: which case is proved at which test layer | People and agents |
| `test/.report-config.json` | The test suites, with their commands and result files | People and agents |
| `test/results/report.html` | The report: one HTML file that opens without a network | `gen_report.py`, after each test run |

Everything except `test/results/` is committed, so Git keeps who changed a case, when, and why.

## Skill Routing

- Ambiguous "写测试用例" / "write test cases" requests mean `testing-strategy` first when the user wants test code, E2E/browser/device tests, CI coverage, mocks, or verification evidence. Use this skill only when the deliverable is a structured TC artifact, a test report, or source-to-TC generation workflow.
- Use `testing-strategy` to decide which test layers (unit / integration / E2E / scenario) are needed *after* the use cases are written.
- Test-code implementation, once test cases are approved, must go to the owning stack skill: `go-microservice-dev` / `python-service-dev` / `nodejs-service-dev` / `web-react-dev` / `miniapp-product-dev` / `app-cross-platform-dev`; TypeScript type tests and type-check gates must also load `typescript-dev`.
- Use `product-rd-workflow` when the test case work is part of a broader feature delivery plan.
- Use `llm-inference-integration` when test cases cover LLM / agent / RAG / inference behavior.
- Use `skill-extraction-workflow` to feed lessons from test case generation or from the report back into this skill after each delivery cycle.

## Scope: one config per deployable unit

A **deployable unit** is anything that ships with its own release cadence and owner: a web frontend, a mini-program, an app, an admin frontend, one backend service. Test cases belong to a unit, **not to a repository**.

| Wrong | Right |
|---|---|
| Monorepo → one `.report-config.json` and one giant case file at the root | One `<unit>/test/.report-config.json` and one `<unit>/test/cases/all.md` per unit |
| TC IDs unique across all units | TC IDs unique **within one case file**. `web` and `app` may both have a `TC-SY-001` |
| One report for everything | One report per unit. Each unit reports independently |

In a monorepo each unit runs itself, with its own cases, config, helper and report. So splitting a unit leaves no coupling to undo, and merging two units takes one step: join their case files, and renumber the IDs that both have. For the layout, the root Makefile that delegates and CI path filters, see `references/makefile-template.md`.

## Source Types

There are five kinds of sources. A task can have one or several; if they disagree, use [Multi-source fusion](#multi-source-fusion).

**There are published workflows for each source**: Specification by Example and Example Mapping for A; a matrix of variants and prototype links for B; mutation and property-based testing for C; Schemathesis, Pact, Dredd and Prism for D. `references/source-to-case-workflows.md` says for each when to use it, when not to, and how to write the result down here, with an example.

### Source A: Requirements document

Read it with the tool that fits the place where it is kept, and read all of it. If you cannot open it, ask for the text; do not guess from the title. Extract the list of features, acceptance criteria, edge cases, roles and permissions, error states, limits on the data, and the states of the UI.

**Only here** do you find the business intent, the decisions of the stakeholders, and what is out of scope. Code cannot tell you that.

### Source B: Figma design

Use the Figma MCP tools. Look at the hierarchy of frames and components, the states (empty / loading / success / failure / disabled / recovery / error), interaction paths and transitions, design tokens (the roles of color, spacing and typography), variants for screen size and density, and the cues that guide people: why something is disabled, what a confirmation will do, whether a retry is safe, where they return to.

| In Figma | In the case |
|---|---|
| Top-level frame or page | `Module` |
| Child frame or component | `Feature` |
| One state (empty / loading / error / disabled) | A TC of its own, with the state in `Preconditions` |
| Interaction path (A→B→C) | `Steps`, one numbered step each |
| Change of state, with its copy and tokens | `Expected result`, with the details that can be observed |
| Copy of a disabled, confirmation or recovery state | `Expected result` contains the original wording |

**Only here** do you see what users are meant to see, and how they recover from an error. Requirements and code rarely say it reliably.

### Source C: Repository code

Read the handlers, the router, the models and the business logic. Extract API contracts, data models, business rules, error paths, permission checks and state transitions. In a large codebase, concentrate on entry points, domain logic and files that changed recently.

**Only here** do you see what the system really does today.

### Source D: API contract (OpenAPI / proto / GraphQL)

For a backend service, the contract is often the most authoritative source, because its consumers write their code against it. Read the `.openapi.yaml` / `*.proto` / `*.graphql` file:

| In the contract | In the cases |
|---|---|
| Each path or RPC method | One `Module`, with one or more features (success, validation, authentication, rate limit) |
| Each required field of a request | A negative TC: missing → 400 / VALIDATION_ERROR |
| Each enum | One TC for its boundaries, with a table of values in the steps. Do not write one TC per value: an enum with 50 values would give 50 noisy TCs. **Except** the default value (known or unknown), deprecated values, and values that matter for security (admin/root, sandbox/prod). Each of those gets its own TC, because the system behaves differently there |
| Each status code (200/4xx/5xx) | An `Expected result` of its own: the success path, and each error |
| Each security scope or way to authenticate | A matrix of permission TCs: authenticated / not authenticated / wrong scope |
| Rate limits and quotas (`x-rate-limit`, other extensions) | A TC: over the limit → 429. It is easily `blocked`, because not every environment lets you reach the limit |
| A path with `deprecated: true` | It still has to work, so its TC stays. Retire the TC when the path is gone |
| A promise of backward compatibility (only additions?) | A contract test; `testing-strategy` decides between the integration and the contract layer |

For versions in the path, `oneOf` / `anyOf`, extensions (`x-*`), gRPC streaming, and subscriptions or nullability in GraphQL, use the table in `references/source-to-case-workflows.md`, D.5.

**Only here** are the types and the required fields certain, in a form that a machine can read. Compare it with the code to find drift: if the contract says `required` and the server treats the field as optional, write a TC for the missing field, and take the difference to the team that owns it.

### Source E: Bug report (regression TC)

When a bug has been reproduced (go to `defect-diagnosis` first for the root cause), write a P0 `[regression]` TC that keeps it fixed:

| In the bug report | In the case |
|---|---|
| Title | `Feature`, with `[regression]` in front |
| Affected component | `Module` |
| Steps to reproduce | `Steps`, word for word |
| Expected and actual behavior | `Expected result` is the expected behavior. The actual one is the bug; describe it in `Notes` |
| Environment and version | `Preconditions`, with the exact version in which the bug was first reproduced |
| Severity | `Priority` is always P0: a bug that was fixed once must not come back unnoticed, however small it was |
| The change that fixed it | A link in `Notes` |

A race or another bug that you cannot reproduce reliably does not fit "steps + expected result". Use an invariant instead of one expected output, plus stress parameters and a flake budget (how many reruns are acceptable). For the table of fields and the stress or property test, see `references/source-to-case-workflows.md`, E.1; `testing-strategy` decides the layer.

**Only here** can you be sure that the failure really happened to a user. Every fixed bug should leave a regression TC behind; otherwise it comes back next quarter. `defect-diagnosis` owns the account of the cause, and this skill owns the case that catches it next time.

### Multi-source fusion

| Sources | What to do |
|---|---|
| The document says X, the code does Y | The code tells you the **current** behavior, the document the **intended** one. Write the TC for the code, and open a task for the product owner: is it a bug, or is the document out of date? **Never** quietly bring one in line with the other |
| Figma says X, the code does Y | Figma wins for **what users see and do**, the code for **data and contracts**. `Expected result` follows Figma, and assertions on the backend follow the code. If the code has no such state (Figma shows a recovery button that is never rendered), open a task |
| The document says X, Figma says Y | Figma wins for **what users see**, the document for **business rules and limits**. Usually they complement each other: the document lists features without states, and Figma has the states. Keep both |
| All three | The code for the contract, Figma for what is visible, the document for priority, scope and business rules. Write conflicts down; do not hide them |
| Only one | Say in `Notes` and to the user what has not been checked, for example "no Figma: states derived from the code, visual review pending" |
| The API contract and the code differ | The contract is what was promised, the code is what happens. Write the TC for the contract, and open a task: is the server wrong, or the contract out of date? |
| A bug report and anything else | The bug report wins for the steps and the expected result of the regression TC, because it describes a failure that was seen. Put the rest into `Notes` |

A TC is **not complete** until you have read the most authoritative source for each column: for `Priority` the document; for `Module` and `Feature` the document, Figma or the contract; for `Preconditions` and `Steps` Figma (UI), the code or contract (API), or the bug report (regression); for `Expected result` Figma, the code and the contract together.

## Test Case Design

Before you write test cases, consult `testing-strategy` for the scenario matrix. Then write one row for each scenario. The case file needs the columns `ID`, `Module`, `Feature` and `Priority`:

```markdown
| ID | Module | Feature | Priority | Layer | Type | Preconditions | Steps | Expected result | Status | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| TC-SY-001 | Sign-in | Correct password | P0 | integration | api-automation | A user exists | 1. Sign in | The home page opens | | spec 3.2 |
| TC-SY-002 | Sign-in | Fingerprint | P1 | manual | manual-verification | A phone with a sensor | 1. Tap the sensor | The home page opens | passed (Alex, 2026-12-20, 1.4.2) | |
| TC-SY-003 | Sign-in | Sign in by text message | P1 | e2e | ui-automation | | 1. Ask for a code | A message arrives | retired (feature removed in 1.4) | |
```

- **Language.** The column names and the words in `Priority`, `Layer`, `Type` and `Status` stay in English, because the script reads them. Write everything else in the language of the team.
- **ID.** `TC-<module>-<number>`. The short name of the module starts with a capital letter, and has only capital letters and digits, such as `SY` or `H5`. An ID is never used again, also not after its case is retired. `gen_report.py --next-id` prints the next free one of each module.
- **Status holds only what a person decides.** Leave it empty for an automated case: its result comes from the tests. For a case tested by hand, write `passed`, `failed`, `blocked` or `skipped`, with the person, the date and the version in parentheses, as in the example. The date must be `YYYY-MM-DD`. A case that is no longer valid gets `retired (<reason>)`.
- **Notes** is a column of our own, and the script ignores it. It links a case to its source: a section of the specification, a bug, the change that fixed it. A project can add more columns.

`references/report-config-schema.md` has the exact rules for the file. The script stops at a wrong row, and names the line.

**`Layer` and `Type` answer two questions:**
- `Layer` says **where the main proof lives**: `unit` / `contract` / `integration` / `e2e` / `manual`
- `Type` says **how the scenario is exercised**: `ui-automation` / `api-automation` / `device-automation` / `contract-validation` / `llm-eval` / `manual-verification`
- Do not collapse the two axes into one enum. `e2e` is a layer; `ui-automation` is an execution form. A web admin flow may legitimately be `e2e + ui-automation`; an OpenAPI drift case may be `contract + contract-validation`.
- One TC carries **one primary layer and one primary type**. If the same scenario needs a separate result at several layers, or a test and a check by hand, split it into several TCs. The report shows one result per case, and the worst one counts.

| Scenario | `Layer` | `Type` |
|---|---|---|
| A user journey in a browser or an admin frontend, with assertions on what is rendered | `e2e` | `ui-automation` |
| Proof on a real device or in the host of a mini-program | `e2e` | `device-automation` |
| A backend or service endpoint, proved by API suites | `contract` or `integration` | `api-automation` |
| Compatibility of OpenAPI / proto / GraphQL, and drift from a published contract | `contract` | `contract-validation` |
| Behavior of a model, prompt, replay or eval harness | `integration` or `e2e`, whichever has the main proof | `llm-eval` |
| Evidence that only a person can give, or that cannot be automated yet | `manual` | `manual-verification` |

**Mandatory coverage per module** (use scenario matrix from `testing-strategy`):
- Primary success path (P0)
- Key error / negative path (P0–P1)
- Edge / boundary case (P1–P2)
- Permission / role path when access control exists (P0–P1)
- Data edge (empty, partial, large list) when UI or data surface exists (P1–P2)

**Priority mapping** (same P0/P1/P2 blocking tiers as the canonical severity rubric in `../skill-extraction-workflow/references/review-finding-standards.md`; here the tier is picked by scenario centrality, not by a defect's consequence):
- P0: blocking, must pass before release
- P1: important, should pass before release
- P2: nice-to-have, can follow up post-release

## Linking tests to cases

A small helper for each stack links a test to its cases. Each link is one line in `test/results/tc-map.jsonl`, and `gen_report.py` finds the test of each link in the JUnit XML by its file and name. It lists links without a test in the report, and with `TC_SIDECAR_STRICT=1` they fail the run. **Function names stay clean**: the link is metadata, not coupling.

**The link is written when the test is registered**, not when it runs. So tests that are skipped or whose fixture fails still belong to their case. A common mistake in Go: `tc.Mark` must be the first line of the test function, before any `t.Skip`.

Copy the helper of your stack from `references/tc_helpers/` into the project, and follow `references/tc-marker-conventions.md`: installation, markers and wrappers, tests with several cases, CI, and tools without a helper. A Playwright test, for example, must name its case in an annotation, not with `tc.ts`.

For an ID that is known only when the test runs (rare, such as in a property-based test), the helper can be called in the body. It then records nothing for a skipped test, so prefer the marker or wrapper for anything that may be skipped.

**A test does not need a case.** Unit and boundary tests usually have none. The report lists them all the same, and a failed one counts.

## Workflow Steps

### Entry Decision: Greenfield vs Iteration

Before you write any TC, read the case file, if there is one: `test/cases/all.md`, or the `cases_file` that `test/.report-config.json` names. **A requirements document is almost never the entire feature set.** In real iterations, it describes what is added, changed or retired, and assumes that the existing system is known. Without this check you get duplicate cases, missed updates, and cases for features that are gone.

| Case file | Workflow | Why |
|---|---|---|
| Missing or without a case | **Create** | There is nothing to reconcile |
| Has cases, and the new document looks like a delta ("迭代 / 新增 / 优化 / 调整 / 下线") | **Iteration** | The usual case: extract the delta, and classify it against the existing cases |
| Has cases, and the new document looks like a rewrite (a full specification that does not mention an earlier one) | **Iteration**, for every feature in the document | The author may have described stable features again. The case file tells you what exists already |

### Iteration: the usual case

Classify each feature in the document against the case file. **Do not** start as if there were no cases.

| The document says | Is there a case? | What to do |
|---|---|---|
| 新增 / new | no | **New case**, with the next free ID |
| 调整 / 优化 / 变更 / changed | yes | **Update** its steps and expected result. If it was tested by hand, empty its status, because the result is about the old behavior. Update the linked tests too |
| 下线 / 废弃 / removed | yes | **Retire** it, and [deal with its tests](references/update-lifecycle.md#a-retired-case-and-its-tests) in the same commit |
| Described again, with no sign of a change | yes | Compare the two. If they agree, do nothing. If not, ask which one holds |
| Described again, with no sign of a change | no | **New case, or a gap in the document**: ask the product owner whether it is really new |

1. **Read the case file**, and group its cases by module.
2. **Read the source**, completely.
3. **List the features** in it, as `(module, feature, kind of change)`.
4. **Classify each one** with the table above.
5. **Change the case file and the matrix**, row by row.
6. **Check the result**: the diff contains exactly the rows that you classified as a change, `gen_report.py --next-id` reads the file without an error, and the matrix has every active case and no other (`make report-validate-matrix MATRIX=test/cases/test-matrix.md`, if the project has the report).

### Create: only without existing cases

1. **Identify the source**, and pick the most authoritative one for this task. Most real projects have two or three; use the table under [Multi-source fusion](#multi-source-fusion) when they disagree.
   - **A: Requirements document**: product intent, scope, priority
   - **B: Figma design**: visible states, interaction paths, TCs for the UI
   - **C: Repository code**: what the system does now, business rules, error paths
   - **D: API contract**: `.openapi.yaml` / `*.proto` / `*.graphql`, for the surface of a service
   - **E: Bug report**: the regression TC. Go to `defect-diagnosis` first for the root cause, then come back here
2. **Read it**, completely.
3. **List modules and features** before you write a case. For D these are endpoints, RPCs and types; for E it is what the failure affects.
4. **Consult `testing-strategy`**: its scenario matrix makes sure that the risks are covered.
5. **Write the test matrix**, `test/cases/test-matrix.md`, and commit it. It has one row per module, and the columns `Module | unit | contract | integration | e2e | manual | blocked`. Each cell lists the TC IDs that are proved at that layer; a `blocked` cell also has the reason and the owner. It answers at a glance: "does this module rely on unit tests only? Does it have any integration test?" Update it in every iteration. `Type` stays in the case file. Example:

   ```markdown
   | Module | unit | contract | integration | e2e | manual | blocked |
   |---|---|---|---|---|---|---|
   | Login | TC-SY-001 | — | TC-SY-002 (Redis session) | TC-SY-003 (real browser) | — | — |
   | Payment | TC-PY-001, TC-PY-002, TC-PY-003 | TC-PY-004 (OpenAPI) | TC-PY-005 (DB tx) | — | TC-PY-006 (OCR on a real device) | TC-PY-007 (waiting for sandbox cert · @alice) |
   ```

   List every ID one by one; the script does not read ranges.

   **Checking it.** `make report-validate-matrix` compares the IDs in the matrix with the case file, in both directions, and always exits 0. **Never use it as a merge gate.** The blocking check is `make report-validate-matrix-gate`: it runs the suites itself, and fails if the matrix does not fit the cases or the results.

   **Layers are checked only if you ask for it**: once a suite of the fast gate has a `layer` in the config, a TC ID in the column of an automated layer needs a passing test in a suite of that layer. Otherwise move it to `manual` or `blocked`. For all rules, and for suites that you deliberately keep out of the fast gate, see [the matrix check](references/report-config-schema.md#the-matrix-check).

   **Which technique fits a cell** (EP / BVA / Decision Table / State Transition / Pairwise / Exploratory+SBTM / Soap Opera / CRUD / Visual Regression / Error Guessing / Checklist-Based / Syntax-Grammar): see `references/classical-test-design-techniques.md`. It says for each when to use it, when not to, and how to write it down here, with an example.

6. **Write the rows of the case file**, and have them [reviewed](references/tc-review-and-prioritization.md) with the pull request that adds them.
7. **If tests should follow**, hand the cases to `testing-strategy` (TC list input mode) and the stack skill. This skill does not implement test code.
8. **If the project wants the report**, set it up as the next section says.

## Test Report

### Set it up

1. **Copy `references/gen_report.py`** to `test/scripts/gen_report.py`, and commit it. It needs Python 3.9 or later, and nothing else. All commands use this copy, so CI does not depend on an installed skill. When the skill's copy gains something you need, copy it again, together with the helper.
2. **Write `test/.report-config.json`**: copy the example from `references/report-config-schema.md`, and put in the commands of the project.
3. **Link the tests**, if there is a case file: see [Linking tests to cases](#linking-tests-to-cases). Without a case file, the report covers only the tests, and says so.
4. **Check the Makefile**, and make the smallest change that is needed. The table under "When to Apply" in `references/makefile-template.md` says what each state of the Makefile needs. Never rewrite an existing Makefile; only append to it, or edit single lines.
5. **Add `test/results/` to `.gitignore`.**

### Use it

```bash
make report-run    # run the tests, then write the report
make report        # write the report from the results that are there
```

Without `make`: `python3 test/scripts/gen_report.py --run-tests`, or the same without `--run-tests`.

The report is `test/results/report.html`. It starts with a verdict, "Ready for release", "Check before release" or "Not ready for release", and with every reason for it. Then come the failures with their messages, what changed since the last run, the cases that nobody has tested, and all cases and tests. `references/report-config-schema.md` says [what leads to which verdict](references/report-config-schema.md#the-verdict).

- **Tell the user the verdict, the reasons and the full path of the file.** Do not call a version ready if the report does not.
- **Look at the report before you share it.** It shows the output of failed tests, and that can contain addresses, names or keys.
- **When the tests of a new version start, first empty the statuses of the cases tested by hand.** The script cannot know whether an old result still holds. It only shows how old it is.

### Exit code

The exit code says whether the **tests** passed, so that CI can stop a merge. It ignores cases that wait for a person.

- `--fail-on=any` (default): not 0 if a test command failed, a suite has no readable results, or any test failed or is blocked, linked to a case or not
- `--fail-on=tc-failures`: only for failed and blocked tests, linked or not
- `--fail-on=suite-only`: only for a failed test command, or results that are missing or damaged
- `--fail-on=never`: always 0. Use it only to try out the report itself
- With `TC_SIDECAR_STRICT=1`, every policy except `never` is also not 0 if a link finds no test. If a suite with `matrix_gate: false` has no results, links whose test has no result do not count

In CI, run `make report-run`, or run the tests in one step and `make report` in the next one, also if the tests failed. Keep `test/results/report.html` as an artifact. Without this exit code, a red `make test` followed by a report would end green.

## Updating cases

| What happened | What to do in the case file |
|---|---|
| A detail of the requirement changed (other steps or another result) | Change `Steps` and `Expected result`. Empty the status of a case tested by hand. Say why in the commit message |
| A new feature | Add rows at the end of its module, with new IDs. Never reuse one |
| A feature was retired | Write `retired (<reason>)` in `Status`. Do not delete the row. Deal with the tests of the case **in the same commit** |
| Somebody tested a case by hand | Write the result, the person, the date and the version in `Status` |
| A bug was fixed | Add a P0 case with `[regression]` in `Feature`, and the bug and the fix in `Notes` |
| A case was retired by mistake | Delete `retired (…)`, put the ID back into the matrix, and say why in the commit message |

**The ID is the only stable key.** Never change it, and never identify a case by its module or feature.

Read `references/update-lifecycle.md` before you retire a feature, delete tests, or write tests for a case together with other people or agents. It has the search for the tests of a case, the question whether their business code is still in use, and how to avoid implementing an old version of a case or the same case twice.

## Quality Checks Before Delivery

- Every module from the source has at least one P0 test case
- Every identified error path has a negative test case
- IDs are unique and follow the naming convention
- `Steps` has numbered steps (1. 2. 3.), with `<br>` between them
- `Expected result` describes an outcome that can be observed, not an implementation detail
- `Status` is empty for every new case
- `gen_report.py --next-id` reads the case file without an error. If the project has no copy of the script, run the one in `references/` of this skill, from the folder of the unit

**For a deeper review and a method for priorities** (a checklist with 7 elements; Three Amigos / Power of Three as a light review; Risk = Probability × Impact; a shortcut inspired by PRISMA / TMAP; the rules that raise a P0 / P1 / P2 priority), see `references/tc-review-and-prioritization.md`. It says who reviews, what they check, and how to set the priority, with examples.
