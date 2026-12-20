---
name: practice-go
description: 'Use when writing, reviewing, or refactoring Go code, or settling a design question about errors, concurrency, modules, or tests. Not for other languages or repository and CI setup.'
---

# Go practice

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

This skill replaces the Go 1.25 to 1.27 forms an agent writes from older memory and names the gates that prove a change.

## Before you write

Read the `go` and `toolchain` lines in `go.mod`, `go.work`, `.golangci.yml`, `gglint.toml`, the `Makefile` or `justfile`, and the CI workflows. The project's pins and existing tools win: never raise a `go` line, a tool version, or a dependency unasked, and never use a symbol newer than the file's `go` line. Reference chapters carry older review stamps, so confirm a claim from them with `go version` and the release notes.

Grounded on 2026-12-12 against Go 1.27.5.

## Picks for new code

| Job | Pick | Replaces | Why |
|---|---|---|---|
| Linting | `gglint` | `golangci-lint` v2, or `staticcheck` alone | owner default: it runs its analyzers through `go vet -vettool`, reads `gglint.toml`, and exits `1` on findings, `2` on a config error, and `3` when a package fails to load |
| Property testing | `rapid` | `testing/quick` | typed generators with shrinking; `testing/quick` has neither |
| JSON at a new boundary | `encoding/json/v2` | `encoding/json` v1 | v2 rejects invalid UTF-8 and duplicate object names by default |

Picks cover new code and projects. In existing projects, follow the project's choice, say so once, and do not migrate unasked.

## What changed

| Stale form | Current form | Since |
|---|---|---|
| `wg.Add(1)` then `go func() { defer wg.Done(); ... }()` | `wg.Go(func() { ... })` | 1.25 |
| `time.Sleep` to settle concurrent code in tests | `testing/synctest` bubble with a fake clock | 1.25, stable |
| free-form `t.Log` for structured test output | `t.Attr("key", value)` | 1.25 |
| `fmt.Sprintf("%s:%d", host, port)` for a dial address | `net.JoinHostPort(host, port)`; `go vet` has a `hostport` check | 1.25 |
| `httptest.NewServer` inside a synctest bubble | `httptest.NewTestServer`, which uses an in-memory fake network | 1.27 |
| hunting leaks in goroutine dumps by hand | the `goroutineleak` profile in `runtime/pprof` and `net/http/pprof` | 1.27, stable |
| `ptrTo(v)` helper, or a declared variable plus `&v` | `new(expr)` for an optional pointer value | 1.26 |
| `var e *T; errors.As(err, &e)` | `errors.AsType[*T](err)`; typed, compile-checked | 1.26 |
| `%w` wrapping `*E` where `E` itself implements `error` | wrap the value `E`; `go vet` reports the pointer form because `errors.Is` and `errors.As` miss it | 1.27 |
| a package-level generic function with a name prefix | a generic method on the type; interface methods still cannot declare type parameters | 1.27 |
| `strings.LastIndex` plus slicing | `strings.CutLast` | 1.27 |
| shallow copy of a `*url.URL` | `u.Clone()` and `url.Values.Clone()` | 1.27 |
| `github.com/google/uuid` for new code | the standard `uuid` package | 1.27 |
| `io.Copy(io.Discard, resp.Body)` before `Close` | `defer resp.Body.Close()` alone; HTTP/1 close drains unread bytes up to a conservative limit | 1.27 |
| `encoding/json` at a new strict boundary | `encoding/json/v2`; v1 stays supported and is backed by v2, so its error text may differ | 1.27 |
| the `inline` struct tag option in v2 | the `embed` tag option | 1.27 |
| `go tool doc` | `go doc`, which also takes `package@version` and `-ex`; `cmd/doc` and `go tool doc` were deleted | 1.26 |
| hand-merged duplicate `require` blocks | `go mod tidy`, which merges them for `go 1.27` modules | 1.27 |
| `asynctimerchan=1` in `go.mod` `godebug` or `//go:debug` | the setting is removed and the build fails; timer channels are always unbuffered | 1.27 |
| `go mod init` followed by a hand-picked `go` line | `go mod init` writes the running toolchain version; set the line you need with `go mod edit -go=...` | 1.26 |
| hand-editing old idioms | `go fix ./...` first; it gained `atomictypes`, `embedlit`, `slicesbackward`, and `unsafefuncs` in 1.27, and `fmtappendf` was removed | 1.26 to 1.27 |
| a `go test` that compiles with a symbol newer than the `go` line | `go test` runs the `stdversion` vet check by default, so it fails before the tests run | 1.27 |
| In a project that already uses golangci-lint: a v1 config with `linters.disable-all` | `version: "2"`, `linters.default: none`, and formatters under `formatters:`; `golangci-lint migrate` converts a v1 file and leaves a `.bck` copy but does not migrate comments | v2 |

