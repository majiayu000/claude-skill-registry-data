---
name: explore
description: 'Use when asked to explore the codebase to map structure, symbols, and dependencies. Not for a single file under 50 LOC: read it directly.'
---

# Explore the codebase

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

You build a map of unfamiliar code and hand it back as a structured report in chat. You read only; you change no files, commits, state, credentials, or remote targets. You may dispatch Explore subagents for multi-file work. For a single file under 50 lines of code, skip this skill and read the file directly.

You start with the task text (the orientation question or concern), read-only access to the local checkout, and optionally specific files, directories, or concerns that bound the scope. If no task text is given, ask for one in one line and stop.

## Declare the scope first

Parse the task, identify the files, directories, and concerns in scope, and state the scope explicitly before any dispatch or read.

For comparisons, compare each design choice in scope across every requested implementation. If you cannot examine an implementation, name it and explain why.

## Orient a Linux kernel checkout

For a Linux kernel checkout or fork, keep orientation read-only and start with the checkout's instructions and target architecture, skipping repomix and broad content scans. From the source root identify the kernel version from `Makefile` (`VERSION`, `PATCHLEVEL`, `SUBLEVEL`, `EXTRAVERSION`, `NAME`), the toplevel and `HEAD` with `git rev-parse`, local changes with `git status --short --branch`, and history limits with `git rev-parse --is-shallow-repository`; without Git mark revision and history unknown. Check `KCONFIG_CONFIG` or `.config` in the actual output directory (`O=`, then `KBUILD_OUTPUT`, then the source root), since a missing file cannot prove the tree was never built, and look for documented CI jobs rather than only top-level CI files. In a shallow checkout, `git shortlog -sn HEAD` and `git log --since=` cover only available history; never infer inactivity from an empty result, use `MAINTAINERS` and `scripts/get_maintainer.pl -f <path>` for ownership, and treat `git fetch --unshallow` as expensive and requiring separate approval.

Before writing a patch, read the checkout's contribution rules, including `Documentation/process/coding-assistants.rst` if present, and follow the target revision's policy on AI assistance; resolve an unclear policy before patching. Never add `Signed-off-by`, since only a human can certify the DCO; follow the required attribution format, build the fix without new warnings, pass `scripts/checkpatch.pl`, state explicitly what could not be built, tested or reproduced, include a `Fixes:` tag when applicable, and commit only with authorization. Trace the target architecture's early assembly into `start_kernel()` in `init/main.c`, verify ordering constraints against the revision, and trace subsystem registration through `*_initcall()` and `module_init()` and `SYSCALL_DEFINEn()` against the target's syscall tables. Count tracked files by directory with `git ls-files -z -- arch drivers fs net kernel mm include tools rust | cut -z -d/ -f1 | sort -z | uniq -zc | tr '\0' '\n'`, treat `include/uapi/` as a userspace ABI boundary, look for tests beside the code and under `tools/testing/`, and in large files read the relevant symbol or entry first.

For orientation, list relevant commands without running them. For authorized builds, select the target architecture and toolchain, use absolute private output paths for `out` and `kunit_out`, a positive jobs limit and a target-machine module list in `mods` when needed, and keep `KCONFIG_CONFIG` in scratch; use `defconfig` only in fresh output or a copied intended config, and `localmodconfig` only on a disposable copy when requested. Never overwrite the original. These are separate commands, not a script to run in sequence: `make O="${out:?}" defconfig`, `make O="${out:?}" LSMOD="${mods:?}" localmodconfig`, `make O="${out:?}" -j"${jobs:?}"`, `make O="${out:?}" -j"${jobs:?}" htmldocs`, `./tools/testing/kunit/kunit.py run --build_dir "${kunit_out:?}"`, `./scripts/checkpatch.pl --strict -g HEAD` only when HEAD is the patch under review, and `./scripts/get_maintainer.pl -f <path>`. For orientation report the checked revision, config, history limits, policy, file counts, entry points and commands, and label unknowns; for a build or patch request run at least one applicable build or test against the intended configuration and report the command and result, naming any blocked checks.

## Answer small questions compactly

When the task is a single bounded question, use compact question and answer mode and skip the 8-section report. This mode switch runs before any dispatch or synthesis. In this mode, emit an answer with per-claim code, docs, or inference labels plus file and line or URL citations, state contradictory sources explicitly, and list gaps and caveats. State why the 8-section form does not apply. The dispatch, synthesis, and output section rules below do not apply in this mode.

The one exception that also permits direct reads: external API or library docs needed to answer the bounded question may be fetched with web search and URL reads. Cite the source and distinguish documented behavior from observed behavior. Standalone external library research is out of scope here. No persistent artifact is required here.

## Send scouts for anything wider

For multi-file or uncertain tasks, dispatch Explore subagents instead of reading directly, and dispatch first: do not grep or glob a multi-file task before dispatching. Use 1 subagent for a single-concern known scope, 3 for multiple concerns or unknown scope, and 5 for a cross-module or architectural survey. Direct reads without dispatch are allowed only for a single file under 50 lines.

Keep discovery token-efficient: file discovery by extension with bounded result count, structural symbol search or `git grep` with narrow context, targeted line-range reads instead of whole-file reads, and shallow directory listings.

Never re-enter a router or orchestrator skill from inside this leaf skill.

## Write the orientation report

Emit all 8 sections in order: task understanding, architecture context, pattern context, tooling context, dependency map, critical files summary, constraints and considerations, and recommended next steps. Omit a section only when it genuinely does not apply, and state why.

When the scope exceeds 50 files, use a codebase-packing tool only as an internal analysis aid. Never give packed output to the user; search it for targeted extraction instead. If no packing tool is available, narrow the scope, state the narrowing, and proceed with the reduced scope.

Stay inside read-only file discovery, structural and literal search, targeted file reads, line counting, and available codebase-analysis or codebase-packing tooling, plus web search and URL reads solely for the compact-mode case above. Never invoke any file-editing, file-writing, git-commit, or state-mutating command. If a mutating call is attempted, stop immediately, perform no mutation, and report the attempt. No rollback is needed because no mutation occurs.

When source is empty or missing, state per affected section that it does not apply and explain why rather than fabricating content. When dispatch fails, return a partial result with the sections that could be filled, and never claim the run is done while required sections are missing. A blocked or non-converged result is a terminal classification stating which sections could not be filled and the concrete reason.
