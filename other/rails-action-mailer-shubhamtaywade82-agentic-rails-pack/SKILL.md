---
name: rails-action-mailer
description: "Use when designing, implementing, reviewing, testing, or operating Rails Action Mailer delivery, templates, attachments, asynchronous delivery, provider configuration, email security, previews, observability, and failure/retry behavior."
license: MIT
---

# Rails Action Mailer Engineering

## Purpose

Treat outbound email as an external side-effect boundary with its own content, delivery, security, observability, and recovery contracts.

This skill composes existing capabilities:

- `rails-active-job` owns durable asynchronous execution, retry/discard, queue, idempotency, and job lifecycle;
- `rails-api-integration` owns external provider boundaries, timeouts, provider adapters, and integration contracts;
- `rails-security` own authentication, authorization, tenant isolation, secret, abuse, and trust-boundary controls;
- `rails-observability` owns logging, error reporting, correlation, and instrumentation;
- `rails-test-engineering` owns test-boundary and deterministic test strategy;
- this skill owns Action Mailer-specific content, recipient, delivery, provider, and message lifecycle decisions.

Rails currently documents both immediate `deliver_now` and Active Job-backed `deliver_later`; asynchronous delivery should be treated as a durable side-effect workflow rather than merely a faster controller call.

Core flow:

```text
business event
-> authorization / recipient eligibility
-> mailer contract
-> render HTML/text/attachments
-> delivery mode
-> provider boundary
-> delivery outcome
-> telemetry/retry/recovery
```

## Activate when

- adding or changing an `ActionMailer::Base` / `ApplicationMailer`;
- adding or changing email templates, layouts, multipart content, or attachments;
- deciding between `deliver_now` and `deliver_later`;
- configuring SMTP or another delivery method;
- changing sender, recipient, reply-to, or delivery headers;
- adding email previews or mailer tests;
- diagnosing missing, duplicated, delayed, or failed email;
- changing retry, queue, or provider behavior for email;
- reviewing tenant/user authorization or sensitive-data exposure through email;
- adding delivery observers, interceptors, or email instrumentation.

Do not activate merely because a background job exists. Use `rails-active-job` unless the task actually crosses the Action Mailer message boundary.

## Repository inspection

Inspect before changing mail delivery:

1. Ruby/Rails version and Action Mailer API available in that version;
2. `ApplicationMailer` and existing mailer hierarchy;
3. mailer views, layouts, partials, previews, and helper conventions;
4. default sender/domain and environment-specific delivery settings;
5. SMTP/API/provider gems and credentials;
6. existing queues, `deliver_later`, job retry/discard policy, and enqueue transaction semantics;
7. recipient eligibility and authorization rules;
8. tenant isolation and data classification;
9. attachments and Active Storage integration where applicable;
10. existing email previews, mailer/request/job tests;
11. logging, error reporting, delivery observers/interceptors, and correlation conventions;
12. deployment/runtime configuration and secret management.

Do not introduce a second mailer abstraction or provider adapter when the repository already has an explicit boundary.

## Mailer boundary

A mailer action should describe the message contract:

```text
purpose
recipient eligibility
sender/reply-to
subject
content formats
template/layout
attachments
delivery mode
provider
failure/retry semantics
observability
```

Keep business eligibility and state transitions outside the template.

Prefer a mailer action that receives the minimum durable input required to reconstruct the message.

Do not pass request/controller objects or arbitrary runtime state into mail delivery.

## Recipient and authorization semantics

An email address being syntactically valid does not make the delivery authorized.

Before sending, determine:

- who is entitled to receive the message;
- which tenant/account owns the data;
- whether consent/preferences/unsubscribe rules apply;
- whether the message contains private or sensitive information;
- whether the user can still receive the content when delivery is delayed;
- whether authorization must be rechecked at execution time.

For `deliver_later`, assume recipient state can change between enqueue and execution.

Never treat the mailer itself as the sole authorization boundary for business actions.

Use `rails-security` when the message contains sensitive, tenant-scoped, or privileged data.

## Delivery mode
Prefer `deliver_later` (backed by Active Job); use `deliver_now` only when synchronous delivery is explicitly contracted. Do not use synchronous delivery from request paths merely because it is simpler.

