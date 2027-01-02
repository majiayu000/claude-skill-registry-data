---
name: write-rust
description: Write, review or clean up Rust so that binaries stay small, builds and tests stay fast and idle processes stay quiet, when changing Rust code, adding a crate, exposing Rust to Swift, Kotlin, Python or Node, or when a Rust project is bloated, slow to compile, flaky to test or fills the disk.
argument-hint: "[path] [--new] [--report]"
---

## Context

Repository: !`git rev-parse --show-toplevel 2>/dev/null || echo "(not a git repository)"`
Manifests: !`out=$(git ls-files 2>/dev/null | grep -E '(^|/)Cargo\.toml$' | head -20 | tr '\n' ' '); echo "${out:-(none)}"`
Profiles: !`out=$(git ls-files 2>/dev/null | grep -E '(^|/)Cargo\.toml$' | head -40 | xargs grep -n -A6 '^\[profile' /dev/null 2>/dev/null | head -40); echo "${out:-(none)}"`
Toolchain: !`out=$(git ls-files 2>/dev/null | grep -E '(^|/)(rust-toolchain(\.toml)?|\.?mise\.toml|\.tool-versions)$' | head -5 | xargs grep -nE 'rust|channel|nextest' /dev/null 2>/dev/null | head -8); echo "${out:-(not pinned)}"`
Cargo commands: !`out=$(git ls-files 2>/dev/null | grep -E '(^|/)(Makefile|justfile|AGENTS\.md|CONTRIBUTING\.md|[^/]+\.(sh|yml|yaml))$' | head -80 | xargs grep -hoE '(cargo|\$\(CARGO\)) (build|test|check|clippy|nextest|run|rustc)[^|;&]*' 2>/dev/null | cut -c1-140 | sort -u | head -16); echo "${out:-(none)}"`

## Instructions

**The one rule: write every crate to the standard before anyone complains, prove it on the artifact that ships, and leave a check that keeps it true.** Each trap here is easy to explain once someone points at it, and each one shipped because nobody did: cargo drops a setting that does not apply without an error, and a manifest that looks right stays wrong for months. A great result is a number before and after, with cargo, clippy, or a script in the repository holding it there. Open [examples/report.md](examples/report.md) before reporting on a repository, and check the draft against [examples/rejected.md](examples/rejected.md).

### Process

