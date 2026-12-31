---
name: web-react-dev
description: "Build, fix or refactor React pages and components. Triggers: Next.js, Vite, Tailwind, 用 React 写前端, 表单, 前端路由, 前端状态, 数据请求, 浏览器验证. Visual design → product-ui-ux-design."
---

# Web React Dev

Use this skill to build React web clients. It covers React applications that render in the browser: components, routing, data fetching, forms, API integration on the client side, accessibility, performance, build and deploy checks. It does not own the behavior of mini-program hosts, Flutter, native mobile, the design of backend services, or the rules of a visual design system. After code/test edits, self-check and invoke `code-review` automatically before completion.

## Routing

- Use `product-rd-workflow` first if the work spans product, design, architecture, implementation, testing, review, and release.
- Use `product-ui-ux-design` before or alongside coding for the interaction model, layout, visual hierarchy, density, states, and UI acceptance.
- Use `miniapp-product-dev` for WeChat/Alipay/Douyin/Baidu mini-program pages, host-platform APIs, developer tools, review submission and release. If a React or H5 page is embedded in a mini-program webview, this skill owns the React page, and `miniapp-product-dev` owns the mini-program shell, the bridge, host capabilities, and review and release evidence.
- In a Taro project (React syntax compiled for a mini-program runtime), this skill owns the React layer: how components are split, hooks, which component owns which state, the disciplined use of Effects, and accessibility primitives. It also owns the **pure** part of the shared code, in the module that the repository already uses for it: DTOs, types, validators and pure mapping functions.
  - Follow `references/react-architecture.md` for the boundary with the Taro mini-program, the gate for the runtime adapter that both skills own (`miniapp-product-dev` `## Sibling Boundary With web-react-dev`), and the ban on browser globals in the shared layer.
- Use `app-cross-platform-dev` for Flutter, React Native, native Android, native iOS, app store releases, and device-native capabilities.
- Use the Go or Python backend skill for API and service ownership, persistence, auth services, queues and server contracts.
- When you integrate a backend over HTTP, keep the current wire behavior of the client, unless there is an explicit decision to migrate the consumers. Use `../platform-service-connectivity/references/protobuf-http-contract-signals.md` to tell plain JSON from HTTP that is backed by protobuf.
  - Follow `references/web-quality-release.md` for classifying the wire format, reading the response envelope as it is recorded, and the rules for stopping with `pending-contract-owner`.
  - Do not fork the IDL, and do not maintain a second copy of the DTOs by hand in the web repository.
- Use `typescript-dev` alongside this skill for the TypeScript layer: `tsconfig` and strictness, module resolution, type design, types for untrusted API data, declaration output for shared packages, and the type-check gate. Types that are specific to React (props, events, unions for component state) stay here.
- To check a React project against team standards, read `references/web-quality-release.md`. It also says what a tool checks and what an agent reviews.
- Use `testing-strategy` to choose the test layers: unit, component, API or E2E. Return here for the implementation in React.
- Use `test-artifact-management` if the user wants structured test cases written from a requirements document or the code before implementation begins, or asks about the test report.
- Use `defect-diagnosis` first for failed tests, browser bugs, hydration or rendering problems, flaky UI, API integration problems, or production regressions.
- If the work involves any of these, apply the high-risk resilience gates of `product-rd-workflow` before you treat the UI as complete: money, quotas, permissions, tenant or user data, high-impact AI, repeated submissions, async finality (whether async work reaches one final state), or incidents that support must be able to trace.

## Core Workflow

Before you edit components, routes, state, API clients, styles, configuration or tests, analyze and plan enough that the change can be reviewed. How much planning you need depends on the risk:

- A simple, low-risk change in one component can have a short inline plan.
- Work needs an explicit plan if it changes more than one file; if its effect is visible through an API; if it can affect accessibility; if it is a release, a bug fix, or work on a branch or MR; or if its risk is high or unclear. Before the first edit, the plan must list the task breakdown, acceptance checks, verification commands, rollback or stop conditions, and named handoffs to the skills for testing, mini-programs or apps, the backend, or diagnosis.
- Work that is visible at run time also needs the Design brief and Test selection Phase 0 of the canonical UI/UX delivery contract before the first implementation edit.

The agent contracts in the repository (`AGENTS.md` at the root and in source directories) are part of the delivery contract. If a change affects a stable boundary, a generated surface, a workflow or a directory-level rule, update the nearest contract in the same MR, and keep the `AGENTS.md` coverage in sync, as the spec / repo-contract sync gate of `product-rd-workflow` requires.

