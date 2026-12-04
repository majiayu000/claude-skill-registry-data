---
name: draft-reviser-opencode
description: Revises an existing draft in content/drafts/ from its dossier instead of re-running the genre skill that produced it -- reads the recorded scope, reader, glossary, kept evidence and rejected candidates, edits only the affected sections, and logs what changed. Triggers when the user asks to revise, shorten, expand, restructure or correct an existing draft, including in a session that did not write it. Also covers copy-editing that touches no evidence ("fix the grammar", "convert this to British English", "make it en-GB") and re-grounding after the corpus moves ("re-ground", "a cited paper left the corpus", a `dossier status --all` report naming a draft). The cheap, scoped default for any change. A whole-corpus re-search ("search everything, cost regardless") is corpus-reviser-opencode; a NEW draft is a genre skill's job. Must pass `python -m chitragupta.draft gate` before presenting and never invents a citekey.
tags: [revision, dossier, citation]
---

# draft-reviser-opencode

Revises an existing draft from its dossier, editing only what the change
touches. Re-running the genre skill that wrote it would re-retrieve,
re-score and rewrite the whole file to change one paragraph. Paths in
this skill are from the project root, not from this skill's own folder.

The judgment behind a draft is on disk, in
`content/dossiers/<draft path minus suffix>/`: the reader, the scope, the
glossary, the kept evidence, the rejected candidates and the steering the
user gave in chat. If unsure what one of its files is for, read
`.claude/skills-common/references/genre-steps.md` §2.

## When to invoke

| Situation | Action |
| --- | --- |
| User asks to shorten, expand, restructure, correct or update an existing draft | This skill: `## The loop` |
| User asks for a grammar pass, a spelling fix, a dialect conversion (en-US -> en-GB/en-IN), or rephrasing to meet a style guideline | This skill, in **copy-edit mode** (below) -- the loop's search and evidence steps short-circuit |
| A sync moved the corpus, or `dossier status --all` names this draft | Re-grounding mode (below), not the ordinary loop |
| The draft exists but has no dossier | Bootstrap one (below), then continue here |
| User asks to re-target the draft at a **different reader** | Hand off to `corpus-reviser-opencode` -- what counts as support changes with the reader, so the kept set has to be re-judged, not extended |
| User asks to re-check the **whole** draft against the corpus, cost regardless, or a scope change agreed in step 2 has invalidated the recorded queries | Hand off to `corpus-reviser-opencode`, which re-searches every sub-theme and keeps the dossier -- not this skill, and never the genre skill |
| User asks for a **new** draft, or a different genre of the same topic | Use the matching genre skill |
| Ledger is empty or absent | Revise anyway if the change touches no citations; say so. In re-grounding mode, stop instead -- the ledger *is* the request |

## Prose standards

`docs/WRITING-STANDARDS.md` applies unchanged.
Two of its rules bind harder here than in a fresh draft, because a
revision is the moment they break:

- **The reader is already fixed.** `scope.md` names them. A revision that
  quietly writes for someone else produces a draft with two audiences.
- **Terminology is already fixed.** `scope.md`'s glossary is the
  definition the rest of the draft uses, so read it before editing, not
  after: a second name for a concept in the one section you touched is
  the exact seam a reader notices (`docs/WRITING-STANDARDS.md` §2).

When the change touches a figure, a table, an equation or a quantity,
read the matching section of
`.claude/skills-common/references/figures-tables-equations.md` before
editing it:

