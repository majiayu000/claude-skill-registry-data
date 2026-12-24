---
name: website-docs-sync
description: Bring the Spinbox documentation site (spin-stack/website) up to a spin release - usually the one the user's installed `spin` binary reports - and prove every hand-written page says only what that release does. Moves the spin pin, regenerates the reference, sorts refgen's findings into hard failures and stale reads, fans the pages out to agents on disjoint files, checks the prose's inline commands against the real binary, verifies each change against the source, and lands it on the daily sync's pull request. Use when the user asks whether the docs are current, to validate or update the website against spin or a new release, why the sync PR is red, or in Spanish (validar la documentación, la doc está actualizada, actualizar el website con spin, el PR de sync está en rojo).
license: MIT
metadata:
  version: "1.0.0"
  type: workflow
  requires: go,git,gh,task,spin
---

# Website docs against a spin release

The website already holds itself to spin: `refgen` regenerates `reference/` and fails on every
hand-written line the sources no longer support. This skill is the run around it. Read the
website's `AGENTS.md` and `README.md` first; they are the rules for every page edit below, and
they win over this file.

Run Go commands with `export PATH=$HOME/go/bin:$PATH` and `SOURCES_TOKEN=$(gh auth token)`.

## 1. Name the target

```bash
spin version                                    # release and commit the user runs
grep -A4 'name: spin$' versions.yaml            # what the site documents
gh release list -R spin-stack/spin -L 3
gh pr list -R spin-stack/website --head sync/sources
```

The target is the binary's release. When the newest release is past it, say so: `tools/sources
-bump` moves only to the newest.

## 2. Branch where the fix will land

The daily sync force-pushes `sync/sources`, and its PR is where page fixes for a new release ride
(`AGENTS.md`). Branch from it, not from `main`:

```bash
git fetch origin && git switch -c docs/spin-<release> origin/sync/sources
go run ./tools/sources -bump spin               # pin to the newest release, fetch it
task reference 2>&1 | tail -40
```

When refgen fails before it reaches the pages (a fetch, the image catalog, a signature), the
tooling is behind, not the docs. Fix it at its source and never skip a check. Seen: go-tools'
`sigcheck` accepted only P-256 after spin's catalog moved to P-384; `go get
github.com/spin-stack/go-tools@latest && go mod tidy` fixed it.

Commit the mechanical part alone (pin, go.mod, regenerated `reference/`, shots, openapi) before
any page edit, so the review sees generated and hand-written changes apart.

## 3. Sort the findings

```bash
go run ./tools/refgen -spin .sources/spin -terraform .sources/spin-terraform-aws \
  -brand .sources/brand -shots .sources/spin-site-shots -check > refgen.txt 2>&1
grep -c 'changed since' refgen.txt              # stale reads
grep -v 'changed since' refgen.txt | grep refgen: # hard failures
```

- **Hard failures**: a command or flag the CLI lost, a `feature:` link to a row that was renamed
  or removed, a `figures.txt` constant that moved, a built feature no page links (`unsaid.txt`).
  Find the spin commit behind each (`git -C .sources/spin log --oneline <old>..<new> -- <path>`)
  and read its message: a removal says what replaced it.
- **Stale reads**: each line names a page, a source file and the exact `git diff` to read.

`figures.txt` and `unsaid.txt` are shared by every page: you edit them, nobody else. A moved
constant is one line in `figures.txt`; check the value is the same before repointing it.

## 4. Check the prose against the binary

refgen checks commands in `bash` blocks. The script checks the ones quoted inline:

```bash
"${CLAUDE_PLUGIN_ROOT}/skills/website-docs-sync/scripts/inline_commands.sh" <website> "$(command -v spin)"
```

It checks itself on a command no spin has before it trusts an empty result.

## 5. Fan the pages out

Group the pages with findings by section (`use/`+quickstart, `security/`, `concepts/`, `admin/`,
`overview/`+`aws/`), one agent each, on the same checkout. Each brief says:

- Read the website's `AGENTS.md`; grep `refgen.txt` for your pages; read every diff it names.
- Check each claim against the source line, each command with `spin <cmd> --help`; a `feature:`
  link names a row of `src/data/features.json` exactly.
- After correcting a page: `go run ./tools/refgen -spin .sources/spin -terraform
  .sources/spin-terraform-aws -reviewed <page>` (stamps that page only). Verify with the
  `-check` run above, grepped for the page.
- Edit only your pages. Never `task reference` or `task check` (they write generated files),
  never commit, stash, reset or switch branches. Report each change with the line that proves it.

Pass the hard failures that sit on a page to that page's agent, with the spin commits behind them.

## 6. Verify, then land

`AGENTS.md`: an agent's audit is right about half the time. For each change an agent reports,
open the source line it cites. Revert what the source does not say.

Then: link from the new pages the board rows they now explain, and add to `unsaid.txt` only the
built rows still without a page. Run `task check` until green, commit by section, push, and open
one PR against `main` that names the release and the pages changed; close or point the sync PR at
it, since the next sync run writes over `sync/sources`. The repository is public: nothing of
spin's in the PR but what the pages publish (`task exposure`).

## Report

The release documented before and after, the tooling fixed, per page what changed and why, what
an agent proposed that the source refuted, and the `unsaid.txt` lines left.
