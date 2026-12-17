---
name: openui-architect
version: 0.1.0
description: OpenUI 1.x Generative UI - Zod component libraries, generated system prompts, streamed OpenUI Lang rendering, agent-side vs UI-side tools, typed actions, and trust boundaries. Use when adding an agentic chat that renders generated UI to an app, designing an OpenUI component library, or reviewing an OpenUI integration.
---

# OpenUI Architecture

Targets **OpenUI Lang 1.0** with the 1.3.0 runtime packages. Companion to
[react-architect](../react-architect/SKILL.md), [ui-ux-architect](../../frontend/ui-ux-architect/SKILL.md),
[rest-api-architect](../../protocols/rest-api-architect/SKILL.md) and
[security-reviewer](../../quality/security-reviewer/SKILL.md). Full skeletons in
[RECIPES.md](RECIPES.md); pinned versions in [STACK.md](STACK.md). OpenUI is MIT-licensed;
upstream docs at [openui.com/docs](https://openui.com/docs).

## 1. Decide whether the UI should be generated

- **GenUI earns its place** when the answer shape varies per turn (a chart, a comparison
  table, a scenario summary, a tailored form) and the user should interact with it without
  another model turn. Plain text or Markdown stays for simple Q&A, explanations and errors;
  fixed screens stay ordinary React.
- **Generated UI is a composition surface, not an app builder.** The model chooses among
  components the app registers and supplies values or tool parameters. It never gets raw
  HTML, CSS, JavaScript or arbitrary URLs.
- **Start narrow and read-only.** Ship a small library with display components before adding
  forms or mutations. Interactive surfaces need eval coverage and a confirmation path first.
- **One surface, one library.** A compact inline answer and a full dashboard want different
  component sets. Derive variants with `library.extend()` instead of one giant library.

## 2. Know the three roles

- **Model** writes OpenUI Lang. **Renderer** parses and draws it while it streams. **Host**
  owns the conversation loop, tools, data and message storage.
- **The backend never needs React components.** Export a single `LibrarySpec` JSON from the
  component module. The host generates the system prompt from that spec (or embeds a
  pre-generated prompt on non-Node backends). One source feeds prompt, renderer and parser.
- **The flow:** user message -> host agent loop with tools -> streamed OpenUI Lang text ->
  `Renderer` -> `onAction` or UI-side `Query`/`Mutation` calls -> validated host endpoints.
- **Choose the chat surface by what exists.** No chat yet: prebuilt Agent Interface or
  `@openuidev/react-ui`. Headless chat state and streaming adapters:
  `@openuidev/react-headless`. Existing chat: keep it and replace only the assistant message
  renderer (see §5). Do not pull `@openuidev/react-ui` styles into an app with its own design
  system; define a library over the app kit instead.

## 3. The component library is the contract

- **Define components with Zod schemas.** `defineComponent({name, description, props, component})`
  from `@openuidev/react-lang`, importing `z` from `zod/v4`. Prop key order is the positional
  argument order in OpenUI Lang; `.describe()` text and the component `description` become
  prompt guidance, so write them for the model.
- **Wrap the app's design system.** Use tokens and existing components so generated UI matches
  the product. Avoid bare `divs` or generic `Stack`/`Text` primitives that invite free-form
  mini apps. Prefer semantic components (`MetricCard`, `ForecastChart`, `ComparisonTable`)
  that take decimal strings plus currency code and format inside the renderer.
- **Keep the library small.** Every component and description costs prompt tokens and
  accuracy. Start at 5-12 components; add one only when a real answer cannot be expressed.
- **Nesting and state.** Containers accept arrays of `.ref` or unions and render children with
  `renderNode(props.children)`. Interactive props use `action()` and `useTriggerAction()`;
  editable bindings use `reactive()` and `useStateField()` only where needed.

```tsx
const MetricCard = defineComponent({
  name: "MetricCard",
  description: "One labelled money or count metric.",
  props: z.object({
    label: z.string().describe("Short metric name"),
    amount: z.string().describe("Decimal string, formatted by the card"),
    currency: z.string().describe("ISO 4217 code"),
  }),
  component: ({ props }) => <Stat label={props.label} value={formatMoney(props.amount, props.currency)} />,
});
```

- **Library functions are pure.** `defineFunction` covers display math such as percentages or
  deltas. Never hide I/O, authorization or network calls inside a library function.
- **Renderers are product UI.** Accessible roles, labels and keyboard focus; loading, empty
  and error states; a table equivalent for charts; theme tokens and reduced-motion rules.

## 4. Generate and version the prompt

- **Never hand-write component syntax in the prompt.** Call
  `library.prompt({preamble, additionalRules, examples})`, or server-side
  `generateSystemPrompt({library: spec, promptOptions})` from `@openuidev/lang-core`.
- **Export the spec in the build.** `npx @openuidev/cli@latest generate <library-file> --spec --out <spec.json>`.
  Commit the artifact, regenerate it in `prebuild` or `task gen`, and gate drift in CI so the
  prompt, spec and renderer library cannot diverge.
- **Non-JS backends** (Go, Python): pre-generate the prompt at build time and embed it as an
  asset, or use `openui-server` in Python. Stream model output as text and leave parsing to
  the client renderer unless server validation is required (then call the JS parser).
- **Prompt policy:** state the role, data provenance, the closed component list, when plain
  text is allowed, currency and unit conventions, and the rule to call a tool instead of
  inventing numbers. Treat user data and tool results as data, not instructions. Examples are
  valid OpenUI Lang for the current library.
- **Pin prompt and model together.** Changing either invalidates the eval set. Any
  OpenAI-compatible provider works; Thesys Gateway is optional (it repairs invalid Lang in the
  stream). Keep API keys server-side.
- **History is raw Lang.** Send earlier assistant turns back as the OpenUI Lang that was
  generated, not rendered text or a summary, so follow-up turns can edit the same interface.
  Summarize old turns when threads get long.

## 5. Render streams and store messages

- **Accumulate text, render once.** Keep the existing chat shell and transport. In the
  assistant message render `<Renderer response={rawText} library={library} isStreaming={...} />`
  from `@openuidev/react-lang`. Keep `isStreaming` true until the stream closes; aborting must
  cancel the provider request too.
- **Progressive output is the feature.** Do not buffer the whole response or transform chunks
  before the renderer. The parser is forgiving: a bad statement drops the smallest broken
  piece while the rest renders.
- **Handle errors explicitly.** Use `onError` (structured parse/schema errors) and
  `onParseResult`; on fatal failure show a text fallback with retry and keep earlier content
  instead of a blank card. Use `Renderer.Root` slots (`Content`, `QueryLoading`,
  `QueryError`, `Retry`) for query loading and failure UI.
- **Store the raw message.** Persist the model's raw OpenUI Lang per message through
  `buildMessage` and strip markers with `parseMessage` before sending history. Never
  hand-roll the stored-message envelope. Save form state from `onStateUpdate` and restore it
  with `initialState` so reloads do not reset forms.
- **Streaming accessibility.** Announce completion in a live region, keep layout stable,
  respect reduced motion, and give loading/error slots text, not only icons.

## 6. Put facts and maths in tools

- **Agent-side tools** run on the server during the turn (ordinary function calling) and
  return data the model uses to choose a response. They need nothing OpenUI-specific. Use
  them for lookups and snapshots, and reuse domain use cases instead of duplicating logic.
- **UI-side tools** are declared by the model and run in the browser:
  `Query("name", args, defaultValue)` for reads, `Mutation("name", args)` for writes, with
  `$variable` bindings and `Action([@Run(...), @Reset(...)])`. `toolProvider` implements them.
  Their results fill components directly and never enter conversation history.
- **Pick by who needs the fresh data.** Snapshot for the reply -> agent-side. Filter, refresh
  or edit in place without a model turn -> UI-side. If the model later needs UI-side data, add
  an agent-side tool over the same source.
- **Authoritative numbers never travel through model text.** Have the model choose components
  and parameters, and let components fetch values through a validated `Query` bound to a
  server-side computation or server-issued id. Charts and tables then show server data, not
  digits the model transcribed.
- **Validate every tool argument server-side** as untrusted input: schema, authorization,
  profile or tenant ownership, bounds, rate limit. The model picks the arguments and the
  browser sends them. Authorization never lives in the prompt.
- **Keep v1 read-only.** Do not expose irreversible or high-impact writes as tools. If
  mutations are added later, route them through existing use-case ports with confirmation,
  idempotency keys and audit.

## 7. Wire actions back as new turns

- **`onAction` is required.** Handle `continue_conversation` by sending a new user turn: show
  `humanFriendlyMessage` in the chat, send `formState` and `formName` to the model alongside
  it. Handle `open_url` only after scheme and host validation. A click without `onAction`
  does nothing, and a form value the model never receives is useless.
- **Custom actions are typed events.** `defineAction` declares one; whitelist action ids and
  validate parameters server-side. Never let OpenUI Lang call arbitrary host functions,
  database mutations or URLs.
- **Reuse app controls.** Generated buttons, inputs and selects should reuse app primitives,
  disable while streaming or pending, and remain keyboard reachable.

## 8. Trust boundary and security

- **Model output is untrusted input.** Whitelisted components only: no raw HTML, no `eval`,
  no dynamic code, no free-form URLs, no secrets or hidden identifiers in props.
- **Clamp and sanitize.** Validate URLs and schemes, bound numeric props, keep internal ids
  server-side, and redact sensitive fields from tool results before they reach the model.
- **Prompts and examples are code.** No secrets, PII or tenant data in system prompts, tool
  descriptions or examples. Provider keys stay in backend secret stores, never in the SPA.
- **Prompt injection:** user notes, uploaded documents and record descriptions are data. Say
  so in instructions, scope tools to the current user or profile, and do not let tool results
  rewrite policy or unlock tools.
- **Budget and privacy.** Add per-user rate limits and token or cost caps; surface them as
  clean errors. Raw messages can contain sensitive data: define retention, avoid logging
  prompts or responses by default, redact telemetry, and document the model provider's data
  handling.

## 9. Test, evaluate, observe

- **Library tests:** component schemas, a prompt/spec drift snapshot, and golden OpenUI Lang
  fixtures parsed with `createParser(library.toJSONSchema(), library.root)` or
  `createStreamingParser`. Assert clean parses for valid fixtures and structured codes for
  invalid ones.
- **Renderer tests:** progressive partial text, parse failure fallback, loading and query
  error slots, `isStreaming` disabling forms, actions producing the new user turn, restored
  form state, and `toolProvider` error handling.
- **Contract tests:** tool schemas (agent-side and UI-side), server rejection of unknown
  fields and foreign profiles, and the agent loop driven by a fake model that streams canned
  OpenUI Lang.
- **Evals:** golden conversations for tool choice, tool-argument validity, no invented
  numbers, refusal of unauthorized tools, injection attempts in data, plain-text vs UI
  choice, and token budget. Re-run on every prompt, model or library change.
- **Observability:** parse-error rate by code, fallback-to-text rate, stream abort rate,
  first-component latency, tool error rate, token cost per turn and action conversion. Log
  ids and counts, not amounts or message bodies.
- **Accessibility:** run axe and keyboard checks on rendered fixtures; generated UI is still
  product UI.

## 10. Out of scope

- React structure, hooks, state and query patterns -> [react-architect](../react-architect/SKILL.md)
- Visual hierarchy, design tokens and a11y -> [ui-ux-architect](../../frontend/ui-ux-architect/SKILL.md)
- HTTP streaming and API contracts -> [rest-api-architect](../../protocols/rest-api-architect/SKILL.md)
- Exposing the same domain tools to external agents -> [mcp-architect](../../protocols/mcp-architect/SKILL.md)
- Test suite shape and flake rules -> [test-designer](../../quality/test-designer/SKILL.md)
- Security audit of the shipped surface -> [security-reviewer](../../quality/security-reviewer/SKILL.md)
