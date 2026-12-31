---
name: defect-diagnosis
description: "Find a bug's root cause and fix it. Load before reading logs or code. Triggers: debug, 报错, 测试挂了, CI 失败, 线上问题, 接口变慢, CPU 飙高, 白屏, 复现, 找根因, 核实 AI 说的原因."
---

# Defect Diagnosis

Find what caused the failure and prove it, fix the place that owns it, and make the next one fail loudly. Two mistakes cost the most: stating a cause nobody tested, and reporting "cause unknown" while a check that would find it is still available.

- Code/test changes require self-checks; invoke `code-review` automatically before completion.

## Settings Files

What a tool prints goes to the model provider, also in the code review; tell the reviewer.

- List folders first and read source files by name: a loop, `*` or `grep -r` prints settings files too.
- For `.env`, credentials and other files that may hold passwords, you must run `python3 <this skill's directory>/scripts/show_settings.py FILE...` instead of opening them or using `cat`, `grep`, `diff` or `od`. Pipe `env` into it. It hides each value but shows its length, fingerprint and spaces around it.
- Print a value only when its name shows it holds no secret, such as a port; of a URL, only scheme, host and port.
- Do correct a wrong value there, with a short Python script: the edit tool prints the lines around it.

## When The Cause Is Found

A cause is proven only when all four hold. Until then call it a `hypothesis` and keep working.

1. **It switches the failure on and off.** Create only the suspected condition and the same failure appears; remove only that condition and it disappears. For a run that cannot be repeated, its own records show something only this cause produces. A green rerun, a reading of the code, or a fix that turned the test green does not show this.
2. **It accounts for the whole failure**: every reported symptom, its size, why it started when it did, and why it hits only these cases. If it explains half of a slowdown or two of three failures, another cause remains.
3. **It says what is wrong, not only what happened**: which code, config or data breaks which contract, so the fix also covers related failures.
4. **Its other effects are checked.** The same mechanism often does damage nobody reported: wrong data saved without an error, records lost, another caller hit. Look for it and tell the user what to check or repair.

**Then fix it now (Phase B), also when the question was only "can I merge?" or "was anything affected?". A suggested follow-up fix leaves the defect open. Every user limit and gate listed there stops the step it covers.**

"Flaky", "load", "timing", "environment", "infra", "it was like that before", the slowest stage and the line that threw all describe the failure. None is a cause: ask what in the code, config or data lets that condition break it.

## Keep Going Until It Is Found

A question about the cause that your access can answer is your next step, not a line in the report.

| What stopped you | Next step |
| --- | --- |
| It passes on rerun, or passes alone | The rerun removed the trigger. Put the failing run's conditions back; see Intermittent below. |
| The log does not say why | Log the swallowed error and the values there, redacted as in Phase A.2, then reproduce it on a synthetic target. Keep any logging that would explain the next occurrence. |
| The logs or data from that run are gone | Rebuild the case from the code and inputs, look for other copies, and close the logging gap. |
| A query, search or command failed, or returned nothing and you have not confirmed it covers the case | You have not read that source; it is not a sign of health. Fix the query or use another source you may read. |
| A device, service, tool or permission seems unavailable | Try it within the Phase A.1 safety preflight, then remediate. Only an actual refusal or failure counts; never work around a refused permission. |
| It looks old, or like another team's or the platform's problem | Diagnose as far as your access reaches. Who owns the fix is settled after the cause is known. |
| You know where the time or the errors are | That is a location. Ask why that part got worse, and which change did it. |

Hand it back without a proven cause only when access was actually refused, the only probes left are unsafe, the user limited the work, or bounded attempts ended under Convergence Control. Then send the handoff packet described there, plus the likely cause marked as a hypothesis, the one check that would settle it, and any instrumentation in place. Waiting for the next occurrence needs the severity gate there.

## Two Kinds That Get Closed Too Early

**Intermittent failures**

