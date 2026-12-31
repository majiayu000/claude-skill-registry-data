---
name: miniapp-product-dev
description: "Build, debug and ship WeChat, Alipay and Douyin mini-programs. Triggers: Taro, 小程序开发, 微信小程序, 登录授权, 真机调试, 小程序审核, 重构这个小程序页面/组件."
---

# Miniapp Product Dev

Use this skill to build and deliver mini-programs on WeChat, Alipay, Douyin/TikTok, Baidu and similar hosts. It does not own product strategy, backend architecture or visual design. After code/test edits, self-check and invoke `code-review` automatically before completion.

## Framework Scope

The main framework is **Taro**, a React-based framework for mini-programs on several platforms. Assume Taro when you apply the recipes here, unless the task says otherwise.

These are also recognized, but they are not the default:

- **uni-app / Remax / kbone / mpvue**: the recipes here usually apply once you replace the Taro parts with their equivalents in that framework. Verify the behavior before you rely on it.
- **Native WeChat / Alipay / Douyin / Baidu mini-program**: the contracts with the host platform (config, capabilities, review, release) stay the same. Code that depends on the framework (JSX/hooks vs WXML/WXSS, lifecycle hooks, runtime APIs) needs its native equivalent.
- **Embedded H5 inside a mini-program webview**: this skill owns the mini-program shell, the bridge contract, host capabilities, and review and release evidence. The H5 page in React or Vue belongs to `web-react-dev` (or the relevant web skill).

If the team makes another framework its main one, this skill must declare its scope again. Otherwise Taro recipes would silently be applied to a runtime they do not fit.

To decide whether Taro is right for a project (or native code, uni-app, Remax/kbone, or a separate codebase for each platform), read `references/framework-choice.md`. Taro is the current default, not a permanent decision. Evaluate it again when the project's set of target platforms, the differences between its design systems, or the framework's maintenance health change materially.

## Runtime Compatibility

OpenCode, Codex and Claude Code share this skill, so keep its instructions independent of any one tool. Prefer the repository's scripts, the platform's developer tools, CLI commands, simulator evidence, screenshots and explicit manual checks over features that only one of these hosts has. If a tool is unavailable, record which evidence is missing and use the closest deterministic check. Do not pretend that the platform was verified.

## Routing

- Use `product-rd-workflow` first if the work spans product intent, design, service contracts, implementation, testing, review, release and follow-up.
- Use `product-ui-ux-design` before or alongside coding for the visible page structure, the interaction model, density, empty, error and loading states, copy that builds trust, accessibility and launch acceptance.
- Use `web-react-dev` for the React layer if Taro shares code with a React web project (see Sibling Boundary below).
- Use the backend architecture and development skills for API contracts, auth services, payment callbacks, subscriptions, persistence, async jobs, and admin or operations surfaces.
- When you integrate a backend over HTTP, keep the current wire behavior of the client, unless there is an explicit decision to migrate the consumers. Use `../platform-service-connectivity/references/protobuf-http-contract-signals.md` to tell plain JSON from HTTP that is backed by protobuf.
  - Follow `references/contracts-and-state.md` for classifying the wire format, reading the recorded response envelope, and the rules for stopping with `pending-contract-owner`.
  - Do not fork the IDL, and do not maintain a second copy of the DTOs by hand in the mini-program repository.
- Use `testing-strategy` to choose the layers: unit, component, integration, mini-program automation, E2E, manual tests on devices, and release verification.
- Use `test-artifact-management` if the user wants structured test cases written from a requirements document or the code before implementation begins, or asks about the test report.
- Use `defect-diagnosis` first for crashes, failed builds, a rejected platform review, flaky behavior on devices, failures of auth, payment or sharing, or symptoms in production.
- Use `feature-risk-router` if the slice touches money, login or identity, user data, permissions, generated or AI content, write finality (whether a write reaches one final state), the review policy of a platform, or release risk.
- Use `skill-extraction-workflow` to feed lessons from real mini-program work back into this skill and to manage its maturity baseline. That baseline stays `vendor-spec + framework-canonical` until it is upgraded as `references/source-evidence-map.md` describes.
- For handoffs to other skills between lifecycle stages, and for conformance checks, read `references/qa-release.md`. For what must stay aligned when one brand spans several stacks, read `references/cross-stack-alignment.md`.

## Sibling Boundary With web-react-dev

Taro is React syntax compiled for a mini-program runtime, and a Taro project often shares much of its code with a React web project in the same monorepo. Without an explicit boundary, it becomes unclear who owns state hooks, API clients and shared components.

