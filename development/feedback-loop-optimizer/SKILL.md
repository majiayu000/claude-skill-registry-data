---
name: feedback-loop-optimizer
description: Use at the start of every APPLEWORM hunt or self-improvement cycle, and whenever writing outcomes to memory. Turns lead selection, PoC attempts, fuzz mutations, Target Flag conversion, packaging, and meta-evolution into typed action-observation loops with cheap filters, external oracles, exact failure classes, and durable memory updates. Prevents reward-only learning, repeated walls, early stopping after a partial win, and unverifiable self-improvement.
phase: orchestration, validation
prerequisites: appleworm_pass_provenance
chains_with: appleworm-pass-provenance, apple-verify-gates, apple-red-team
gate_artifacts: feedback_action, feedback_observation, review_lane_packet
default_oracle: external-checker
validator_roles: cheap-filter, maker-checker-split, gate0-checker
negative_policy_traps: model-self-verification, vague-stop-rule, parallel-host-mutation, memory-only-change
---

# Feedback Loop Optimizer

This skill adapts the COMPILOT lesson to APPLEWORM: the model proposes constrained actions, a cheap filter rejects obvious bad moves, an external oracle checks reality, and the exact outcome is fed back before the next action. The model does not learn from "I tried"; it learns from typed observations.

## Invariants

- Every meaningful attempt has a stable lead key and one typed action before tool use.
- Every pass and cross-pass proof records source/build/artifact provenance. Load `skills/appleworm-pass-provenance/SKILL.md` at cycle start and whenever old evidence, source diffs, generated repros, duplicate suppression, stale negative verdicts, or package readiness are in play. A provenance mismatch is HOLD/retry-later, not a trusted ready/duplicate/non-viable/hard-wall verdict.
- Cheap filters run before expensive or risky work: recall/known-walls/submitted-surface checks, parser reach, sample still decodes, victim exists, entitlement/sandbox baseline, build/syntax, SIP/M2 applicability.
- The oracle is outside the model: `appleworm-mem verify-gate`, `appleworm-mem verify-vm`, an IPS/panic log, dtrace/kernel log, denied-baseline readback, Target Flag audit, compiler/build output, disasm, or package completeness audit.
- When compressing, summarizing, or excerpting bulk tool output for model context, first preserve the complete raw output under the lead workspace or cite the immutable source file, and carry the raw artifact path plus sha256 hash in the action/observation/provenance. A summary or bounded excerpt is navigation, not checker evidence.
- The stop rule is objective and checkable. It names exactly what permits package, pivot, retry-later, or hard-wall. "Until done", "until confident", "keep going", "best effort", and a model's own assessment are invalid stop rules.
- Time/proactive loops must name an objective `progress_marker`: the artifact, counter, typed row, or state delta that must change before the next iteration. If the marker does not change, record the no-change oracle result as a paired observation and stop, pivot, or repair rather than rerunning the same loop.
- Maker/checker separation is mandatory. The maker may propose, mutate, implement, and run the target; the checker must be independent evidence: deterministic command output, disasm, IPS/log/readback, package lint, Target Flag audit, or a checker subagent reviewing produced artifacts. Do not let the same model transcript be the final checker for its own claim.
- Parallelism is bounded by shared state. Run independent read-only/disasm/search tracks in parallel when they do not share mutable host state; serialize PoC execution, VM/device access, package edits, ledger writes for the same lead, and cleanup/release steps. Prefer direct grep/file reads over subagents for simple single-context work.
- Minimal derived change beats generalized prompt churn. Do not add abstractions, config knobs, broad refactors, new skills, or helper files unless the current action and checker require them. Do not hardcode targets/builds/parser lists/offsets/queue rows/evidence names to satisfy one case; derive them from source, diff, runtime enumeration, recall, leases, or typed ledgers, and record provenance.
- Feedback records must explain why the action failed or helped. Reward alone is not feedback.
- A success is not the end of search. Try conversion to a stronger artifact or impact tier: distinct victim, Target Flag when applicable, SIP-on repro, public-API differential, leak-to-secret, or package completeness.
- A wall is not trusted until `push-harder` criteria are satisfied and the failed oracle output is written to memory.

