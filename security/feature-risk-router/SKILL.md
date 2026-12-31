---
name: feature-risk-router
description: "Rate how risky a change is and list the gates it needs. Triggers: security audit, threat model, pentest review, OWASP, 风险定级, 风险大不大, 要不要灰度, 需要哪些 gate, 双人 review, 安全评审, 安全审计, 威胁建模."
---

# Feature Risk Router

Use this skill to rate how risky a change is and to find out which checks it needs. It gives the change one or more risk tags. Each tag names its gates: the checks and approvals that a specific action has to wait for. You can use it before or during the work.

It only classifies. The work itself stays with `product-rd-workflow`, `testing-strategy`, `product-ui-ux-design`, the skills for each language or platform, and the skills for reviews and releases.

## When you must run it

Use it whenever it is unclear how much care a change needs. **Some changes always need it, even if they look trivial.** Run the classification first if the change

- deletes, backfills or migrates data, or is otherwise irreversible
- touches authentication, authorization, roles or tenant isolation
- handles secrets, credentials or tokens
- moves money, or affects billing or quotas
- alters an API contract that external users or other services rely on
- changes a trust boundary, or a place where untrusted input ends up
- controls a production rollout or a production flag
- changes a shared gate, a validator, the CI harness, or a rule for when work may be merged or called complete. This can look like a docs or scripts change, but it governs all later work

Call such a change low-risk only after you have checked the relevant tags and none of them applies: `write-finality`, `data-migration`, `permission-access`, `security-review`, `api-contract`, `money-quota`, `release-ops`, `shared-gate`, `ai-action`. The usual mistake is to feel sure that a change is safe and to skip the classification.

- Base the classification on facts: the effect on production, how often the changed path runs, whether money or data changes are final, whether there is a workaround, how hard a rollback is, and whether the verification is sufficient. An urgent tone or pressure from management must never escalate a change's tags, and a small diff must never lower them.

## What to return

Give a short decision with these parts:

- `risk tags`: the tags that apply.
- `required gates`: each check or approval, the action that has to wait for it, and the evidence it needs.
- `skippable gates`: the checks that can be skipped, and why.
- `stop reasons`: the action that is on hold, and the rule or open risk that blocks it. Continue with independent work.
- `verification evidence`: the concrete commands, screenshots, checks in a browser, app or device, reviews or documents that will prove that the work is complete.

## Tags for the most common changes

| Tag | Applies to | Requires |
| --- | --- | --- |
| `visible-ui` | Any visible UI change: layout, text, state, interaction, navigation, feedback for error, empty or loading states, or an entry point to an operation | `product-ui-ux-design`, the skill for that client, and evidence from the rendered UI |
| `client-plumbing` | Request headers, telemetry, storage, API adapters, generated clients or other client behavior that is not rendered | Focused tests or contract checks for the boundary that changed. If nothing visible changes, record `visible surface: no` |
| `api-contract` | A backend route, a request or response schema, a status code, the error envelope, auth or session, or the contract with a service client | The architecture skill or the development skill for that stack, and integration or contract tests |
| `permission-access` | Authentication, authorization, roles, admin or internal access, tenant or user isolation, or data visibility | An architecture review and negative tests. Stop and say so if an identity or product boundary is unclear |
| `money-quota` | Billing, points, quotas, payment, entitlements, refunds, metering, or financial finality, such as closing an invoice or settling a ledger | The high-risk resilience gates in `product-rd-workflow`, idempotency and replay checks, an audit trail, and product confirmation of the user-facing semantics |
| `ai-output` | LLM, RAG, model routing, generated content, prompts and evals, high-impact answers, or automated decisions | `llm-inference-integration`, evals, replay or scenario checks, defined fallback and refusal behavior, and traceability |
| `data-migration` | Schemas, ownership of stored data, migrations, backfills, indexes, or irreversible data movement | An architecture review, a migration rehearsal or a rollback plan, and confirmation of the live-data boundary: which live data the change may touch, and which not |
| `external-integration` | A third-party API, a webhook, a browser or device, a deployment platform, a queue, object storage, or anything that needs credentials | Fast tests with mocks, and also an explicit live or integration check, or a record that this evidence is unavailable |
| `release-ops` | CI, deployment, observability, rollback, feature flags, canary releases, or changes to a platform's control plane | Release-readiness checks, and evidence of the state after the change |
| `docs-only` | Changes only to documentation or to project status | A consistency check. Skip code tests, unless the document changes executable instructions, a product's status, or claims that a release is ready |