| Layer | Owner | Notes |
| --- | --- | --- |
| React component structure, hooks, JSX, TSX types | `web-react-dev` | The rules for splitting components, lifting state and disciplined use of Effects are the same. |
| Pure shared layer (DTOs, types, validators, pure mapping) | `web-react-dev` (monorepo pkg-shared) | No platform branches; no I/O. |
| Shared runtime adapters consumed by mini-program targets (request client, auth state machine, storage namespace, finality/idempotency wrapper, observability transport) | **Co-owned, with one named person who decides** (one engineer per adapter, recorded in the repository) | `web-react-dev` sets the semantics in the browser. The contract of this skill is a **blocking acceptance gate** before mini-program targets import the adapter; its requirements are listed below the table. Web may not merge a change to an adapter that is safe in the browser but unsafe in a mini-program; the gate's miniapp-contract tests must pass first. The merge record must carry the fixed token `gate: miniapp-product-dev SKILL.md Sibling Boundary → shared runtime adapters row`, plus a passing miniapp-contract run recorded on the change under merge. |
| Shared design tokens / theme | `product-ui-ux-design` + injection per stack | Tokens come from the design source. How they are injected is described in `multi-project-token-consistency.md`. |
| Component library choice (Taroify, NutUI-Taro, tdesign-miniprogram) | **Co-owned** with `product-ui-ux-design` | Design owns the criteria for UX, tokens, accessibility and brand fit. This skill owns the fit with the runtime: package size, compatibility with the host platform and the framework version, and integration into the build pipeline. Both must sign off. See `references/framework-choice.md` → "What this skill does NOT decide", and `../product-ui-ux-design/references/multi-stack-strategy.md` for checking the design source of truth. |
| Taro lifecycle (`useReady`, `useLoad`, `useDidShow`, `useDidHide`) | This skill | The lifecycle of a page differs from the React DOM lifecycle. |
| `Taro.*` runtime APIs (`Taro.request`, `Taro.login`, `Taro.navigateTo`, `Taro.getStorage`, etc.) | This skill | Use the repository's existing adapter if there is one. Introduce an adapter for shared or high-risk surfaces (request, auth, payment, storage, host capability). Do not call host APIs ad hoc from arbitrary components. |
| Platform branching (`process.env.TARO_ENV`, conditional compilation, platform-specific files) | This skill | Branch in the adapter or wrapper layer, not scattered through render code. |
| Subpackage config, preloading, package size budget | This skill | These exist only in mini-programs. |
| Host capabilities (login, pay, share, subscribe messages, scanning, location, file, scope) | This skill | Detecting the capability, and the states for denial, cancellation, timeout and recovery. |
| Mini-program app/page config files (`app.config.ts`, `page.config.ts`, platform-specific `project.config.json`) | This skill | Versioning, route registration, the layout of tabs and subpackages, and the declaration of permissions. |
| Build target, `taro build --type weapp/alipay/tt/swan`, CI matrix | This skill | One target that compiles does not prove that the others pass. |
| Host-platform review submission, gray release, real-device evidence | This skill | Does not apply to the web. |
| H5 build target inside a Taro multi-target project | `web-react-dev` | It owns the React and browser concerns of the H5 output. This skill stays out, unless the H5 is embedded back inside a mini-program webview. |

The mini-program contract for shared runtime adapters covers:

- fencing with the full session-epoch tuple, so that work from an old session is dropped;
- fencing of late callbacks, also within one session;
- canceling requests when the route changes;
- namespaced storage with a manifest, and purging historical key prefixes;
- the handling of sensitive fields;
- idempotency by a business key on the server;
- reconciling pending work, with a bounded timeout, on a cold start, on page show and after a new login;
- propagating the support ID and the trace, and the dimensions of the kill switch.

If you edit code that is shared with a React web project, also check the relevant React rule in `web-react-dev` (state ownership, effects, accessibility, observability). For code that exists only in the mini-program (config, host API, platform branch), this skill is authoritative.

## Core Workflow

Before you edit Taro or native mini-program code, page config, adapters for host capabilities, platform project files, styles, assets or tests, analyze and plan enough that the change can be reviewed. How much planning you need depends on the risk:

- A simple, low-risk change on one page can have a short inline plan.
- Work needs an explicit plan if it affects more than one target; if its effect is visible through an API; if it uses or changes a host capability; if it is a platform review or release, a bug fix, or work on a branch or MR; or if its risk is high or unclear. Before the first edit, the plan must list the task breakdown, the matrix of hosts and targets to verify, acceptance checks, verification commands, rollback or stop conditions, and named handoffs to the skills for testing, web or apps, the backend, releases or diagnosis.
- Work that is visible at run time needs the canonical Design brief and Test Phase 0 before implementation.

The agent contracts in the repository (`AGENTS.md` at the root and in source directories) are part of the delivery contract. If a change moves a stable boundary, or changes a generated surface, a workflow or a directory-level rule, update the nearest contract in the same MR, and keep the `AGENTS.md` coverage in sync, as the spec / repo-contract sync gate of `product-rd-workflow` requires.

1. Find out which platforms you target and what you deliver.
   - Host platforms: WeChat, Alipay, Douyin/TikTok, Baidu, or more than one at once. More than one target needs a verification matrix of its own; one target that compiles does not prove that another passes.
   - Framework: confirm that the project uses Taro, the default of this skill. If the repository is native, uni-app, Remax, kbone or mpvue, replace the Taro parts of a recipe with their equivalents, and name the replacement in the change description.
   - For Taro: confirm the major version of Taro, the React version, the list of build targets (`taro build --type weapp/alipay/tt/swan/h5/rn`), and which targets actually ship and which are only listed but not verified.
   - What you build: a new page, tab, component, package or subpackage, plugin, webview bridge or platform capability.
   - Release channel: a preview in the developer tools, an experience build, a gray release, a full release, or a submission for platform review.

2. Analyze the existing client surface before editing.
   - Find who owns the page, the route registration, the config of tabs and subpackages, the app or global state, the API client, the storage wrapper, the code that owns auth and the session, the analytics wrapper, and the tests.
   - Use `references/qa-release.md` at two points. Load the rules for writing tests and TC coverage lookup (`createTcSuite` / sidecar) before you add or change a test, and 5-surface deprecation liveness rules before you delete deprecated coverage or mini-program code.
   - Read the config files of the framework and of each target (`app.config.*`, `project.*.json`, `app.json`, `mini.project.json`, `manifest.json`/`pages.json`), as `references/platform-capabilities.md` describes.
   - Find the code that branches by platform: `process.env.TARO_ENV` checks in Taro, conditional compilation blocks, or platform-specific files (`*.weapp.tsx`, `*.alipay.tsx`). Confirm that the branches are in the adapter or wrapper layer, not in render code.
   - Decide whether the change must be shared, forked, or guarded by detecting the capability.
   - For every visible UI change, load `../product-ui-ux-design/references/delivery-contract.md` and consume either its full Design brief + Phase 0 or its valid low-risk copy-only record + lightweight Phase 0 before coding.
     - The lightweight path checks semantics, the accessible name, localization, the rendered extent and the render on the target host. Do not invent matrices that have nothing to do with the change. Copy that carries risk uses the full path.
     - For a full slice, map the structure, the state and adaptation matrices, the behavior and the criteria to the pages or host adapters that own them. Record how users enter the page (route, back, share), the hosts, the capabilities, the layout of recovery states, and the preserved behavior.
     - A mini-program `web-view` has a record member for the host here, and a separate member from the owner of the web content. A preview that ran only in a browser or as H5 covers neither the bridge of the shipped host nor the complete set of owners.
   - Before the first implementation edit, add the canonical `client_entry` defined there: local rule identifier or short quote and implementation decision, target surface/runtime, planned run/capture command, and behavior that must remain unchanged.

3. Define the contract of the mini-program before coding.
   - Follow `references/contracts-and-state.md` to define how untrusted scene, share and QR values are validated, how single-flight auth is fenced by epoch, how finite values are mapped in one place, and how the server enforces the final state of high-risk actions.
   - Storage: the local storage keys, TTL, handling of sensitive data, migration, cleanup on logout and account deletion, and recovery from a stale cache.
   - Capability contracts: login, user profile, phone number, location, camera, album, file, scan, payment, subscribe message, share, webview, Bluetooth/NFC, clipboard, and open settings.
   - Analytics: page exposure, the entry scene, clicks and submits, funnels, errors, performance, and the release version as a dimension.