- APPLEWORM source/control-plane ownership is role-specific. Hunt cycles MUST NOT edit or commit `runner/`, `scripts/`, `cmd/`, `internal/`, `skills/`, `docs/`, `config/`, `campaigns/`, canonical Markdown, or build metadata; when a hunter finds such a defect, record exact file/line, root cause, minimal patch shape, and verification command as a `meta-evolve` feedback request or lead-workspace note, then keep git clean. The overseer/self-improvement pass owns those edits; it MUST verify (build/test/doctor/self-audit green) and COMMIT in the same pass. The hunter blast-radius guard reverts/quarantines any hunt-child source edits that violate this contract.
- Variant kernelcache inputs must be architecture-validated before any ready count. On Apple Silicon, `/System/Library/Kernels/kernel` and `/System/Library/KernelCollections/*.kc` can be x86_64 live artifacts; never treat them as macOS arm64e variant inputs unless `file -bL` proves `Mach-O 64-bit arm64/arm64e`. For the live build, prefer decoded `/System/Volumes/Preboot/*/restore/kernelcache.release*` IM4P payloads (`ipsw img4 im4p extract`) or UniversalMac IPSW-extracted kernelcaches, and report an operator stager/metrics patch if x86 symlinks appear under `work/variant-kernel/<build>/`.
- Known ad-hoc App-Sandbox producer-admission fact: `adhoc_app_sandbox_producer_launch=0` is NOT by itself a host-capability verdict, and a `signing-profile` / `session-absent` blocker may never be filed from it. Read the structured `adhoc_app_sandbox_producer_launch_verdict` that `./bin/appleworm-mem admission-scan -kind signing-profile` emits alongside it: `launched` and `container-minted` both prove the sandboxed producer executed (`container-minted` means libsecinit minted the container this run but the in-container marker lost a race, i.e. contention), `deadline` means LaunchServices ACCEPTED the request and nothing was observed inside the deadline, and only `refused` (open(1) itself failed) names an absent host capability. On `deadline`/`container-minted` the correct outcome is a harness/contention repair or a retry under lower load, never a typed resource blocker. Evidence: on runtime-host.example 26A5416b the identical probe answered `launch=0` three times inside one hour at load ~13/12 and `launch=1` from the same host once load fell to ~9.4/12, and each `launch=0` parked `quicklook-security-qlgenerator-oob-read-conversion` at `TARGET_TRIGGER_SENT=0`.

- Known `verify-vm` clone-oracle fact: repeated `utimes(2) Operation not permitted` clone failures are intermittent fleet contention, not proof that the configured lab-resources Tart base is missing, the workspace seatbelt blocks Tart, or `TART_HOME` should be redirected. A direct `verify-vm` smoke can reach the guest and print output when uncontended. Treat new rows with this signature as `transient-infra` and stop re-root-causing those falsified theories; the durable operator patch is to serialize Tart clone/boot in `cmd/appleworm-mem/verifyvm.go` or cap concurrent kernel/verify-vm cycles in the runner. Future measurement: top-recurring-errors should show fewer new `utimes` meta-evolve loops and more kernel rows parking/pivoting until clone serialization lands.

- Known `verify-vm` guest-start fact (measured, runtime-host.example 27.0/26A5425a): a `boot_timeout` is NOT automatically fleet contention. Virtualization.framework mints its per-VM host key against the invoking user's Aqua/GUI session; with no session `tart run` exits rc=1 in under a second with `VZErrorDomain Code=-9` / `Failed to get current host key`, no guest ever starts, `bridge100` never comes up, and bootpd is never asked for a lease. The discriminating oracles are `stat -f '%Su' /dev/console` (must equal the invoking user) and `launchctl print gui/<uid>` (must exit 0); a 118-sample host trace over one full 4m02s `verify-vm -smoke` showed `bridge100=ABSENT` for every sample. That class is deterministic and repeats identically on retry, so `transient-infra` alone is the wrong verdict: the observation must carry `failure_subtype=gui-session` plus `next_action=retry-later`, which is the exact pair `ApplyFeedbackEscalationResourceState` requires to park the lead on the resource instead of re-leasing it. An untyped `boot_timeout` with the free-text next action `fix VM infra` parks nothing. Do not infer this class by substring-matching tart's error text; re-run the two structured oracles.