- **A figure.** Whether one belongs at all follows the draft's genre
  (`scope.md`'s `genre:` line) and its genre skill's threshold, from most
  (`tutorial`) to least (`survey`) to none (a deep-research report).
  Before redrawing one, you may look at a source's figures with
  `python -m chitragupta.draft figures <citekey>`, never reproduce them:
  `.claude/skills-common/references/figures-tables-equations.md` §1.
  **Touch a figure, touch both forms:** the TikZ picture in
  `figures/<name>.tex` and its ASCII twin `figures/<name>.txt` change
  together, panel letters included, logged in `revisions.md`:
  `.claude/skills-common/references/figures-tables-equations.md` §2.
  **To redraw or fix the picture, hand it to `figure-drawer-opencode`** and come
  back to step 6 to log it. If the two forms have drifted too far to
  reconcile, say so and drop the figure.
  A photo or a scan of a figure corrected by hand goes to
  `figure-drawer-opencode` too. The rows it reads back are the instruction
  `steering.md` records in step 6, and each wording it reports changed
  is yours to carry into the caption, the prose, the glossary and
  `math.md`.
- **A table, a captioned figure or a numbered equation.** Each renumbers
  itself; its id does not. The prose points at one with
  `<!-- tableref: <id> -->`, `<!-- figureref: <id> -->` or
  `<!-- equationref: <id> -->`, never a literal number, and a revision
  must not break the id, such as the `<!-- table: <id> -->` beneath a
  table's caption (`docs/writing-standards/tables.md` §13):
  `.claude/skills-common/references/figures-tables-equations.md` §3, §4
  and §5.
- **A quantity** is set by `docs/writing-standards/mathematics.md` §12,
  and step 6 keeps `math.md` in step. When the change adds or rewords a
  symbol, a condition or a derivation, read
  `.claude/skills-common/references/mathematical-prose.md` before writing
  it.

## Collection scoping: inherit it, do not re-ask

`scope.md` may carry a `collection:` line, written by the genre skill
that produced this draft. If it does, **every retrieval call in this pass
carries the same `--collection`**, and the user is not asked again. A
draft grounded in one curated shelf and then revised against the whole
library has silently changed what it is made of, and nothing shows it:
the citekeys are all real and the gate still passes. A missing line, or
`- collection: (whole corpus)`, means search everything. Pass the slug
path, not its `#` note. If `--collection` exits 2, handle it as
re-grounding's `unresolved_collections`.

## The loop

A revision runs steps 1 to 7 in order, then the three unnumbered steps
after them, before presenting.

### 1. Locate the draft and read its state

```bash
python -m chitragupta.draft dossier status content/drafts/<path>
```

This prints which dossier files are filled in, the draft's section count,
and whether the corpus has moved since the draft was written. A missing
*dossier* is the one thing it treats as an error: it prints the `init`
line and exits 1, your cue to go to "When there is no dossier" below.

**If `status` reports the draft fingerprint `CHANGED since last stamp`**,
the draft was edited by hand since the last `dossier stamp`. That alone
is not a problem; the findings listed under it, if any, may be real drift
between the draft and its dossier. Offer each one to the user **one at a
time**, in your own words, and act only on what they agree to -- never
apply a repair unasked, and never block the revision on an unanswered
one (`docs/USER-EDITS.md` has why each arises):

| Finding | What to offer |
| --- | --- |
| a citekey is cited with no `evidence.md` block | add a block for it (treat it like a newly kept citation in step 6), or say why it doesn't need one |
| an `evidence.md` block for a citekey no longer cited | `python -m chitragupta.draft dossier prune <draft> --citekey <key> --apply` (dry-run without `--apply`), or note that the citation belongs back in the draft. Log the run in `revisions.md`: the command does not |
| a heading with no row in `sections.md` | run `dossier sections --citekeys --write` |
| a `sections.md` row with no matching heading | the same command; a rename and a deletion both show up here |
| a `math.md` row appearing nowhere in the draft or its glossary | update the row's key to the reworded span, or drop it (and its `## Symbols` row) if the quantity was cut |

A `not recorded` fingerprint means this draft has never been stamped:
say so once, and don't treat it as drift to chase.

**Once those findings are settled** -- never before, and never folded
into the same offer -- and only for a section `outline.md` declares
`queries:` for, offer one more thing: *"Since you hand-edited
`<heading>`, I can also re-run that section's own declared query --
currently `<query, read fresh from outline.md>` -- with your new wording
appended: ITER-RETGEN with you in the generation slot, not a model. Want
me to?"* Show the query text verbatim, read fresh from `outline.md`
every time. If they agree, carry that section's current prose into step
4 as `--y-prev`. If the section has no declared query, or there is no
`outline.md` (the common case), say so and make no offer. Never more
than once per section per revision, and an `outline.md` edited with the
draft untouched is no trigger.

Then read `scope.md` and `steering.md`. **Always both, always first:**
they are what stops a revision from undoing a decision the user already
made. Mark the start of this revision, before any retrieval call or edit:

```bash
python -m chitragupta.draft dossier mark-revision content/drafts/<path> --label "<one phrase, e.g. what the user asked for>"
```

The marker lets `dossier status` total retrieval cost per revision, and
the snapshot it takes is the baseline "Show what changed" diffs against.

Done when both files are read, each drift finding is offered, and the
revision is marked.

### 2. Check the request against the recorded scope

If the change contradicts `scope.md`'s "Covers"/"Does not cover", say so
in one sentence and ask -- do not silently widen the draft. "You asked
for adoption economics; scope.md excludes it. Add it and update the scope
statement, or leave it out?" A scope change is a legitimate answer; a
scope change made without saying so is not.

Done when the change fits the scope, or the user has decided.

### 3. Map the change onto sections

```bash
python -m chitragupta.draft dossier sections content/drafts/<path>
```

Read **only** the sections the change touches, using the printed line
ranges (`read` with `offset=<start>`, `limit=<lines>`). Consult
`sections.md` when you need to know which section owns a citation
without reading anything.

Two exceptions, and only two, each paid for deliberately: a change that
alters the draft's argument (restructuring, or a claim other sections
lean on), and a copy-edit pass, which touches every section. Reading the
whole draft is still not re-searching it -- if the evidence also has to
be re-judged, that is `corpus-reviser-opencode`.

