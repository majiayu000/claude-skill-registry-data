---
name: test-performance
description: "Benchmark, diagnose, and optimize test-suite runtime in any language: slow files and tests, import/startup hotspots, CPU and RSS, heap growth, fixture and server lifecycle cost, and slow paths in modular or monorepo suites, without losing coverage."
---

# Test Performance

Use evidence first. The goal is a real, measured speed or memory improvement in
the repository's test suite with coverage intact, not runner tuning by
guesswork.

These rules are language- and framework-agnostic. Before measuring, discover
the repository's own test runner, per-file and per-test filters, parallelism
flags, reporters, and CI entry points from its build files (`Makefile`,
`package.json`, `pyproject.toml`, `go.mod`, `Cargo.toml`, `pom.xml`,
`build.gradle`, etc.), contributor docs, and `.github/workflows/`. Commands
below are examples; substitute the repository's equivalents.

## Workflow

1. Read root and scoped contributor guidance (`AGENTS.md`, `CLAUDE.md`,
   `CONTRIBUTING.md`, or equivalents) for every area you may touch, especially
   guidance on test helpers, fixtures, lazy loading, and server lifecycle.
2. Establish a baseline before changing code:
   - For full-suite ranking, produce per-file and per-test durations with the
     runner's timing or machine-readable report (JUnit XML, JSON reporter,
     `pytest --durations=0`, `go test -json`, `cargo nextest` JUnit, etc.).
   - For modular or monorepo suites, run the smallest relevant package or
     module slice before jumping to the full sweep.
   - For a scoped hotspot, run one file serially with resource accounting:
     `/usr/bin/time -v <runner> <file> <serial-flag>` on Linux
     (`/usr/bin/time -l` on macOS).
   - For suspected import, module-load, or startup cost, enable the runtime's
     import timing (for example `python -X importtime`, `node --cpu-prof`,
     Vitest/Jest import-duration reporting, JVM class-loading logs).
3. Separate wall and runner noise from real file cost:
   - Compare runner-reported duration, test-body timing, import or startup
     breakdown, wall time, and max RSS.
   - Re-run single files when grouped or full-suite numbers look stale or
     noisy.
   - If a grouped run reports a lane failure but the machine-readable report
     says tests passed, record it as harness noise and verify the suspect file
     directly.
4. Pick the next attack by return and risk:
   - High return: one file or test dominates seconds or RSS and has a clear
     root cause.
   - High leverage: one shared module, barrel, or package entry point makes
     every package's tests load a broad runtime.
   - Lower risk: static descriptors, parsing, routing, auth bypass for tests,
     registry fixtures, or test server lifecycle.
   - Higher risk: real memory or runtime behavior, live external services,
     protocol contracts, or broad production refactors.
5. Fix the root cause, not the symptom:
   - Move static metadata and parsing into narrow helpers or lightweight
     artifacts reused by both the full runtime and fast paths.
   - Prefer dependency injection, explicit fixtures, and pure helpers over
     broad mocks.
   - Reuse suite-level servers, clients, databases, or containers when a fresh
     handshake is irrelevant to the test; reset state instead of restarting.
   - Keep schedulers and background loops off unless the test proves
     scheduling.
   - Keep heavyweight runtime loads behind explicit execution boundaries so
     metadata-only paths never pay for them.
6. Preserve coverage shape:
   - Do not delete a slow integration proof unless the exact production
     composition is extracted into a named helper and tested.
   - Keep one cheap integration smoke test when cross-component wiring
     matters.
   - State explicitly what incidental coverage was removed, if any.
7. Re-benchmark the same command on the same machine after the change and
   compute seconds plus percent gain.
8. Update the running report when requested or when this thread is tracking
   one. Include before/after commands, artifacts, coverage notes,
   verification, and next attack order.
9. Commit and push only when the user asked for it. Stage only the files
   touched for this attack.

## Modular and Monorepo Suites

Use this section when the suite is split into packages, modules, plugins, or
workspaces, or when shared entry points fan out into many test runs.

1. Map the suite shape first:
   - per-package or per-module source tests;
   - package-boundary or published-artifact tests (tests run against the built
     or packed output rather than source);
   - the full workspace sweep;
   - import or startup memory per package, if the repository has a tool for
     it.
2. Start narrow, then widen:
   - one package changed: run that package's tests.
   - shared or public entry point changed: add representative consumers from
     each kind of dependent package.
   - loader, build, or packaging changed: add package-boundary checks and
     build proof.
   - unknown shared behavior: run package groups before the full sweep.
3. Treat tooling failures as product signals: machine-readable output must
   parse, warnings and errors must be classified rather than hidden, and
   command output should include wall time, exit code, and peak RSS when
   available.
