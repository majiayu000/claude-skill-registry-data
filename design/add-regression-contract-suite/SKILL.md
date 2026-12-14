---
name: add-regression-contract-suite
description: >-
  Assess, design, implement, and validate framework-internal, human-approved
  behavioral regression contracts for Hosanna UI components or sample rigs.
  Use when selecting component rigs, ranking contract work by automation
  confidence, creating a test-only component contract suite, capturing
  candidate baselines, extending an existing suite, or preparing parallel
  framework regression-suite tasks and PRs.
---

# Add a regression contract suite

Preserve the distinction between agent confidence and product correctness.
Rank confidence in the agent's ability to produce a deterministic and
reviewable test. Never infer that an existing rig or captured result is the
correct product behavior. A human must approve the fixture, journey, and
baseline.

## Scope boundary

This skill owns hermetic contracts for framework components inside
`hosanna-ui`. It does not own an application's live-service UI integration
suite, target launch, MCP-assisted authoring, image readiness, or proof report.
For a Hosanna application, use
[write-hosanna-ui-tests](../write-hosanna-ui-tests/SKILL.md).

## Read the local contract policy

For CollectionView or when using its suite as the template, read:

1. `test/collection-view-contracts/WORKFLOW.md`
2. `test/collection-view-contracts/AGENT_RUNBOOK.md`
3. the target rig's README and contract files

Also read the nearest `AGENTS.md` before editing. Keep all regression contract
code outside `src`, normally under `test/<component>-contracts/`. Do not make
private test code importable from the framework runtime or published package.

## Assess before implementation

Inspect the production component, existing unit tests, candidate sample rigs,
data dependencies, platform dependencies, timing, generated IDs, external
assets, and observable state.

Assign one automation-confidence rating:

- **High**: deterministic input and observable output; real production class
  can run hermetically; stable local fixture; no unresolved product decision.
- **Medium**: feasible, but requires browser/device capture, timing
  normalization, sample-host adaptation, or a human choice of journeys and
  expected output.
- **Low**: behavior is actively changing, expected behavior is disputed, or
  reliable observation requires unsupported device/platform instrumentation.

For every rating, provide evidence and list the human decision still required.
Proceed autonomously only with high-confidence implementation work already
authorized by the user. Prepare medium-confidence work up to the explicit
human decision. Assign low-confidence work to a human with the exact blocker
and the evidence needed to unblock it.

## Define the contract

Before coding, record:

- component and production classes exercised;
- deterministic fixture and local assets;
- user journeys and checkpoint boundaries;
- observable fields to retain;
- unstable fields to exclude and why;
- strategy or platform matrix;
- candidate-baseline capture path, if required;
- human approver and approval boundary.

Prefer final externally meaningful state: focus, layout, visibility, geometry,
rendered content, navigation result, animation endpoints, and selected state.
Include trajectory frames only when interpolation itself is contractual.
Avoid contracts based only on method calls, mocks, or private implementation
details.

For a rig-derived CollectionView suite, define two distinct products:

1. **Browser evidence** captured from a deterministic samples host for human
   review and recertification.
2. **Executable runtime contracts** that independently rebuild the approved
   fixture in `hosanna-ui`, instantiate real production classes, replay the
   approved journeys, and compare observable state with checked-in baselines.

Browser evidence alone, artifact-schema validation, fixture-shape assertions,
and checkpoint-count assertions are not a completed runtime regression suite.
For a new schema-v4 rig, use the repository's generic candidate-review command
before approval. Passing structural review means only that the artifact is
complete enough for human inspection; it does not make any captured value
correct or approved.

## Implement safely

Create a dedicated directory under `test/`. Own deterministic fixture data in
the framework repository; do not import sample application config or rig data
into routine tests. Exercise real production component instances and mock only
environmental boundaries.

If browser evidence is necessary, own its deterministic host template and
capture tooling under the framework test directory. Materialize the host
temporarily into `hosanna-ui-samples`, use samples only as the runnable
application, and restore every touched samples-side file exactly. Treat output
as candidate evidence and never make routine framework tests depend on the
samples checkout. Never overwrite an approved baseline automatically. Require
an explicit human decision before editing approved TypeScript, JSON, or
snapshot expectations.

For an external schema-v4 artifact from a not-yet-approved rig, run:

```bash
HOSANNA_CV_CAPTURE_FILE=/tmp/new-rig-candidate.json \
  npm run review:collection-view-contracts:candidate
```

Use the exact approved comparator only after the fixture has an approved
checked-in mapping.

## Stop at the human approval gate

Authorization to investigate a rig, add tests, capture candidate evidence, or
"continue" is not approval of expected behavior. Passing tests or structural
candidate review is also not approval.