## Action Record
Variant staging must be autonomous and partial-success tolerant: if `scripts/macos-variant-stage.sh` or `scripts/macos-kernel-stage.sh` stages some builds and one build fails with an `ipsw` usage/availability/timeout blocker, keep the successful stages, record the blocker as a durable learn, and continue the variant refresh on the staged inputs instead of turning the whole pass into a manual task.

Before a non-trivial attempt, write this in notes/worklog or keep it visible in the turn:

```text
APPLEWORM_FEEDBACK_ACTION
lead: <leased slug or stable proposed key>
action_type: brainstorm|diff|static-audit|harness-build|mutation|verify|target-flag|package|meta-evolve
boundary: <victim/delivery/privilege boundary being tested>
target: <binary:function, service, parser, or package>
input: <file/corpus seed/field/PoC command/change>
cheap_filter: <fast rejection test before expensive run>
oracle: <external checker that decides reality>
expected_artifact: <IPS/log/readback/FLAG/completeness/output>
provenance: <source_rev/build/artifact hashes; exact string, not prose>
stop_rule: <what result permits package, pivot, or hard-wall>
progress_marker: <for time/proactive loops: artifact/counter/typed row/state delta that must change before next iteration>
```

The visible loop state for the same action must also name:

```text
APPLEWORM_LOOP_STATE
lead: <same stable key>
lease: <leased key or NONE for overseer/source-only work>
objective: <single concrete outcome for this loop>
loop_kind: <turn|goal|time|proactive>
loop_trigger: <user-prompt|lease|timer|schedule|event|feedback-row|resource-delta>
stage: <brainstorm|diff|reach|harness|verify|convert|package|meta-evolve>
next_action: <one tool-backed action, not a general plan>
progress_marker: <artifact/counter/typed row/state delta expected to change, or NONE for one-shot turn/goal work>
maker: <hunter|overseer|subagent name responsible for producing the artifact>
checker: <deterministic oracle or checker subagent that did not produce the artifact>
parallel_group: <serial|readonly:<group>|mutates:<vm/device/package/lead>>
cleanup_release: <lease release, cleanup trap, package status update, or NONE>
```

Keep this state in the turn, lead notes, or the feedback action input. Use `turn` or `goal` for one-shot exploration and source repair; reserve `time` or `proactive` for loops driven by an explicit schedule, event, feedback row, or resource delta, and give those loops a per-run exit condition plus `-progress-marker`. If the action's `stop_rule`, `progress_marker`, checker, trigger, or cleanup/release action is vague, repair that before running target code.

## Agentic Review Lane Packets

Before expensive or host-mutating verification (`verify-vm`, hardware/device run, on-target PoC, Target Flag conversion, package mutation), the lead must carry the AVDH-style packet chain below, either as `huntLog` events or embedded verbatim in the feedback action. Missing packets are retry/enrichment state, not negative evidence. Packet completeness only admits verification; Gate 0 still requires a real runtime artifact.