Done when you know which sections the change touches.

### 4. Decide whether you need to search at all

Most revisions don't, and a copy-edit pass never does: in that mode,
skip this step. Before any retrieval call:

- Check `evidence.md` -- the claim (or, in an older dossier, the
  `support:` quote) may already be recorded. `support:`-only blocks are
  never rewritten to the new shape -- read one as `quote:`, the
  conservative reading.
- Check `rejected.md` -- if a candidate is listed there with a reason,
  **do not retrieve and re-judge it**. That list exists to stop the most
  expensive repeated work in the pipeline.

Search only when the change opens genuinely new ground:

```bash
python -m chitragupta.draft retrieve search "<query>" --k 15 --collection "<from scope.md>" --log content/drafts/<path>
python -m chitragupta.draft retrieve evidence "<query>" --citekey <key> --log content/drafts/<path>
```

**If step 1's offer was accepted**, run that section's query as a
re-grounding round instead of a plain search:

```bash
python -m chitragupta.draft retrieve search "<the section's declared query>" \
    --y-prev "<the section's current, hand-edited prose>" \
    --k 15 --collection "<from scope.md>" --log content/drafts/<path> --origin reground
```

The CLI bounds `--y-prev` and merges the two rounds itself;
`--origin reground` is what lets `dossier status` count the section's
declared query as run. (`chitragupta.core.corpus.enrich.embed_index.search()`,
run with `.venv-full/bin/python`, may stand in for `search` where the
embedding index has been built.)
`evidence` is optional: reach for it when a snippet cannot settle a
source you are minded to cite. Before recording what you kept and what
you turned down, read `.claude/skills-common/references/genre-steps.md`
§5.

If `status` reported corpus drift, read the named citekeys only if they
bear on the sub-theme you are changing. **Drift is not itself a reason to
redraft.** A corpus that *lost* a paper the draft cites is different:
that is a broken citation, the gate fails on it, and it is fixed whether
or not anyone asked. See "Re-grounding after the corpus moves".

Done when you have decided no search is needed, or every call has run
with `--log` and both outcomes are recorded.

### 5. Edit in place, inside the section

Use `edit` on the specific passage. Do not `write` the whole file: a
whole-file rewrite of a survey-length draft costs thousands of output
tokens, re-runs the citation-gate hook over everything, and produces a
diff the user cannot review.

A new quotation the person asked for gets its `quote:` line first, as
`.claude/skills-common/references/genre-steps.md` §5 says.

Never write a citekey that isn't already in the draft, in `evidence.md`,
or in a `search()` result you just read. **A fabricated citekey is the
one failure this whole pipeline exists to prevent.**

Done when every change is an edit inside its section.

### 6. Write the dossier back

Update only what actually changed:

- `evidence.md` -- new kept citekeys, in the block shape
  `.claude/skills-common/references/genre-steps.md` §5 gives
- `rejected.md` -- anything newly retrieved and turned down, with a
  reason worth reading later: later revisions trust this file rather
  than re-judge it (`docs/REJECTION.md`)
- `retrieval.md` -- nothing by hand; `--log` appends to it for you
- `sections.md` -- if headings or their citations moved
- `scope.md` -- the scope statement only if the user agreed to a change
  in step 2. A tutorial's `## Verified environment` block is bookkeeping
  that goes stale the moment you edit a step without refreshing it
- `steering.md` -- append the instruction that prompted this revision,
  dated. It has nowhere else to live; skipping it is how the next session
  loses the thread
- `math.md` -- **only if the draft has one.** Any edit that adds, removes
  or rewords a quantity desyncs it, and a new symbol needs a meaning in
  its `## Symbols`:
  `.claude/skills-common/references/figures-tables-equations.md` §6. Read
  step 7's `[math]` warnings
- `revisions.md` -- append one entry: date, what changed and why, and a
  closing `Sections:` line naming every section changed (by title in a
  `.tex` draft). A copy-edit pass logs one entry for the whole document
  and updates nothing else in this list

Done when every file the change touched is written back and
`revisions.md` has its entry.

### 7. Gate, reference, render

```bash
python -m chitragupta.draft gate content/drafts/<path>
python -m chitragupta.draft references content/drafts/<path>          # .md drafts; see --heading below
python -m chitragupta.draft render content/drafts/<path> --format tex
python -m chitragupta.draft render content/drafts/<path> --format pdf
python -m chitragupta.draft render content/drafts/<path> --format md
```

Fix and re-run until the gate reports `OK`. **Never present a draft that
hasn't passed.** A `[missing-binary]` or `[error]` from a render is a
one-line warning in chat and does not block presenting.

Once the gate passes, and not before, re-stamp the draft fingerprint:
stamping first would record a fingerprint for a draft that was never
accepted (`.claude/skills-common/references/genre-steps.md` §7 says
what the fingerprint is for):

```bash
python -m chitragupta.draft dossier stamp content/drafts/<path>
```

Two things the genre decides, which a reviser looks up rather than
assumes:

- **`--heading`, if the references section is number-prefixed.**
  `draft references` replaces the section it finds by heading; miss it
  and it appends a second. A numbered textbook chapter's is
  `## N. References` (pass `--heading "N. References"`). Every other
  genre uses the bare `## References` default; a tutorial written before
  that says `## Further reading`, so rename it to `## References` first,
  or the render carries two bibliographies. Skip the command for a `.tex`
  fragment, which manages its own bibliography.
- **A tutorial must still run.** The citation gate does not check that,
  and a tutorial often has no citekeys for it to check. If you edited a
  step, a command, a version or an expected output, run the lesson from
  the top before presenting it, and update `scope.md`'s
  `## Verified environment` block with what you ran on. **Never present
  an unrun tutorial as if it were tested**; if you could not run it, say
  exactly that.

Done when the gate reports `OK`, each render has run or its warning is
reported, and the draft is stamped.

### Run the prose check

After step 7 and before presenting:

```bash
python -m chitragupta.draft style content/drafts/<path>
```

Read `.claude/skills-common/references/prose-check.md` now and follow it.

**Say which findings are yours.** The check reads the whole file, so most
of what it reports predates this revision; a reviser who tidies all of it
has made a whole-document change nobody asked for. If the user wants them
acted on, that is **copy-edit mode** below.

Done when every finding is reported, with this revision's marked.

### Run the verbatim scan

Before presenting, rebuild the section map and scan:

```bash
python -m chitragupta.draft dossier sections content/drafts/<path> --citekeys --write
python -m chitragupta.review verbatim scan content/drafts/<path>
```

The rebuild matters most after a revision, which is exactly what makes
`sections.md` wrong. Text rewritten to sit closer to a source is the text
likeliest to have drifted into its wording. **A review aid, not a gate:
it is never a condition of presenting.** Read
`.claude/skills-common/references/verbatim-scan.md` now and follow it.
Repairing a finding is `agenda-reviser-opencode`'s job, and only if the user asks.

