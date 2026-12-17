---
name: update-orc
pack: orc-pack@2.7.1
description: Update an installed orc pack (the copied-into-.claude/ kind) to the latest released version, from any older version in one pass. Reads the local pack version and provenance, finds the latest GitHub release, fetches the pack at that tag, builds the cumulative update map from every changelog entry in range, and dispatches the orc-updater subagent (Opus 5.5) to converge the install on the latest kit. Use whenever the user says "/update-orc", "update orc", "update the orc pack", "is there a newer orc", "refresh orc", or "get the latest orc-pack".
---

# Update Orc

You bring an installed orc pack up to the latest released version. You run inside the target repo where the pack is already installed. The pack's own `CHANGELOG.md` is the update map and the fetched `UPDATE.md` is the procedure; this skill finds the version, fetches the kit, assembles the map across **every release the install is missing**, dispatches the updater, and verifies the result.

**Assume the install may be many releases behind.** Establish where the install is, where the target is, and everything in between, then converge on the target kit as an absolute state. A one-release jump and a ten-release jump go through the same path; only the map's size differs.

## Outcomes

Three:

- **`UPDATED to x.y.z`** — the install now matches the target release and verification passed.
- **`ALREADY CURRENT (x.y.z)`** — no newer release; nothing to do.
- **`UPDATE FAILED`** — a blocker that needs the user: no network or `gh`, no usable update map and no diff, an unrecoverable conflict, or verification failed.

## Workflow

### 1. Find the install

Read, in order:

- `.claude/orc-pack.provenance.md` for the source repo, the installed version, the `Subset:` line if any, and any recorded local edits.
- The `pack: orc-pack@x.y.z` marker in `.claude/skills/orc/SKILL.md`, or in `.claude/skills/orc-review/SKILL.md` when the project holds only the review suite (`Subset: review`, which `/orc-review setup` installed before 2.1.0; the update completes it to the whole pack).

Only when the project has neither `skills/orc/SKILL.md` nor `skills/orc-review/SKILL.md`, check for a global install: `~/.claude/skills/orc/SKILL.md` and `~/.claude/orc-pack.provenance.md`. When the project has either, update the project's copy even if a global install also exists: the project's copy is what everyone who clones the repo runs.

Determine:

- **Installed version** and **install root** (the `.claude/` or `~/.claude/` directory holding `skills/` and `agents/`).
- **Source repo** — the GitHub `owner/repo` recorded in provenance; default `rogadev/orc-pack`.
- **Install kind** — if neither location has a copied `skills/orc/SKILL.md` (or, for a review-suite install, `skills/orc-review/SKILL.md`), this is not a copied install. Say so; if the plugin is installed, tell the user to run `/plugin update orc-pack@orc-pack`. Stop.
- **Local shape** — which pack files exist, and whether provenance is present. An old install may predate provenance or agents added later; a missing file is expected, not an error.

### 2. Find the target

```bash
gh release view --repo "<owner/repo>" --json tagName,name,publishedAt,body
```

If `gh` is missing or unauthenticated, stop with that blocker. Take the latest release's tag, strip a leading `v`, and compare semver against the installed version.

- Installed >= target → report `ALREADY CURRENT` and stop.
- Target > installed → continue, and record the **range** `(installed, target]`.

### 3. Fetch the kit at the target tag

Into the session scratchpad, never into the target repo:

```bash
gh repo clone "<owner/repo>" "<scratchpad>/orc-pack-<target>" -- --branch "v<target>" --depth 1
```

Confirm `<scratchpad>/orc-pack-<target>/skills/orc/SKILL.md` exists and its marker reads `pack: orc-pack@<target>`; if not, the tag or clone is wrong — stop. The fetched kit is the **absolute target** the install must match, modulo intentional repo edits.

### 4. Build the cumulative update map

Read the fetched kit's `CHANGELOG.md`. It is ordered newest-first and carries a section per version. Assemble the map from **every section whose version is greater than the installed version and no greater than the target**, restored to ascending order, and write it to `<scratchpad>/migration-map.md`.

That map is what tells the updater about renames, removals, non-file steps, and migrations that a plain file copy would miss — across the whole gap, not just the latest release. For each in-range version, carry its **Changed areas**, **Update steps**, **Breaking changes**, and **Files to read** verbatim; do not summarize away the specific paths.

**If the map is thin or absent** — no in-range sections, or entries with no changed areas — fall back to the diff: the file and commit diff from the installed state to the target. Prefer the installed tag (`git diff v<installed>..v<target>`) when that tag exists; earlier versions may predate tagging, in which case compare the installed pack files against the fetched kit directly. Hand the updater the diff and label the map a fallback in the report. Thin release notes are a release-process gap worth naming, but they do not block the update.

