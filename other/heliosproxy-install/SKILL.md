---
name: heliosproxy-install
description: Install HeliosProxy from crates.io or build from source. Pick feature flags. Verify with `--version`. Use when the user says "install heliosproxy", "set up the proxy", "cargo install heliosdb-proxy", or hits a "command not found" on `heliosdb-proxy`.
allowed-tools: Bash(cargo *), Bash(rustc *), Bash(heliosdb-proxy *), Bash(which *), Read
related: [heliosproxy-overview, heliosproxy-start, heliosproxy-config]
---

# Install HeliosProxy

Two paths: install the published binary from crates.io (or prebuilt
GitHub release / container image), or clone the repo and `cargo build`
for development. Default features are minimal (`pool-modes`); opt in to
additional Cargo feature flags explicitly.

## When to use

- Fresh machine: no `heliosdb-proxy` on `$PATH`
- Need a specific build (auth proxy, plugins, edge proxy, topology, etc.) compiled in
- Reproducing an issue from a specific version
- Working on the proxy itself (developer install)

🔵 Read-only on the system; reversible (`cargo uninstall heliosdb-proxy`)

## Surfaces

| Surface | When to use |
|---|---|
| `cargo install heliosdb-proxy --locked` | Operator install from crates.io (default features) |
| `cargo install heliosdb-proxy --locked --features all-features,postgres-topology,oads,observability` | Install from crates.io with the features of the prebuilt binaries |
| `git clone … && cargo build --release` | Developer install with custom `--features` |
| Prebuilt binary from a GitHub release | Linux / macOS x86_64 and aarch64, built with `all-features,postgres-topology,oads,observability` since 3.5.0. Linux needs glibc 2.28 or newer (no musl) |
| `scripts/install.sh` in the repository | Downloads that binary, checks its SHA-256 and installs it |
| `ghcr.io/heliosdatabase/hdb-heliosdb-proxy:3.5.0` | Container deploy (Docker/K8s), same features, `linux/amd64` and `linux/arm64` |

## Recipes

### Recipe 1: Install latest from crates.io (default features)

```bash
cargo install heliosdb-proxy --locked
heliosdb-proxy --version
# heliosdb-proxy 3.5.0
```

Default features: `pool-modes` (Transaction Replay, Switchover Hold Gate,
`INSERT` Batching, `EXPLAIN (HELIOS)`, SCRAM auth, HTTP/MCP gateways,
`heliosdb-proxy check`, and Prometheus metrics are always built in).
`cargo install` installs both `heliosdb-proxy` and `helios-plugin`.

Requires Rust 1.86+ (MSRV). Check with `rustc --version`.

### Recipe 2: Install a specific version or add as a library dependency

```bash
cargo install heliosdb-proxy --version 3.5.0 --locked

# Or add heliosdb-proxy to another Rust project's Cargo.toml:
cargo add heliosdb-proxy@3.5.0
```

### Recipe 3: Install with all daemon features

```bash
cargo install heliosdb-proxy --locked --features all-features,postgres-topology,oads,observability
```

`all-features` enables every proxy feature module (`pool-modes`,
`query-cache`, `routing-hints`, `lag-routing`, `rate-limiting`,
`circuit-breaker`, `query-analytics`, `multi-tenancy`, `auth-proxy`,
`ldap-auth`, `query-rewriting`, `wasm-plugins`, `graphql-gateway`,
`schema-routing`, `anomaly-detection`, `edge-proxy`, `distribcache`,
`heliosdb-topology`). Three features are not part of it:
`postgres-topology` (`[topology] provider = "postgres"` / `"patroni"` and
`[auto_promote]`), `oads` (`[oads]`) and `observability` (`[observability]`,
OpenTelemetry traces).

See [`_index/feature-matrix.md`](../_index/feature-matrix.md) for
which feature unlocks which subsystem.

### Recipe 4: Developer install from source

```bash
git clone https://github.com/HeliosDatabase/HeliosDB-Proxy.git
cd HeliosDB-Proxy
cargo build --release --features all-features,postgres-topology,oads,observability
./target/release/heliosdb-proxy --version
```

For a faster compile during iteration, select only the features you need:

```bash
cargo build --features wasm-plugins,auth-proxy,anomaly-detection
./target/debug/heliosdb-proxy --version
```

### Recipe 5: Docker image

```bash
docker pull ghcr.io/heliosdatabase/hdb-heliosdb-proxy:3.5.0
docker run --rm ghcr.io/heliosdatabase/hdb-heliosdb-proxy:3.5.0 --version
```

The image is published by `.github/workflows/docker.yml` on every
release tag push. For a local image build:

```bash
docker build -t my-heliosproxy:dev -f docker/Dockerfile .
```

### Recipe 6: Verify the install and deploy embedded skills

```bash
heliosdb-proxy --help                  # subcommands (check, top, shard, cluster, install skills) + daemon flags
heliosdb-proxy --version               # heliosdb-proxy 3.5.0
which heliosdb-proxy                   # ~/.cargo/bin/heliosdb-proxy
heliosdb-proxy install skills --dry-run
```

## Pitfalls

- **MSRV failure during `cargo install`** — confirm `rustc --version` is
  ≥ 1.86 (`rustup update stable`).
- **`linker 'cc' not found`** — install a C toolchain
  (`apt install build-essential` / `xcode-select --install`).
- **`--features wasm-plugins` pulls `wasmtime`** — disabled in the default
  build so minimal installs compile quickly and stay small.
- **Uncompiled feature enabled in `proxy.toml`** — in permissive mode
  startup logs a warning; run `heliosdb-proxy check -c proxy.toml --strict`
  (or set `strict_config = true`) to fail fast when a configured subsystem
  is missing from the binary.
- **Two topology features** — `postgres-topology` tracks the primary of
  PostgreSQL and Patroni clusters, `heliosdb-topology` that of HeliosDB
  nodes (`[topology] provider = "heliosdb"`). Only the second one is part
  of `all-features`.

## See also

- `heliosproxy-start` — once installed, daemonize it
- `heliosproxy-config` — `proxy.toml` authoring and `heliosdb-proxy check`
- `heliosproxy-release` — how new versions land on crates.io
- crates.io: <https://crates.io/crates/heliosdb-proxy>
- docs.rs: <https://docs.rs/heliosdb-proxy>
- Container: `ghcr.io/heliosdatabase/hdb-heliosdb-proxy`
- Code: [`Cargo.toml`](../../../Cargo.toml) (feature flag list)
