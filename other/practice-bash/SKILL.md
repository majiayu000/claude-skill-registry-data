---
name: practice-bash
description: 'Use when writing, reviewing, or refactoring Bash or POSIX shell scripts, shell test suites, and shell helper libraries. Not for Python packaging, container image builds, or CI service configuration.'
---

# Bash practice

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

This skill lists only the Bash 5.3, POSIX.1-2024, ShellCheck, shfmt, and Bats changes an agent would miss, and it changes no pin or remote system.

## Before you write

Grounded on 2026-12-12 against bash 5.3, shellcheck 0.12.0, shfmt 3.15.0, and bats-core 1.14.0.

Read the project's pins first: the shebang (`bash` or `sh`), `.shellcheckrc`, `.editorconfig` (`language_dialect`, `indent_style`), `package.json` for a `bats` devDependency, and any `bats_require_minimum_version` floor in the suite. The project's pinned version and existing tools win: a project on an older `bash` keeps that version where newer releases changed its rules. Never raise a pin or a dialect unless the task asks.

## Picks for new code

| Job | Pick | Replaces | Why |
|---|---|---|---|
| Shell test helpers | `bats-assert`, `bats-support`, `bats-file` through `bats_load_library` | assertions copied into each test file | they ship from the `bats-core` organization beside the runner |
| `sh` scripts | `shellcheck -s sh` and `shfmt -ln=posix` | bash-mode checks on a `sh` script | bash-only syntax warns in `sh` mode, and `shfmt` rejects `[[ ]]`, `select`, and `function` in posix mode |

Picks cover new code and projects. In existing projects, follow the project's choice, say so once, and do not migrate unasked.

## What changed

| Area | Stale form or assumption | Current form | Since |
|---|---|---|---|
| Command substitution without a child | `$(cmd)` when no fork is wanted | `${ cmd; }`, or `${\|cmd;}` to put the result in `REPLY` | bash 5.3 |
| Array subscripts | `unset 'a[$k]'` assumed to expand `$k`; `@` and `*` assumed not to be keys | `unset` takes the subscript without expanding it, and `@` and `*` are ordinary keys of associative arrays | bash 5.2 |
| `shopt` name for array expansion | `assoc_expand_once` | `array_expand_once`; `assoc_expand_once` is a deprecated synonym | bash 5.3 |
| `wait -n` | assumed to keep every job in the table | in posix mode it removes notified jobs and can return ended process substitutions | bash 5.3 |
| Second `coproc` | warning on a second coprocess | `MULTIPLE_COPROCS` defaults on, so no warning | bash 5.3 |
| `read -E` | `read` without line editing | edits with `readline` and the default completion | bash 5.3 |
| `source -p` | `source` searching `$PATH` | `source -p PATH file` searches `PATH` | bash 5.3 |
| `compgen -V` | completions printed to stdout | `compgen -V name` stores them in `name` | bash 5.3 |
| `test` with more than 4 arguments | pre-5.3 grouping assumed | parenthesized groups parse like coreutils `test`; ambiguous expressions stay ambiguous, so keep tests short | bash 5.3 |
| `exit` in a trap | `exit` with no argument assumed to use the trap's own status | at trap top level, `exit` with no argument reuses the `$?` from before the trap | bash 5.3 |
| New variables | `date` arithmetic for elapsed time; no pathname order control | `BASH_MONOSECONDS` reads the monotonic clock; `GLOBSORT` orders pathname expansion; `BASH_TRAPSIG` holds the trapped signal number | bash 5.3 |
| `command` before a declaration builtin | assumed to change assignment parsing | keeps assignment parsing, a new POSIX requirement | bash 5.3 |
| `jobs` | `jobs` assumed to leave the list alone | running `jobs` clears the jobs list | bash 5.3 |
| `printf '%q'` output | exact bytes snapshotted across versions | the alternate form forces single quoting; do not snapshot its bytes across versions | bash 5.3 |
| ANSI-C quoting | `$(printf '\t')` or a literal tab | `$'\t'`; ShellCheck 0.12 removed SC3003 because POSIX.1-2024 specifies it | POSIX.1-2024 |
| `test` operators | `-ot`, `-nt`, `-ef` treated as bash-only | standard operators; ShellCheck 0.11 removed SC3013 | POSIX.1-2024 |
| `pipefail` | `set -o pipefail` treated as bash-only | POSIX option; ShellCheck 0.12 accepts it (SC3040) | POSIX.1-2024 |
| `cat` in a pipeline | ShellCheck warning on `cat file \| cmd` | SC2002 is off by default; enable `--enable=useless-use-of-cat` only if the project asks | ShellCheck 0.11 |
| `grep -q` under `pipefail` | `cmd \| grep -q` in a pipeline | ShellCheck 0.12 warns (SC2337) that it hides failure | ShellCheck 0.12 |
| Recursive copy | `cp -r` | `cp -R`; ShellCheck 0.12 warns (SC2336) | ShellCheck 0.12 |
| EditorConfig | `.shellcheckrc` as the only option file | EditorConfig `shellcheck.*` keys are read too | ShellCheck 0.12 |
| Bats pipes | `run a \| b` | `run bats_pipe` with each pipe written as a backslash followed by a pipe, which mimics `pipefail` by default | bats-core 1.10.0 |
| Bats version floor | no floor | `bats_require_minimum_version`, which needs 1.7.0 or later, or the `bats-backports` plugin on older runners | bats-core 1.7.0 |
| Bats status checks | `$status` read by hand | `run -N` (for example `run -1`) or `run !` for an implicit status check | bats-core 1.5.0 |
| Bats long-lived children | a child inherits FD 3 and `bats` waits on it | close FD 3 with `cmd 3>&-` before spawning it | unconfirmed on 2026-12-12 |
| Bats shared values | values set in `setup_file` and not exported | `export` them from `setup_file` so tests see them | unconfirmed on 2026-12-12 |

## Check the work

On an untrusted checkout, such as a contributor pull request, read the build, test, and task scripts first. Run them only with the user's consent or in a credential-free sandbox: they run project code with your process access, and a timeout bounds only duration.

Run each command under `timeout`, from the project root. Prefer the project's own `Makefile` or `package.json` scripts when they exist.

```sh
timeout 120 shfmt -l -d .
timeout 120 shellcheck -S warning -x ./*.sh
timeout 300 bats test/
```

Pin the `shellcheck` version in CI: new releases add warnings that break clean builds. `bats test/` runs the top level of each directory without `-r`.

## Keep this skill current

When the grounding date is over 90 days old or a command fails as written, open the release pages in references/versions-and-sources.md, correct the facts, and update the date.

## Reach for more only when

No chapter is read by default. Open one only when the task is the kind named here.

| File | Load when the task is |
|---|---|
| `references/practices.md` | the task reviews existing code or designs a public API |
| `references/common-failures.md` | a build, test, or run fails and the cause is not yet known |
| `references/security.md` | the task handles untrusted input, authentication, secrets, cryptography, deserialization, file paths, or subprocesses |
| `references/concurrency.md` | the task adds threads, async tasks, shared state, locks, channels, or cancellation |
| `references/performance.md` | the task optimizes a measured hot path |
| `references/testing.md` | the task writes or repairs tests |
| `references/versions-and-sources.md` | the task pins or upgrades a tool, or the grounding date is more than 90 days old |