1. Define the web surface.
   - Route or page, component boundary, URL parameters and query state, auth and permission state, responsive breakpoints, and browser support. Apply centralized finite-value mapping in `references/react-architecture.md` for enum, URL/query, filter, storage, and analytics boundaries.
   - User-visible states: loading, skeleton, empty, partial, success, error, retry, disabled, permission denied, stale/offline, and optimistic update.
   - Data boundary: API client, request cancellation, cache/revalidation, mutation invalidation, pagination, streaming/websocket if used, and typed error mapping. Apply the rules in `references/web-quality-release.md` for observing API calls in the central client and for covering response envelopes.

2. Analyze the existing web surface.
   - Before you edit, find the route or page that owns the change, the component tree, the owner of the state, the API client, the data-fetching layer, the styling system, the tests and the build scripts.
   - Load the rules in `references/web-quality-release.md` at two points. Before you add or change a test, load the rules for writing tests and for looking up which test cases are covered (`createTcSuite` / sidecar). Before you delete deprecated coverage or web code, load the rules for using the `madge` import graph to see whether it is still in use.
   - Decide whether state belongs in the URL or query parameters, cache or server state, form state, local component state, browser storage, or global app state.
   - Read the repository's own wrappers first: package manager, dev/build scripts, lint/typecheck/test runners, browser/E2E tools, environment variables, and generated clients.
   - Check the workspace lockfile for the installed versions of component libraries, and run each library's lint rules and codemods as `references/react-architecture.md` describes.
   - If there is a design, decide which component owns each visible state and interaction before you implement.
   - For every visible UI change, load `../product-ui-ux-design/references/delivery-contract.md` and consume either its full Design brief + Phase 0 or its valid low-risk copy-only record + lightweight Phase 0 before coding.
     - The lightweight path checks semantics, the accessible name, localization, the rendered extent and the target render. Do not invent matrices that have nothing to do with the change. Copy that carries risk uses the full path.
     - For a full slice, map the structure, the state and adaptation matrices, the behavior and the criteria to the React code that owns them. Record the route and server, the owners of components and state, the viewports, themes and input modes, and the behavior that you preserve.
     - If React is embedded in a native WebView, a mini-program `web-view` or an Electron shell, this skill owns the record member for the content layer. The owner of the native, mini-program or desktop host must add its own entry, binding and runtime record, even if the host code does not change.
   - Before the first implementation edit, add the canonical `client_entry` defined there: local rule identifier or short quote and implementation decision, target surface/runtime, planned run/capture command, and behavior that must remain unchanged.

3. Structure React code by ownership.
   - Split the UI by responsibility, not into arbitrary visual fragments. Put state in the lowest owner that needs to read or write it, and lift it only if siblings need to share it.
   - Compute derived data during render. Avoid Effects for derived state or event handling. Isolate external side effects, and let loaders and caches follow the pattern of the repository. See `references/react-architecture.md`.

4. Implement browser behavior deliberately.
   - Apply form/navigation/table/long-task surface contracts in `references/react-architecture.md`.
   - Apply the rules in `references/web-ui-quality.md` for where design tokens come from; for the registry of shortcuts and the command palette, and for isolating shortcuts from input methods (IME) and modals; for lifecycle and cleanup of charts, canvas, images, PDFs and annotations, dense tables, cards and menus, and browser storage; and for cleanup across tabs.
   - Apply the rules in `references/embedded-h5-in-host.md` for who owns what in an embedded or hosted web shell.
   - The patterns for complex workbenches and workspaces are in `references/complex-workspace-patterns.md`. Load it for every workbench or complex workspace (including standalone batch-operations workbenches and dense review, report, assignment, resource, assistant, media/capture, or app-hosted workspaces): first apply the common rules for the workbench shell, for permission-gated actions and for restored selections, then select any pattern family that is relevant.

5. Debug systematically when behavior is wrong.
   - Reproduce the failure with the smallest page, route, component test, browser trace or network fixture that shows it. Use `references/web-quality-release.md` to classify the cause by layer, payload and ownership.
   - Add regression evidence at the lowest layer that is sufficient, then run a browser smoke test for visible flows.