4. Implement within the limits of the platform.
   - Keep the render code of a page thin. Keep data loading, command handling, mapping, validation and platform adapters separate from it.
   - Keep platform APIs behind local wrappers if the repository already has them. Do not call host APIs (`Taro.request`, `Taro.login`, `Taro.requestPayment`, `wx.*`, `my.*`, etc.) ad hoc from arbitrary components.
   - For Taro: keep `process.env.TARO_ENV` checks and conditional compilation inside adapter or wrapper modules. Render components should use capability flags or platform-specific files (`*.weapp.tsx`, `*.alipay.tsx`), not branch on `TARO_ENV` inline.
   - Model these states: permission denied, permission denied permanently, sending the user to the settings page (`Taro.openSetting` / native equivalent), capability unavailable, offline or weak network, coming back from the background, and an incompatible host version.
   - Keep copy and UI states safe for platform review where the policy applies: privacy prompts, user authorization, payments, ads, sensitive medical, financial or legal wording, generated content, and moderation of user-generated content (UGC).
   - Keep risky client flows no-op when their server-side feature flag is off. Do not load or initialize a third-party SDK until the flag is explicitly enabled. If a change of the host config was submitted, review it before approval: what happens if it must be disabled without a new submission? (kill-switch runbook in `references/qa-release.md`).
   - Treat webview bridges and plugin APIs as security boundaries, not just contracts (`Capability Checklist` in `references/platform-capabilities.md`).
   - Apply H5-only DOM isolation and the other rules in `references/platform-capabilities.md`: for subpackages and preloading, for the static route APIs (`switchTab` vs `navigateTo`), and for the size and frequency of `setData` calls. Apply the rules in `references/contracts-and-state.md` for a durable store vs `Taro.eventCenter`, and for async epoch controllers on each page.

5. Verify in the right environment.
   - Run the repository's formatter, type check or build, focused tests, and the platform's compile commands. For Taro, run `taro build --type <target>` for every target that the change touches; the success of one target says nothing about the others.
   - When you write test code, pick the matching section from the decision table in `testing-strategy/references/test-code-authoring-patterns.md`. Lint it for smells as `testing-strategy/references/fitness-functions.md` §4.1.4 describes.
   - Apply `references/qa-release.md` for **TC traceability** (`createTcSuite` / local TC sidecar), **5-surface deprecation checks**, comparing the declared host targets with the configured build targets in a systemic UI/UX redesign, the `N/A` rules for a UI/UX redesign, conflicts between observation channels, host tests that need a person to help, checks of the appid and the runtime surface of the developer tools, the `device-state gap` gates for a cold entry, and the checks of the sandbox, the release kill switch and the policy URLs.
   - For a visible change, inspect the rendered page in the relevant developer tool (WeChat DevTools, Alipay IDE, Douyin DevTools, Baidu DevTools), simulator, preview build or real device, and capture evidence where feasible.
   - Return the complete canonical client-record member defined in `../product-ui-ux-design/references/delivery-contract.md` for testing Phase 1 and the design verdict. The member includes its applied rule/decision, affected files/components, preserved behavior, exact command, immutable candidate binding, producer member/version actually exercised, artifacts, tested host/tool/device targets, states/dimensions/capabilities, criterion-mapped observations, coverage boundary, and gaps. A render on a host proves only the states of the host or member that were captured; it cannot close a producer member that is not bound. `testing-strategy` records whether the evidence as a whole is sufficient before the design owner records the verdict, which is bound to the candidate.
   - If a change affects what the mini-program does at run time, a smoke test in the developer tool or on a real device is a completion gate, not optional evidence. This includes changes to `Taro.*` or host APIs, `wx.*`/`my.*` calls, chunked or streaming transport, recovery after foreground or background changes, behavior of routes, shares and scenes, storage and session restore, permissions and capabilities, and loading, error and final states that the host renders. If the tool or device is missing, first try to find it and set it up in the normal way; if still unavailable, stop at `pre-runtime-test-ready` or `blocked` and name the owner, attempted commands, residual risk, and next unblock action. `pre-runtime-test-ready` is a handoff-only label; it is not merge-ready, release-ready, or complete.
   - For the affected flows, verify the route entry, the scene parameters of shares and deep links, the auth state, restored storage, a network error, a denied permission, and the main recovery path.

## Non-Negotiable Rules