```text
APPLEWORM_REVIEW_LANE
threat_model/recorded:
  lead: <stable key>
  boundary: <delivery/privilege boundary>
  victim: <distinct Apple process/service/consumer>
  attacker_input: <field/file/frame/message/object>
  expected_gate0_artifact: <IPS/log/readback/FLAG>
  provenance: <source_rev + target_build + hashes>
entrypoint/discovered:
  entrypoint_type: <xpc|mach|iokit|quicklook|spotlight|hardware-descriptor|network-daemon|app-bundle|...>
  entrypoint: <binary:function/selector/listener/handler>
  attacker_input_path: <how input reaches it>
context/enriched:
  caller_chain: <2+ frames or explicit HOLD if not memory-safety>
  sink_candidates: <copy/store/alloc/loop/policy sink>
  sanitizer_context: <bounds/auth/entitlement checks present/missing>
  source_or_disasm_anchor: <binary:function@offset or source rev>
  known_fp_refs: <false_positive ledger refs or NONE>
  skills: <loaded skill names>
hypothesis/generated:
  bug_class: <class>
  trusted_field: <name + offset + mutation strategy when applicable>
  cheap_filter: <fast check before expensive run>
  oracle: <external checker>
  expected_artifact: <artifact>
  reject_if: <self-harness/static-only/stale/no-victim/etc.>
hypothesis/validated:
  validator_role: <reachability-checker|dataflow-checker|gate0-checker|redteam-checker>
  verdict: <admit-verification|disprove|reject|hold>
  evidence_refs: <files/commands>
  admits_verification: <true|false>
  gate0_ready: <true only with a real Gate-0 artifact>
```

Do not schedule VM/device/PoC/package mutation from "model confidence" or a prose-only lead note. Keep cheap read-only/disasm enrichment parallel when independent, then serialize shared mutation once a validated packet admits it.

Preferred durable command:

```sh
./bin/appleworm-mem feedback action -lead <slug> -action-type <type> -boundary "<boundary>" -target "<binary:function-or-service>" -input "<input/command>" -cheap-filter "<fast gate>" -oracle "<external checker>" -expected-artifact "<artifact>" -provenance "<source/build/artifact identity>" -stop-rule "<stop rule>" -progress-marker "<artifact/counter/typed row/state delta for time/proactive loops, or omit for turn/goal>"
```

**Witness-driven fuzzing example** (symbolic/concolic witness → structure-preserving corpus):

```text
APPLEWORM_FEEDBACK_ACTION
lead: appleh264sw-counted-store
action_type: mutation
boundary: VTDecoderXPCService via QuickLook movie thumbnail
boundary: AppleH264SW bundle counted store at [x0+0x74]
target: /System/Library/Video/Plug-Ins/AppleH264SW.bundle/Contents/MacOS/AppleH264SW
input: appleworm-fuzz -format mp4 -batch 1500 -witness symqemu_witness.h264 -witness-fields 0x4c -witness-hint count -witness-length 4
cheap_filter: witness file decodes in in-process harness and field offset matches disasm [x0+0x74]
oracle: appleworm-fuzz RunFuzzBatch returns outcome=crashed with procName=VTDecoderXPCService
expected_artifact: IPS with faulting fn in AppleH264SW and FAR in mapped/tagged memory
provenance: build=26.5.2_25F84, source=dyld DSC+on-disk bundle, witness=SymQEMU 0.4.2 lifted LLVM IR
stop_rule: distinct-victim OOB write confirmed, else record witness-not-reproducible and pivot
```

Keep the action constrained. If it has several independent hypotheses, split it into separate actions so feedback can isolate the cause. Capture the printed `id=...`; pass that same ID to the observation.

Examples of invalid action shapes:

- `stop_rule="keep trying until it works"` — replace with the exact artifact, failed oracle, or hard-wall fields that end the action.
- One action that says "audit all parsers" — split by leaf, boundary, or coverage cell so feedback identifies which hypothesis failed.
- A helper subagent that both builds a PoC and declares it exploitable — require deterministic evidence or an independent checker review of the produced artifact.
- A source change that adds a generic orchestrator, config surface, or new skill for a one-off repair — make the smallest rule/source edit that the checker can verify.
- A target list copied from memory prose — derive current targets from recall, queue rows, source/diff bytes, or runtime enumeration.

## Observation Record

After the oracle returns, reduce it to one record and write memory:

```text
APPLEWORM_FEEDBACK_OBSERVATION
lead: <same key>
outcome: invalid|illegal|runnable|parsed|rejected|crashed|flagged|leaked|quarantined|wall
oracle_result: <one-line exact result>
artifact: <path or NONE>
failure_class: invalid-command|format-gate|legality-wall|reachability-wall|no-distinct-victim|self-boundary|sip-artifact|target-flag-provenance|public-api-differential|transient-infra|stale-evidence|not-apple|submitted-duplicate|witness-not-reproducible|none
failure_subtype: optional typed refinement, e.g. tart-vm|gui-session|signing-profile|hardware-absent|producer-absent|prerequisite-missing|external-admission|host-policy
next_action: extend|modify|revoke|reorder|convert|package|suppress|pivot|retry-later
provenance: <same source/build/artifact identity as the action; observations inherit when omitted>
memory_write: <exact appleworm-mem observe/learn/intervene command>
```

Preferred durable command:

```sh
./bin/appleworm-mem feedback observation -id <action-id> -lead <slug> -outcome <outcome> -oracle-result "<exact result>" -artifact "<path-or-NONE>" -failure-class <class> -next-action <action> -provenance "<source/build/artifact identity>" -memory-write "<exact observe/learn/intervene command>"
```

For pre-target `retry-later` blockers, include structured `-failure-subtype` so queue gates do not parse prose: use `hardware-absent`, `producer-absent`, `prerequisite-missing`, `consumer-absent`, `session-absent`, `gui-session`, `device-absent`, `companion-absent`, `signing-profile`, `external-admission`, `tart-vm`, or `host-policy` as appropriate.

`signing-profile` has a hard precondition. A LOCAL macOS App-Sandbox producer needs no Developer ID: an ad-hoc `codesign --force --sign - --entitlements sandbox.entitlements --timestamp=none Probe.app` bundle carrying `com.apple.security.app-sandbox` mints and enforces a real container (launch with `open [-n] Probe.app`; direct exec SIGTRAPs). `security find-identity` returning `0 valid identities` is therefore NOT a blocker for that harness, and a cheap_filter demanding "at least one valid signing identity" is a self-imposed false gate that parks the lead on a resource it never needed.

Before writing `failure_subtype=signing-profile`, run the structured probe and read its verdict:

```sh
./bin/appleworm-mem admission-scan -kind signing-profile | grep -E '^(valid_signing_identity_count|adhoc_app_sandbox_producer)'
```

- `adhoc_app_sandbox_producer=1` -> `signing-profile` is NOT admissible. Build the producer ad-hoc and continue to the target.
- `adhoc_app_sandbox_producer_launch=1` -> LaunchServices already EXECUTES an ad-hoc App-Sandbox bundle on this host and mints its container. A producer that still does not run is a HARNESS DEFECT to repair, not a host blocker: `consumer-absent`, `session-absent`, and `signing-profile` are all inadmissible for it, and the correct typed outcome is `invalid-command` with the failing command plus the next repair, not `transient-infra` / `retry-later`.
- The measured-good producer shape (re-verified by the probe every `admission-watch` run; the probe prints the exact recipe in `adhoc_app_sandbox_producer_launch_detail`):
  1. bundle main executable must be a Mach-O (a script cannot carry entitlements); `codesign --force --sign - --entitlements sandbox.entitlements --timestamp=none Probe.app`.
  2. launch with `/usr/bin/open -g -n /abs/path/Probe.app --args ...` — never wrap it in `verify-gate` (it backgrounds/SIGTERMs the app before it writes anything) and never direct-exec the signed binary (SIGTRAP in `_libsecinit_appsandbox`).
  3. the producer writes its marker under `$HOME`, which IS the container `Data` dir; writing to any other absolute path is denied by the sandbox and looks identical to "the app never ran".
  4. poll the container marker for at least ~10s and `fflush` after every line; `OPEN_RC=0` alone is never admission evidence, and `open -W` does not block on `LSBackgroundOnly` apps.