1. **Pick the path.** Parse `$ARGUMENTS`: a path (default the repository root), `--new` for a project that does not exist yet, and `--report` to propose without changing.

   | Ask | Take |
   |---|---|
   | Write or review Rust code | [references/code.md](references/code.md) and [references/tests.md](references/tests.md) for what the change touches. Report a setup gap in one line and leave it alone. |
   | Add a crate to a workspace | Step 2, then [references/cargo.md](references/cargo.md) for the crate, its crate type, its bindings, and its build and test commands. Add the template's profiles and lints to the root when they are missing, and say what they change for the other crates. Then steps 6 and 7 for what you added; when nothing can run, give the commands that prove it. |
   | A project that does not exist yet | Step 2, then the template in [references/cargo.md](references/cargo.md) with the library from [Boundaries](references/code.md#boundaries) in it, then steps 6 to 8. |
   | A repository that is too big, too slow, flaky, or due for the standard | Steps 3 to 8. |

   An analysis, a "why" question, and `--report` edit no tracked file: take steps 3 and 4, read the reference behind each large share, and go to step 8 with proposals in place of changes. Building in the repository's own `target` is fine.

2. **Decide whether Rust earns its place** before adding a crate or porting code. It does for work bound by CPU, for one core that several platforms link, and for a resident process that must stay small. Glue around I/O, UI, and vendor SDKs stays in the language of its host, because each crossing adds a binding, a build step, and a second place to fix a bug. For a port, find the measured hot path first and port only that.

3. **Scan the setup:**

   ```bash
   d="${CLAUDE_SKILL_DIR}"; python3 -I "${d:-$HOME/.agents/skills/write-rust}/scripts/audit.py" <path>
   ```

   It prints the facts of each workspace and the gaps a match can find. Leave vendored sources and recorded test evidence as they are. Add `--tree` in a repository you trust, because it runs cargo there: it counts the dependencies that `-p` and `--workspace` compile apart, and tells whether two crypto libraries ship. A finding is a lead: read the code and the build scripts before acting on it.

4. **Measure what the complaint names**, and keep each number with the command that produced it. Without a complaint, measure every row that applies, because the worst cost is often one nobody has noticed. When another build is running, wait for it or label the timing as loaded.

   | Complaint | Measure |
   |---|---|
   | Size | Every shipped file over 1 MB, grouped into Rust, other code, and data. Then each Rust binary stripped, as it is and under [other release settings](references/cargo.md#compare-release-settings). |
   | Build | A rebuild after `touch` on a source file in the crate people change most, then `cargo build --timings` for the crates that dominate a cold build. |
   | Tests | Compile time and run time apart, then the slowest tests. Stable `cargo test` prints no times per test, so without nextest time each test binary. |
   | Disk | `target` by profile, with `incremental` apart. |
   | Idle or battery | The installed build while nothing happens. On macOS, `top -l 2 -s 60 -pid <pid> -stats pid,time,csw,sysbsd,idlew` prints running totals twice, and the difference between the two samples is the cost of that minute. Then read every timer the audit lists. |

   State Rust's share first. When data, assets, or another language holds most of a package, say so and name that work, because no cargo setting reaches it.

5. **Fix the largest share first**, from the reference that covers it:
   - Size, builds, disk, bindings, and dependencies: [references/cargo.md](references/cargo.md).
   - Slow, hanging, or flaky tests: [references/tests.md](references/tests.md). A test that fails only under load can be a product bug, so find the cause before touching the test.
   - Idle work, writes, memory, and hangs: [references/code.md](references/code.md).

6. **Prove each change on the result, not the diff:**
   - **A profile or crate type.** `cargo rustc ... -v` shows the flag on the final crate's `rustc` line, and the stripped artifact is smaller than before.
   - **`opt-level = "s"`.** The product's own benchmark or slowest user action holds, and the suite passes under the shipped profile (`cargo nextest run --cargo-profile <name>`). Without a benchmark, write a temporary one first, or leave the crate at `3`.
   - **A stripped dynamic library.** The system it ships to loads the file, because a file can be smaller, signed, and still refused.
   - **A panic setting, crate type, or binding.** Build the shipping archive of every platform, because a link that passes on one target or in a debug build can fail on another. Run the consumers' tests, and call a temporary exported function that panics, because the bindings turn bad input into an error without one.
   - **A lint, a size limit, or a cap.** Plant the fault it exists for and watch it fail, then restore.
   - **A speedup.** Time the same command from the same cache state, at a comparable load.

7. **Hold the gain in the repository.** Each one below is a line in the existing check or release entry, never a second system beside it.
   - Clippy with `-D warnings` over `--workspace --all-targets` runs in the gate, for every target that ships. When the gate caches results, `clippy.toml` belongs in the key.
   - The release fails, before it uploads, when a binary or the whole package passes its size limit. Copy [scripts/check-size.sh](scripts/check-size.sh) into the repository, and set each limit about 5% above today's measured size.
   - The gate trims `target/debug` past a cap. Copy [scripts/trim-target.sh](scripts/trim-target.sh).
   - The instruction file names one scoped test command, one full gate, and the selection both use.

8. **Stop at an uncommitted tree and report** in the user's language, in the shape of the example: Rust's share, each change with its before and after, the planted fault that proves each guard, what was not measured, and what needs the owner's decision. A `--report` run lists proposals in order of measured gain, with no guards.

### Rules

- Never delete, skip, or retry a test to make a build or a gate pass. An unneeded or slow test is a finding (`prune-tests` when installed).
- Never run `cargo clean` or delete inside `target` while another session builds or tests, because it loses its work. Cargo holds no lock while tests run, so the trim script also looks for a running cargo and for programs started from the folder.
- Never change the public API, default features, edition, minimum Rust version, or panic behavior of a published crate as part of a cleanup. Report it for the owner.
- Never add a dependency for what the standard library or a crate already in the tree does.