## Transaction boundary
Enqueue mail only after database mutations commit (`after_commit` / transactional enqueue semantics per `rails-active-job`) when message content depends on persisted state.

## Idempotency and duplicate delivery
Email delivery is at-least-once across retries; separate business-event uniqueness from delivery-attempt uniqueness (`pending`/`sending`/`sent`/`failed`/`unknown`). Do not assume a failed SMTP/API call means the provider definitely did not send.

## Message content contract
Keep HTML/multipart/plain-text templates deterministic from explicit authorized inputs; derive URLs from configured canonical hosts (`default_url_options`), never untrusted request headers.

## Attachments
Stream/store large blobs via Active Storage and pass durable identifiers to jobs rather than serializing large payloads; validate MIME type, size, sensitivity, and provider limits.

## Provider boundary
Isolate SMTP/API clients behind explicit adapters with timeouts, error classification (retryable vs permanent vs uncertain), and rate limits. Do not retry permanent rejections.

## Configuration and secrets
Verify environment delivery toggles, sender defaults, TLS, and open/read timeouts cleanly. Never print SMTP credentials, provider tokens, or auth headers into logs or errors.

## Previews and development safety
Verify layouts with Action Mailer previews and enforce staging delivery interceptors/recipient overrides so accidental external sends are structurally blocked.

## Security and privacy
Treat email as a data-export boundary: re-verify recipient authorization and tenant scoping at send time, avoid accidental CC/BCC or secret token leaks, and scrub sensitive fields from logs.

## Observability
Emit bounded structured telemetry (mailer/action, delivery mode, job/correlation/event ID, provider, outcome, retry count, latency, failure class) and keep observers/interceptors cross-cutting only.

## Testing
Verify rendered headers/body/attachments, tenant authorization, `deliver_later` enqueue + post-commit semantics, retry classification, previews, and provider boundaries without live SMTP calls. See `references/delivery-retries-and-testing.md` for `InvoiceMailer` and retry details.

## References

| Load when | Reference | Covers | Patterns |
|---|---|---|---|
| designing retry/idempotency records, SMTP/provider boundaries, or deterministic `InvoiceMailer` tests | [references/delivery-retries-and-testing.md](references/delivery-retries-and-testing.md) | Commit timing, delivery state, provider timeouts, attachments, and `InvoiceMailer` reference example | `mailer-delivery-semantics`, `mailer-testing` |

## Agent review checklist
Verify recipient authorization & tenant boundaries, `deliver_later` commit safety, idempotency under uncertain provider failures, canonical URL host config, isolated secrets/credentials, staging preview safety, scrubbed observability, and deterministic tests.

## Anti-patterns
Sending synchronously on request threads; querying/authorizing inside templates; enqueuing uncommitted state; assuming failed SMTP didn't send; retrying permanent rejections; logging SMTP secrets/tokens/full bodies; hitting live SMTP in tests.

## Verification
Trace mailer contract -> focused mailer tests -> enqueue/delivery semantics -> provider boundary tests -> security/privacy checks; never claim real-world delivery without provider/runtime evidence.

## Source foundation
Rails guides (`action_mailer_basics.html`, `testing.html`, `active_job_basics.html`, `security.html`); composed with `rails-active-job`, `rails-api-integration`, `rails-observability`, `rails-security`, and `rails-test-engineering`.

## Rails Action Mailer changes

For email and Action Mailer changes:
- inspect ApplicationMailer, mailer views/layouts, delivery configuration, provider dependencies, queue behavior, recipient rules, security controls, and mailer tests before implementing;
- define the recipient/authorization contract separately from message rendering;
- justify deliver_now versus deliver_later from latency, transaction, retry, and duplicate-delivery semantics;
- ensure asynchronous mail observes committed state when the message depends on transactional data;
- classify provider outcomes as retryable, permanent, or uncertain rather than assuming a failed network call means no email was sent;
- isolate provider-specific behavior and credentials from domain code;
- protect tenant/private data, security tokens, attachments, and email logs;
- use deterministic mailer/Active Job/provider tests rather than live SMTP/API calls;
- preserve delivery correlation without logging full message bodies or sensitive headers;
- use previews/interceptors/observers only for their intended rendering or cross-cutting lifecycle responsibilities;
- do not claim real-world delivery without provider/runtime evidence.
