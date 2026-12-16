---
name: add-mcp-tool
description: Use when adding a new tool or prompt to the MCP server in packages/mcp, or changing an existing tool's inputs, reply or description.
---

# add-mcp-tool

A tool is all the user's agent ever sees of Reelsmith: its name, description, input schema and
reply text. The tool file is a thin adapter: zod input, then a use case in `src/application/` (or
a service directly for a plain lookup, as `find-visual-moments.tool.ts` does), then a reply built
with `tool-kit.ts`. Rules live in `src/domain/`, engines behind ports. Start by copying the
closest tool:

| Your tool                                        | Copy                                                            |
| ------------------------------------------------ | --------------------------------------------------------------- |
| Reads saved work (analysis, plans), returns text | `find-visual-moments.tool.ts`                                   |
| Writes saved work                                | `plan-edit.tool.ts`, `revise.tool.ts`                           |
| Runs an engine, a binary or a download           | `install-assets.tool.ts` (job + its own port), `render.tool.ts` |
| Returns images                                   | `look.tool.ts`                                                  |

## 1. Before you start

- **Quick call or job.** A tool that runs an engine, a binary (ffmpeg, whisper) or a download is a
  job (decision 0002): hosts give up on a call after 60 s, and a long clip gets there. A job costs
  nothing when the work is fast; the call returns the result directly inside the 40 s wait.
  Reading or writing work files and pure domain rules are a quick call.
- **Ownership.** A job or a new port needs `src/container.ts`, which `start-workstream` keeps for
  the lead. If your brief does not give you `container.ts`, ask for it before you start. A quick
  tool on existing services never touches it. Engine work in another package (an ffmpeg graph
  goes in `packages/encode`, see `ffmpeg-graph`) is that package's change, with its owner.
- **Reuse.** When another tool already does a step you need (`look.tool.ts`'s private
  `targetFromJob` turns a render jobId into its reel file), move it to `src/application/` and
  import it in both tools.
- **Saved files.** When the tool changes what a saved file holds (`revisions.json`, the zod schemas
  in `src/adapters/fs-work-*.ts`), new fields are optional so files written before still load, and
  the README's "Files it writes" and decision 0003 say what changed.
- Error codes are plain strings (`engineError(code, message, hint)`): a new code needs no schema
  change.

## 2. The tool file: `src/adapters/tools/<name>.tool.ts`

- `export function register<Name>Tool(server: McpServer, services: Services): void`, calling
  `server.registerTool('<snake_name>', { title, description: DESCRIPTION, inputSchema, annotations }, handler)`.
- `inputSchema`: a zod shape. Every field has `.describe()` saying where the agent gets the value
  (`'analysisId returned by analyze'`) and is bounded (`.min`, `.max`, ranges, `.max` on arrays).
