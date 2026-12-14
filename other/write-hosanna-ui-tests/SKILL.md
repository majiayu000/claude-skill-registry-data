---
name: write-hosanna-ui-tests
description: Create, extend, diagnose, or repair deterministic Hosanna Vitest UI integration and regression tests on native Roku and its browser emulator. Use for live-service fuzzy content checks, controlled mock or precondition scenarios, target-specific coverage, image readiness, visual proof reports, or translating an interactive Hosanna MCP debugging session into committed TypeScript tests.
---

# Write Hosanna UI Tests

Author ordinary Vitest TypeScript tests. Global setup imports `@tantawowa/hosanna-tools/testing/vitest`; the worker fixture imports `@tantawowa/hosanna-tools/testing/vitest/fixture`. Application support may import shared types and helpers from `@tantawowa/hosanna-tools/testing`. MCP is an interactive discovery aid only; committed tests never invoke an AI or MCP server.

This skill owns application-level integration and regression coverage. For a
hermetic behavioral contract around a framework component inside `hosanna-ui`,
use
[add-regression-contract-suite](../add-regression-contract-suite/SKILL.md).

Hosanna UI targets Roku only. Browser coverage exercises Roku emulation; it does
not establish support for another application platform.

## Workflow

1. Read `integration/hosanna-test.config.ts`, `integration/fixture.ts`, and the closest existing tests.
2. Read [references/regression-strategy.md](references/regression-strategy.md) to choose live-service, controlled-state, or external-platform coverage. Read [references/test-api.md](references/test-api.md), then [references/examples.md](references/examples.md) when adding a flow.
3. Select one target and an explicit named precondition. Use `createHosannaTestTarget()` and `test.runIf(...)` for genuine platform differences. Start the relevant test in Vitest watch mode.
4. Use Hosanna MCP to inspect the live screen, hierarchy, focus, collection metadata, image state, logs, and screenshots and to perform remote or touch input.
5. After every meaningful action, add its deterministic TypeScript equivalent. Add an observable wait before the next state-dependent action or assertion.
6. For editorial or service-driven content, discover runtime IDs from semantic rows and cells. Assert minimum counts, required row types, loaded artwork, navigation outcomes, and data compatibility without pinning titles, order, or a fixture programme ID.
7. Locate controls by stable application `id` or `testId`. Before visual proof, require image success with HTTP(S) URI, ready status, positive rendered dimensions, and decoded bitmap dimensions.
8. Capture named `hs.proof` evidence only at review-worthy states such as focus styling, populated grids, privacy disclosures, compatibility dialogs, purchase outcomes, or platform sheets. Include the controls and images that explain the screenshot.
9. Reset the precondition and rerun from the beginning. Repeat until it passes without intervention, then run outside watch mode and inspect the HTML report, proof images, and configured full-run WebM.

## Guardrails

- TypeScript is the only executable test source. Never create JSON recordings, replay suites, or a second intermediate format.
- A configured browser WebM is review evidence only. Never treat it as a
  recorder, replay source, or substitute for assertions.
- Never call or recreate the deleted `hst test:record` or `hst test:ui` replay
  runners, replay logic, or recording MCP tools. An application's
  `npm run test:ui` script is expected to invoke Vitest directly.
- Never persist runtime `_hid` values.
- Do not replace genuine content integration coverage with maintained fixture catalogues. Prefer the real non-production service for browse, categories, Bible, search, metadata, artwork, and deep-link compatibility.
- Use controlled mocks only when the outcome itself must be forced, such as purchase success/cancellation/failure, backend faults, or incompatible-version gates. Keep the rest of that flow real.
- Do not pin editorial row order, content titles, or permanent programme IDs unless that exact content is the contract. Discover real content dynamically and fail clearly when the service no longer supplies the required semantic shape.
- Prefer observable waits. Use `hs.pause(ms, reason)` only when the external platform exposes no observable state.
- Never accept an image-bearing proof merely because its container exists. Require a non-empty URI, `loadStatus: "ready"`, and positive rendered and decoded bitmap dimensions. Assert `loadWidth`/`loadHeight` only when the control requests a fixed decode size.
- Do not assert after every key press; assert meaningful acceptance states.
- Do not capture a screenshot after every action. Proofs document meaningful acceptance moments and do not replace state assertions.
- Do not turn every proof into a pixel baseline. Use target-specific visual matching only when exact appearance is itself the regression requirement.
- Treat live-service errors, empty required data, broken images, and incompatible payloads as test failures. Do not invent a separate `BLOCKED` result.
- Never put credentials in source, console output, diagnostics, or screenshots. Use declared `envSecret` values.
- Do not accept a test that passes only after the AI manually changed app, registry, account, or backend state.
- Keep product-specific account, entitlement, fixture, and mock-store setup in the application repository.
- Use browser Channel Store mocks only on browser targets. Physical Roku purchase coverage uses Roku Pay billing testing/test users and must be opt-in and serial.