## Check the work

On an untrusted checkout, such as a contributor pull request, read the build, test, and task scripts first. Run them only with the user's consent or in a credential-free sandbox: they run project code with your process access, and a timeout bounds only duration.

Prefer the repo scripts (`just check`, `make test`) when they exist. Otherwise run each under a timeout:

```sh
timeout 300 go build ./...
timeout 120 go vet ./...
timeout 60 sh -c 'test -z "$(gofmt -l .)"'
timeout 300 gglint run -format agent ./...
timeout 600 go test -race -shuffle=on -count=1 ./...
timeout 300 govulncheck ./...
```

`gofmt -l` exits zero even when it lists files, so the `test -z` form is the one that fails. Column alignment changed in 1.27, so a first run on older code may list files once; format them, then re-run. `-race` is unsupported on `freebsd/arm64` and `windows/arm64`.

## Diagnosing a Go failure or false pass

Keep the original command, working directory, revision, local edits, output and exit status. Record `go version`, module and workspace selection, GOROOT, cache and scratch roots, tool pins, target, CGO, tags, experiments, race mode, overlays and runtime limits. Compare the exact base with the candidate under the same conditions, reusing evidence when it matches, and change one suspected cause at a time.

Check which code and tools ran before attributing a failure to the patch. Follow `go version -m <binary>` and `go env GOBIN` against the build recipe, tool pin and active release; if a pinned tool is missing or mismatched, build it into fresh scratch with `GOBIN="$scratch" go install <command>@<version>` when authorized, verify both versions, and prepend that directory to `PATH` for the original target and the baseline, never replacing a global binary. For standard packages that resolve inside an outer module, run the tree's own `bin/go list -export -f '{{.Export}}' "$GOROOT/src/bytes"` with matching PWD and GOROOT, and test a disposable symlink under a directory with no enclosing module, removing only the temporary link.

For `error obtaining VCS status: exit status 128`, check the actual failing child directory and its ancestors for Git repository, worktree, index, common-directory, config and ceiling overrides, and treat an empty `.git` marker as a candidate only when `git status --porcelain` exits 128 and the marker is an empty directory. Check free bytes and inodes, then set both `TMPDIR` and `GOTMPDIR` to a private directory on a writable scratch parent outside `HOME` and all repositories. Keep VCS stamping enabled and other gate settings unchanged; never add `-buildvcs=false`, edit home metadata, or change permissions. A separate approved quarantine needs a fresh emptiness check; stop on access denial.

After sourcing a scenario file in a persistent shell, check `HOME` first: a temporary home can hide global Git config, break hooks, change the account visible to `gh` and redirect `go env GOCACHE GOMODCACHE`. Compare `git config --global --get user.email >/dev/null`, cache paths and the failing output against a clean shell running the same revision; never override Git identity to compensate, and source trusted scenario files only in a subshell with their consumer.

For Go toolchain tests that disagree with intended defaults, inspect the generated files in the tree that produced the binary: `src/cmd/go/internal/cfg/zdefaultcc.go` (`DefaultCC` should be a bare compiler name for automatic discovery, not an absolute path), `src/internal/buildcfg/zbootstrap.go` (`DefaultCGO_ENABLED` should be `""` for automatic selection, not `"1"`) and the generated `GOEXPERIMENT` defaults. Rebuild from `src` with an explicit environment (intended `PATH`, real `HOME`, valid scratch and cache paths, required `GOROOT_BOOTSTRAP`, `GOENV=off`, `GOTOOLCHAIN=local`) and read both files back; for a missing-compiler test repeat the narrowed `PATH` with `CC=` and `CGO_ENABLED=`. For a `TestScript` rerun use `-count=1` and require the named `--- PASS: TestScript/...` line.

For a module-replacement failure, inventory the graph first, use a module-aware parser for single and grouped `replace` directives, and drop only offending workstation paths with version-aware `go mod edit -dropreplace`, then tidy and compare selected versions and major paths with the replaced graph. Request a needed newer version explicitly with `go get <module>@<version>` rather than a local path. Never report a required check as passing because a diagnostic run passed.

## Lint exit status and matched controls