After the complete proposed scenario matrix has been captured, repeated for
determinism, and structurally reviewed:

1. mark the result `CANDIDATE — HUMAN APPROVAL REQUIRED`;
2. report the fixture, full scenario matrix, captured values, exclusions, and
   unresolved questions;
3. stop before adding or changing approved snapshots, gzip candidates,
   comparator mappings, or human-maintained expectations;
4. request a separate explicit human instruction equivalent to:

   > I reviewed the complete CollectionView candidate for "<fixture>",
   > including its documented fixture, full scenario matrix, and captured
   > behavioral values. I approve it for promotion into checked-in baselines
   > and approved comparator mappings.

Do not infer approval from "ok", "continue", the original task authorization,
silence, or a request to run more tests. If the artifact contains only a
focused or partial matrix, label it `REHEARSAL/PARTIAL — NOT APPROVABLE` and
do not request promotion approval yet.

## Exclude unresolved technical observations

Do not ask a human to approve a state that has not been proven to be a stable
final state. If CollectionView and row-level animations disagree, an animation
remains active, focus and target differ unexpectedly, repeated captures
diverge, or the harness may have stopped too early:

1. label the case
   `UNRESOLVED TECHNICAL OBSERVATION — EXCLUDED FROM APPROVAL`;
2. remove it from the approvable matrix and baseline proposal;
3. report the raw observation, active animation state, reproduction steps, and
   relevant production path;
4. determine whether the cause is harness settlement, capture instability,
   known production behavior, or a defect;
5. add it back only after browser/runtime evidence reaches the same stable,
   repeatable final state.

An unresolved technical observation is an engineering investigation, not a
product-correctness choice. It must not block approval of unrelated complete
scenarios, and a human must not be asked to bless the unresolved value as an
expected baseline.

The browser runner must preflight the prepared execution host, wait for its
launcher process group and ports to stop, restore guarded files and generated
outputs even when another cleanup step fails, and compare the complete project
tree afterward. Exclude only explicitly documented external state such as
top-level `.git` and `node_modules`; write candidate artifacts outside the
execution host.

For executable CollectionView contracts:

- use the shared runtime harness where it fits, and extend it narrowly when a
  rig has a new observable;
- start each independent scenario from a clean deterministic instance;
- use real `CollectionView` and real production row/layout classes;
- replay genuine single input, long press, tab/content switching, horizontal
  movement, and programmatic navigation when they belong to the approved
  matrix;
- advance production ticks until both CollectionView-level and row-level
  animations settle;
- retain the approved focus and target indices, virtual positions, visible and
  sticky rows, layout, rendered row/cell geometry, and contractual trajectory
  frames;
- assert important journey destinations directly as well as through snapshots,
  so an ignored input cannot create a misleading baseline;
- follow the repository's focused runtime discovery convention and confirm
  both focused and normal repository test discovery; do not append individual
  test paths to an ever-growing package script.

Add focused package scripts and ensure the normal `npm test` command discovers
the suite. Document where tests live, how they are authored, how candidate
data is captured, how approved data is changed, and how local/CI runs work.

## Parallelize by ownership boundary

Use one branch/worktree and one task per component family. Give each worker a
non-overlapping test directory and avoid shared edits where possible. A worker
may inspect sample rigs but must not declare captured behavior correct.

Safe parallel task output is:

1. assessment and confidence rating;
2. proposed deterministic fixture and journeys;
3. implementation for authorized high-confidence work;
4. focused scripts and documentation;
5. lint and test evidence;
6. draft PR with baseline changes clearly identified.

Keep shared `package.json` script edits small and merge them deliberately after
component branches are ready. Do not have parallel workers modify the same
baseline or capture registry.

## Validate and report

Run the focused contract command, then repository `npm run lint` and `npm test`.
Run browser/device certification only when the contract requires it. Report:

- coverage added and production classes exercised;
- files containing approved baselines;
- confidence rating and remaining human decisions;
- whether routine tests are hermetic;
- commands and results;
- intentional exclusions and follow-up work.

Before declaring an executable regression suite complete, perform a targeted
sensitivity proof:

1. choose a meaningful production calculation that the new journeys are
   intended to protect;
2. temporarily alter or bypass only that calculation;
3. run the ordinary focused runtime command without updating baselines;
4. confirm that an expected contract fails for an observable behavioral
   difference;
5. restore the production file exactly and confirm the command passes;
6. verify that the restored production file has no diff.

Do not weaken assertions or update a baseline during the sensitivity proof.
The temporary mutation is validation evidence, never part of the delivered
change.