Done when the findings are shown.

### Show what changed

Last, once the `revisions.md` entry is written:

```bash
python -m chitragupta.draft diff content/drafts/<path> --format pdf
```

Read `.claude/skills/draft-reviser/references/draft-diff.md` now and
follow it: the fallback, what to show, `Needs a log entry`, milestones.

Done when the user has the report.

## Copy-edit mode

A grammar pass, a spelling fix, a dialect conversion, or rephrasing to
meet a style guideline is still a change to a draft that already exists,
so it is still this skill. But it touches *every* section, and changes no
citekey, no evidence, no section map and no argument.

**Say you are in this mode before you start**, naming the convention you
are about to apply. That sentence is what lets the user stop you if they
meant a change of substance. Then read
`.claude/skills/draft-reviser/references/copy-edit.md` now and follow
it: what changes in each step of the loop, the dialect target, the
single `revisions.md` entry, and where a copy-edit stops being one.

**Still `edit`, never `write`, and now for a second reason.** Every
objection in step 5 holds. The new one is that the citation-gate plugin's
gate runs per write, so editing section by section checks each edit for a
mangled citekey or `\citep{}`. One `write` of the whole file trades that
away exactly where the risk is highest.

## Acronym-realignment mode

The prose check can report a glossary acronym whose recorded expansion
has drifted from the current vocabulary (`content/acronyms.toml` merged
over the vendored floor). Recognise a request to fix that finding --
"align this draft's acronyms with my vocabulary", "the DT definition is
stale", or the finding itself pasted in -- and say you are in this mode
before you start, naming the term(s) involved.

Then read `.claude/skills/draft-reviser/references/acronyms.md` now and
follow it. Same guardrails as copy-edit mode, and
`edit`, never `write`, for the same
gate-plugin reason step 5 above gives.

## Re-grounding after the corpus moves

When `python -m chitragupta.corpus sync` adds papers or drops stale ones,
every existing draft moves with it and nothing says so.
`dossier status --all` is what notices; this is what acts on it. It is
the same loop entered from a report instead of a request, so steps 5, 6
and 7 above still apply verbatim -- what changes is how the work is
found.

Read `.claude/skills/draft-reviser/references/re-grounding.md` now and
work through its R1 to R5 in order.

## When there is no dossier

Drafts written before `chitragupta/core/draft/dossier/` existed have none,
and so do drafts written by hand. Bootstrap one rather than refusing: read
`.claude/skills/draft-reviser/references/no-dossier.md` and follow it.
Leave `evidence.md` and `rejected.md` empty, say so in chat, and never
invent evidence entries to fill them.

## Guardrails

- **Never re-run the genre skill to make a change.** It discards the
  dossier and pays to rediscover a worse version of it. If the request
  truly needs a new draft, say that and hand off explicitly. Wanting a
  wide re-search is not that case -- that is `corpus-reviser-opencode`, which
  keeps the dossier.
- **Never turn this into a wide pass, and never refuse one either.**
  Searching every sub-theme because the change felt big is the failure
  this skill is scoped to prevent; the scoped default is an economy, not
  a rule about what the user may want. Say what you think the request
  needs, and hand off to `corpus-reviser-opencode` rather than arguing.
- **Never run `python -m chitragupta.corpus sync` or `python -m chitragupta.enrich`.**
  The corpus is read-only: both take the pipeline's write lock, can run
  for tens of minutes, and are the user's to run.
- **Never fabricate a citekey**, and never "fix" a gate failure by
  inventing a plausible-looking key -- correct it or remove the claim.
- **Never silently change scope, reader or terminology.**
- **Never let a copy-edit change a claim.** A style pass that quietly
  strengthens a hedge, drops a citation or reorders an argument is a
  substantive revision arriving in a diff the user is reading for
  spelling. Finish the wording, then say what you found and ask.
- **Never record a rejection you did not make.** Writing an unpursued
  candidate into `rejected.md` to tidy a drift report turns a title into
  a permanent judgment that every later revision trusts.
- **Report what you didn't do.** If the change requires re-searching a
  sub-theme and you judged it out of scope for this revision, say so
  rather than leaving a half-updated draft that looks finished.