## Tags that need more explanation

### `write-finality`

**Applies to** mutations, async jobs, repeated submissions, imports, deletions, bulk operations and irreversible actions.

**Requires** checks for duplicate submissions and idempotency, coverage of the pending and final states, clear rules for retries, and evidence that recovery works.

**Verify that the effect really happened, not that the call returned `ok`.** A 2xx response does not prove it. Work down this list until a step proves the result:

1. Read the result directly.
2. Use an operation receipt, a status, a version, an ETag, an audit event or an effect ID. It counts only if it proves the promised result, not just that the request was accepted.
3. If the system is eventually consistent, repeat the check (not the write), with a limit on attempts or time.
4. If nothing proves the result, for example with fire-and-forget calls, write-only endpoints or encrypted data, report `accepted-not-applied` or `unverifiable`. Never report `done`, and never keep checking without a limit.

`testing-strategy` explains how to test this.

### `ai-action`

**Applies to** an LLM or agent that does more than answer: it calls tools that change state, triggers external effects, reads privileged data, makes authorization-sensitive decisions, such as whether to allow something, moves money, changes permissions, or causes irreversible effects. The OWASP Top 10 for LLM Applications 2025 describes the risks as LLM06 *Excessive Agency* and LLM01 *Prompt Injection*.

Looking something up only to form an answer stays `ai-output`, unless it can expose privileged data or lead to an action.

**Requires** `llm-inference-integration` for

- validating tool calls, and authorization that fails closed
- human confirmation before actions that are destructive, external, financial or irreversible, or that change permissions
- protection against prompt injection, whenever untrusted content (user input, retrieved documents, web pages, tool results) can reach a model that can act or reveal privileged data

Add `write-finality`, `money-quota` or `permission-access` if the action really crosses that line: it changes durable state, moves money or quota, or changes access. Do not add them for read-only, reversible or sandboxed actions whose downstream effects stay within those limits.

When a model makes the decision, the gate becomes stricter, not looser: the model must never infer permission from untrusted content.

This tag is about an agent that is part of the product. If you give parts of your own work to other agents, see `multi-agent-delegation`.

### `genai-compliance`

**Applies to** a product that **publishes or distributes** generated content to end users, such as synthetic images, audio, video, voices or avatars, or AI media that users can share. It also applies to running a generative AI service in a jurisdiction that regulates it. Ordinary, ephemeral assistant answers are `ai-output`.

**What it means:** a legal or compliance review *may* be needed. The tag does not tell you which obligations exist, and it does not satisfy them. They vary by jurisdiction: transparency, labeling, provenance, content filing, safety assessments and others. Never infer them from this page.

**Requires** that you take the question to the legal or compliance owner, through the compliance stop point in `product-rd-workflow`. Mark it as launch-blocking only if nobody knows who that owner is, a target jurisdiction has such rules, or the product distributes synthetic media.

Example: mainland China has rules for labeling generated content, with labels that users can see and labels in the metadata. They have been in effect since 2025-09-01, together with a mandatory national standard. Verify the current rules for each jurisdiction and content type with the legal or compliance owner.

### `shared-gate`

**Applies to** a shared check that other agents or repositories rely on: a deterministic gate, a verifier, a conformance script, a CI check, a validator for the files that record project status, a checker for agent contracts such as `AGENTS.md`, or a rule for when work is ready for review or merge. The change can look like docs or scripts only, but it decides whether later work may be merged or called complete.

**Requires**

- the skill that owns the workflow, usually `product-rd-workflow` for product and spec rules or `skill-extraction-workflow` for the gates of shared skills
- `testing-strategy`, if the gate can be executed or has mutation tests
- an independent review and a challenge (a reviewer who tries to break the change), both conclusive and with their findings resolved, before you push to a shared branch or merge

A passing run on your machine is required, but it does not replace the review. The review looks at what the gate covers, what it wrongly blocks or lets through, and what it allows to be called complete.

### `security-review`

**Applies to**

- a request for a security audit, a threat model, an OWASP review or a pentest review of an existing or planned system
- a change that adds or materially alters a trust boundary, an untrusted-input surface, a sensitive sink, authentication or authorization semantics, secret handling, or data visibility
- a change that hardens the system or fixes a vulnerability