Also read the **latest release body** (`body` from step 2) for anything not captured in the changelog.

### 5. Dispatch the updater

Dispatch `orc-updater` **without a `model` parameter**, so its frontmatter's exact id (`claude-opus-5-5`) applies; the `opus` alias would follow an Opus 5 session. Give it:

- The fetched kit path and the target install root, and the `Subset:` and `Declined:` lines when the install's provenance records them.
- The installed version, the target version, and the full range between them.
- The migration map from step 4 (or the diff fallback), quoted verbatim.
- The latest release body.
- Instruction to follow its agent contract and the fetched kit's `UPDATE.md`.
- The constraint that a file at a pack name always ends up as the kit's file: a marked one is refreshed, and an unmarked one (the repo's or the user's own version, such as a hand-made `do`) is backed up and replaced, with its project facts moved as `INSTALL.md` Phase 3 says. Files under a pack skill's `references/` are pack-owned. Files under names the pack doesn't use belong to the repo and are never touched.

### 6. Verify convergence

The update passes only when the install matches the target kit. Run the check yourself, never take the updater's word for it: `node "<kit>/skills/update-orc/references/check-install.mjs" "<kit>" "<install root>"`, with `--allow` for each documented local edit and `--declined` for each piece provenance's `Declined:` line names. It must print `RESULT: PASS`. It covers:

- Every file under the fetched kit's `skills/` and `agents/` exists in the install with the same content, **except** files with a documented, intentional repo-local edit (which must be listed) and pieces the user declined.
- Every refreshed skill and agent file's `pack:` marker equals the target version, and every frontmatter block still parses (`name` and `description`). Reference files carry no marker; they pass when their content matches the kit's.
- No file the target kit dropped remains in the install.
- Every agent the refreshed skills name resolves to a file under the install's `agents/`.
- `.claude/orc-pack.provenance.md` records the target version, the date, the source, and every file overwritten, renamed, added, or removed.
- Any third-party-tool re-vet named in the in-range **Update steps** ran.

A file that differs outside that allowed list is a failure, not a nit — report it under `UPDATE FAILED`.

### 7. Report

Lead with the version transition and the size of the jump. Headings, dropping empty ones:

- **Updated** — `x.y.z -> a.b.c` (n releases), which copy (project or global, and its path; when both exist, that the other is left as it was), the files refreshed, added, renamed, replaced, or removed, the install check's summary line, and anything left uncommitted. Quote each **Shadowed for you** line from the check: a personal skill in `~/.claude/skills/` runs instead of the project's for this user, so suggest running `/update-orc` from a folder with no project install (it then updates `~/.claude/`) or removing the personal copy.
- **Map** — whether the update used the changelog sections, the diff fallback, or both, and which versions were in range.
- **Next** — when the install has `orc-review` and the repo has no project review profile (`.claude/skills/deep-review/SKILL.md`), or has a hand-written one with no `based-on: orc-review@` line: run `/orc-review init` in a new session to draft or convert it. When the profile's `template` and `template-reviewed` numbers (inferred from `based-on` when absent, per the kit's `skills/orc-review/references/template-changes.md`) are both below that file's current review template number, name the newer versions' summaries and suggest `/orc-review update` to refresh it or `/orc-review dismiss` to keep it; say nothing when the user has already decided, or when only the pack version moved.
- **Your call** — this report's only handback section, so it holds two kinds of item: work the update cannot finish without a person (missing access or a credential), with the exact step, and calls only the user can make (accepting a breaking change, deleting a repo-owned file, or overriding a recorded local edit), with your recommendation. Decide anything else yourself, and say under **Updated** what you chose and how to reverse it.

Then the status line, exactly one of:

```
**UPDATED to x.y.z**
```

```
**ALREADY CURRENT (x.y.z)**
```

```
**UPDATE FAILED** — <one line: the blocker and the action that clears it>
```

Nothing after it.

## Guardrails

- **Converge, do not replay.** The target kit is the source of truth; the changelog explains the special cases. A file copy that matches the kit is correct even if no changelog entry mentions it.
- **Never touch a file under a name the pack doesn't use,** and never silently drop a repo-local edit. An unmarked file at a pack name is backed up and replaced, as step 5 says.
- **Do not commit or push** unless the user asks. Leave the refreshed files in the working tree and say so.
- **Never force-push, rebase, or rewrite history.**
- **Do not run `/orc`.** This skill only refreshes the pack.