6. Verify in a real browser.
   - Run the repository's formatter, type check, lint, unit and component tests, and the build or the affected checks.
   - Apply `references/web-quality-release.md` for conformance checks, API observability, checks of performance and Core Web Vitals, writing test code and linting it for smells, **TC traceability** (`createTcSuite` / local TC sidecar), and **`madge` import-graph deprecation checks**. For a UI/UX redesign, apply the rules for stress viewports and `N/A` in `references/web-ui-quality.md`.
   - For API-backed UI, test component states, API client parsing/error translation, and at least one browser/E2E smoke path when feasible.
   - Inspect the rendered page in a browser for any visible UI change, responsive behavior, empty/error states, and console/network errors.
   - Return the complete canonical client-record member defined in `../product-ui-ux-design/references/delivery-contract.md` for testing Phase 1 and the design verdict. The member includes its applied rule/decision, affected files/components, preserved behavior, exact command, immutable candidate binding, producer member/version actually exercised, artifacts, tested route/server, viewport/container sizes, themes/input modes/states, criterion-mapped observations, console/network checks, coverage boundary, and gaps. The browser render proves only the content layer that was captured; it cannot close the member of an embedded host, or a producer member that is not bound. `testing-strategy` records whether the evidence as a whole is sufficient before the design owner records the verdict, which is bound to the candidate.
   - If a change affects what happens in the browser at run time and lower layers cannot prove the behavior, a browser smoke test is a completion gate. This includes changes to routing, browser storage and session restore, how streams and fetches reach their final state, behavior when the page becomes visible or moves between foreground and background, prompts for permissions or capabilities, callbacks from a WebView bridge, upload and media flows, and rendered loading, error and final states. If the browser or app server is missing, first attempt normal setup; if still unavailable, stop at `pre-runtime-test-ready` or `blocked` and name the owner, attempted commands, residual risk, and next unblock action. `pre-runtime-test-ready` is handoff-only, not merge-ready, release-ready, or complete.
   - Check accessible names, labels, focus order, keyboard navigation, contrast and text wrapping, and that ARIA is used only where semantic HTML is not enough.

## Non-Negotiable Rules

- Do not use mocked happy-path component tests as proof that API integration works.
- Do not add Effects for state that can be derived from props/state during render.
- Do not ship user-visible UI without inspecting the rendered page in a browser when layout or interaction changed.
- Do not add hidden keyboard traps, icon-only controls without accessible names, or critical actions that work only with a mouse.
- Handle configurable shortcuts in one place: the registry, the enforcement of reserved keys, overriding and unbinding, and isolation from inputs and modals. See `references/web-ui-quality.md`.
- Do not let transport errors from the server leak into the text that users see; map them to useful UI states.
- Handle finite values in one place, as `references/react-architecture.md` describes: parsing, display labels, defaults and unknown values. Also replace the raw values in tests that do not test this boundary.
- For high-risk actions, show explicit pending, final, retry and support states, as `references/react-architecture.md` describes.
- Do not debug a React or browser failure only by reading code if you can collect a browser reproduction, console output, a network trace, a screenshot or a focused test.
- Do not claim that a web client fix is complete without naming the browser or rendered verification that you ran. If required browser/runtime verification is unavailable after remediation, the status is `pre-runtime-test-ready` or `blocked`, not complete.

## Reference Loading

- When you audit this skill or derive it again from its sources, read `references/source-evidence-map.md` for its sources, the limits of the current extraction, and what was kept, merged or discarded.
- For embedded H5 inside a host (mini-program `web-view` / native WebView / payment / vendor app WebView), read `references/embedded-h5-in-host.md` (the contracts on the host side stay in `miniapp-product-dev` and `app-cross-platform-dev`).
- To extract rules from a Figma design AND a React/web monorepo together (mapping package classes, checking design tokens against each other, finding deprecation markers), read `../skill-extraction-workflow/references/two-source-extraction-pattern.md`. Use it if both sources are available. It gives design rules and implementation rules that agree, with tokens checked across both sources.
- For component decomposition, state ownership, effects, routing, forms, and data fetching, read `references/react-architecture.md`.
- For workbench shells (including standalone batch-operations workbenches) and dense review, report, assignment, resource, assistant, media/capture, or app-hosted workspace state-machine patterns, read `references/complex-workspace-patterns.md`.
- For browser accessibility, keyboard/focus, responsive behavior, and visual verification, read `references/web-ui-quality.md`.
- For API integration, caching, error handling, testing, performance, build, and deployment readiness, read `references/web-quality-release.md`.