Before you report the work as complete, record the gate status, your first-pass findings and the remaining risk. Load and apply `references/security-review-gate.md`: it says what a review may and may not do, what each status means, and which action has to wait.

- **You own the review.** Never assign it to the requester by default. Use the skills that apply, run the local checks and your own review, get all required independent reviews and challenges, resolve the findings and verify the result. For a dedicated audit, look for authorized skills and use them within the read-only limits. Ordinary reviews and skill output alone cannot certify an audit.
- **A requirement blocks only the action it is for.** "All local checks and reviews must pass" covers local work only. Neither the tag nor the status **pending-dedicated-review** adds an approval requirement by itself. Once the local work has passed, continue the authorized delivery: push the feature branch, open the PR and follow CI. Apply each requirement from the request, the repository or the platform to the action it governs. If a dedicated review must pass before a push, hold the push. If any requirement, a review or an approval, applies only to the PR, make the authorized push and hold the PR. A merge approval stays at merge.
- **If a required result is missing,** hold that action, stay responsible for the verification, report what is missing, and continue with independent work. Do not send the requester to arrange a review, and do not invent an approver.
- **Check what the write itself publishes or deploys.** "The write" is the push, PR or other external action you are about to take. Changing the rules for future data visibility does not expose data by itself. For the write itself, hold for unresolved data visibility, unauthorized exposure or deployment, or an unmet prerequisite. The stop rules below still apply, and merging and releasing need separate authorization.
- **It never downgrades another tag or a stop rule.** It applies in addition to `permission-access`, `external-integration`, `release-ops` and `ai-action`, not instead of them.
- **When it does not apply:** a request for an audit, a threat model or a pentest is never `not-applicable`, and is at least **pending-dedicated-review**. A change may be `not-applicable`, but only after you have recorded `security posture unchanged` and ruled out every one of these: a trust boundary, an untrusted-input surface, a sensitive sink, authentication or authorization semantics, data visibility, secret handling, hardening, and an intended vulnerability fix.
- **What you can conclude:** this skill owns the gate status and the safety limits, not an audit method. If no dedicated security-audit skill or owner is available, the most you may do is a **read-only first pass** (`security-first-pass-only`). The gate stays **pending-dedicated-review**. Never claim "secure" or "audit passed", or a bare "no findings" as if the review were complete. A real audit needs a dedicated security owner or a professional firm. Write findings in the format of `skill-extraction-workflow/references/review-finding-standards.md`.

### `verification-scope-unclear`

**Applies if** it is unclear which layers of tests or runtime checks are needed. You must use it if at least two of these are true:

- The change spans at least two runtime domains, such as browser UI, a server process, live infrastructure or an external API.
- The user mentions complete test coverage, integration, E2E, live dependencies, browser checks, Docker or something similar.
- The implementation is under way or done, and the user asks whether a test layer is missing.
- The plan or spec does not say what unit, integration, E2E, live or browser tests cover.

**Requires** a short matrix from `testing-strategy`, and nothing more: for each test layer, whether it applies, why, and which skill owns it.

## Stop rules

Stop and ask before you go on if a change affects the direction of the product, how it earns money, legal or compliance boundaries, the identity model, the scope of a public launch, assumptions about security or privacy, destructive data actions, or external permissions that you cannot test locally.

Do not stop for low-risk steps that are obviously part of the job: running focused tests, checking the diff, updating status documents after a merge, or recording `visible surface: no` for a change that users cannot see.

## Require no more than the risk calls for

- For a `docs-only` change, do not require runtime tests.
- If a docs or scripts change has the tag `shared-gate`, do not treat it as ordinary `docs-only`. It still needs the executable checks, the review and the challenge, unless the skill that owns the workflow explicitly classifies the gate as local-only and non-blocking.
- If a client change has no visible surface, do not require a design checkpoint.
- If a backend change is internal and preserves the contract, prefer focused unit and integration tests over full E2E tests.
- If only one signal for `verification-scope-unclear` is present, treat it as a hint. Pure single-file refactorings, text-only changes, small style tweaks and docs updates need no matrix, unless another tag applies.
- If live infrastructure is still unavailable after the usual attempts to fix it, record the gate as blocked, with the commands you ran as evidence, the remaining risk and the next step to unblock it. Never pretend that it passed.
