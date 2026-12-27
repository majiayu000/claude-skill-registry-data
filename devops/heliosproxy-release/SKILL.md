---
name: heliosproxy-release
description: Cut a HeliosProxy release. Bump version → CHANGELOG → release notes → quality gates → commit → tag → push. The `crates-io.yml`, `release.yml`, and `docker.yml` workflows publish on tag push. Use when the user says "release", "cut a version", "publish to crates.io", "tag a release", or "bump version".
allowed-tools: Bash(git *), Bash(cargo *), Bash(gh *), Read, Edit
related: [heliosproxy-overview, heliosproxy-install]
---

# Cut a release

Tag-driven publish. Pushing an annotated `vX.Y.Z` tag whose version
matches `Cargo.toml` triggers:
- [`.github/workflows/crates-io.yml`](../../../.github/workflows/crates-io.yml) (`cargo publish --locked`),
- [`.github/workflows/release.yml`](../../../.github/workflows/release.yml) (Linux/macOS `x86_64` + `aarch64` archives built with `all-features,postgres-topology,oads,observability`, `.sha256` checksums, and GitHub Release notes from `docs/releases/X.Y.Z.md`), and
- [`.github/workflows/docker.yml`](../../../.github/workflows/docker.yml) (`ghcr.io/heliosdatabase/hdb-heliosdb-proxy:X.Y.Z`).

🟡 Mutating, irreversible — once a version is published to crates.io, it
cannot be overwritten (only yanked).

## Surfaces

| Step | How |
|---|---|
| Bump version in `Cargo.toml` (+ `Cargo.lock`) | `Edit Cargo.toml` and `cargo update -p heliosdb-proxy` |
| Update `CHANGELOG.md` + `docs/releases/X.Y.Z.md` | `Edit` |
| Run quality gates | `scripts/ci-local.sh`, `heliosdb-proxy check`, Criterion & user-path gates |
| Commit | `git commit -m "release: X.Y.Z"` |
| Push commit & wait for `main` CI | `git push` |
| Tag & push tag | `git tag -a vX.Y.Z -m "vX.Y.Z" && git push origin vX.Y.Z` |

## Recipes

### Recipe 1: Standard release flow

```bash
cd HeliosDB-Proxy

# 1. Bump version in Cargo.toml (e.g. "3.4.0" -> "3.5.0") and refresh Cargo.lock
cargo update -p heliosdb-proxy

# 2. Finalize CHANGELOG.md ("## [3.5.0] - YYYY-MM-DD"), docs/releases/3.5.0.md,
#    README.md container tags, docs/admin-api.md version examples, and the
#    versions in .claude/skills/ (compiled into the binary).

# 3. Run all mandatory quality gates (fmt, clippy, test matrix, MSRV 1.86,
#    shipped config checks, Criterion bench-gate, and live user-path gate),
#    then dry-run cargo publish:
cargo publish --dry-run --locked

# 4. Commit and push to main first
git add Cargo.toml Cargo.lock CHANGELOG.md README.md docs/
git commit -m "release: 3.5.0"
git push

# 5. Once CI on main is green, create and push the annotated tag
git tag -a v3.5.0 -m "v3.5.0"
git push origin v3.5.0
```

### Recipe 2: Watch workflow runs and verify crates.io

```bash
gh run watch --workflow crates-io.yml -R HeliosDatabase/HeliosDB-Proxy

curl -s https://crates.io/api/v1/crates/heliosdb-proxy | jq '{
  default_version, max_stable_version, num_versions
}'
```

### Recipe 3: Verify tag ↔ `Cargo.toml` match before pushing

```bash
TAG=v3.5.0
CARGO=$(grep -m1 '^version = ' Cargo.toml | cut -d'"' -f2)
[ "${TAG#v}" = "$CARGO" ] && echo "OK: tag matches Cargo.toml" \
                          || echo "MISMATCH: $TAG vs $CARGO"
```

### Recipe 4: Yank a defective version (never delete)

```bash
cargo yank --vers 3.5.0 heliosdb-proxy
```

## Pitfalls

- **Tag and `Cargo.toml` version must match** (`v3.5.0` ↔ `version = "3.5.0"`).
- **Push the commit to `main` and wait for CI before pushing the tag.**
- **3.x minor releases are additive** — keep existing `proxy.toml` defaults
  and public Rust API signatures backwards-compatible (deprecate rather
  than removing public items).

## See also

- `.github/workflows/crates-io.yml`, `.github/workflows/release.yml`, `.github/workflows/docker.yml`
- `heliosproxy-install` — installing published releases
- `CHANGELOG.md` and `docs/releases/`
- Code: [`Cargo.toml`](../../../Cargo.toml)