- Only a genuinely profile-backed requirement (a restricted/profile-backed entitlement such as `application-identifier`, a device install, or distribution) may be typed `signing-profile`, and the observation must name that requirement.

Use existing memory commands, do not invent a new store:

- Attempt result: `./bin/appleworm-mem observe -lead <slug> -surface <s> -strategy <x> -outcome <parsed|rejected|crashed|flagged|leaked> -note "<exact gate/oracle result>"`
- Durable heuristic: `./bin/appleworm-mem learn -surface <s> -claim "<why this action failed/helped and how to steer next time>"`
- Validated heuristic only when backed by runtime artifact: add `-validated`.
- Self-improvement: `./bin/appleworm-mem intervene -tier <soft|skill|loop|model> -scope "<win-class-or-surface>" -change "<action, oracle, observed effect expected>"`

## Adaptation Rules

- `invalid-command`: fix syntax/schema first; do not spend target runtime.
- `invalid-command` from stateful instrumentation (`launchctl debug`, suspended launch,
  debugger injection, tracing): treat setup and teardown as one command contract. Run a
  non-interactive privilege preflight, register cleanup before arming state, and make the
  cheap oracle prove the target can be armed again after the run. A target return code is
  not a repaired harness if stale debug state makes the next run fail before target launch.
  The target bootstrap and target trigger must also be separable: bootstrap or suspend the
  victim, wait for an explicit observer-ready marker (breakpoints/tracing/crash watcher
  installed), and only then release or send the trigger. Starting a one-shot harness and
  attaching after its target dispatch has begun is `invalid-command`, even when the target
  later returns a plausible status; rebuild the harness with a ready/pause handshake or a
  separate trigger process before learning anything about the target.
- `format-gate`: mutate structure-preserving from a decoding seed; record the field that killed parsing.
- `legality-wall`: revoke or reorder one component and re-run the cheap filter before calling it dead.
- `reachability-wall`: change boundary, victim, or entrypoint; static call graph alone is not reach.
- `no-distinct-victim` or `self-boundary`: harness is only root-cause evidence. Build the real consumer path before any ready claim.
- `target-flag-provenance`: treat `FLAG_CAPTURED` as HOLD until apple-target-flags audit passes full provenance.
- `public-api-differential`: if public API or same-privilege baseline gets same data/effect, suppress this exact strategy.
- `stale-evidence`: re-run on the current source/build/artifact identity. Do not mark duplicate, false-positive, non-viable, verified, package-ready, or hard-wall from stale evidence.
- `transient-infra`: release the lease, record retry-later, and do not burn the lead as negative.
- `witness-not-reproducible`: the symbolic/concolic witness does not decode, the anchored field offset is wrong, or the witness crashes only the harness. Re-derive the field from fresh disasm, validate the witness against a real decoder, or pivot to a different boundary before calling the surface dead.
- `crashed|flagged|leaked`: keep exploring conversion until Gate 0/0b and package checks are stronger or a `push-harder` hard wall exists.

## Best-of-N Discipline

Borrow the autoscheduler habit: a single run is evidence, not proof of the best reachable artifact. For high-value primitives, run a small best-of-N conversion pass:

1. Baseline artifact: what fired, in which process, on what build.
2. Boundary strengthening: distinct victim/default runtime/SIP-on or SIP-independent baseline.
3. Impact strengthening: Target Flag, leak-to-secret, write-to-state, sandbox denied-baseline, or root/kernel reach.
4. Variant isolation: revoke or modify one component to identify minimal necessary cause.
5. Package audit: map every claim to exactly one evidence file.

Stop only when the stronger path is packaged, or the failed oracle output plus alternate shaping proves a hard wall under `push-harder`.

## Meta-Evolution

For overseer changes, the action is the proposed loop/skill/memory change and the oracle is later `appleworm-mem effect`, package audit, loop health, or a reprobe. Do not evolve on vibes. If the change cannot name the observed failure it should prevent and the measurement that will judge it, do nothing.
