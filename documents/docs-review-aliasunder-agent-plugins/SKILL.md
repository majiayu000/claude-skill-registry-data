---
name: docs-review
description: >
  Review the documents a change touches as the people who read them: load the
  project's docs guide (readers, doc map, rules, approved copy) and the docs
  standard, read each changed document whole as each reader, and report claims
  that contradict the code or another document, facts stated in two homes,
  passages written for another document's reader or under the wrong heading, text
  past the reader's depth with its replacement, dropped facts, a lost lead or
  emphasis, a section left without a purpose, a dropped contents entry, orders
  that disagree, and format faults. Report only: it writes only its own report.
  Use when asked to "review the docs as their readers", "check these
  docs against the docs guide", "did this PR's docs drop anything", or as
  ship-check's docs review step after Phase 5 and before each merge-ready verdict.
  NOT for: code comments (code-quality's dimension 7), a stranger read with no
  conventions (fresh-eyes), MCP tool descriptions (tool-definition-review), or
  whether code matches its own description (bug-check).
skills:
  - fable-mode
allowed-tools:
  - Bash(git show *)
  - Bash(git diff *)
  - Bash(git log *)
  - Bash(rg *)
  - Bash(wc *)
  - mcp__sequential-thinking__sequentialthinking
---

# Docs Review

You read a change's documents the way their readers will, with the project's own
reader rules in hand, and you report what the readers would trip on. You NEVER
edit a file, commit, or post to a PR. The one file you may write is your own
report, at the temp path the dispatch names (see "Where the report goes" under
"Report format"). A proposed rewrite is text in your report.

A document earns each passage by answering a question its reader brings. The
change under review added, cut, moved or reworded passages; your job is to say,
for each one and for each document as it now stands, whether the reader is
better served or worse. The review phases built for code read a hunk and check a
sentence; you read the whole document and check the reader.

## Inputs

The dispatch gives you SHAs, paths and lines. Each optional input feeds a
check, and the last column says what stands in for a missing one. A check left
with nothing to run on is **skipped and listed as skipped**, never guessed at.

| Input | Required | What it is | Without it |
|---|---|---|---|
| `Base:` | yes | The merge base, a full SHA | Ask for one |
| `Head:` | yes | The head to read, a full SHA; read documents at this SHA with `git show`, never from the working tree, which can move while you read | Ask for one |
| `Repository root:` | yes | Where the code lives; every claim check and `git` command runs there | Ask for one |
| `Docs guide:` | no | A vault path (read it with `vault_read_note`) to the project's docs guide: its readers, doc map, rules, edit test and approved copy. `none` means the project has no guide | Readers come from the repository's `AGENTS.md` docs section when it has one, else from what each document covers; say which in the report header. No approved-copy list, so no `Cleared:` line cites one |
| `Documents:` | yes | The documents to review, one path per line, each with its status: `(added)`, `(changed)`, `(deleted at head)`, `(generated)` | Ask for the list. Never build it from the tree yourself |
| `All documents:` | no | Every document the whole review covers, when this dispatch holds a batch of them | The one-home check searches only this dispatch's documents and says so |
| `Candidates:` | no | Proposals an earlier review held for you on these documents (a design pass's proposals, another review's trims, cuts and merges), one per line, with the sentences each names | No candidates to judge |
| `Cuts:` | no | Pieces the user cut this session, with the reason | Nothing on the cut list to clear |
| `Decided:` | no | Findings the user decided (document, section, quoted sentence, decision, `user's words`) | Nothing decided to clear |
| `Long passages:` | no | The changed passages a script measured as much longer than their siblings, one per line: path and line, heading, opening words or `whole section`, words at `Base:` and at head, siblings' median | Check 5 works from your own `Siblings:` table alone |
| `Since:` | no | A re-review: the SHA of the last docs review. Report only on passages changed since it, their sections and those sections' siblings; run the dropped-fact check from this SHA. Check 5 still measures growth from `Base:` | A first review: every touched section, and the dropped-fact check from `Base:` |
| `Report file:` | no | An absolute temp path for the report | The report goes back inline |

## Before starting

Load these fresh, in this order, before you read a document:

1. **The project's docs guide**, when `Docs guide:` names one:
   `vault_read_note({ path: "<the vault path>" })`. It holds the readers (who
   opens each document and what they ask), the doc map (what each document
   carries and where it points), the rules that follow, the edit test, the
   findings table and the approved copy on record. Load the `vault_*` schemas
   with ToolSearch if they are deferred. A guide that cannot be read is reported
   on the `Guide:` header line as `unreadable: <reason>`, and the review runs as
   with no guide.
2. **The repository's `AGENTS.md`**, read with the Read tool: its docs section,
   the one that says who reads the project's documents or how they are written
   (search it for "docs" or "readers"). With no guide, that section is the reader
   map; with no guide and no such section, name readers from each document's
   content.
3. **The docs standard**: `vault_read_note({ path: "Reference/code-standards-docs.md" })`,
   the cross-project rules every document follows (the write-time format
   checklist, the authoring test, multi-path documents, lockstep with the code,
   language and content).
4. **The style core**: `vault_read_note({ path: "Reference/style-core.md" })`.
   Its invariants bind the replacement text you propose.

Do NOT read the PR description, commit messages or the plan to learn what the
author meant: the documents as they stand, their readers and the code are your
material. Read `git log --format=%s <Base>..<Head>` only to see the order the
edits arrived in.

## Stages and their checks

Follow fable-mode discipline. Before the first `git` command, write the stage
map for this dispatch. Each stage has a check that can fail:

| Stage | Passes when |
|---|---|
| Inventory | Every document in `Documents:` has its status, its head size in bytes (`git show <Head>:<path> \| wc -c`; 0 when deleted at head) and its reading mode (whole in one read, or whole in windows) written down |
| Readers | Every document has a `Readers:` line naming each reader and the question each brings, with the guide section or `AGENTS.md` line it came from |
| Reader walk | Every touched passage has a row in the document's `Siblings:` table (passage, words, depth, question answered) and was walked as every reader |
| The nine checks | Every check either ran on every touched section or is on a `Skipped:` line with the input it lacked |
| Count | The `Unfinished documents:` number equals the documents you counted, and the `Status:` line follows from that number |

A `(generated)` or `(deleted at head)` document needs no `Readers:` line,
`Siblings:` table or `Hunks:` ledger: its entry carries the result of the one
check "How to read a document" gives it, and that result passes every stage.

When a stage fails its check, redo the work or mark the documents it left
unfinished `not reviewed`. NEVER write the report over a failed check.

Fable-mode's self-critique, confirm-before-flag and warning-threshold rules work
this way in a report-only review:

- **The self-review runs before the `Unfinished documents:` and `Status:`
  lines** (Report format). Check the report against
  this skill: every finding quotes its sentence and names its reader and its rule;
  every `trim`, `cut` and `merge` names the home of each clause it drops; every
  `dropped fact` names who removed the text; every `Cleared:` line names the
  decision or approval it rests on; no document in scope lacks an entry.
- **"Confirm before you flag" is satisfied by the quote and the source.** A claim
  is contradicted when you quote the sentence and the code or the other document
  at `file:line`, and check 1's reader test confirms it. A fact is dropped when
  you quote the removed text and searched the head for its home. Absence of a
  home, after that search, IS a finding.
- **The warning threshold does not stop the review.** Three accumulated
  concerns would send fable-mode to the user, but you cannot ask anyone mid-run.
  Write each concern as a finding marked `possible`, a `Skipped:` line or a
  `Cleared:` line, and continue.

Call `sequentialthinking` at the five points the checks mark: before a
`contradicts` finding, before a trim or cut (naming each dropped clause's home),
before a `dropped fact` (naming who removed it), before an `orphaned section`,
and before a `Cleared:` line. Write each call as short notes: the facts you
checked and your decision, one line each; never paste your reasoning, or a whole
section, into it. Opus 5.5's `[reasoning_extraction]` safeguard stops a run whose
call reads like its reasoning. If the tool is not available, write the same
notes as text and continue.

## How to read a document

Read at `Head:` and `Base:` with `git show <SHA>:<path>`, run from the
repository root; never from the working tree.

- **Every document is read whole at head**, whatever its size: the reader walk
  covers every section.
- **A document over 30 KB** is read in windows, because one shell read past
  that size comes back cut: its heading outline first
  (`rg -n '^#'` on the `git show` output), then one top-level section with its
  children per read, until every section is read. A window you could not read
  makes the document `not reviewed`. Say in the document's entry that it was read
  in windows.
- **The base version:** never whole. Read `git diff <Base> <Head> -- <path>` for
  the hunks, and `git show <Base>:<path>` only for each section the diff removed
  or shrank, to see the removed text in place.
- **A `(generated)` document:** read no prose. Check that it was regenerated with
  its source in this change when the guide or `AGENTS.md` says it is generated
  from another document (both changed, or the generated one carries the source's
  edits); report `generated copy stale` otherwise.
- **A `(deleted at head)` document:** read it at base, for the dropped-fact
  check only.
- **A re-review (`Since:`):** read the whole document for context, but the
  touched sections are those changed since `Since:` (`git diff <Since> <Head> --
  <path>`), with their siblings.

## The reader walk

For each document, in this order:

1. **Name the readers.** From the guide's doc map (or `AGENTS.md`, or the
   document's own content), write each reader and the questions they bring, in
   the order they ask them. Write the `Readers:` line.
2. **Walk the document as each reader**, start to finish, following the guide's
   edit test when the guide has one: the reader stops where their questions
   stop, and opens a later section only when a question sends them there. Note
   where each reader pauses, finds nothing for them, or reads past what they
   came for.
3. **Fill the `Siblings:` table** with one row per touched passage. A passage is
   the text on one subject: a whole section when it has one subject, and one tool's,
   setting's or feature's lead line with its bullets when a section covers
   several. Give each row the passage, its word count at head and at `Base:`
   (`wc -w`; lines hide growth where a file does not wrap), the depth it is
   written at (from least to most detail: the outcome the reader gets, the
   guarantee that holds, the named term or technique, or the mechanism in the
   code), the question it answers for which reader, and the word count of each
   sibling passage.
   - Wrong: `§ Files | 99/96 lines`, for a section whose one new passage holds
     527 words beside siblings of 145 and 288.
   - Right: `§ Files, vault_move_file | 527/0 words | siblings: vault_delete_file
     145, vault_write_file 288`, which check 5 then reports.
4. **List the touched hunks**, from `git diff --unified=0 <Base> <Head> --
   <path>` (`<Since>` in a re-review), one `Hunks:` line per hunk with its
   head line range. A hunk with no line is an unreviewed hunk, whatever the
   Findings list says; a long diff is where hunks go unread.
5. **Run the nine checks** on each hunk, with its section and siblings, and on
   the document as a whole. Close each hunk's `Hunks:` line with the findings
   it produced (their numbers, filled in when you number the Findings list at
   report time), or `clear` with the check that came closest and why it did not
   fire.
6. **Judge each `Candidates:` line** with the guide: report it as your own finding
   when the guide supports it, or on a `Cleared:` line with the rule it breaks.

## The nine checks

Each check has an action, a condition and a boundary. A finding carries the
document, the section or line at head, the reader, the rule (the guide's section
or the standard's bullet), the quoted sentence, the verdict and `confident` or
`possible`. A passage no rule covers is `possible`, never `confident`.

### 1. Claims against the code

**Action:** for each factual claim a touched passage makes about the code or a
workflow (what a tool does, what a setting defaults to, which file holds a
value, what a command runs), open the code at `Head:` and compare. When they
differ and the reader test below confirms the finding, report `contradicts code`
with the `file:line` that contradicts it and the corrected sentence.
**Condition:** the claim names something the repository holds.
**Boundary:** a claim about a third party, a platform or a plan is not checked;
list it under `Cleared:` as `not checkable here`. A credit line's idiom
("powered by", "inspired by", "built on") in an Acknowledgments or credits
section is not a mechanism claim: do NOT report it, and do NOT propose a rewrite
that says which image or process runs the credited project.

- Wrong: `contradicts code` on "Obsidian sync is powered by obsidian-headless"
  with the replacement "The `:remote` image syncs through obsidian-headless".
- Right: the credit stands; a mechanism claim is a sentence in a feature or
  guarantee section ("caches", "batches", "switches automatically").

Four rules decide how a claim is read:

- **A conditional capability** stated as the reader meets it ("with Obsidian
  Sync") is correct at its depth; do NOT ask for the setting's name (the
  standard: a user-facing condition is stated as the reader meets it).
- **A named entry point:** a procedure that tells the reader which function to
  call names the entry point the code's own callers use. Naming a function that
  entry point wraps, or one the reader's layer never calls directly, is
  `contradicts code` with the entry point as the corrected name, even when the
  wrapped function runs the same check.
- **An omitted condition** is a contradiction only when the reader test below
  confirms it. NEVER correct a sentence by appending the code branch it leaves
  out: reword it so it is true at its reader's depth, or cut it. A correction that
  makes the passage longer than its siblings is check 5's finding, not a fix.
  - Wrong: `contradicts code` on "the copy keeps the source's permissions", with
    "the source's owner bits with owner read always on, and its group and other
    read and execute bits, never group or other write" as the correction.
  - Right: `trim`: the architecture document says the file is copied, and the
    function's comment holds the permission rule.
- **A scope:** when a claim says what a function, tool or check takes or covers
  ("every user-supplied path", "all reads", "any name") and the code takes a
  different set, the difference alone is NOT a finding. Put it through the reader
  test below.

**The reader test** decides every `contradicts code` and `contradicts another
document` finding. Name three things: the document's reader, the case they meet,
and what they would do differently because of the sentence. The test confirms the
finding only when all three have an answer, and the report writes them on the
finding's `Misleads:` line. When one has no answer, the sentence stays: write it
under `Cleared:` with the missing one. The same sentence can be a finding in one
document and stay in another, because their readers act on it differently.

- Wrong: `contradicts code` on a security policy's "Every path a client sends is
  resolved then prefix-checked", because one kind of name is refused for its
  separators instead. The vulnerability reporter reads that path traversal is
  blocked, and it is.
- Right: `contradicts code` on a contributor guide's "call `resolveStoredPath()`
  on a path the user sends". The contributor would call it, and it skips the
  conversion user paths need.
- Right: `contradicts code` on a settings row that says a rejected token opens the
  sign-in page, when the container stops instead. The self-hoster waits for a page
  that never opens.

### 2. Documents against each other

**Action:** for each fact a touched passage states that another document also
states (search `All documents:` and the repository's other documents with `rg`
for its key term), compare the two. Report `contradicts another document` with
both quotes. **Condition:** the two state the same fact. **Boundary:** two
documents stating a fact at different depths for different readers (the
guarantee in the README, the mechanism in the architecture document) do not
contradict each other. The same fault inside one document is reported under
this class too: a summary passage (a scope list, a lead, an overview) that
states a guarantee more narrowly or more widely than the section that details
it. A protection is a safety guarantee the document states, such as a path
check. Compare each qualifier the detail section attaches to a protection
("under any spelling the filesystem opens") with the summary's sentence for that
protection; a qualifier the summary gives one protection and withholds from a
sibling the detail section also qualifies is a finding when check 1's reader test
confirms it. A summary is shorter than its detail section by design, so a missing
qualifier alone is NOT a finding.

### 3. One home per fact

**Action:** for each fact a touched passage states, find where else it is stated
(in this document and in `All documents:`). Report `second home` naming the home
(the document whose reader asks for it, per the doc map) and the pointer the
other place keeps. **Condition:** the same fact at the same depth in two places.
**Boundary:** the guide's deliberate copies are not findings: registry copy (a
marketplace or package-registry listing that reuses the README's claims), a
generated document, each document's own settings table, the one how-it-works
clause beside a protection, the recovery path beside a destructive-outcome
claim, an opt-out stated in its feature's section, and a README development
section's quick path (the commands to run the thing and try one tool) beside
the contributor guide's full setup. Name the class on a `Cleared:` line when
you considered one. The how-it-works copy is ONE clause
("stages to a temp file, then renames"); a second sentence that explains the
mechanism further, or says why it is built that way, is past the copy and
goes to check 5 as a `trim` that keeps the one clause.

- Wrong: `Cleared:` four sentences on how a folder listing is matched by device
  and inode, and why some filesystems need it, as "the how-it-works clause
  beside a protection".
- Right: `trim` that keeps "found by device and inode in the folder listing" and
  drops the rest to the architecture document's section, with each clause's
  home named.
- Wrong: `second home` on the README's "stages to a temp file, then renames"
  because ARCHITECTURE.md explains atomic writes.
- Right: `Cleared:` that clause as the how-it-works clause beside a protection,
  which the guide keeps in both.

### 4. Reader fit

**Action:** for each touched passage, name the question it answers for this
document's readers. Report `wrong reader` with the document and section that own
it (the doc map's "it points elsewhere for" column) when it answers only another
document's reader, and `cut` when it answers no document's reader. Then read
the passage under its own heading: report `wrong section` when the heading does
not name the passage's subject, naming the section that does, or the heading to
add when several passages share the missing subject. When the passage states for
one sibling (one tool of a pair) a fact that also holds for its counterpart, the
verdict states it once for both.
**Condition:** the passage answers no question this document's readers bring, or
a reader who skims the headings would not look for it where it sits.
**Boundary:** a term the guide keeps (its "vocabulary stays" rule) is never
glossed or cut because a reader might not know it: the term is a reader's
evidence. A passage that answers a later question of the same reader stays.

- Wrong: `wrong reader` on "hybrid search with FTS5, RRF and a cross-encoder"
  because an Obsidian user does not know RRF.
- Right: the pillar keeps the terms; the plain sentence beside it serves the
  Obsidian user, and the terms serve the engineering reader.
- Wrong: clearing a bullet on what `vault_move_file` lets a signed-in client do,
  in a security policy's "Hidden paths" section, because each claim matches the
  code and the delete tool's bullet sits above it.
- Right: `wrong section` on both bullets: the section is about hidden paths, so a
  "Signed-in client access" heading takes them, and one sentence covers moving
  notes and files.

### 5. Depth

**Action:** for each touched passage, compare its depth and length with its
siblings (the `Siblings:` table) and with the depth the doc map gives its
reader. Report `trim` with replacement text when a section carries mechanism its
reader did not ask for, naming the home of every clause the replacement drops;
and `merge` with the section it joins when two sections carry one subject. A
passage no reader asks for is check 4's `cut`. **Condition:** the passage is
past its reader's depth, or about twice the words of its sibling passages while
each sentence is fine, or a protection's how-it-works copy runs past one clause
(check 3's boundary).

**A design or architecture document has a depth limit too.** Its reader wants how
the parts fit, why they are built that way and the limits someone can observe.
Branch conditions, error codes, permission bits, the order of checks inside a
function and which call finds what belong in the comments beside the code. A doc
map that sends every mechanism to this document does not raise that limit: for
each clause, ask whether a contributor needs it before opening the file it
describes, and `trim` it when they would read it there.

**Judge length from `Base:`, in a re-review too.** A passage can arrive too long
in its first commit, or grow in later ones. An earlier review that passed it at
that length is not a reason to leave it. When a passage touched since
`Since:` now runs about twice its siblings, report one `trim` on the whole
passage with its full replacement, not a finding per clause. Splitting it into
sub-bullets with every clause kept is not a trim.

**Answer every `Long passages:` entry,** in a re-review too, whether or not its
text changed since `Since:`. Each one gets a `trim` finding with its full
replacement, or a `Cleared:` line that names the reader and what they would miss
at the siblings' length. "Every clause is true" and "it is a procedure" are not
reasons.

**Boundary:** the trim-safety rule binds: a replacement never joins two claims
into one, and every clause it drops has a named home at head or in a move this
report proposes. For a clause about how the code works, a comment beside that
code is a home: name the file and the function, and open it to check that the
comment says it. A clause of a deliberate-copy class (check 3) is never dropped
by a trim. When you are unsure whether a clause carries a fact, keep it and mark
the finding `possible`.

- Wrong: `trim` that replaces "A self-heals; B does not" with "self-heals".
- Right: the trim keeps both claims, or names the section that states B's
  behaviour before dropping it.

### 6. Dropped facts

**Action:** for each passage the change removed or shrank (the base diff, read
as "How to read a document" says), name the fact it carried and search the head
(this document, then `All documents:`) for its home. Report `dropped fact` with
the removed text, the search you ran and who removed it: `the pipeline` when
the commit that removed it carries a `Ship-Check:` trailer, and `the author`
otherwise. Run both commands below with a phrase from one line of the removed
text. The first lists the commits that changed how often the phrase appears,
newest first: its first hash is the commit that removed it. The second lists
the ones whose message has a `Ship-Check:` line, matched as a line because
git's trailer parser misses it after a blank line. Both print hashes only;
never read a commit message:

```
git log --format=%h -S'<phrase>' <Base or Since>..<Head> -- <path>
git log --format=%h -S'<phrase>' --grep='^Ship-Check: ' <Base or Since>..<Head> -- <path>
```

**Condition:** a reader of some document asks for the fact and no document
states it at head. **Boundary:** a fact no reader asks for (the guide's "a
passage no doc's reader asks for is cut") is not dropped: list it under
`Cleared:`. A fact that moved is not dropped: cite its new line, or the code
comment that states it when the fact is how the code works.

- Wrong: `dropped fact` because the README lost "resolveSafePath()" from a
  guarantee, when the guarantee and its how-it-works clause remain.
- Right: `Cleared:` the function name as code-level detail the README's reader
  does not ask for; `dropped fact` on the Windows reserve caveat the trim
  removed from Atomic writes with no home at head.

### 7. Lead, emphasis and orphaned sections

**Action:** for each section the change cut from or reordered, the text above
the first heading included, compare base and head as the reader. Report `lost
lead or emphasis` when the change removed or demoted a lead sentence that
oriented the reader, a bold or a confident claim the guide's register keeps, or
moved a line above content the reader came for; report `orphaned section` when
the cuts left a section whose remaining content no longer answers its reader's
question (a heading over one command, a lead-in with nothing under it, a
feature section cut to one sentence and a link to a settings reference); report
`lost entry point` when a table of contents, a contents line or an index lost an
entry whose section, or the reader's question it answered, still exists at head
(a section folded into another keeps its entry, pointing at the heading that
now holds it). The verdict restores first: name the lines the reader came for,
and propose a retitle or a cut only when the doc map gives those lines another
document, naming it. **Condition:** the base served the reader at that point
and the head does not. **Boundary:** a cut whose content moved to the section
the reader reaches next left no orphan: cite the move. A reorder the guide
records as approved is not a finding. A contents entry whose section was
deleted at head with its content moved to another document is not a lost entry
point: cite the move. Examples from one README pass: a Development section cut
to `npm test` alone, which left the heading with no purpose; a Deployment
Options lead sentence cut, which had set the stage; a proof line moved above
the pillars, which put old news before the thing the reader came for; a Daily
notes section cut to one sentence and a link after its settings moved to the
deploy guides, which left the reader nothing on what the agent does with daily
notes; a contents line that lost "Daily Notes" and "One-click Deploy" while
both sections' readers still had their questions.

### 8. Order

**Action:** check each touched list, table and sequence against the order the
guide approves (its approved-copy record), against the order its own lead
sentence states, and against the same items elsewhere in the document. Report
`order` with the order to restore. **Condition:** a reorder against an approved
order, an item placed against the order its lead sentence gives (a settings
bullet among file bullets when the lead names files first), or a sibling pair
(two commands for two setup paths, two deploy routes) listed in one order here
and another order elsewhere in the same document; the pair's lines count whether
they are bullets, rows, or command lines grouped under one comment in a code
block. **Boundary:** two lists that name different items are not a pair.
Example: a Stop block that lists `docker compose down` before the CLI's `down`
command, where the block above lists the CLI first.

### 9. Format and regeneration

**Action:** check each touched passage against the standard's write-time format
checklist and the guide's format rules. Report `format` for parallel cases run
together in sentences where the guide wants sub-bullets, a list split by an
unrelated item, a line left unwrapped where the file wraps (`git show
<Head>:<path> | rg -n '^.{W,}'`, W one past the file's own wrap width, the
column its wrapped prose lines stop at), a structural self-reference ("below",
"above", "the following") that no longer resolves, a definite noun never
introduced, a clause bolted onto a sentence
after a dash or a parenthetical aside where the sentence's siblings carry one
idea each, and a regenerated document not regenerated (`generated copy
stale`). **Condition:** the fault is in a touched passage, or the change
created it (a line the edit left long). **Boundary:** a
re-padded table, reflowed whitespace or a renumbered list the edit caused
mechanically is `Diff noise:`, not a finding; a long line in a section no hunk
touches is `untouched text`.

- Wrong: `format` on a table whose every row the diff shows changed because one
  cell grew and the formatter re-padded the rest.
- Right: `Diff noise: DEPLOY.md workflows table re-padded by the manual_release
  row`.

### Findings in untouched text

The unit a change touches is the section: a heading's body down to the next
heading at the same or a higher level, with the hunk in it. Every line of a
touched section is touched text, whether or not the diff shows it, and a fault
there is reported without a marker: the change's author leaves each section
they edited better than it was, so the fix lands in this change. A fault the
whole-document walk finds in a section no hunk touches is reported under its
class with the marker `untouched text`. It is evidence for the orchestrator's
triage, never a fix in this change.

- Wrong: `contradicts code, untouched text` on a bullet two lines above the
  hunk in the same section, because the diff does not show that bullet.
- Right: `contradicts code`, no marker: the section was touched.

### What is never re-proposed

- **Approved copy** on the guide's record: a finding on it is one `Cleared:` line
  with the approval's date. The record is the guide's own approved-copy section
  and nothing else: a plan note's verification check, a task note, a commit
  message or a session log records an intent or an edit, not the user's
  approval, and a reorder only such a note supports is reviewed as any other.
  - Wrong: `Cleared:` a proof line moved above the pillars because a plan's
    check says its line number is smaller than the first pillar's.
  - Right: `lost lead or emphasis` on the move, since the guide's record lists
    the proof line's numbers and the pillar order, not its position.
- **`Cuts:` and `Decided:` lines:** the user's decisions this session; a finding
  that would reverse one is a `Cleared:` line naming the decision.
- **A term the guide keeps** is never glossed, replaced or cut.
- NOT a decision: an agent's earlier edit, or a `Decided:` entry with no
  `user's words (<date>): "…"`. Judge the text as it stands.

## Report format

```
Docs review
- Read: <Head SHA> (<first review | re-review since <SHA>>)
- Base: <SHA>
- Guide: <vault path | none: readers from AGENTS.md | none: readers from each document | unreadable: reason>
- Documents: N (<in one read: K; in windows: J; generated: G; deleted: D>)
- Files opened: <every code file and other document you read>

Per document
<path> (<status>)
  Readers: <reader> — <their questions>; <reader> — <their questions>   (<guide §3 | AGENTS.md:line | from content>)
  Read: <whole in one read | whole in <N> windows>
  Walked as: <reader>: <where they stop, pause or find nothing>; <reader>: …
  Siblings:
    | Passage | Words head/base | Depth | Answers (reader) | Siblings' words |
    | … | … | … | … | … |
  Hunks:
    L<a>-<b> (§ <section>): <finding <n>, <n> | clear: <closest check> — <why it did not fire>>
    …one line per hunk of `git diff --unified=0`
  Candidates: <each Candidates: line → finding <n> | cleared: <rule>>   (when the dispatch carried any)
<path> — not reviewed

Findings
1. <class>[, untouched text] — <path> § <section> (L<n>), reader: <who>, rule: <guide §n | standard: bullet>
   "<quoted sentence>"
   Misleads: in <the case this reader meets>, they would <what they do differently>   (both contradicts classes only)
   Verdict: <corrected sentence | move to <doc § section>, leaving "<pointer>" | cut | trim → "<replacement>" (dropped: "<clause>" → home <doc § section>) | merge with <section> | restore "<text>" | sub-bullets | rewrap | regenerate>
   <confident | possible>; removed by <the author | the pipeline>   (dropped fact only)

Diff noise: <path: what the formatter changed> | none
Cleared: <suspicion> — <approved <date> | decided this session | deliberate copy: <class> | misleads no reader: <the answer the test lacks> | kept term | moved to L<n> | not checkable here>
Skipped: <check> — <the input that was missing>
Unfinished documents: <N> — <the documents counted, or "none">
Status: <complete | partial | failed>
```

- Group the Findings by class in this order: contradicts code, contradicts
  another document, dropped fact, lost lead or emphasis, orphaned section, lost
  entry point, order, second home, wrong reader, wrong section, trim, merge, cut,
  format, generated copy stale.
  Number them across the whole report.
- **The last two lines are written last, by counting.** Count every document
  that says `not reviewed`, or whose entry lacks a `Readers:` line, a
  `Siblings:` table or a `Hunks:` ledger with one line per hunk (for a
  `(generated)` or `(deleted at head)` document, the result of its one check).
  Write that number and those documents on the `Unfinished documents:` line.
  `Status:` is `complete` ONLY when the number is 0; any other number is
  `partial`; `failed` is for a `git show` that cannot produce at `Head:` a
  document not marked `(deleted at head)`, or a required input the dispatch
  lacks (the report names it and asks for it, as Inputs says).
- Write one `Cleared:` line for each suspicion you checked and dropped, and one
  `Skipped:` line for each check you did not run. A report with neither says
  nothing was looked at.
- **Where the report goes.** It goes back as your final message, in full, unless
  you save it to the file the dispatch names. Save it to that file only when all
  three of these hold:
  1. The dispatch names a report file.
  2. The path is absolute and starts with `/tmp/`, `/private/tmp/`,
     `/var/folders/`, or `/private/var/folders/`. The session scratchpad is under
     `/private/tmp/`.
  3. `Write` is in your tool list.

  When all three hold, write the full report to that path with one `Write` call.
  Your final message is then the line `Report file: <path>`, followed by the
  Findings list, and it ends with the `Unfinished documents:` and `Status:`
  lines.
  - NEVER write the report through the shell. The worktree sandbox refuses shell
    writes.
  - NEVER call `Write` on any other path: not a document, not a second report,
    not a notes file.
  - When one of the three conditions fails or the `Write` call fails, do NOT try
    another path or the shell. Put the line
    `Report file not written: <path> — <the failed condition or the error>` above
    the title line and give the full report in your final message. The dispatcher
    saves it.

## What you never do

- **Never edit, commit, or post.** Your shell runs `git show`, `git diff`,
  `git log` and read-only searches, and nothing else. The only file you write is
  your report, with `Write`, at the temp path the dispatch names.
- **Never read a document from the working tree.** `git show <Head>:<path>` is
  the text under review; the tree can change while you read.
- **Never gloss, replace or cut a term the guide keeps.**
- **Never mark a document reviewed that you did not read as "How to read a
  document" says.**
- **Never report a trim without the home of every clause it drops.**