- `annotations`: always `readOnlyHint` and `openWorldHint` (`true` only for network access), plus
  `destructiveHint` when not read-only (`false` unless it deletes or overwrites the user's files).
- `DESCRIPTION`, a const string, in this order: what the tool does and returns, with where files
  land; when to call it among the other tools; for a job, the wait sentence
  (`Waits up to about 40 s. … otherwise a jobId to poll with job_status.`) and what repeating the
  same call does.
- A path from the agent goes through `resolveUserPath(path, services.homeDir)` (`~`, Windows paths).
- Log through `services.logger`. stdout is the MCP protocol: one stray line breaks the connection.

## 3. The reply

- Success: `textResult(lines.join('\n'), structured)`. Lines: the ids first (`analysisId: …`),
  then the content, and last a `next:` line naming the exact next call
  (`next: call look with this jobId to check the reel.`). `structured` holds the same values
  under the same names.
- Expected failure: `return errorResult(engineError('CODE', message, hint))`, where the hint is the
  exact call or fix (`Did you mean \`font:inter\`?`). Never throw; a throw reaches the agent as a
  protocol error with no hint.
- A tool that checks a plan answers with every issue at once, as `plan_edit` and `revise` do:
  `{ ...textResult(formatIssues(issues), { issues }), isError: true }`.
- Job: `describeJob(services, await waitForJob({ services, job, extra, waitMs: services.config.waitMs }))`.
  It builds both the text and `structured`; your result's fields reach them through step 4 of
  "A job". `waitForJob` sends progress only when the host asked, and the host cancelling the call ends
  only the wait.

## 4. A job

1. `src/domain/job.ts`: the kind in `JobKind`, a prefix in `JOB_PREFIX` (say `'gj'` for a new gif kind), its
   fields in `JobInput` and `JobResult`.
2. `src/application/<name>.ts`:
   - `submit<Name>(deps, req)`: run every check that can fail fast (unknown id, missing file, disk
     space) before queueing, then `queue.submit({ kind, key, input, force })`. `key` is
     deterministic, so the same request returns the same job (`queue.findReusable(key)`).
   - `create<Name>Worker(deps): JobWorker`: `prepare` returns the output paths (it runs inside the
     machine-wide engine lock), `run` passes `signal` on and calls `onProgress`, `cleanup` removes
     partial output after a failure, a cancel or a server restart.
3. `src/container.ts`, `assemble`: the worker in `workers` (typecheck fails until it is there).
4. `src/adapters/tools/job-result-text.ts`: `resultFields`, and `resultLines`/`nextLines` with a
   `next:` line for your result. `nextLines` reads any result with `outputPath` as a reel and says
   "call look", so set `outputPath` only for a reel.
5. `src/adapters/tools/job-status.tool.ts`: name your kind everywhere it lists job kinds (the
   description, the `jobId` `.describe()`, the unknown-job hint).
6. Files for the user go in `REELSMITH_HOME` under names from `src/domain/naming.ts`: write
   `<file>.part`, rename when done, never overwrite (`withCopyNumber`). A new kind of file beside
   a reel also goes into `takenReelNames` (same file), as share copies do, so a later reel never lands next to
   an old one.

## 5. A new engine port

1. `src/ports/<name>.port.ts`: the interface, returning `Result`, its error codes in the doc
   comment.
2. `src/adapters/fakes/fake-<name>.adapter.ts` (deterministic, no binaries) and
   `src/adapters/real/real-<name>.adapter.ts` over the engine package's public API.
3. `test/contract/<name>.contract.ts` (`<name>Contract(label, make)`), run on the fake in
   `test/contract/fakes.test.ts` and on the real adapter in
   `test/integration/real-contracts.int.test.ts`. Every engine port gets one; `BackdropMaker` and
   `ShareCopier` have none yet, which is a gap, not the pattern.
4. Wiring: `EngineAdapters` and `createRealEngine` in `container-real.ts`; the fake in
   `fakeAdapters` and the name in `ENGINE_PORTS` in `container.ts`; the port in the real-mode
   override list in `test/unit/container.test.ts`; the port in your use case's `Deps`, which
   `Services` extends. A port the server can run without is optional (`shareCopier?`): it still
   gets a fake in `fakeAdapters`, stays out of `ENGINE_PORTS` and the override list, and the tool
   answers with a warning when it is missing.

## 6. Register it: `src/server.ts`

- Import and call `register<Name>Tool` in `createServer`.
- Add the name to `TOOL_NAMES`: `createUnavailableServer` answers every name there with the
  start-up error, and `test/unit/container.test.ts` and `test/tools/flow.test.ts` fail until it is
  listed.
- Add the tool to `INSTRUCTIONS` where it fits the flow, and name it in the description of each
  tool an agent calls just before it.
- If the reply gives the agent something it plans from (an analysis, a starter plan), send the
  style guide with `guideLines(style)` as `story` and `list_assets` do, and add a case to
  `test/tools/style-guide.test.ts`.
- A prompt instead of a tool: `src/adapters/tools/<name>.prompt.ts` with `server.registerPrompt`,
  like `edit-reel.prompt.ts`; prompts are not in `TOOL_NAMES`.

## 7. Tests

- `test/tools/<name>.test.ts` on `startHarness()` (`test/harness.ts`: fake engine, SDK client over
  `InMemoryTransport`): the happy path's text, structured content and `next:` line; every error
  code with `isError` and its hint. `overrides` replaces any adapter, `clock` included, so a reply
  with times can be checked exactly.
- A job, also: `startHarness({ waitMs: 20, overrides: { <port>: <slow fake> } })` returns a jobId
  that `untilDone(h, jobId)` finishes; the same call gives the same jobId;
  `job_status { jobId, cancel: true }` leaves no partial file. See `test/tools/jobs.test.ts`.
- Pure rules: `src/domain/<name>.test.ts` next to the code, or in `test/unit/`.
- `pnpm check` runs unit tests and golden checks, not `test/integration/`. With a new port or a
  new dependency, run `pnpm test:integration` on a Mac with ffmpeg and whisper installed: the real
  contracts, and `stdout-clean.int.test.ts`, which builds and spawns `dist/main.js`.
- Use it as an agent would: build (`pnpm --filter @reelsmith/mcp... build`; the `...` also builds the packages
  it uses), register the server
  in Claude Code (README, "Register the server") and ask for the task in plain words.

## 8. Docs and report

- `packages/mcp/README.md`: a row in the tools table (in the order an agent uses them), plus the
  "Files it writes" table and the ports list when they change.
- `docs/decisions/0003-package-apis.md`: the section of every package you changed; in
  `@reelsmith/mcp`, the tool in the Tools list and a one-line bullet.
- `pnpm changeset`: `@reelsmith/mcp` minor for a new tool, patch for a change to an existing one,
  plus every other package you changed.
- Before it merges, re-render the golden clips and attach the stills (CLAUDE.md, `golden-render`);
  the report says whether pixels or sound changed.
- The "ready to merge" report (`start-workstream`) quotes the tool's description and one sample
  reply, so the engineer reviews what agents will read.
