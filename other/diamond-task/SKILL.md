---
name: diamond-task
description: 'Use when one issue or PR is too large for a worker and partitions into disjoint write sets. Not for independent parallel tasks: use fan-out. No remote or irreversible changes.'
---

# Diamond task

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

One issue or pull request is too large or too entangled for a single worker, yet its whole writable surface splits cleanly into pieces no two workers need to touch at once. This skill turns that issue into a small production line: partition the work into disjoint write sets, run one isolated worker per set, union their diffs mechanically, and have an isolated read-only reviewer subagent approve the result. It is the sole generator of production task DAGs, and it works only on the local machine: named local run artifacts and declared target write sets, with the pre-run checkpoint as rollback. Nothing here reaches a remote or makes an irreversible change.

Genuinely independent parallel tasks that share no issue and no writable surface belong outside this skill (`fan-out`).

## What you need before starting

One issue or pull request with its acceptance criteria; the local target workspace, whose current bytes and metadata are the composition base; the checks each worker and the final composed result must satisfy; named local locations for the checkpoint, the isolated composition, and the run report; and any fixed ordering constraints between units of work (otherwise the partition itself decides which worker nodes are independent). The production task DAG comes from those units of work and their declared ordering constraints only. If required input, a checkpoint, isolation, or a required check is unavailable, return `blocked` without touching the target. When the acceptance criteria or the write-set partition were drafted by the agent rather than supplied by the user, confirm them with the user before dispatching any writer.

## Checkpointing the base

Capture the exact target base in the named checkpoint first. Then enumerate every target byte the task may create, replace, or delete: integration edits, formatting changes, and generated output the final result requires all count. An unenumerated byte is an uncovered byte later.

## Splitting the surface into worker nodes

Partition the complete writable surface into worker nodes with pairwise-disjoint write sets. Define each set by canonical target paths and, where a path is shared, by non-overlapping byte regions or insertion boundaries. Give every node its task, its allowed write set, the checks it must satisfy, the proof it must return, and only the inputs it needs. Every content byte the composer might otherwise have to author must belong to some worker node, because the composer authors nothing: it applies returned diffs by mechanical union inside the declared sets and changes nothing outside them.

Stop before running any worker if coverage is incomplete, any two sets overlap, or isolation cannot be provided. That stop is `split-falsified`: discard any isolated compositions, restore the target from the checkpoint if application began, keep the evidence, and emit no partial composition.

## Running and vetting the workers

Run every ready node in an isolated copy of the base, give each worker that copy's absolute path, and state in its brief that every read and write must resolve under it. Each worker may change only its declared write set and must return its exact diff, its check results, and its proof. No worker approves its own result, and no worker approves the composition. Any change to the target checkout that no approved composition declares stops the run as `split-falsified`.

Validate each returned diff against its node contract before composing anything. An overlap, an out-of-set byte, or a failing check falsifies the responsible node: re-run only that node in fresh isolation and validate again. When the failure spans write sets or exposes missing partition coverage, the split itself is falsified instead of any one node.

## Composing without authoring

Rebuild the isolated composition from the checkpoint and union the validated worker diffs mechanically: reproduce every diff byte-for-byte, change nothing outside the declared write sets, and write no reconciling, improving, formatting, or completing content of your own. Verify the composed bytes against every returned diff and run the declared composed-result checks.

Attribute any composition mismatch or failing check to exactly one worker node, re-run only that node, then rebuild from the checkpoint and repeat validation. A mismatch that spans write sets falsifies the split. If a node repeats an equivalent out-of-set change, check failure, composition mismatch, or review finding after its isolated re-run, that node is terminally falsified (`node-falsified`): stop with the target unchanged or restored, the responsible node named, the falsifying evidence retained, and no partial composition emitted.

## Isolated review and landing

Spawn a new read-only reviewer subagent per review and re-review cycle (never a worker, never the composer, and never fork or resume a reviewer). Give the reviewer the artifact, rubric and sources only: the validated composition artifact, acceptance criteria and node contracts, objective check outputs, and paths to referenced sources; strip author rationale and worker or composer narrative self-report, reasoning, deliberation, and prior-cycle fix justifications. Only that reviewer may approve. Never self-review. Retry a failed, timed-out, or empty reviewer once with a new read-only subagent; if it fails again or subagent spawning is unavailable, stop and report `not run` with status `blocked` (never zero findings, target unchanged or restored, no partial composition emitted). A review finding falsifies exactly one worker node (re-run it, rebuild from the checkpoint, repeat composition, checks, and a new read-only review), or the split when the finding spans write sets.

After approval, apply the reviewed mechanical union to the named target and verify its bytes equal the approved composition. Record everything in the run report: the node contracts, the diffs, the proofs, the composed check results, the reviewer identity, two-axis isolation (`parent-turn`: `verified` or `unverified`; `host-instructions`: `excluded` or `leaked (<carrier>)`, never bare "fresh"), the verdict, and the final byte comparison. Never report approval unless the composed checks, the byte comparison, and the read-only reviewer verdict all pass in the same replay.

On success return `approved` with the applied composed local result and that run report. On a clean stop return `blocked` (including reviewer `not run`), `split-falsified`, or `node-falsified` with the unchanged or restored target, no partial composition, the responsible node or split, and the falsifying evidence. Report either case in run order: checkpoint → partition → run → validate → compose → attribute → review → apply.
