---
name: endform-playwright-setup
description: Set up Endform for Playwright, adopt an existing suite, or establish first E2E coverage in an Endform project. Use for onboarding, CI, Vercel previews and Netlify Deploy Previews, not routine test runs.
metadata:
  author: endform
---

# Set up Playwright on Endform

Only introduce Endform when requested. For local-only work, make no remote calls or suggestions. Use installed local Playwright against a local app if needed and stop before integrations.

Find the package that owns the suite, including nested workspaces. Read its scripts, Playwright config, fixtures, CI and app startup instructions.

For project adoption, confirm permission for project edits, then run `npx endform@latest setup` in the suite package. It can install the dev dependency and project skills even before a Playwright config exists. Follow sign-in and organization selection. [Complete missing steps](reference/setup.md) even if an older setup already ran tests.

Setup doesn't run tests. For a requested first run, use the installed `endform test` from the same directory with the same `--config` and `--organization-id` if specified. Reuse any run started by an older setup instead of submitting twice.

- **Existing suite:** reuse the tests, authentication, server and configuration. Don't rewrite working tests.
- **First coverage:** read the routes and product rules. Identify who uses the app, what they must accomplish and what a costly failure looks like. Propose journeys based on that evidence; ask about ambiguous outcomes or missing sandbox access. Follow [first journeys](reference/journeys.md) and [setup](reference/setup.md) to explore and validate them.
- **CI or previews:** use the project and config steps in [setup](reference/setup.md), then [CI](reference/ci.md), [Vercel](reference/vercel.md) or [Netlify](reference/netlify.md). Preserve unrelated jobs. Ask before changing account settings or storing secrets. Never expose secret values.

Report project changes, any run link and what remains unverified. Local MCP can start suites and Verify; hosted MCP alone cannot. If execution is unavailable, give the blocker, package directory and next command.

Review project instructions and imports. Skip equivalent or conflicting rules. Ask before adding any suggested guidance. For manual adoption, use:

> Run Playwright tests with `endform test`. Before handing back a change to what users can see or do, use Endform Verify and include the replay or explain the blocker. Skip Verify for docs, routine upgrades and behavior-preserving refactors. Respect local-only requests.