4. Benchmark on comparable hardware and load. Use a clean remote or CI runner
   when packaging, platform behavior, or isolation is part of the proof, and
   clean up any remote resources you created.
5. If performance depends on the packaged artifact, measure the packaged
   artifact rather than trusting source-only timing.

## Metric Collection

Collect at least one stable metric before and after, on the same machine with
the same command. For remote comparisons, reuse the same runner type and, when
possible, the same instance.

| Metric          | Use for                            | Preferred source                                                        |
| --------------- | ---------------------------------- | ----------------------------------------------------------------------- |
| wall time       | user-visible suite cost            | `/usr/bin/time -v` (Linux) / `-l` (macOS), runner total, CI job timing  |
| runner duration | test body plus setup cost          | runner per-file/per-test report (JUnit XML, JSON, `--durations`)        |
| import/startup  | broad module or runtime loads      | runtime import timing, CPU profile of the first test                    |
| max RSS         | memory pressure and OOM risk       | `/usr/bin/time`, runner memory reporting, container/cgroup stats        |
| CPU user/sys    | CPU-bound vs wait-bound split      | `/usr/bin/time`, CI job timing when local CPU is noisy                  |
| heap evidence   | real leak vs retained object graph | heap snapshots or allocation profiles (see below)                       |

Scoped command with CPU and RSS (Linux):

```bash
timeout 240 /usr/bin/time -v <runner> <file> <serial-flag> <verbose-flag>
```

Examples of the placeholder: `go test ./pkg/foo -p 1 -v`,
`pytest path/to/test_foo.py -p no:xdist -v`, `cargo test -p foo -- --test-threads=1`,
`npx vitest run path --maxWorkers=1 --reporter=verbose`.

Escalate to heap analysis when RSS keeps growing across intervals, workers run
out of memory, or the suspect code retains application objects. Use the
runtime's tools: `pprof` heap profiles (Go), `tracemalloc` or `memray`
(Python), `--heapsnapshot-signal` or `--inspect` snapshots (Node), heap dumps
with a retainer analyzer (JVM), `heaptrack` or `valgrind --tool=massif`
(native). Do not call RSS growth a leak until snapshots or retainers support
it.

## Common Root Causes

- Full application or plugin runtime loaded just to read static data.
- Runtime registry lookups used where an already-loaded fixture or a pure
  parser would suffice.
- Broad barrel, index, or package entry-point modules pulled into hot tests;
  aliases that route focused subpaths back into the broad graph.
- Tooling that loads runtime code just to render metadata, reports, or policy
  scores.
- Tests reusing real config or home-directory state instead of synthetic,
  isolated state.
- Partial mocks that import the real module around a broad dependency.
- Module or import caches reset per test, forcing fresh imports in loops.
- Shared fixtures seeded once per suite while dependent runtime state resets
  per test, forcing hidden reinitialization.
- Per-test server, client, database, or container startup when a state reset
  would suffice.
- Expensive defaults (model, auth, provider, or config resolution) paid by
  idle fixtures that never use them.
- Optional feature discovery triggered before checking whether the input
  needs that feature.
- Parallel runs contending on a shared cache, temp directory, port, or
  database without per-worker isolation.
- Real sleeps, timeouts, or retry backoffs where a fake clock would do.

## Verification

- Always run the targeted tests that prove the change.
- For source changes, run the repository's changed-files or affected-targets
  gate before pushing, or the full suite if none exists.
- For test-only changes, run the exact edited tests or the changed-tests gate.
- Run the build when touching lazy loading, build output, packaging, dynamic
  imports, or public surfaces.
- When the change may alter a public API surface, diff it between the merge
  base and the tested head with the repository's API-diff tooling, if it has
  any.
- For modular-suite fixes, verify at least one representative package group
  plus the changed gate; measure the packaged artifact if the problem only
  exists there.
- If dependencies are missing or stale, ask before reinstalling with the
  repository's package manager; then retry the exact failed command once.
- Use the report format:

```markdown
| Metric         | Before |  After |          Gain |
| -------------- | -----: | -----: | ------------: |
| File wall time |   `Xs` |   `Ys` |  `-Zs` (`P%`) |
| Max RSS        |  `XMB` |  `YMB` | `-ZMB` (`P%`) |
| CPU user/sys   | `X/Ys` | `A/Bs` |       explain |
```

## Handoff

Keep the final concise:

- Root cause.
- Suite or package scope.
- Files changed.
- Before/after wall, runner/import, CPU, and RSS numbers where available.
- Leak classification if memory was involved: real leak, retained object
  graph, or inconclusive.
- Coverage retained.
- Verification commands.
- Remote runner ID or workflow URL for remote proof.
- Commit hash and push status.
