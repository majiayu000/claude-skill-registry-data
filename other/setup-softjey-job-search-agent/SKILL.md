---
name: setup
description: Set the user up — create their private data repo as data/ at the root of this repo, then fill what the parts they will use need — triage criteria and the LinkedIn search, the resume files, the profile and stories for applying, the recordings folder and key for interviews. Use on a fresh clone, when any skill or script reports "No data repo found", when a part is still empty (blank criteria.md, skeleton profile.json), or when the user says "set me up", "create my private repo", "fill my criteria", "I just cloned this repo", including phrasings in other languages.
---

# Set up

This repo is code and generic knowledge; it holds nothing about any one person.
Everything personal lives in a **private data repo**, reached as `data/` at the root
of this repo (git-ignored): `criteria.md` and `linkedin/` for triage, `skills.csv`,
`CV_Base.html`, `resume-config.json` and `out/` for resumes, `profile.json`,
`apply-config.json`, `stories.json`, `credentials.json`, `runs/` for applying,
`triage/` for both kinds of report. This skill creates it once and then fills only the
parts the user will use. It is safe to re-run: it refuses to overwrite, and on a
second run it picks up where the parts are still empty.

Each part has its own file, read only when the user sets that part up:

| Part | What it is for | File |
|---|---|---|
| Triage | sort new vacancies against their criteria | [`triage.md`](triage.md) |
| Resumes | tailor one per vacancy | [`resumes.md`](resumes.md) |
| Applying | fill and send application forms | [`applying.md`](applying.md) |
| Interviews | prepare, practise, transcribe and review calls | [`interviews.md`](interviews.md) |

## 1. Check what exists

```sh
ls -la data/ data/criteria.md data/profile.json data/skills.csv profile.json .data-dir
ls -d ../*-data
```

- An old layout (a `.data-dir`, folders `../*-data`, or a `profile.json` in this
  repo's root) → hand over to the **`migrate-data`** skill and stop here.
- No `data/` → § 2.
- `data/` exists → skip to § 4 and fill only the part the user named, or else what is still empty: `criteria.md` with
  `<…>` placeholders, `profile.json` whose fields are all `null`, no `skills.csv` /
  `CV_Base.html` (only the `.example` files). Say what is already done.

## 2. Ask three things, in one message

1. **What will they use?** Any combination of the four parts; all four is the default. Skip
   this when the user already named a part.
2. **Where should it live?** Default `data/` inside this repo, nothing to configure.
   If they already have a private data repo, they clone it into `data/` instead and
   this skill goes on at § 4. Anywhere outside this repo works too: the script then
   makes `data` a symlink to it and allows that folder once in
   `.claude/settings.local.json`.
3. **Should it have a remote?** Only ever a **private** one, and only if they want
   off-machine backup. Never create or add a public remote: the repo will hold a
   salary floor, a phone number, work-authorization status, every job they rejected
   and recordings of filled-in forms. Creating any remote is the user's call — ask,
   and do nothing if they do not say yes.

## 3. Create it

```sh
node lib/init-data-repo.mts [--dir=<path>]
```

It copies the whole of `templates/data-repo/` (a blank `criteria.md`,
`linkedin/filters.json` and an empty ledger; the resume examples; a skeleton
`profile.json` with every field `null` and `apply-config.json`; `README.md`,
`.gitignore`, empty `out/`, `runs/` and `triage/`), runs
`git init` with one commit, and, for a `--dir` elsewhere, links `data` to it and
allows the folder in `.claude/settings.local.json`. It refuses a directory inside
this repo other than `data/`, and one that already has a `profile.json`.

If they asked for a remote: `gh repo create <name> --private --source=data --push`
— after confirming the exact name and that it is private.

## 4. Fill the parts they use

Read and follow the file of each part they use, in the order of the table above, and no
other. Commit in the data repo after each one:
`git -C data add -A && git -C data commit -m "feat(<part>): initial …"`.

## 5. Finish

Each part's file ends with its own checks. Then:

```sh
git -C data remote -v                                             # empty, or a private remote you created
```

Tell the user where the data repo is, that it is private, and what comes next:
`/job-triage` for new vacancies, `resume-blocks` for a vacancy they keep,
`apply-method-triage` (to see the queue) or `apply-to-jobs`.
