---
name: read-source
description: Answer how a dependency behaves, or whether it supports something, from its source at the pinned version, or what changed upstream since that version and what we must change for it, including asks to read a library's or upstream's source.
argument-hint: "<package> [symbol] [@version]"
---

## Context

JavaScript lockfile: !`for f in pnpm-lock.yaml yarn.lock package-lock.json bun.lock bun.lockb; do if test -f "$f"; then echo "$f"; exit 0; fi; done; echo "(none)"`

node_modules directory: !`test -d node_modules && echo "present" || echo "(none)"`

## Instructions

**The one rule: every claim about a dependency names the source that proved it.** Prove the answer in real source at an exact version; docs and memory are never proof. Before writing, open [examples/answer.md](examples/answer.md), and check the draft against [examples/rejected.md](examples/rejected.md).

### Process

1. **Read the ask** from `$ARGUMENTS`: a package name, an optional symbol, and an optional `@version`. Without a version, use the installed or lockfile-pinned one.
2. **Start at the rung that matches the question**, and stop at the first rung that answers it. Docs (L3) come last, and only to confirm intended usage.

   | Question | Start at |
   |---|---|
   | Does this exist in our version? Why does our build fail? | L0, step 3 |
   | What shipped in published version V? When did the behavior change? | L1, step 4 |
   | How or why does it behave this way? What did the maintainers intend? What is unreleased? | L2, step 5 |
   | What changed upstream since our version, and do we need to change anything? | Drift, step 6 |

3. **L0, installed.** Read the version in `node_modules/<pkg>/package.json`, then the type declarations and JS it ships. This rung decides what the project can import and typecheck, and no upstream read overrides it.
   - When the project patches the dependency (`patchedDependencies`, a `patches/` directory), follow the active export to the patched file. Reconcile conflicting results against that file, the original release and any other ref the user supplied.
   - For a worktree without `node_modules`, an installed CLI, a Rust crate, or a Maven or AAR artifact, [references/rungs.md](references/rungs.md) says where the installed copy is.
4. **L1, published artifact.** In a scratch directory outside the repository, run `npm pack <pkg>@<ver> --ignore-scripts`, extract it, and search the result. To find when a behavior changed, compare a short list of versions.
5. **L2, upstream source.** Read the package's repository at the release tag of the target version, with the commands in [references/rungs.md](references/rungs.md). Always pin the ref, because the default branch describes a future version. Code does not explain its own intent: for a why question, read the commits, PRs, and issues that touched the lines, and where they are silent, report the intent as unknown.
6. **Drift**, for anything we integrate: a dependency, a CLI we drive, or a repository we track by commit.
   - Read the range between our pin and the latest release at exact refs: `gh api repos/<o>/<r>/compare/<pin>...<latest>` and the release notes in between.
   - List every changed flag, option, schema, event, model id, and exported symbol, and grep our integration surface for each.
   - Classify each one as breaking (we use it and it changed), adoptable (new and useful to us), or irrelevant, with the upstream ref and our `file:line`.
7. **Run what reading cannot settle.** Write a scratch script that imports the installed package and makes the call. For a CLI, drive the installed binary through the project's own integration path, because a source read covers only the layer it read. When neither can run, report the claim as unproven.
8. **Report the answer first**, then the rung, the exact version or ref, and the file and line that settle it. Separate the library's return value from its effect in the application when the caller has not been traced, because a consumer can replace or ignore that value.