`gglint` exits `0` for no findings after configured filtering, `1` for remaining findings, `2` for usage or configuration errors, and `3` for a package-load, analyzer, tool or interruption failure; any other status is reported unchanged. Capture stdout, stderr and the scanner's actual exit status before piping or formatting, and never treat empty output or an empty `findings` array as clean without exit `0`. A package-load failure is not a clean scan. Read `gglint rules -selected` and the effective `gglint.toml` (discovery walks upward to a Git boundary or world-writable directory) and preserve mode, enabled and disabled rules, test coverage, build tags, complexity limits and exclusions during repairs. `typecheck` findings cannot be suppressed; fix the compiler or type error. Use `-fix` only when source edits are authorized and understood, never in a read-only scan; after a repair or approved exception, rerun the original scan with the same package patterns, config, mode and filtering flags.

## Keep this skill current

When the grounding date is over 90 days old or a command fails as written, open the release pages in references/versions-and-sources.md, correct the facts, and update the date.

## Reach for more only when

| File | Load when |
|---|---|
| `references/index.md` | the topic is not named in this skill and you need the chapter map for one of 200+ topics |
| `references/modern-go.md` | the task uses a Go 1.18 to 1.27 feature this skill does not list |
| `references/advanced-resources.md` | the task needs a primary source: a proposal, a paper, or a compiler internals reference |
| `references/concurrency.md` | the task designs goroutine lifecycles, worker pools, channels, or cancellation |
| `references/errors-and-resilience.md` | the task designs error types, retries, timeouts, or circuit breakers |
| `references/networking.md` | the task writes TCP, UDP, or Unix socket code |
| `references/http-and-apis.md` | the task adds an HTTP handler, middleware, or client |
| `references/api-design.md` | the task designs a REST or RPC contract, versioning, pagination, or bulk endpoints |
| `references/mcp-and-agents.md` | the task builds an MCP server, an MCP client, or an agent loop |
| `references/database.md` | the task touches SQL, connection pools, or migrations |
| `references/encoding-and-serialization.md` | the task writes a wire codec, a protobuf path, or a custom marshaler |
| `references/event-driven.md` | the task builds queues, pub/sub, or event handlers |
| `references/testing.md` | the task writes unit, table, or benchmark tests |
| `references/testing-advanced.md` | the task writes property, fuzz, load, or integration tests |
| `references/debugging-and-diagnostics.md` | the task uses `dlv`, `GODEBUG`, or a goroutine or heap dump |
| `references/performance.md` | the task profiles code or cuts allocations |
| `references/internals.md` | the task asks how the garbage collector, the scheduler, or the runtime behaves |
| `references/data-structures-and-caching.md` | the task picks a data structure or a cache |
| `references/project-patterns.md` | the task disputes package layout or module boundaries |
| `references/design-patterns.md` | the task picks or disputes a design pattern such as Adapter or Factory |
| `references/advanced-patterns.md` | the task integrates an AI or LLM SDK, or needs a pattern `design-patterns.md` does not cover |
| `references/cli-and-config.md` | the task adds command-line flags, config files, or environment loading |
| `references/style-synthesis.md` | naming or style conflicts between files of one project |
| `references/modules-and-dependencies.md` | the task edits `go.mod`, proxies, vendoring, or workspaces |
| `references/supply-chain-security.md` | the task needs an SBOM, checksums, signing, or module provenance |
| `references/ecosystem-and-tooling.md` | the task chooses a third-party library or framework |
| `references/migration-guides.md` | the task ports code between Go versions or from another language |
| `references/gglint.md` | the task runs `gglint`, reads its exit status, or answers its findings |
| `references/security.md` | the task handles auth, JWT, TLS, or untrusted input |
| `references/cloud-native.md` | the task deploys to Kubernetes or writes an operator or webhook |
| `references/observability.md` | the task adds logs, metrics, or traces |
| `references/file-io.md` | the task reads or writes files, or confines filesystem access |
| `references/platform-and-build.md` | the task sets build tags, cross-compiles, or changes release builds |
| `references/cgo-and-interop.md` | the task uses `import "C"` or calls a C library |
| `references/wasm-and-embedded.md` | the task targets WebAssembly or an embedded board |
| `references/ebpf.md` | the task writes eBPF programs |
| `references/distributed-systems.md` | the task builds consensus, leader election, or replication |
| `references/ai-ml-beyond-llm.md` | the task uses ML or vector search beyond LLM calls |
| `references/common-failures.md` | a build, test, or run fails and the cause is not yet known |
| `references/practices.md` | the task reviews existing code or designs a public API |
| `references/versions-and-sources.md` | the task refreshes this skill or checks where a fact came from |
