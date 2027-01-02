---
name: refactor-repo
description: Refactor, extract, decouple or simplify code, remove duplication and dead code, review a design to make the next change cheaper, or find obsolete backward compatibility (old routes, APIs, configuration, protocols, data readers) and retire it safely.
argument-hint: "[scope | compatibility paths or contracts] [--code-only|--docs-only]"
---

## Context

Current branch and default base: !`b=$(git symbolic-ref --short refs/remotes/origin/HEAD 2>/dev/null | sed 's|^origin/||'); b=${b:-main}; printf '%s (default base: %s)' "$(git branch --show-current 2>/dev/null || echo unknown)" "$b"`

Dirty status: !`git rev-parse --git-dir >/dev/null 2>&1 && { out=$(git status --short | head -10); echo "${out:-(clean)}"; } || echo "(unable to read status)"`

Nearest release tag: !`out=$(git describe --tags --abbrev=0 2>/dev/null || git tag -l 2>/dev/null | tail -1); echo "${out:-(no tags)}"`

Root package.json private field: !`test -f package.json && jq -r '.private // "unset"' package.json 2>/dev/null || echo "(no package.json)"`

## Instructions

**The one rule: make a concrete next change cheaper while preserving behavior for everyone who still depends on the code.** A great report shows what the same extension costs before and after, including adapters, consumers, and tests; a smaller diff alone proves nothing. Before reporting, open [examples/pass.md](examples/pass.md), or [examples/retirement.md](examples/retirement.md) for retired compatibility, and check the draft against [examples/rejected.md](examples/rejected.md).

### Process

1. **Set the scope.** Parse `$ARGUMENTS` for a path or `all`. The default is the changes since the default base on a feature branch, and the whole repository otherwise. `--code-only` includes the relevant tests and leaves docs untouched; `--docs-only` leaves code and tests untouched. Give a time estimate before a long pass, run `date` at each step, and report any step that exceeds twice its estimate. Keep each skipped step visible as `skip: <reason>`.
   - An ask to find, assess, or remove backward compatibility covers the producers and consumers of the contract it names, or the whole repository. After step 2, it follows [references/retire-compatibility.md](references/retire-compatibility.md) instead of the steps below.

2. **Stay within the requested authority.** A question, inventory, analysis, review, or measurement without edit permission works from existing evidence only: do not edit, create scratch patches, run mutating checks, or invoke a specialist that would write. Take its counts from supplied trials or comparable historical diffs, or label them as estimates.

3. **Name the next change.** Choose one variation that a request, repeated change history, or existing parallel implementations support, and specify the behavior and checks it must satisfy, including failure paths. Without a credible variation, limit cleanup to proven surplus and claim no extension savings.

4. **Draw the module map from jobs, data, and callers,** independently of the folders, and propose the merges, splits, moves, and deletions that lead there from today's map.
   - When implementations repeat a sequence, separate the shared orchestration from the final operation that varies, so that a future adapter reuses every common stage, including preparation and error handling.
   - Trace special cases, swallowed errors, retries, waits, and disabled tests to the requirement they reveal before moving them.
   - For a product or public surface decision, show both maps and proceed only with authorization for that change.

5. **Plan compatibility before any edit.** Establish the release posture from tags, manifests, artifacts, and downstream use. For a package that no tag, published artifact, or shipped app contains, plan to remove obsolete internal paths without aliases. Preserve public building blocks, stored data, failover, and published contracts, also when the release evidence is uncertain.

6. **Measure the baseline before restructuring.** Try the variation in an isolated disposable copy of the starting state, including relevant pending edits, or use a comparable actual change with its diff and test results. For documentation work, use one recurring update.
   - Count distinct files and independent edit sites, including new files. Count a file once overall even if it serves several roles.
   - Break the counts out by shared policy, adapters, consumers, and tests, and show the zeroes.
   - Record which tests need edits and which pass unchanged.

7. **Remove the surplus,** preferring a whole unnecessary branch or layer.
   - For the riskiest removal, state the fact that makes it safe and prove it by running a test or scratch script that imports the shipped path. Retain the path if the fact is unproven.
   - In code that has shipped, an old route, alias, configuration key, protocol, or data reader is surplus only once [references/retire-compatibility.md](references/retire-compatibility.md) proves it, because an import search misses shipped clients, stored data, and rollback.

8. **Reuse before adding.** Before keeping parallel code, name the existing shared alternative and why it fails. Match placement, names, and idioms to a neighboring file you can cite. Reject extension points, registries, flags, and public APIs without a present caller.

9. **Change tests only for behavior the refactor touches.** Requested suite pruning or speed work goes to `prune-tests` when installed.

10. **Sweep each changed pattern across the scope,** and account for every site as changed, or skipped with a reason. Look beyond text matches, at serialized strings, wire formats, other languages, generated files, and pinned or patched library consumers. Flag out-of-scope consumers without editing them.

11. **Update the changeset and docs.** Add a changeset for published changes when `.changeset` exists. In authorized docs, replace false sentences and delete descriptions of the tree, so that only rules, commands, and pointers remain (`normalize-md` when installed for a broader cleanup). For repository-wide `--docs-only`, inventory every README and doc, and consolidate the survivors into a minimal structure.

12. **Repeat the same extension after the edits,** in fresh scratch space, with the acceptance criteria, scope, and counting units fixed. When the evidence differs in scope or is missing, mark the savings unverified. Rework or drop an abstraction that merely relocates work. Remove only the scratch material you own, and verify that no trial code, fixtures, or registrations entered the deliverable.

13. **Verify the deliverable** without the trial, using [references/verify-ladder.md](references/verify-ladder.md). Report failures and skipped rungs explicitly.

14. **Report.** Lead with the variation and its before and after counts, then the release evidence, deletions, reuse, safety proof, sweep, skips, verification, and docs.
    - Name what the measured variation displaced, where each edit moved, and what remained manual.
    - Separate trial-only code and tests from the proposed deliverable, even in a read-only review.
    - Use `git diff --shortstat` only as context, and separate preexisting changes from it.

### Rules

- Never weaken or delete failing tests to make verification pass.
- Add no dependencies during the pass, and leave changes uncommitted.
- Preserve unrelated work, and never reset the user's tree to run a comparison.
