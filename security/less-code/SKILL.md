---
name: less-code
description: "Review a diff, some files or a package for needless complexity (KISS, YAGNI): unused code, idle layers, decisions written twice, hand-written code the standard library or a library already has. Every finding is checked against the code and the repository's own rules (REVIEW.md, linters). Edits only when asked to apply, delete or reduce. Not for a whole repository, a security audit or performance."
license: MIT
---

# Less code

Make code smaller, clearer and cheaper to maintain without changing what it does. A few verified
findings beat many plausible ones: an author who has to argue down a wrong finding stops reading
the right ones.

| The user asks for | Mode |
|---|---|
| A review, an opinion, "is there a library for this?" | **Review**, the default. It leaves the user's files alone and ends in a report |
| The edits: "apply it", "delete what is not needed", "cut this down" | **Reduce**. Steps 1 to 5 find and check the candidates, then `references/reduce.md` takes the place of step 6 |

A whole repository is the job of `once-and-only-once`, from the same marketplace. If it is not
installed, agree on one package to start with.

## 1. Scope, size and rules

1. The scope is what the user named. Otherwise it is their staged and unstaged changes, and you say
   so. With neither, ask for files, a diff or a base branch. Read outside the scope only to judge
   what is in it.
2. Start from the risk tier that the list of files suggests. The highest one wins, and the report
   says which files set it. The tier says where to start, not where to stop: raise it when what you
   read shows more at stake, and follow what looks wrong wherever it leads.

   | Tier | Files | What to do |
   |---|---|---|
   | Low | Documents, CI and lint configuration, tests only, generated code | Look for unused code and for what the standard library has. The references are rarely worth reading here. With nothing to fix, the report is a paragraph |
   | Medium | Everything else | Every step |
   | High | Authentication, money, cryptography, concurrency and lifecycle, migrations, stored formats, consensus, what `REVIEW.md` names | Every step, step 2 first and strict. Each proposal names the test that holds the behavior, or the test to write first |

3. Read the repository's rules: `REVIEW.md` (at the root, in `.github/` or `docs/`), `AGENTS.md` and
   `CLAUDE.md` at the root and in the folders under review, and what CI and the linters check.
   **`REVIEW.md` wins over this skill**: what fails here, what is intended, what to ignore, how many
   optional findings. Name a disagreement once, under "Left alone on purpose".
4. For Go in the medium or high tier, read `references/dave-cheney.md` and
   `references/go-stdlib-replacements.md`, and note the `go` directive in `go.mod`: a call newer than
   it cannot be proposed.
5. For a second look at the same change, or a finding that turned out wrong, read
   `references/review-context.md`.

## 2. What must stay

Say in a line or two what the code has to do today, from its callers, tests and documents: inputs,
outputs, failures. That is what "needed" means below, not a roadmap.

Then look for what a simplification would hide: a bug, a dropped error, missing validation, a race,
a leak, a test that would no longer reach its case. One that you can show with an input and the
wrong result is a blocker. **A change of behavior is never part of a simplification.** It is reported
on its own, as a fix or as optional.

## 3. Has somebody already written this?

Ask it of each block that parses, searches, sorts, deduplicates, retries, synchronizes, formats,
encodes, joins paths, walks files, builds URLs or routes requests. Stop at the first that fits:

1. The language or its standard library.
2. A dependency that the module already has.
3. A new, maintained library, only where it replaces code that is easy to get wrong: a real format or
   protocol, retries with jitter, rate limits, cryptography, time zones. For a few lines, keep the
   copy and say so.

Ask it the other way too: a dependency whose only use the standard library now covers can go.

In a Go module, with Go 1.26 or newer, run `go fix -diff` on the packages in scope first. It changes
nothing. **What a check already reports is not a finding.** Leave out what CI checks. If CI does not
run `go fix`, its whole output is one finding, "run `go fix`", with the number of rewrites and the net
lines. The same goes for a linter that is configured and not run.

Before you propose a call, see that it exists at the module's version (`go doc strings.CutPrefix`)
and compare the edges with the code it replaces: empty input, no separator, final newline, nil map,
order. A difference is a change of behavior (step 2).

## 4. What can go?

- **Unused.** Code, parameters, options, flags and fields that nothing needs today, and an option that
  only ever takes one value. Search callers, exports, configuration, names built at run time, build
  tags and the repositories that import it. No local caller does not prove that a public API is dead.
  What stays in doubt stays in the code, and the report names the doubt.
- **Called only by tests.** That is unused too. It goes together with the tests that call nothing
  else. If such a test holds a promise made to somebody outside (a format, a protocol, a public API),
  the code is in use.
- **Layers.** A wrapper that only delegates, an interface with one implementation, a factory of one
  thing, a registry with one entry. It stays if a consumer, a test or a dependency needs that
  boundary today.
- **A decision written twice.** The same decision written twice is a copy even if the code differs.
  The same code for two decisions is not a copy. Ask whether a change to one must change the other.
  Where two copies answer differently, the difference is a suspected bug: report it with the input
  that shows it, and do not merge them until somebody decides which answer is right.
- **Hard to follow.** Nesting that hides the main path, a dense expression, a flag that steers from far
  away, a function with unrelated jobs, stored state that could be derived.

Leave alone the handling of errors that happen, the validation of outside input, the complexity of
the subject itself (money, time zones, permissions), and a fast path that has a benchmark. Never
trade a plain version for a shorter puzzle: the aim is fewer things to keep in mind, not fewer
characters.

Prefer, in this order: delete, replace with what exists, flatten, inline, extract. Follow the style
that the repository already has.

## 5. Check every candidate

A candidate is not a finding yet. Go back to the source for each one, without your notes, or give the
code and the claim to an agent that did not find it. Keep it only if:

- what you say is true at `path:line` now;
- the behavior stays, edges included;
- no rule of the repository calls it intended, and no check reports it (step 3);
- its benefit is one sentence that a new teammate would accept;
- its net lines are counted on the written change, not estimated.

Say of each whether you ran it or read it. To run one, **try it in a worktree of its own, never in the
user's files**:

```bash
work="${XDG_CACHE_HOME:-$HOME/.cache}/less-code/$(basename "$PWD")-$(date +%s)"
start=$(git stash create); start=${start:-$(git rev-parse HEAD)}  # with their uncommitted changes
git worktree add --detach "$work" "$start" && echo "$work $start"
```

`git stash create` records the changes to tracked files and touches nothing. Copy in the untracked
files that the scope needs. When you finish, `git worktree remove --force "$work"`.

Drop what fails. Keep at most three optional findings, or the number that `REVIEW.md` sets, and no
remarks of taste. Do not list what you dropped, except what you dropped for doubt: one line each,
under "Limits".

## 6. Report

Use `references/report-template.md`, in the user's language. Be concrete: "replace the 14-line loop at
`scan.go:40` with `slices.ContainsFunc`", not "consider the standard library". A proposal that adds
lines says what it buys. When the code is already simple, a paragraph that says so is the whole
report. Post it on a pull request only if the user asks, and leave a security hole out of what others
can read.