- Do not treat a browser or H5-only preview as proof that a miniapp platform passes. For Taro, a passing `taro build --type h5` is no evidence that the `weapp`/`alipay`/`tt`/`swan` targets pass.
- Do not call mini-program work for more than one platform complete just because one host platform compiled.
- Do not call platform APIs directly if the repository has wrappers or adapters.
- Do not import `react-dom` or use real browser-only APIs (DOM mutation, browser observers, RAF/layout APIs, browser globals) in Taro code that compiles to a mini-program target; isolate that code behind the H5 build target.
- Do not make branching on `process.env.TARO_ENV` inside render code a project convention. Keep platform branches in adapter or wrapper modules or in platform-specific files. (Taro permits inline branches; this rule is about maintainability, not a limit of the framework.)
- Do not use `Taro.eventCenter` as the canonical owner of durable state that several pages share. Use it only for navigation handoff and simple lifecycle events, and clean up its listeners on `useDidHide` / `useUnload`.
- Do not ship a page without verifying the route registration, the entry scene and share params, the semantics of a tab, `navigateTo`, `switchTab`, `redirectTo` and `reLaunch`, and the limit on the depth of the page stack. Routing defects are a leading cause of rejections in platform reviews.
- Do not leave async work running after a page is hidden or unloaded or the route changes. Every long-running operation lives under a controller for its page that can cancel it, tracks a lifecycle epoch and ignores late callbacks: a callback that arrives after the epoch advanced is dropped.
- Do not let a mutation of money, quota, publishing or account finality rely only on a UI lock in the client. The main defense is idempotency by business key that the server enforces. Persist the pending state before you invoke the action. On a cold start, on page show and after a new login, reconcile with the backend before you enable a retry. Treat a local `cancel` as not final until the backend confirms it.
- Do not let work in flight survive a logout or a switch of accounts: increment the auth epoch, abort pending requests, uploads and pollers, clear query caches and storage namespaces, and drop any callback whose epoch is stale.
- Do not store sensitive durable fields (phone, profile, tenant flag, identity proof, payment metadata) in raw mini-program storage by default. If the product needs durable storage, namespace it by user + tenant + platform + app version, limit it with a TTL, prefer storage that is encrypted or on the server, and add a purge test that runs on logout and account deletion.
- Do not trust payloads from a scene, a share, a QR code or a webview bridge. Parse them against a schema and authorize them on the server against the current identity. Require share tokens that the backend issued, that expire with a TTL and that are protected against replay. Gate the webview bridge by HTTPS origin, a path allowlist, a capability allowlist for each message, and a nonce.
- Handle finite values in one place, as `references/contracts-and-state.md` describes: parsing, display labels, defaults and unknown values. Also replace the raw values in tests that do not test this boundary.
- Do not ship flows for auth, payment, phone, location, camera, share, subscription or generated content without explicit denial, error and retry states.
- Do not ship on a host platform without evidence that it compiles for that platform and runs in its developer tool or on a real device. "Recorded as unverified" is only acceptable for targets that are not shipped.
- Do not claim that a fix of mini-program runtime behavior is complete if no smoke test ran in the developer tool or on a real device. Build output, unit tests, source-regex checks, and independent code review can make the branch `pre-runtime-test-ready`; they cannot make host-runtime behavior complete.
- Do not ship surfaces that platform reviews look at closely (payment, privacy disclosure, AI/generated content, minors, financial/medical/legal copy, account deletion, SDK data collection) without naming the URL of the current platform policy and the date on which you read it.
- Do not claim that something is ready for platform review or for real devices without current evidence.
- Do not put private app IDs, secrets, tokens, reviewer accounts or internal product names into this skill or shared references.

## Reference Loading

- When you audit this skill or derive it again from its sources, read `references/source-evidence-map.md` for its sources, the limits of the current extraction, and what was kept, merged or discarded.
- For checks of capabilities and config that are specific to a platform, read `references/platform-capabilities.md`.
- For product or page acceptance and the checklist of UI states, read `references/product-page-checklist.md`.
- For API, auth, storage, analytics, and high-risk finality contracts, read `references/contracts-and-state.md`.
- For QA, developer-tool, real-device, review submission, release, and rollback checks, read `references/qa-release.md`.
- For choosing the framework (Taro, native, uni-app, Remax/kbone, or a separate codebase for each platform) and what decides it, read `references/framework-choice.md`.
- For what must be aligned across web, app and mini-program beyond theme and logo (auth copy, error vocabulary, payment confirmation, privacy disclosure, share payload schema, deep-link routes), read `references/cross-stack-alignment.md`.
- For adopting best practices from online sources, read `references/online-practice-uptake.md`: canonical Taro / WeChat / Alipay / Douyin examples, leading mini-programs as a source of UX idioms, and how to tell weak from strong online sources, without claiming more than observation can prove.
- For aligning one brand across desktop web, H5, native app and mini-program, read `../product-ui-ux-design/references/multi-stack-strategy.md` and `../product-ui-ux-design/references/multi-project-token-consistency.md`.
