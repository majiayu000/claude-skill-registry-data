---
name: docs
description: Write the project documents that are missing — requirements, flows, data schema,
  implementation plan, threat model and the rest of the catalogue — from the repository, from
  your answers, or both. Every claim cites its file:line, the draft is shown before it is
  written, and a document that does not apply is ignored only on your word. Use when the documents
  panel shows missing documents, after /project adopts or creates a project, or before /plan
  on a project whose product, data or security has never been written down. Not for an ADR
  on a single decision, which is /adr.
metadata:
  short-description: Write the project documents that are missing — requirements, flows, data
    schema
  generated-from: plugins/*/skills/docs
  argument-hint: '[<id>[,<id>…]] [--mode ask|context|both] [--refresh [<id>…]] [--help]'
---
> Paths below are rooted at `${CODEX_HOME:-$HOME/.codex}/plugins/cache/kodflow/kodflow-workflow/0.0.0-r2ce6510456b5`, where Codex installs this plugin. If that directory is missing, the plugin root is the directory two levels above this SKILL.md.


# /docs — the project's missing documents

the arguments

## Overview

A project carries up to fifteen documents (the catalogue below). kodflow-hooks
computes which exist and shows the missing ones in a panel; its « Créer »
button drafts `/docs <id>,… --mode both` in the prompt. This
skill writes them.

**Principle**: a document says what is true of this project, and says how it
knows. Every statement is either read from the repository (cited
`fichier:ligne`), given by the user in this session, or marked as deduced or
uncertain. A plausible paragraph nobody can trace is worse than a gap: the next
`/plan` will trust it.

---

## Arguments

| Pattern | Action |
|---------|--------|
| *(none)* | every document whose state is `missing` |
| `<id>[,<id>…]` | those documents, in the order of § Order |
| `--mode both` | *(default)* the repository first, then questions on what is missing or doubtful |
| `--mode context` | the repository only; the draft is shown, nothing is asked but the go |
| `--mode ask` | questions only, the repository is not read for content |
| `--refresh [<id>…]` | rewrite documents the code has overtaken, see § Refresh |
| `--help` | this table, then stop |

An unknown id stops the run with the list of valid ids. A mode outside the
three stops it with the usage line.

---

## The catalogue

Copied from kodflow-hooks into `catalogue.json` (a plugin is installed alone).
`docs.sh` reads it; never retype it from here.

| id | Document | Default path |
|----|----------|--------------|
| `prd` | Exigences produit | `docs/product/requirements.md` |
| `trd` | Exigences techniques | `docs/tech/requirements.md` |
| `flow` | Parcours | `docs/product/flow.md` |
| `design` | Brief de design | `docs/design/brief.md` |
| `data` | Schéma de données | `docs/tech/data.md` |
| `impl` | Plan d'implémentation | `docs/plan/implementation.md` |
| adr | Décisions (ADR) | `docs/adr/` |
| `voice` | Ton et règles d'écriture | `docs/design/voice.md` |
| `glossary` | Glossaire | `docs/product/glossary.md` |
| `quality` | Qualité attendue | `docs/tech/quality.md` |
| `testing` | Stratégie de test | `docs/tech/testing.md` |
| `threat` | Modèle de menaces | `docs/security/threat-model.md` |
| `rgpd` | Registre RGPD | `docs/compliance/rgpd.md` |
| `ops` | PRA et runbooks | `docs/ops/` |
| `readme` | README et démarrage | `README.md` |

`docs/manifest.json` (git root, versioned) moves a document (`path`) or
ignores it (`ignored`, a reason). Absent manifest: every default, nothing
ignored.

---

## Phase 0 — State

```!
bash "${CODEX_HOME:-$HOME/.codex}/plugins/cache/kodflow/kodflow-workflow/0.0.0-r2ce6510456b5"/skills/docs/scripts/docs.sh open <<'KF_ARGS_END'
the arguments
KF_ARGS_END
true
```

One line per document: `id state path`, then `state` is `ok`, `missing` or
`ignored` (its reason in parentheses). When the request names up to four ids
first, their templates follow. For another document run
`bash "${CODEX_HOME:-$HOME/.codex}/plugins/cache/kodflow/kodflow-workflow/0.0.0-r2ce6510456b5"/skills/docs/scripts/docs.sh template <id>[,<id>…]`,
all targets in one call. Never Read `templates.md` whole.

| First line | Meaning | Do |
|------------|---------|----|
| `ERROR jq not found` | `jq` missing | say so, stop |
| `ERROR not in a git work tree` | no repository | say so and point at `/project`, stop |
| `ERROR docs/manifest.json …` | manifest unreadable | run `jq empty docs/manifest.json`, show its error (none: the shape is wrong, `documents` is absent or holds one object per id), ask the user to repair the file, stop; never rewrite it |

Then resolve the targets:

- **No id**: every `missing`. None: print `Aucun document manquant.` with the
  ignored ones and their reason, stop.
- **An id that is `ok`**: ask (AskUserQuestion) *Compléter l'existant
  (recommandé)* · *Laisser tel quel*. Never rewrite a document wholesale.
- **An id that is `ignored`**: ask *Le garder ignoré (recommandé)* · *Le
  rédiger quand même*. Rédiger: note the call `docs.sh unignore <id>` for § Deliver.

Read `CLAUDE.md` and the constraint ledger once: they hold decisions every
document must agree with.

---

## Order

Each document leans on the ones before it. Whatever the order typed, write in
this one:

`readme` → `glossary` → `prd` → `trd` → `data` → `flow` → `design` → `voice`
→ `quality` → `testing` → `threat` → `rgpd` → `ops` → adr → `impl`

`impl` comes last: its tasks are drawn from everything above. A document whose
inputs are missing and not targeted is written anyway, its gaps marked
`À confirmer` rather than invented.

---

## Phase 1 — Gather (`context`, `both`)

Skipped in `ask`. For each target, read what the repository already says. The
sources per type are in `templates.md`, under each template's **Sources**
line; in general:

| Kind | Where |
|------|-------|
| what the project is | `README*`, `CLAUDE.md` and its ledger, `docs/**`, ADRs |
| what it does | routes, handlers, CLI commands, templates, tests' names |
| what it stores | migrations, `*.sql`, models, schema files |
| what it runs on | manifests (`go.mod`, `package.json`…), Dockerfiles, IaC, CI |
| why it is so | `git log` (subjects and bodies), ADRs, issue links in commits |

`git ls-files` bounds the search: never read what git ignores. More than three
targets: one `Explore` agent per document in a single message, each told the
template's sections and to return facts with `fichier:ligne`, never prose.

Every fact carries one of three marks, kept in the draft:

| Mark | When |
|------|------|
| `[fichier:ligne]` | read in the repository, at that line |
| `(déduit)` | follows from several sources, none says it outright: name them |
| `(à confirmer)` | plausible, unsupported, or two sources disagree |

---

## Phase 2 — Ask (`ask`, `both`)

a multiple-choice question to the user, one to four questions per call, each with two to four
concrete options, the recommended one first and labelled `(recommandé)`. The
tool always offers a free answer: never write an open question when options
can be listed.

- `ask`: every section of the template becomes questions, grouped by section,
  four at a time. Options come from the template's typical answers and from
  what the conversation already said.
- `both`: only the `(à confirmer)` facts and the sections Phase 1 left empty.
  A section the repository answered is not asked again.
- `context`: no question but the go of Phase 4.

An answer turns `(à confirmer)` into `(confirmé le <date>)`; a section the
user declines to fill stays as an `À confirmer :` line in the document.

---

## Phase 3 — Should it exist?

Some documents have no subject in some projects: `design` for a CLI with no
interface, `rgpd` where no personal data is stored, `ops` for a library,
`data` with no storage. When Phase 1 shows it (cite what shows it), ask
before drafting:

*Ignorer : <raison en une ligne> (recommandé)* · *Le rédiger quand même* ·
*Plus tard*

Ignorer: note the call `docs.sh ignore <id> "<raison>"` for § Deliver; no
document is written. Plus tard: skipped this run, state unchanged. Never ignore without that answer,
never propose it without evidence.

---

## Phase 4 — Draft, show, write

1. Fill the template of the document (printed above by Phase 0, or by
   `docs.sh template`), in the language of the project's existing documents
   (French when there are none). Sections the template marks *optional* are
   dropped when empty; mandatory ones stay, with an `À confirmer :` line when
   nothing fills them.
2. Show the draft in the conversation, marks included, then ask:
   *Écrire (recommandé)* · *Corriger d'abord* · *Ignorer ce document*. When
   the delivery is delegated (§ Deliver), the first option reads *Écrire (PR)
   (recommandé)*: the yes covers the pull request, and the question says so.
   Corriger: take the corrections, show the changed sections, ask again.
3. Collect every approved draft, then deliver them (§ Deliver below). Inside a
   document, the marks become: `[fichier:ligne]` kept as a link in a closing
   **Sources** section, the link path relative to the document's own folder
   (`../../src/a.go#L12` from `docs/product/`), the `(déduit)` kept inline,
   `(à confirmer)` turned into `À confirmer :` lines at the end of their
   section, and the header's `À confirmer : <n>` counts them.
4. Directories: adr writes `docs/adr/NNNN-<slug>.md` per decision found
   (when kodflow-review is installed, hand each decision to
   `/adr` instead; the template is for when it is not); `ops`
   writes `docs/ops/README.md` (the index) and one runbook per procedure found.
5. A path outside the default (the user named another place): note the call
   `docs.sh path <id> <path>` for § Deliver.

When the manifest is missing and the run ignores or moves a document, note
`docs.sh init` before the other calls; a run that only writes at default paths
leaves no manifest.

### Deliver

If the main thread may not write in this repository (kodflow-hooks refuses
with [motif:root], or the session context says that code in a repository goes
to a subagent, in whatever language), do not retry: the delivery is delegated.
Otherwise it is direct. A run that only ignores or moves a document is delivered
the same way.

**Direct**: write each document at its `path`, then run the noted calls. Commit
nothing; the user commits on a branch.

**Delegated**: run none of `init`, `ignore`, `unignore`, `path` in this
checkout: each one writes `docs/manifest.json` there, and the user's next pull
is refused once the pull request is merged. Write each approved draft to the session scratch directory,
outside the repository, under its final relative path. Dispatch ONE subagent (code worker,
well specified, sonnet, medium effort, its own worktree) with: those paths to
copy unchanged, the absolute path of `docs.sh` and the noted
calls to run in its worktree, then the order: write the files byte for
byte, run `docs.sh compute` and `docs.sh verify <id>` there, commit
`docs: add <ids>`, push, open one pull request, return the output of both. With
no remote or no forge, it commits on its branch, stops and says so.

---

## Phase 5 — Verify and hand off

```bash
bash "${CODEX_HOME:-$HOME/.codex}/plugins/cache/kodflow/kodflow-workflow/0.0.0-r2ce6510456b5"/skills/docs/scripts/docs.sh compute
```

Each written target must read `ok`, each ignored one `ignored`. In delegated
mode, use the output the subagent returned. Then check the citations of each
written target:

```bash
bash "${CODEX_HOME:-$HOME/.codex}/plugins/cache/kodflow/kodflow-workflow/0.0.0-r2ce6510456b5"/skills/docs/scripts/docs.sh verify <id>
```

Exit 7 means a link points at no file or at one git ignores, a line number is past the end
of its file, or the header's `À confirmer` count differs from the lines: fix the
citation from the source and run it again. It also exits 7, with the reason
`no source`, on a document with no link, no `(déduit)` and no `À confirmer` line
(`no_source` names each such file): cite what was read. A citation that cannot be repaired
becomes `À confirmer`. This proves each citation exists, not that it supports
the sentence beside it.

Then print one line per target: id, path, `écrit` · `ignoré (<raison>)` ·
`reporté`, the count of `À confirmer` left.

**`impl` written**: propose turning its tasks into the epic's tasks:
*Créer les tâches dans l'épopée active (recommandé)* · *Dans une nouvelle
épopée* · *Non*. Créer: `task_list` for the active epic (or `task_epic` with
the plan's title), then one `task_create` per task in dependency order, each
`blocked_by` the ids already created for its `Dépend de`, subject at most 30
characters, the task's `Fait quand` in `description`. Never create them
without the answer.

In direct mode nothing is committed: the documents are left in the work tree,
uncommitted, for the user to commit on a branch.

---

## Refresh

`--refresh [<id>…]` is for documents the code has overtaken. Without ids it
runs `docs.sh drift`, which lists, among `data`, `threat`, `rgpd` and `ops`,
those written months ago that have commits since on the files they describe.
With ids it checks those documents, whatever they are:
`docs.sh drift <id>…`. The output is `{id, path, since, commits, files}`; a
commit count is a reason to re-read, not proof that the document is wrong.

For each listed document, read only its listed files and the document. Propose
the edits section by section, each with its new citation, and never touch a
section no listed file concerns. Deliver as in Phase 4: show, ask, then write.

---

## Guardrails

| Action | Status |
|--------|--------|
| A statement with no source, no `(déduit)` and no `(à confirmer)` | FORBIDDEN |
| Writing a document before the user saw its draft | FORBIDDEN |
| Overwriting an existing document instead of completing it | FORBIDDEN |
| Ignoring a document without the user's answer | FORBIDDEN |
| An open question where options could be listed | FORBIDDEN |
| More than four questions in one a multiple-choice question to the user | FORBIDDEN |
| Editing `docs/manifest.json` by hand instead of `docs.sh` | FORBIDDEN |
| Reading files git ignores, or copying a secret into a document | FORBIDDEN |
| Creating tasks from `impl` without the user's answer | FORBIDDEN |
| Committing, pushing or opening a PR outside the delegated delivery | FORBIDDEN |
| Reading `templates.md` whole instead of `docs.sh template <id>` | FORBIDDEN |

---

## Related

- `templates.md` — one template per document, with its sources
- `../project/SKILL.md` — creates the manifest and proposes this skill
- `../plan/SKILL.md`, `../challenge/SKILL.md`, `../refine/SKILL.md` — read the
  documents present before proposing
- `/adr` — one decision, one record