- Read the failing run first: the assertion or error, then its conditions (what ran beside it, order, machine type and resources, frequency, timing, data shape).
- Rerun N times and record the pass/fail ratio before calling a failure flaky: one that fails 100% of the time is deterministic. The ratio says how often it fails, never why.
- List what the code or test assumes without checking: this finishes first, that name is unique, the file is complete once it exists.
- Force the suspected order: a delay in the suspected gap, the pieces run at the same moment, less CPU, a fixed seed. Get the same failure, fix it, then pass under the same forced condition.
- Decide from the contract whether the product or the test is wrong. A longer wait, a retry or a rerun is a fix only when the contract says to wait or retry; otherwise it hides the defect.

**Slower, costlier or worse than before**

- Measure the good and the bad version the same way, split the total by stage, and follow the largest difference.
- Find what changed: commits, config, dependencies, data volume. Switch one change at a time and measure it, including the one meant to help.
- Check that the parts explain the whole gap; parallel or interacting causes may show only when undone together. After the fix compare with the last good number, not the bad one; a remaining gap is another cause.

## Non-Negotiable Rules

- Required failures, including inherited debt: diagnose, safely repair and rerun that check before handoff. Read [repair-before-handoff](../product-rd-workflow/references/refactoring-discipline.md#responding-to-quality-gates). Successful workarounds never close defects.
- Do not delete, comment out, or weaken a failing test just to make the suite pass.
- Do not call a workaround the fix unless the owner explicitly accepts the tradeoff and residual risk is recorded.
- No broad refactoring while the cause is unknown.
- Do not stop at "this line was wrong" when the defect reveals a missing contract, guardrail, test, review check, or skill rule.
- Do not state or act on a root-cause verdict, even as a confident aside, before you have read the failing component's own evidence yourself: the assertion diff for a test, the stack or exception for a crash, the trace or log slice for a production symptom, source only when it is itself the failing artifact. This applies to your own analysis too. Until then name the evidence that would confirm or reject it, and do not go on to choosing or applying a *fix* or handing the user a decision or tradeoff that rests on the cause. While a falsifying check is runnable, run it before asking anyone to choose.
- Mitigation is exempt: where you are authorized, you may roll back, flag off or shed traffic at once while the cause stays marked unknown. Save the logs and state it would destroy first.

## Phase A: Diagnose

1. Reproduce.
   - Record exact steps, inputs, environment, command, config, and observed failure.
   - Prefer a failing test, trace, payload, or smallest runnable reproduction. Check that it fails with the reported symptom, not merely that something fails, and that it covers every part of the report.
   - A production symptom that cannot be re-triggered in place is not blocked on reproduction: diagnose from the failing run's own telemetry (step 4). Race or deadlock evidence may stay suggestive, but the cause still needs a falsifying probe before any fix.
   - **Before declaring a bug non-reproducible, or an environment, service, tool or dataset "unavailable" or "blocked", run the normal remediation for that layer first.** Start the service, emulator, container or dependency and wait for readiness; run the repo setup or fixture/seed script; restart the client daemon; provision or refresh the test data; or try a *different* reproduction strategy (smaller or adversarial input, another transport or endpoint, added tracing, a forced interleaving or race detector for a concurrency bug). Record `can't-reproduce`, `unavailable` or `blocked` only **after** that bounded remediation fails, with the command evidence, the residual risk, and the next concrete unblock action. A claim with no attempt behind it is `pending`, not a closed defect.
     - Remediation attempts are *bounded* by the same frame-change and escalation rules as hypotheses: after repeated failed attempts stop inventing new strategies, escalate with a handoff packet, and keep the defect open under an owner.
     - **Safety preflight for any mutating remediation** (setup, fixture, seed, data refresh, daemon restart, or a `docker compose up`-style stack start): first prove the target endpoint, credential, and namespace are synthetic and disposable, never a live, prod or shared DB, API, token, or environment, and disable or isolate any side-effecting consumers, webhooks, or scheduled jobs the start would wake (they can process real queued events or reconnect to shared staging). If you cannot confirm the target is safe, the remediation is itself `blocked`.

2. Isolate.
   - Narrow by layer (product logic, contract mapping, persistence, cache, async processing, dependency, runtime config, release state, test setup), recent change, data shape, permission, timing, or environment, using minimal reproduction, binary search, feature flags, dependency substitution, or generated-file drift checks.
   - **For a failing test, read the actual assertion error (Expected/Actual) and the failing test body FIRST**, before diagnosing flakiness, concurrency, shared state, mock setup, or external dependencies. A passing/failing count, a debug log line, or "passes in isolation, fails in suite" is a symptom, not the assertion evidence. Confirm the test's network and dependency boundary by reading its setup (e.g. whether it is already mocked), not by inferring from logs.
   - If the failure appears only in tests or CI, classify the test evidence before changing code: deterministic assertion, fixed external data, live infrastructure, random/log-only behavior, long sleep, allow-failure gate, generated/vendor test, or deploy/build-only pipeline.
   - **A red CI pipeline/job is not by itself a code/dependency defect: read the failing job's own trace (not the red/green summary) and classify the cause before touching code** as a trigger-variant artifact, a retriable infra flake, a deterministic non-code infra fault, or a genuine code/dependency failure, using the checks in `references/diagnosis-playbook.md` (Red CI cause classes) before disowning it.
   - **`git bisect` is the default binary-search tool when the failure is a regression with a known-good and known-bad commit**.
     - Script exit codes: **0 = good; any non-zero exit in 1..127 except 125 = bad; 125 = untestable (skip)**. Emit 125 ONLY when the commit cannot be built or prepared (`make || exit 125`), never when the test fails.
     - **The script must be deterministic**: a flaky reproduction makes bisect converge on the wrong commit. Fix the script first (loop N times, assert ≥M failures, then exit 1) or switch to logging/tracing diagnosis.
     - Do not bisect the whole history when evidence confines the cause to known paths: `git bisect start <bad> <good>... -- <paths>` narrows by path and by every known-good commit. If the restricted search finds no reproducing commit, rerun over the full range: dependency, generator, build-config, or schema changes can sit outside those paths. Merge regressions, slowdowns and handing off a half-finished search: `references/diagnosis-playbook.md`; stack-specific script idioms: the stack dev skills.
   - **With no orderable or partitionable axis (commit, input, dependency version, config, dataset) that has a reliable good/bad predicate, compare against a known-working analog**: a passing sibling test, the same operation on another service, a last-good build, env or config. First verify the analog really passes and has the same contract, then enumerate *every* difference, however small.
   - For build or release-tool failures, reduce the failing command to the smallest responsible tool before editing application code.
   - **A multi-component failure (client → service → store) must be localized to one boundary in a single instrumented run when the chain can be re-run safely and every boundary is reachable, before hypotheses fan out**: log allowlisted, redacted metadata at each boundary (ids, sizes, status codes, field presence, config keys received), never raw bodies, headers, secrets, PII, or env/config values (see Settings Files); run once, find the first wrong boundary, then hypothesize inside that component only. When the chain is historical, partially observable, or unsafe to instrument, use the telemetry path (step 4), partial boundary evidence, or layer narrowing and record the visibility gap.
   - **A wrong value must be traced upstream to the first point where it became wrong**. The fix lands there when that point is owned and changeable; validation at the observation point is then defence in depth, never the fix. When it sits in an external or unchangeable producer, record the upstream cause and enforce the contract at the nearest owned boundary.
   - **A test that passes alone and fails in the suite must be bisected over the tests that run before it**, only for a failure that reproduces on every run under a fixed serial order (parallel or intermittent failures keep the failing schedule and validate each kept or dropped subset over repeated runs, or route to concurrency diagnosis): halve the preceding set in order and keep a failing half; when neither half fails alone, remove one chunk at a time and keep the reduced set whenever the failure persists without that chunk, then halve the chunk size and repeat until every remaining chunk is needed (a minimal ordered polluting subsequence) or the shared fixture/state is found. The same reduction isolates a failing input, config, or dataset when no commit range exists.

3. Hypothesize.
   - For each concrete cause, define the expected observation if it is true **and the observation that would falsify it**, then go get the falsifying one first. A search hit, a log line, or a plausible implementation detail proves the text EXISTS, not that it RAN on the failing path, and watching the suspected code execute rules out non-execution and nothing else. Run it on the failing path for an observation only THAT cause predicts, or build a paired control differing in exactly ONE variable, with every other precondition of the check equal on both sides.
   - Until a check that could have falsified the cause has run without doing so, it stays a `hypothesis`: it must not become the basis of a fix, nor enter a commit/MR body, a durable note, or a report as the cause.
   - Probes stay inside existing sandbox and permission limits: non-destructive, synthetic targets, no production or live credentials, no permission-boundary bypass. Where no safe probe exists the cause stays a `hypothesis`; never upgrade it by running an unsafe one.
   - **Probe order must be decided by discriminating power, then cost, then risk, never by which hypothesis came to mind first**: safety is a filter, not a rank. Drop unsafe probes, then rank by alternatives ruled out per unit of cost, and break ties by likelihood, then residual risk. An active probe that changes the system (more resources, verbose logging, shifted traffic) can change the next observation: record each such change and revert it before the next probe.
   - **The hypothesis log must be kept inside the loop, not written at closeout**: each hypothesis with its prediction, falsifier, probe (cost, side effects), and result. Check a new hypothesis against the recorded observations before it costs a probe; a rejected class is never re-tested under a new name.

4. Instrument.
   - Add targeted logs, assertions, traces, metrics, local probes, or debugger breakpoints. Keep them narrow, never use a trace or request id as a metric label, and remove or downgrade temporary noise before finishing.
   - **A hypothesis about a runtime value or state must be settled by observing it** (breakpoint, print, assertion, or a trace attribute at the exact point), not by inferring it from the code.
   - **When the failure is observable in production telemetry, start from the bad metric or alert and walk back through traces, not from the application code reading bottom-up**: alert, dashboard, an exemplar trace from the spike, its span tree (which downstream call, timing, attributes), logs by the shared trace-id, then a hypothesis. Pipelines, dashboards and alert routing belong to `platform-observability`.
   - **An AI assistant generates hypotheses by default; it never delivers the root-cause verdict.** Ask it for ranked hypotheses with the commands that would test each, then run them and read the actual output.
     - (a) Record the prompt and the output with the diagnosis evidence. (b) Whoever ran the verification commands and read their output owns the final verdict, the regression test and the prevention routing; a cause proposed by any model, including your own analysis, stays a hypothesis until then. (c) Never let an assistant apply a fix without first writing or strengthening a regression test that fails before the fix and passes after; "I fixed it" is not verification.
     - (d) **Sanitize before the error leaves the trust boundary.** Before pasting a stack trace, log, failing-test output, query or trace JSON to an *external* assistant or searching it on the public web, strip internal hostnames, IPs, internal URLs/paths, raw SQL and query bodies, customer data / PII, secrets / tokens, env values, and proprietary identifiers; send only the generic error class plus framework/version, and search the error category, not the raw message. A self-hosted / in-VPC assistant under a no-retention, no-training contract may receive more *diagnostic context*, but secrets / tokens, customer data / PII, request/response bodies, headers, env values, and credential-bearing variable values are minimized regardless of channel. If an error cannot be safely sanitized, do not send it externally; diagnose from local evidence. The record kept under (a) follows Phase B "Record evidence".

5. Verify cause.
   - Prove the cause with evidence, against all four points of When The Cause Is Found.
   - **A diagnosis justifies a fix only when it explains both causality and incorrectness**: how the defect produced this failure on the failing path, and why that code, data, or config is wrong against its contract. A change that makes the failure disappear without the second half is a symptom patch; a genuine defect that cannot be linked to this failure is a different bug: record it, never ship it as this cause.
   - Report query/lookup evidence by cardinality: a data query, log search, or identity resolution that returns 0, 1, or N matches reports each of those outcomes distinctly; never silently take the first row of N, and never treat 0 rows as "no evidence collected" (an empty result over a named scope IS evidence: record which scopes matched and which were empty). A zero failure count says something only after the scope's exposure is confirmed: the path was live and exercised in that window.
   - When the cause is environment/toolchain state, prove it from the tool that owns that state (compiler, generator, runtime registry, dependency resolver, destination platform), not only from the high-level wrapper.
   - If disproven, return to hypotheses instead of guessing. Separate symptom, immediate cause, contributing factors, and prevention.

## Convergence Control And Escalation

- **Frame-change-or-escalate (three-strike).** Count evidence-backed rejected hypotheses within the same frame (same layer, evidence source, and reproduction). After about three, pause to reassess; this is not a cap. Continue in the same frame only when the next hypothesis is materially new, has a distinct falsifier, and rests on new or deeper evidence; otherwise record a material frame change (new reproduction, layer, independent evidence source, owning invariant, or a tool that exposes new evidence rather than re-reading the same signal) or escalate. Rephrasing the same class, swapping tools that observe the same evidence, or renaming owners does not reset the count.
- **Escalation does not close the defect.** Handoff, "instrument and wait", or re-scope leaves the defect OPEN; it never waives the verified cause, fresh verification, or regression evidence before any fix is accepted. A handoff packet carries: symptom, reproduction, rejected hypotheses with evidence, current mitigation, next owner, and the open verification/regression obligations.
- **"Instrument and wait" needs a severity gate.** It is acceptable only with an explicit classification: no plausible user, data-integrity, security, compliance, or SLA impact; mitigation is not applicable or would be riskier; an owner accepts observe-only; and an alert + timeout + owner are recorded. Unknown or latent-uncertain severity defaults to mitigate/escalate, not wait.

## Phase B: Fix And Verify

Every failure or diagnosis task includes this phase. Once the cause is verified, fix, test, review, push the branch and open or update the MR/PR to the repository's development target in the same delivery. "You only asked me to investigate" does not remove authority, and a "read-only" note on one step of a handoff binds that step only.

- Every explicit user limit and existing gate must still stop the step it covers (per session-policy), for example diagnosis only (只查 / 先别改), no push at all, cost or run caps, repository confirm-first areas, the shared-gate route, destructive actions, purchases, merge, deploy or production steps.

1. Scope the fix, then make the smallest correct change covering it.
   - Mitigate live impact first. State the broken rule as the outcome its user needs, not this trigger. Before choosing a fix, search every reader, writer and trigger on that outcome's path or sharing the proven cause (not independent implementations), and read the area's earlier fixes (`git log`, cited plans). Look for places with the same role or dependency, not only similar code. Record both; if defects recur in the area, check for a structural cause.
   - Design for every place found; landing may be split. Leave one out only with code evidence that it does not break, never by calling it a separate defect or next slice. Record a place you may not access as unresolved and still ship the safe in-scope fix.
   - **After two fixes to the same judgement (heuristic, inferred state, limit), or when each fix moves the problem elsewhere, stop patching and trace to the layer that owns the broken rule. Replace what a judgement relies on with a fact that layer can record, not one derived from the same signal; enforce a race or missing guarantee there directly.** Suggested fixes and earlier rejections are options. Past this point, add another condition only with evidence that the owning layer can do neither; one failed candidate is not that evidence.
   - Preserve contracts unless the task explicitly requires a contract change.
   - Storing a new form in an existing field (keyword, unit, enum member, variant) changes its contract: first give each reader a disposition; one that cannot interpret it reports unknown, never the absence default, unless its contract defines rejection or a safe fallback. If one reader mishandled such a form, check the others. Rule: `product-rd-workflow/references/refactoring-discipline.md`.
   - If the minimal fix would change a shared deterministic gate/verifier (workspace verifier, conformance/contract-coverage script, status-source validator, CI harness, continuation-state checker) or shared/cross-repo contract/status/version/release/compatibility semantics, in a named surface or in code, generated artifacts, config, or scripts, stop before editing and route the fix through `product-rd-workflow`'s shared-gate classification (its *Enforce quality gates* step). Diagnosis still owns the verified cause and regression test; that handoff governs only how the fix lands.
   - Keep unrelated cleanup separate.

2. Add regression evidence.
   - Add or update a test that would have caught the defect when feasible.
   - Prefer a test that fails before the fix and passes after the fix.
   - A passing reproduction alone is weak proof of a correct fix: also test the related cases the broken rule covers, and that behavior meant to stay did not change.
   - Do not treat a random, log-only, sleep-heavy, or live-data script as sufficient regression evidence unless it is explicitly marked as a manual/integration probe and paired with a deterministic check.
   - Run narrow verification first, then broader affected tests based on risk.

3. Record evidence.
   - Do not claim the defect is fixed until fresh verification has been run and read.
   - Tell the user first whether it is fixed, then the cause in plain words, what was already affected, and anything they must still do. If the cause contradicts something they told you, say so and show the evidence.
   - Record: symptom and reproduction; proven cause and rejected hypotheses; fix summary; verification command/result; regression test or why it was not feasible.
   - **Sanitize evidence that is persisted or shared.** Any diagnosis evidence copied to a ticket, MR, repo-local file, or shared doc (repro inputs, env/config, commands, request/response headers and bodies, logs, verification output, AI-assist transcripts) is minimized and redacted first of the *same categories* Phase A.4 (d) strips before an external send, plus config values and any credential-bearing value. Raw unredacted repro artifacts live only in an access-controlled incident store with a retention rule, referenced by link, never pasted into shared diagnosis evidence.

## Phase C: Root Cause And Prevention

Run 5 Whys after the immediate defect is understood: why did the observable failure happen; why did that code/data/config condition exist; why did tests, review, monitoring, or runtime checks miss it; why was the contract, workflow, or assumption unclear; what durable prevention changes future behavior?

Stop when the answer points to a reusable prevention mechanism, not when it only names the broken code. Reject disguised non-causes: "developer was careless / didn't follow the rule / will be more careful next time" names the human's diligence, not the mechanism. When a control that was *expected* to catch this (test, check, review, CI, lint, type, contract, runbook) existed but did not fire, and the failure would recur for others, the next why is "why did no trigger/gate make that control fire", and the prevention is the mechanism that fires next time (a failing-first regression test, CI check, lint, type or contract). A genuine one-off low-risk human slip that an existing check already caught may stop at "no shared change needed", but never at "try harder next time".

Scale the depth to defect **complexity**, not only to user-visible status, and record the **complexity verdict** (`simple` / `complex` + which trigger fired) in the evidence:

- **Simple deterministic non-incident**: one local cause plus one regression/control fully explains the defect (test caught it, dev fixed it, no user impact). The linear 5 Whys is sufficient.
- **Complex defect**: intermittent/flaky/racy, multi-component, repeated/recurring, required a Phase-A frame change, spans more than one Diagnosis Playbook lens (or the test layer is itself causal), or more than one expected control failed. **Widen before deepening, even with no user-visible impact**: enumerate the contributing factors across the playbook lenses (contract / state / time / dependency / runtime / test / human-agent workflow), separate the immediate cause from the enabling conditions assuming right intent given the information available at the time, counterfactually rank the primary cause against the failed secondary controls, then close each failed layer and route prevention for each.

For incident-class defects (production outage, data corruption, security event) add:

- **Blameless postmortem**: assume everyone acted in good faith; extract systemic prevention, not individual fault.
- **Swiss Cheese model**: list which defense layers had a hole this time and close it at MULTIPLE layers.

Reserve the **formal postmortem ceremony** (timeline / impact / action items with owners + due dates) for incidents with user-visible or business-visible impact, and for this class:

- **A defect that escaped into a merged change, a release, or a user must get a written postmortem when all three hold: subtle, systemic, costly to rediscover.** *Subtle*: a careful engineer would re-derive the mechanism the hard way. *Systemic*: it escaped through a gap in tests, tooling, or conventions, not a one-off typo. *Costly*: it burned real debugging time and would again. Below all three **and** with no user-visible or business-visible impact, only the write-up is waived; the simple-vs-complex depth rules still apply in full. "Just a typo" never exempts an impacted incident.
- **The write-up must open with a thirty-second executive summary** (what broke, the root cause in plain terms, why it escaped, the durable lesson); it must link the guardrails it produced (tests, rules, runbooks, decision records).

## Prevention Routing

- Product workflow issue -> `product-rd-workflow`.
- Go, Python, or Node.js/TypeScript backend, AI-service host, worker, SDK/package, or batch-job architecture issue -> `software-architecture`.
- Go backend implementation, testing, codegen, DB, Redis, MQ, or protobuf issue -> `go-microservice-dev`.
- Python implementation, pytest, packaging, schema, ORM/migration, Redis, queue, async, or service-wiring issue -> `python-service-dev`.
- Node.js implementation, runtime/module/type path, package-manager or lockfile, async lifecycle, stream, worker, outbound-client, or `node:test`/runner issue -> `nodejs-service-dev`. A Node.js architecture or service-boundary issue -> `software-architecture` plus the relevant `platform-*` owner; it must not be filed under the Go or Python stack defaults.
- TypeScript type-check, compiler, module-resolution, or declaration issue must use `typescript-dev`.
- LLM, inference, RAG, prompt, model-routing, streaming, fallback, evaluation, replay, shadow, token-cost, or agent-runtime/tool-call issue -> `llm-inference-integration`.
- Mobile app issue involving Flutter, Android, iOS, navigation, state, platform bridge, device capability, build/release, crash, accessibility, or performance -> `app-cross-platform-dev`.
- Mini-program issue involving WeChat/Alipay/Douyin/Baidu page routing, host-platform APIs, developer tools, review submission, release, real-device preview, or platform capability -> `miniapp-product-dev`.
- React web issue involving components, routing, browser state, frontend API integration, forms, build/deploy, accessibility, or browser performance -> `web-react-dev`.
- Terminal, CLI, or TUI issue involving ANSI rendering, text layout, PTY behavior, keyboard/mouse/paste/focus input, selection/copy, scrollback, resize, color fallback, or terminal cleanup -> `terminal-cli-dev`.
- Tests, CI, fixture, mock, E2E, device/browser, or verification-layer miss -> `testing-strategy`.
- A regression test case must be written into the test-case document after a bug is fixed -> `test-artifact-management`.
- Hands-on diagnosis method issue -> `defect-diagnosis`.
- UI/product interaction issue -> `product-ui-ux-design` first when UX is unclear, then `app-cross-platform-dev`, `miniapp-product-dev`, `web-react-dev`, or `terminal-cli-dev` for implementation.
- One-off business/domain issue -> do not convert to a generic skill rule.

## Reference Loading

- `references/diagnosis-playbook.md`: load to force an intermittent failure, work through a slowdown, localize or profile, classify a red CI job, or fill in the evidence template and hypothesis log.
- `references/prevention-routing.md`: prevention types, postmortem notes, and what to delegate to an assistant. Load it before changing a skill because of a defect.
