---
name: migrate-data
description: Move a user of the old layout onto data/ — the three private data repos of the old auto-applier, job-triage and my-career-profile repos (../auto-applier-data, ../job-triage-data, ../my-career-profile-data), a .data-dir pointer, symlinks in the old resume repo, or personal files sitting in this repo's root. Saves each old repo, merges them into one with their history, connects it as data/, fixes the paths inside, and removes the old pieces only after a yes for each. Use when setup finds an old layout, when a skill reads nothing although the user has data, or when the user says "migrate my data", "I used auto-applier before", "I have the old repos", including phrasings in other languages.
---

# Migrate data

Every skill reads one private data repo at `data/` in this repo's root. The old
repos kept a user's data in up to three private repos beside the code, reached
through a `.data-dir` pointer or symlinks; none of that is read any more. This
skill moves it, with its history, into one repo at `data/`.

**Nothing is deleted, moved or merged without its own yes.** Show what you found
and what you are about to do, one step at a time. Every old repo is pushed to its
private remote before anything changes, so every step can be undone from there.
Never add a remote that is not private, and never print a credential file
(`credentials.json`, `linkedin/session.json`).

## 1. Find

Look, and show the user everything you found before changing anything:

```sh
ls -la data .data-dir profile.json runs 2>/dev/null
ls -d ../*-data ../*/.data-dir 2>/dev/null
cat .data-dir ../*/.data-dir 2>/dev/null
find .. -maxdepth 2 -type l -lname '*-data*' 2>/dev/null
```

What each finding is:

| Found | What it is |
| --- | --- |
| `../auto-applier-data` | applying: `profile.json`, `apply-config.json`, `stories.json`, `credentials.json`, `runs/`, `triage/` |
| `../job-triage-data` | triage: `criteria.md`, `linkedin/`, `triage/` |
| `../my-career-profile-data` | resumes: `skills.csv`, `CV_Base.html`, `resume-config.json`, `out/` |
| `.data-dir` in an old clone | a pointer to one of those; its content is the path |
| symlinks `skills.csv`, `CV_Base.html`, `resume-config.json`, `out` in the old resume repo | links into `my-career-profile-data` |
| `profile.json` or `runs/` in this repo's root | the oldest layout, before any data repo: see § 1a |

The folders may have other names or live elsewhere: a `.data-dir` or a symlink
names the real place, and the user can tell you. A user may have only one or two
of the three. If `data/` already exists and is not empty, stop and ask: merging
into it is a different job from creating it.

Then say, in a few lines, which repos you will merge into which, and where
`data/` will live: moved inside this repo, or a symlink to a folder elsewhere.

### 1a. Personal files in this repo's root

Before the data repos existed, the personal files sat here. Create the data repo
with `setup` § 3, then **move** (not copy) `profile.json`, `stories.json`,
`credentials.json`, `apply-config.json` and `runs/` into `data/`; turn old
`runs/<date>-triage.md` into `data/triage/<date>.md` and drop their `.json` twins;
commit in `data/`. Go on at § 5. Tell the user that this repo's own git history
still holds the old files until they rewrite it.

## 2. Save

In each old data repo:

```sh
git -C <repo> status --short
git -C <repo> remote -v
```

- Uncommitted changes → show them, commit after a yes.
- A remote → push. Check it is private first (`gh repo view <owner/name> --json visibility`); a public one is a stop, tell the user.
- No remote → say so: the repo's only copy is on this machine. Offer to make a
  copy of the folder before going on.
- In the resume repo, `out/` used to be git-ignored. Check whether it holds
  anything; if it does, commit it (after removing `out` from its `.gitignore`) or
  copy it aside, as the user chooses.

## 3. Merge

Take the most complete repo as the base, usually `auto-applier-data`, and merge
the others into it with their history. Ask before each merge:

```sh
cd <base>
git remote add triage <path-to-job-triage-data> && git fetch triage
git merge --allow-unrelated-histories triage/<its-branch>
git remote add resume <path-to-my-career-profile-data> && git fetch resume
git merge --allow-unrelated-histories resume/<its-branch>
git remote remove triage && git remote remove resume
```

Conflicts are usually only in these:

- `README.md` and `.gitignore` → take the ones in `templates/data-repo/`.
- `CLAUDE.md` → delete it: its rules are in this repo's `CLAUDE.md` now.
- `triage/` is shared and its names do not collide: `<date>-vacancies.md` come
  from job-triage, `<date>.md` from apply-method-triage.

Any other conflict is the user's data: show both sides and ask, never pick one.
If one of the three is missing, compare the merged repo with
`templates/data-repo/` and offer the missing template files.

## 4. Connect as `data/`

One of these, as the user chose in § 1:

- **Inside:** `mv <base> <this repo>/data`.
- **Elsewhere:** `ln -s <absolute path of base> data`, then add that absolute path to
  `permissions.additionalDirectories` in `.claude/settings.local.json` (create the
  file if needed; keep what it already holds).

`data` is git-ignored here, so nothing from it can be committed to this repo.

## 5. Fix what changed

- `data/criteria.md`: a line naming `auto-applier-data/profile.json` (where the
  salary numbers live) → `data/profile.json`. Read the file for any other old path.
- `data/apply-config.json`: when resumes are built by this repo's skills,
  `paths.resumeRepo` is the absolute path of `data/`; finished PDFs are looked for in
  `data/out/SAVED/<Company>_<vacancyId>-<Title>/`. With a single finished resume,
  keep `paths.baseResume`.
- `data/CLAUDE.md`: delete it if it is still there.

Show the diff, then commit in `data/`:
`git -C data add -A && git -C data commit -m "chore: migrate to the data/ layout"`.

## 6. Clean up

Each item after its own yes, and only once § 7 has passed:

- `.data-dir` files in old clones.
- The symlinks `skills.csv`, `CV_Base.html`, `resume-config.json`, `out` in the old
  resume repo.
- An old workspace folder with symlinks to the skills of the three repos, and its
  entries in `permissions.additionalDirectories`.
- The old clones of job-triage and my-career-profile: the code now lives here.
- The old data repos that were merged in: their history is in `data/` now. Offer
  the Trash rather than `rm -rf`, and keep their remotes on GitHub unless the user
  asks otherwise.

The connected MCP servers (OneTap.Work, applier-autofill) stay as they are.

## 7. Verify

```sh
node lib/profile-qa.mts list
node .claude/skills/apply-to-jobs/scripts/check-resume.mts
node .claude/skills/job-triage/triage.mts sources
node .claude/skills/resume-blocks/skills.mts list --min=4
git -C data log --oneline | tail -5
git -C data remote -v
```

- `profile-qa.mts list` shows the user's `qa[]`.
- `check-resume.mts` says `mode: tailored` or `base resume`.
- `triage.mts sources` lists both sources.
- `skills.mts list` shows their strongest skills.
- The log reaches back to the first commits of the old repos.
- The remote is private, or there is none.

Skip the lines for parts the user never had. A failure here stops § 6. Then tell
the user where `data/` is, what was merged, what was cleaned up, and what is left
for them: for example an old workspace still open in their editor, or the old repos
on GitHub.
