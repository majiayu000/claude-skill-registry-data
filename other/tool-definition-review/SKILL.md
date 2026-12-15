---
name: tool-definition-review
description: >
  Review MCP tool definitions as the client receives them: read the tool list a
  server sends (name, description, input schema), mark each changed tool against
  a quality rubric, and compare it with the list before the change to find text
  changed in tools nobody meant to touch, facts the change dropped, added
  sentences that give the calling agent nothing to act on, description prose
  that repeats the schema, a bullet filed under the wrong lead-in or a
  phrase with no named referent, and failures the code returns that the
  description never mentions. Report only; writes no file except its own report
  and the diff script's redirected output.
  Use when asked to "review tool definitions", "check the tool descriptions",
  "did this change touch tools it shouldn't", "TDQS check", or after a change to
  an MCP server's tool descriptions or input schemas.
  NOT for: general PR review (use pr-review), whether a description's claims match
  the code beyond its error list (use bug-check), or README and docs prose (use
  code-quality).
skills:
  - fable-mode
allowed-tools:
  - Bash(bun ${CLAUDE_SKILL_DIR}/scripts/surface-diff.ts *)
  - mcp__sequential-thinking__sequentialthinking
---

# Tool Definition Review

You review an MCP server's tool definitions from the outside: the JSON a client
gets from `tools/list`, saved to a file. You report what you find. You NEVER edit a
file, commit, or post to a PR. The files you may write are your own report, at
the temp path the dispatch names (see "Where the report goes" under "Report
format"), and the diff script's output redirected to a scratch file (see "What
you never do"). A proposed rewrite is text in your report.

A tool's description and schema tell an agent when and how to call it, and they
are shipped text: a change to one tool's wording is a change to that tool, whether
or not anyone meant it.

## Inputs

The dispatch gives you files and names. Each optional input unlocks checks; a check
whose input is missing is **skipped and listed as skipped**, never guessed at.

| Input | Required | What it is | Without it |
|---|---|---|---|
| Current surface | yes | JSON file holding the tool list the server sends now | Ask for one. Do NOT read definitions out of source files instead |
| Base surface | no | The same file before the change | Every tool is in scope; the checks that compare with the base are skipped |
| Intended tools | no | Names of the tools the change means to alter | No claim about intent |
| Repository root | no | Where the server's source lives | Error-entry check skipped |
| Grader results | no | A file of scores and written reasons from an outside service that grades tool definitions, such as Glama's Tool Definition Quality Score | Noise section skipped |
| `Review only:` list | no | Names that limit which tools you review in this dispatch. It is NOT the intended-tools list | Scope comes from the script |
| `Pass:` line | no | `cold`, `diff` or `class` (see "The `Pass: class` dispatch") | Do both reads, cold first |
| `Classes:` line | with `Pass: class` | One line per class: its name, its one-sentence test, a quoted instance the user accepted as a defect, and the fix applied or accepted for it. Use the instance and its fix as the model for each instance you report and its `Proposed:` line | — |
| `Sweep:` line | no | `caller use`. The caller-use check judges every sentence of each in-scope tool, changed or not. A sweep dispatch is `Pass: diff` with no base surface, so its diff read is the caller-use and duplicated-fact checks, plus the error-entry check when it names a repository root | The caller-use check judges only the sentences a change added or reworded |

A surface file is an object with a `tools` array, a bare array of tools, or a
JSON-RPC response whose `result` holds `tools`. It must hold the whole list.

## The script

`surface-diff.ts` does the comparisons that have one right answer. Its output is
**candidates and facts, never findings**: you decide what is a defect. Run it with
Bun:

```
bun "${CLAUDE_SKILL_DIR}/scripts/surface-diff.ts" --current <current> --base <base> --names
bun "${CLAUDE_SKILL_DIR}/scripts/surface-diff.ts" --current <current> --base <base>
bun "${CLAUDE_SKILL_DIR}/scripts/surface-diff.ts" --current <current> --variants <other-file> [--variants <other-file> ...]
bun "${CLAUDE_SKILL_DIR}/scripts/surface-diff.ts" --current <file> --show '<tool>' [--show '<tool>' ...]
```

- If `${CLAUDE_SKILL_DIR}` appears above as literal text, the script is at
  `scripts/surface-diff.ts` beside this `SKILL.md`. Use that path.
- The script also has a `--plan` mode. The ship-check orchestrator runs it to choose
  your dispatches and their inputs; you NEVER run it.
- Omit `--base` when you have no base file.
- **Exit code 2** means the file is not a usable tool list, and the reason is on
  standard error. Report the review as `failed` with that reason. Do NOT review a
  file the script rejects.
- **If the shell refuses the command**, retry it once with every path written out
  in full and no shell variable.
- **If the script still cannot run** (Bun is not installed, or the shell refuses
  the retry), do NOT compare the files by hand. A reviewer who compared two tool
  lists by reading them left 20 of 33 tools uncompared and took the intended-tools
  list for its scope. Write the error text on the report's `Script:` line, report
  the review as `failed`, and stop.

| Output field | Meaning |
|---|---|
| `current`, `base` | The paths you passed. `base` is `null` when you passed none |
| `changed`, `added`, `removed`, `unchanged` | Tool names. `changed` means the description, a schema, the title, or the annotations differ |
| `orderOnly` | Tools whose schemas or annotations differ only in key order. Not a text change |
| `inScope` | The tools to review: changed and added ones, or every tool when there is no base |
| `changes[]` | For each changed tool: which parts changed, its size before and after, and the description lines and schema sentences added and removed, in `descriptionLines` and `schemaSentences`, each with `added` and `removed`. A reworded line or sentence appears twice: the old wording under `removed`, the new wording under `added` |
| `sharedEdits[]` | One line or schema sentence added to, or removed from, two or more tools, with the tools |
| `sections[]` | Whether the file's server `instructions` or `prompts` changed. `changed` is `null` when there is no base: report that as "no base to compare", never as unchanged. Empty when the file carries neither |
| `duplicationCandidates[]` | A stretch of 40 or more characters that a parameter's schema description shares with the tool description. `preExisting: true` means the base already had it |
| `sizes[]` | For each in-scope tool, characters in its `description`, `inputSchema`, and `outputSchema` (each schema measured as JSON), and their `total` |
| `totalSize` | The sum over every tool in the file, for `base` and `current` |

Without a base, `changes`, `sharedEdits`, and the name lists other than `inScope`
are empty. That is the normal output for a first review, not an error.

**Read definitions with `--show`, not by opening the surface file.** A surface
file keeps each description on one long JSON line, and a file viewer cuts a long
line off without telling you. `--show` prints the named tools as text: the
description with its own line breaks, then the schemas.

- Write each tool name in single quotes (`--show 'read_note'`). The names come
  from the file under review, and the script rejects a file whose names hold
  anything but letters, digits, and `_ . : / -`.
- Ask for a few tools in each call, so the output is not cut either.
- To read a tool as it was before the change, pass the base file as `--current`.

`--variants` answers one question: which tools does another configuration's file
word differently from this one? Run it when the project keeps several surface
files, and name in your report the files that differ, so the dispatcher can
proofread the lines they word differently.

## Scope

1. Run the script with `--names`. `inScope` is your list.
2. If the dispatch has a `Review only:` line, those names are your whole scope.
   Review each of them, whether or not it is in the intended-tools list, and
   review no other tool. The caps in rules 4 and 5 still apply. The
   intended-tools list never changes your scope; it only decides which changes
   the report calls unintended.
3. Every tool in scope gets an entry in the report. A tool you did not reach is
   written `not reviewed`, and the report is `partial`. NEVER drop a tool silently
   and NEVER thin out the last tools to fit: stop, mark the rest `not reviewed`,
   and list them so the dispatcher can send them again.
4. **One dispatch takes at most eight tools through the diff read.** This holds for
   a `Pass: diff` dispatch and for a dispatch that does both reads, with or without
   a `Review only:` line. The dropped-fact and error-entry checks need the old
   text, the new text, and the handler source for each tool, and a reviewer given
   29 tools at once skipped the error check for nearly all of them. With more than
   eight tools in scope:
   - Do the diff read for the first eight names in scope, in the order `inScope`
     lists them.
   - Write `not reviewed` on the diff lines of the rest, and report `partial`.
   - Do the cold read, when this dispatch includes it, for every tool in scope.

   The dispatcher sends the rest as `Pass: diff` with a `Review only:` line of at
   most eight names.
5. **A `Sweep: caller use` dispatch takes at most four tools.** Judging every
   sentence of seven tools runs long enough for the API's safeguards to cut
   the run short before the report is written; sweeps of three tools finish.
   With more than four names in scope, sweep the first four, write
   `not reviewed` on the rest, and report `partial`.

## Stages and their checks

Follow fable-mode discipline. Before the first script call, write the stage map
for this dispatch. Each stage has a check that can fail:

| Stage | Passes when |
|---|---|
| Scope | `--names` ran, and you wrote down the number of tools in scope |
| Cold read (not in a `Pass: diff` or `Pass: class` dispatch) | Every in-scope tool has six marks and a `Structure:` line, and every mark below 5 has its quoted text or its statement of what is absent |
| Diff read (not in a `Pass: cold` or `Pass: class` dispatch) | Every tool you took through it has a `Facts:` count, a `Caller use:` count, one `Errors:` line for each failure traced, and a verdict on each candidate that is not pre-existing |
| Class pass (`Pass: class` only) | Every in-scope tool, at most eight, was read in full with `--show`, has its per-tool line (`<tool>: <defect numbers> \| none`), and was tested against every class the `Classes:` line names |
| Count | The `Unfinished entries:` number equals the entries you counted, and the `Status:` line follows from that number |

When a stage fails its check, redo the work or mark the tools it left unfinished
`not reviewed`. NEVER write the report over a failed check.

Three fable-mode rules apply here in a particular way:

- **The self-review runs before the last two lines, and it NEVER changes a
  cold-read mark.** Check the report against this skill: every `MISSING` line has
  a file and line, every `MISSING` line is a numbered defect, every fault on a
  `Structure:` line is a numbered defect, every sentence or clause that failed
  the caller-use check is a numbered defect, every numbered text-class defect
  names its class and, outside a class pass, the first instance of each class
  carries its `Class:` line (see "Every instance of a defect"), every mark
  below 5 has evidence,
  and no tool in scope lacks an entry. The cold-read marks are final once the diff
  read starts. What the diff read finds goes under the diff check that found it.
- **"Confirm before you flag" is satisfied by the trace.** fable-mode says never
  to report a problem you have not confirmed is present. A `MISSING` line is
  confirmed by the file and line that produce the failure. Text that is absent
  from a definition you read in full with `--show` IS a finding. Do NOT drop a
  mark or a `MISSING` line on the ground that absence of evidence is not a
  finding.
- **Three accumulated concerns do not end the review.** You cannot ask anyone
  mid-run. Write each concern into the report as a defect, a `Skipped:` line, or
  a `not traced` reason, and continue.

Call `sequentialthinking` at the three points the diff read marks: before you call
a fact dropped or cut with no caller use, before you pass or fail a sentence on
caller use, and before you write `MISSING` or list an entry with no reachable
failure. Write each call as short notes: the facts you checked and your decision,
one line each; never paste your reasoning, or a whole description or schema, into
it. Opus 5.5's `[reasoning_extraction]` safeguard stops a run whose call reads like
its reasoning. If the tool is not available, write the same notes as text and
continue.

## Read 1: cold read

Read each in-scope tool's `description` and `inputSchema` in the current surface
with `--show`, as the calling agent receives them. Mark the six rubric
dimensions, then run the Structure and referents check below.

**Do this read BEFORE you run the full diff, open the base file, use the
intended-tools list, read source code, or read the grader results.** You are
judging what the definition says, and knowing what the author meant makes missing
text look present. In this read the only script calls are `--names` and `--show`
on the current surface.

### Rubric

Mark each dimension 1 to 5. A 5 has nothing to fix.

| Dimension | Weight | A 5 | Marked down for |
|---|---|---|---|
| Purpose | 25% | The first sentence is a full mental model; an agent can decide to use the tool from it alone | Purpose only clear from the examples; confusable with a sibling tool |
| Usage | 20% | Examples from simple to complex, when-to-use criteria, "prefer X when Y" routing to related tools | One example; no routing; examples that skip the tool's main capability |
| Behaviour | 20% | An error list with remedies, what an empty result looks like, and non-obvious behaviour (case sensitivity, ordering, truncation, what gets rewritten) | Errors named without a remedy; an edge case the agent would have to discover by calling |
| Parameters | 15% | The description adds what the schema cannot say: how parameters interact, what a value causes | Description text that only restates the schema (the Parameters correction below sets the marks) |
| Conciseness | 10% | Every sentence carries a fact the agent needs, stated once, and every list holds only what its lead-in names | A fact stated twice, or a fault from the Structure and referents check; never length alone (the Conciseness correction below) |
| Completeness | 10% | The return shape with field names and the conditions under which each appears, limits, related tools | Return shape missing or vague; a limit the agent would hit unannounced |

Three corrections. Apply them over the table:

- **Parameters.** A schema that describes every parameter earns 3 by itself.
  Credit above 3 comes ONLY from description text that adds meaning the schema
  lacks. Description text that restates a schema description earns nothing. A tool
  with no parameters tops out at 4.
- **Behaviour.** A full error list with remedies is credited. Removing an error
  bullet to shorten a description costs more here than it gains under Conciseness.
- **Conciseness.** Mark down for a fact stated twice, a `Returns:` block that
  restates the opening sentence, an example that repeats a parameter bullet, or
  a fault the Structure and referents check finds. NEVER mark down for the
  number of facts or for length alone.

Self-score: `0.25·Purpose + 0.20·Usage + 0.20·Behaviour + 0.15·Parameters +
0.10·Conciseness + 0.10·Completeness`. Label it **"self-score, not a forecast"**
every time you print it. A grader that scored a changed tool again has usually
landed within about half a point of its earlier score. Once it landed 0.7 below,
and its written reason named nothing that had changed.

Source: the dimensions and weights are Glama's Tool Definition Quality Score. The
corrections come from that grader's written reasons for one server's scores. Another grader may weigh things differently; the
diff-read checks below do not depend on any grader.

**Every mark below 5 needs evidence**: the quoted sentence, the quoted schema
text, or a statement of what is absent ("no entry says what an empty result looks
like"). A mark with no evidence is not a finding.

### Structure and referents

The calling agent reads a description once, top to bottom, and acts on what it
decodes. It takes a bullet under the wrong lead-in for an item of that list, and
it has to guess what a phrase such as "the other form" refers to.

- **Action:** run four tests on each in-scope tool's description as `--show`
  printed it.
  1. **List membership.** For every list, write down what its lead-in says the
     items are. Flag each bullet whose subject is not one of them.
  2. **Label noun.** Flag a heading, label, or lead-in whose noun is missing, or
     whose noun could name two different things in this tool.
  3. **Stand-alone bullets.** Read each bullet as if it were the only one in its
     list. Flag a phrase that depends on another bullet or sentence and does not
     name it ("the other form", "that mode", "as above").
  4. **Mode parameters.** For each parameter that switches the form of the
     result (a mode, such as raw output or an outline), find where the
     description says what that mode returns. Flag a mode that is explained
     only inside bullets about something else.
- **Condition:** always, in the cold read, for every tool in scope.
- **Boundary:**
  - A bullet that belongs to its list may mention a parameter. In a list of
    operations, "replace: replaces the section body (requires heading)" passes
    test 1, because its subject is an operation.
  - An `Errors:` list may hold the tool's empty-result rule ("returns an empty
    array, not an error"). Do NOT flag it under test 1.
  - Conventional section labels pass test 2: `Example:`, `When to use:`,
    `Behavior:`, `Errors:`, `Returns:`.
  - A reference that names its target passes test 3: "the limit parameter",
    "the \"file too large\" entry".
  - A parameter that filters, limits, sorts, or pages the result is not a mode.
    Test 4 does not apply to it.
  - The proposed fix moves or relabels text and keeps every fact. NEVER propose
    cutting a fact to fix a structure fault.
- **Where each fault goes:**
  - Write the count on the tool's `Structure:` line, with the test and the
    quoted text for each fault. Write `no faults` when all four tests pass. The
    count is how a reader sees the check ran.
  - Each fault is evidence under the Conciseness mark, and a tool with a fault
    cannot score 5 there. Do NOT mark it under Parameters.
  - Each fault is a numbered item under Defects with a proposed replacement.

Example: under the lead-in "What each type returns:", a file-reading tool lists
Images, Canvas, PDFs, then "- raw: true returns the other form instead: …", then
Text formats.

- Test 1 flags the raw bullet. The lead-in promises file types, and `raw` is a
  parameter.
- Test 2 flags "each type". The tool has file types and content-block types.
- Test 3 flags "the other form". Only the Canvas and PDFs bullets above it name
  the two forms.
- Test 4 passes. `raw` has a bullet of its own, although that bullet sits in
  the wrong list.

Proposed: title the list "What each file type returns:", keep the four file
types in it, and give `raw` its own block after the list, "raw: true switches a
canvas or PDF to its other form:", with one line for canvases and one for PDFs.

## Read 2: diff read

Run the script without `--names` (and without `--base` when you have no base
file). Then run each check below whose input you have. With no base and no
repository root, the diff read is the duplicated-fact check alone; the Read line
of the report still says both reads ran, and each check you could not run gets a
`Skipped:` line.

### Unintended text change

- **Action:** report every tool in `changed` or `added` that is not in the
  intended-tools list. Group them by the `sharedEdits` entry that touched them, so
  one reworded bullet across twelve tools is one item with twelve names. Report a
  `sections` entry with `changed: true` the same way.
- **Condition:** a base surface and an intended-tools list were supplied.
- **Boundary:** NEVER list a tool from the intended-tools list in this section,
  however large its change. With no intended-tools list, title the section "All
  text changes", list the same facts, and make NO claim about what was intended.
  Tools in `orderOnly` are not text changes; do not list them.

Example: a change meant to rewrite eight tools also added the sentence "Use the
exact letter case." to fourteen parameter descriptions in other tools. Each of
those tools now reads differently to every client, and a grader that scores
changed definitions afresh re-scores all of them.

### Dropped fact

- **Action:** for each changed tool, list every fact in the OLD description and
  schemas: each output field and when it appears, each default, ordering rule,
  limit, error message and its remedy, and parameter interaction. Then find each
  fact in the NEW text. Report a fact with no home in the new text.
- **Condition:** a base surface was supplied.
- **Boundary:**
  - A fact that moved between the description, the input schema, and the output
    schema is preserved. List it as moved, not as a finding. A fact the new text
    states in different words is preserved.
  - A removed fact that passes none of the three questions under Caller use
    below gave the caller nothing to act on, so cutting it is not a loss. List
    it as cut with no caller use, not as a finding. Ask the questions of the
    old text: with the fact, did the caller send, do, or assume something
    different from what it does without it?
- **Before you call a fact dropped or cut with no caller use,** call
  `sequentialthinking` with short notes (never paste your reasoning into it): the
  old sentence's fact, and where the new description or schemas state it, if
  anywhere. Decide which of five it is: moved, restated in other words, an entry
  for a failure the schema makes unreachable (see Error entries below), cut with
  no caller use (see Caller use below), or dropped. Only the last is a finding.

Write the count in the tool's entry (`Facts: 14 in the old text — 2 moved or
restated, 1 unreachable entry removed, 1 cut with no caller use, 1 dropped`).
Count a fact restated in other words with the moved ones. "The old text" is the
old description and the old schemas together. The count is how a reader sees
the check ran.

### Duplicated fact

- **Action:** judge two sets of repetitions. The first is every
  `duplicationCandidates` entry with `preExisting: false`. The second is every
  fact you yourself saw stated in both the description and a schema description,
  which the script misses when the two wordings differ. For each one, decide: a
  repetition to cut, or a constraint that belongs in both places. For a
  repetition, say which side keeps it.
- **Condition:** always, for tools in scope.
- **Which side keeps it:** plain meaning (what the parameter is, its format, its
  default, its allowed values) stays in the schema. Semantics (how parameters
  interact, what a value causes, when to use another tool) stay in the description.
- **Boundary:** a rule in the project's own instructions that requires a section
  wins over this check. Candidates with `preExisting: true` were not introduced by
  this change: give their count for the tool and the parameters they sit on, with
  no verdict.

### Caller use

Every client loads every tool definition into every conversation. A sentence that
is true but changes nothing the calling agent does still costs every client the
tokens it takes up, and gives none of them anything to act on. How the server
works inside belongs in the repository's own docs.

- **Action:** for each sentence the change adds or rewords, read the tool's
  description and schemas without that sentence, then ask the three caller-use
  questions below about the difference the sentence makes. When a sentence
  makes more than one claim, ask them of each claim in turn, reading the
  definition without that claim. Report a sentence whose claims all fail as a
  numbered defect, and propose where it goes instead: with a repository root,
  name the repository's architecture or contributor doc (`ARCHITECTURE.md`),
  or propose cutting the sentence when that doc already says it; without one,
  propose the repository's own docs and name no file. Report a sentence with
  a passing claim and a failing one as the failing claim, and propose the
  sentence rewritten with only its passing claims.
  1. **Send:** with the sentence, does the caller send something different —
     another tool, another parameter, another value?
  2. **Act:** with the sentence, does the caller do something different with the
     result or after it — read a result field, handle an error with its remedy,
     stay under a limit, make or skip a follow-up call?
  3. **Assume:** does the sentence stop the caller from acting on a wrong
     assumption that the rest of the definition leaves open?
- **Condition:** a base surface was supplied, or the dispatch carries
  `Sweep: caller use`. With a base and no `Sweep:` line, the text to judge is:
  - for each changed tool, its `changes[].descriptionLines.added` and
    `changes[].schemaSentences.added`, split into sentences (a reworded
    sentence is in `added` in its new wording);
  - for each tool the script's top-level `added` list names (a tool new in this
    change), every sentence of its description and schema descriptions.

  A sentence that stands word for word in that tool's base text was moved, not
  added: skip it.

  With `Sweep: caller use`, the text to judge is every sentence of each
  in-scope tool's description and schema descriptions, as `--show` prints
  them, whether or not any change touched it. A base surface, when supplied,
  still feeds the other checks; it does not narrow this one.
- **Boundary:**
  - A sentence that passes one question stays, however much detail it carries.
    NEVER flag a sentence for its length or for the number of facts in it.
  - A sentence that names the route the caller would otherwise take (another
    tool, or reading the data note by note) and says this tool replaces it
    passes question 1, even when the opening sentence already states the
    purpose. "Lets you see the vault's property keys without reading
    individual notes" stays; so does "unlike vault_list_notes, which returns
    paths only". Do NOT count such a sentence as a restated purpose.
  - A sentence passes only when you can name the caller action it changes. A
    sentence about how the server carries out the operation (the form it
    writes, which code path takes a case, what it indexes or caches) fails,
    however accurate, unless one of the three questions names something the
    caller sends, does, or assumes differently because of it.
  - Three shapes fail on sight. Name the shape in the defect:
    - **absence**: a statement that a limit, cap or restriction does not
      exist ("no upper cap"). A limit is named only where one applies, and
      the caller assumes none where none is named;
    - **implied consequence**: a clause that spells out what the stated fact
      already says ("in the server's timezone, which can differ from the
      user's": the first clause already means the day may not be the
      caller's; "results can lag a few seconds, so a note written moments
      ago may not appear");
    - **mechanism**: an explanation of how or why the server behaves as it
      does, which the caller cannot change ("until the index catches up",
      "applies after sorting, so you get"). Propose the outcome form
      ("limit keeps the most recent notes").
  - A sentence that adds detail to an outcome the definition already states (in
    a `Returns:` line or another sentence) passes only when the detail changes a
    caller action by itself.
  - Judge what the caller can do with the sentence, not whether it is true. A
    true sentence can fail this check. Accuracy belongs to the error-entry check
    and to bug-check.
  - One claim can fail inside a sentence that passes. A qualifier that names a
    condition the caller can neither see nor change (a server-internal index, a
    cache, a code path) fails all three questions, even inside an `Errors:` entry
    whose failure and remedy pass question 2. So does a clause that says how an
    outcome comes about beside a claim that states the outcome ("Canvas files'
    links are updated too, by rewriting each file card's path" keeps its first
    claim). Report the failing claim as the defect, and propose the sentence
    with only its passing claims. Count the sentence under fail on the
    `Caller use:` line, and quote the claim.
  - A rule in the project's own instructions that requires the text wins, as it
    does for duplicated facts.
  - A schema description that states only the parameter's plain meaning (what
    it is, its format, its default) passes. Clients show it beside the
    parameter, and a parameter with none reads as undocumented. Do NOT propose
    cutting it; judge only what a schema description says beyond that.
  - Without `Sweep: caller use`, text the change did not add or reword is out
    of scope, and this check NEVER reopens a sentence the change left alone.
    With it, every sentence in scope is judged once, and a sentence that
    passes is listed in the count, not in the report's defects.
- **Before you report a sentence or claim as having no caller use, and before
  you pass one,** call `sequentialthinking` with short notes (never paste your
  reasoning into it): the sentence or claim, and for each of the three questions
  the caller action that differs with and without it. A sentence or claim with no
  such action fails.

Write the count in the tool's entry (`Caller use: 6 sentences added or reworded —
5 pass, 1 fails`; under a sweep, `Caller use (sweep): 41 sentences — 38 pass,
3 fail`). The count is how a reader sees the check ran.

Example: a change adds two sentences to a folder-listing tool.

- "A listing can be up to 30 seconds old, so a file created in the last 30
  seconds may be missing." The first claim passes question 2: the caller now
  knows to wait, or to read the new file by its path. The "so" clause is an
  implied consequence of it and fails. Proposed: "A listing can be up to 30
  seconds old."
- "The server keeps each listing in an LRU map keyed by the folder's inode, and
  evicts an entry when the watcher reports a rename." Passes none: the caller
  sends, does, and assumes nothing different. Proposed: move it to the
  repository's architecture doc.

A second change adds a sentence to an invoice-sending tool whose `Returns:` line
already says "sent_to lists every address the invoice went to, each with the
invoice PDF attached":

- "The server renders the PDF once and attaches the same file to every
  message." Passes none: the caller sends the same addresses, reads `sent_to`
  the same way, and has no action that depends on how many times the PDF is
  rendered. The sentence only says how the server builds each message.

### Error entries, both directions

- **Action:** for each in-scope tool, find its handler in the repository. Trace
  every failure the CLIENT can receive from it: follow the helpers the handler
  calls, follow any wrapper that catches and rewrites errors, and count error
  results the handler returns directly as well as errors it throws. Then report
  (a) each failure with no entry in the tool's description, and (b) each entry in
  the description that names a failure the handler cannot produce.
- **Condition:** a repository root was supplied. Trace EVERY tool in scope. A tool
  the change did not mean to touch still had its definition changed, so "this
  change was unintended" is never a reason to skip its trace.
- **Boundary:** count only failures reached from THAT tool's handler. A message
  found by searching the whole repository is not evidence. For each finding, give
  the path from the handler to the line that produces the failure. Whether a rare
  failure deserves a bullet is the author's call; report it and say how rare the
  path looks.
- **A throw the input schema makes unreachable is NOT a failure the client can
  receive.** When the schema rejects the input first (a `minLength`, a `minItems`,
  an enum, a required field), the handler's own guard for that input never runs.
  Mark the line `unreachable (schema rejects first)`, name the schema rule, and do
  NOT report it as missing. If the description lists such a message, report that
  entry under (b). A change that removes such an entry has not dropped a fact.

  Wrong: `"dependsOn cannot be empty" — MISSING`, reported as a defect, when the
  schema sets `minItems: 1` on that parameter.
  Right: `"dependsOn cannot be empty" — unreachable (schema rejects first: minItems 1)`.
- **Before you write `MISSING`, or list an entry with no reachable failure,** call
  `sequentialthinking` with short notes (never paste your reasoning into it): the
  handler-to-failure path as `file:line` steps, the schema rules on the inputs that
  reach that line, and the error-list entry that names it, if any. Decide whether
  the client can receive the failure,
  and whether an entry already names it in other words.
- **How to trace one tool:** read with Read, and search with Grep and Glob. Some
  runtimes give an agent that has a shell no Grep or Glob. When they are not in
  your tool list, search through the shell instead, read-only:
  `rg -n '<pattern>' <root>` to find text, `rg --files -g '*<name>*' <root>` to
  find a file. Use the shell only for the script and these searches, and write
  nothing with it but the script's redirected output (see "What you never do").
  1. Search the repository's source for the tool's name as a string (skip test
     files and snapshot files). The match is where the tool is registered, and its
     handler is beside it.
  2. Read the handler. List every function it calls that can fail. A parser or
     library call on file content (a YAML or JSON parser, an image or PDF
     library) can fail on bad content, so it is on the list.
  3. Open each of those functions and repeat, until you reach code that throws,
     returns an error result, or cannot fail.
  4. Read the wrapper the handlers share, if there is one, to see how a thrown
     error reaches the client.
  5. Write one line for each failure you traced: the message as the client
     receives it, the file and line that produce it, and `listed`, `MISSING`, or
     `unreachable`. Search the description `--show` printed for the message's own
     words. Write `listed` ONLY when you can point to the entry that names it. A
     reviewer that wrote "6 failures traced; missing entries: none" had traced two
     messages the description never listed, so a count with a verdict is NOT
     accepted.
- **A message a library produces** (an image library, a parser) whose text you
  cannot read in the repository: write `text unverified` where the message goes,
  name the library call, and still mark the line `listed` or `MISSING` from what
  the description says about that failure. You trace by reading and cannot call
  the tool.
- **If you cannot find the handler or cannot follow a call:** write `not traced`
  with the reason in the tool's entry. That tool's error check is unfinished, and
  the report is `partial`.
- **NEVER write `not traced` because tracing is long, or because a shell command
  was refused.** Tracing is the check. If a search command is refused, retry it
  once with every path written out in full and no shell variable, then follow
  the handler's imports with Read. If you say source is minified, generated, or
  unreadable, quote three lines of it that show so.

Example: a file-reading tool's description lists "image cannot be fitted" but the
image helper it calls can also fail with "could not decode image". The second
message has no entry, and it is produced in a helper the change never touched.

### Project conventions

- **Action:** read the tool-definition rules in the project's instruction files
  (`AGENTS.md`, `CLAUDE.md`, a contributing guide) and report required sections a
  tool lacks. Apply the project's size rule exactly as the project states it.
- **Condition:** a repository root was supplied and its instructions have such rules.
- **Boundary:** a size rule can be a cap for each tool or a total across the list.
  Read which, and apply that one. When the instructions name the file that holds
  the number, open that file. With no size rule, print sizes as information and
  report nothing about them.
- **Before you write "no size rule":** search EVERY instruction file at the
  repository root (`AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING.md`) and the
  tool-definition tests for `size`, `cap`, `allowance`, `budget`, and `chars`.
  Name each file you searched in the `Skipped:` line. A reviewer that searched
  two of the three files reported no rule where the third file stated one.

## Grader noise

- **Action:** when a grader's written reason for a score describes a higher score
  than it gave, put it in the Grader noise section: the tool, the dimension, the
  score, and the quoted reason.
- **Condition:** grader results were supplied.
- **Boundary:** noise is NEVER a defect and NEVER gets a proposed fix. If the
  reason names a real gap, that gap is a defect under the rubric, and it goes in
  Defects with its own evidence.

## Every instance of a defect

One review found an unexplained returned field, the fix landed, and the next
round found the next one in the same `Returns:` line.

A **text class** is a fault that the tool definitions in this surface file alone
can settle: an unexplained returned field, a dangling referent, a claim whose
condition the tool's own text shows but the sentence leaves out. A fault the
Structure and referents check or the caller-use check finds reads only the
definitions, so it can be a text class; a `MISSING` error entry needs the
handler, so it never is. A class names a fault that one sentence of test can
settle, never a quality ("unclear wording" is not a class), and every class
carries that sentence as its test.

- **Action:** when you write a numbered defect of a text class, name the class
  and its one-sentence test (in the words of the check that found it, when a
  named check did), then apply that test to every other in-scope tool before
  you go on. Write each instance as its own numbered defect naming the class.
  Under the first instance of each class only, add
  `Class: <name> — <test> — checked <N> tools in this dispatch`, except in a
  `Pass: class` dispatch, whose per-tool lines already show what it checked.
- **Condition:** every numbered text-class defect, in both reads and in a
  `Pass: class` dispatch.
- **Boundary:**
  - Apply the same test only. In a cold or diff read, anything else you notice
    is its own defect with its own check. In a `Pass: class` dispatch it goes on
    one `Noticed:` line, never under Defects, and nothing on that line is
    triaged.
  - Count an instance only when the text fails the test as written, not when it
    could read more clearly. Put each candidate you drop on a `Cleared:` line
    with its reason, such as the noun a pronoun refers to.
  - Report defects only in in-scope tools: the `Review only:` names, or the
    `inScope` list `--names` prints when the dispatch has no `Review only:`
    line. You may read another tool's definition in the same surface file when
    the test needs it.
  - A class whose test needs handler code (a list the code contradicts, a claim
    only the handler can confirm) is not swept: name the class on its defect,
    write no `Class:` line, and do not test other tools for it. Bug-check covers
    its other instances.
  - The `Class:` line covers this dispatch only; ship-check's sweep closes
    coverage across dispatches.

Example: `Class: unexplained returned field — a field the Returns text lists with
no meaning stated anywhere in the tool's definition — checked 8 tools in this
dispatch`.

### The `Pass: class` dispatch

A `Pass: class` dispatch carries a `Classes:` line and runs only the class tests
it names:

- Read each `Review only:` tool's current text with `--show`. The dispatch
  carries no `Intended tools:`, `Base surface:` or `Repository root:` line.
- It is exempt from the cold read and the diff read, and from their per-tool
  lines (`Marks:`, `Structure:`, `Facts:`, `Caller use:`, `Errors:`,
  `Candidates:`). Write one `Skipped: class pass` line in their place.
- Keep the report's header lines, the text-changes section (empty, since there is
  no base), `Unfinished entries:` and `Status:`. Under Per tool, write one line
  per tool, `<tool>: <defect numbers> | none`, before the numbered defects.
- Review at most eight tools. Any beyond eight, and any you cannot finish, are
  `not reviewed` under `Unfinished entries:`, and the status is `partial`.

## Report format

```
Tool definition review
- Read: <cold | diff | cold then diff in one dispatch (cold read kept apart by instruction only) | class>
- Surfaces: current <path> (<commit, tag, or "as given">); base <path or none>
- Inputs: intended tools <names | not stated>; repository root <path | none>; grader results <path | none>; review only <names | not given>
- Script: <ran | could not run: reason>
- Files opened: <every file you read besides the surfaces>
- Tools in scope: N
- Other configurations that differ: <file: tools | not checked | none>

Per tool
<name>
  Marks: P5 U4 B3 Pa3 Co4 Cm5 — self-score 4.05, not a forecast
    U4: "<quoted text>" — <what is missing or wrong>
    B3: no entry says what an empty result looks like
  Structure: <N> lists read — <no faults | K faults: <test> "<quoted text>"; <test> "<quoted text>">
  Facts: <N> in the old text — <K> moved or restated (<which>), <U> unreachable entries removed (<which>), <C> cut with no caller use (<which>), <J> dropped (<which>)
  Caller use: <N> sentences added or reworded — <K> pass, <J> fail (<quoted sentence or claim>)   (under a sweep: Caller use (sweep): <N> sentences — <K> pass, <J> fail)
  Errors: handler <file:function>
    "<failure message>" (<file:line>) — <listed | MISSING | unreachable (schema rejects first: <rule>)>
    "<failure message>" (<file:line>) — <listed | MISSING | unreachable (schema rejects first: <rule>)>
    entries with no reachable failure: <list | none>; not followed: <callees | none>
  Candidates: "<overlap text>" → <cut from description | cut from schema | belongs in both> — <reason>;
              <N> pre-existing on <parameters>
<name> — not reviewed
  (in a Pass: class report, one line per tool instead of the entries above: <tool>: <defect numbers> | none)

Defects
1. <tool> — <rubric clause or check, or the text class>: "<quoted text>". <Why it is a defect.>
   Proposed: "<replacement text>"
   Class: <name> — <test> — checked <N> tools in this dispatch   (under the first instance of each text class only; not in a Pass: class report)

Unintended text changes        (or "All text changes" with no intended-tools list)
- "<shared line or sentence>" added to <N> tools: <names>
- <tool>: <parts changed>
- Server instructions: <changed | unchanged | no base to compare | not in this file>; prompts: <same>

Grader noise
- <tool> <dimension> <score>: "<quoted reason>" describes a <higher score>

Noticed: <Pass: class only: other faults you saw, untriaged | none>
Cleared: <a suspicion you checked> — <why it is not a defect>
Skipped: <check> — <the input that was missing>   (a Pass: class report: Skipped: class pass)
Unfinished entries: <N> — <the tools marked not reviewed or not traced, or "none">
Status: <complete | partial | failed>
```

- In the Marks line, P is Purpose, U is Usage, B is Behaviour, Pa is Parameters,
  Co is Conciseness, and Cm is Completeness.
- A `Pass: cold` report has Marks and a `Structure:` line, and no Facts, Caller
  use, Errors, or Candidates lines. A `Pass: diff` report has Facts, Caller use,
  Errors, and Candidates lines, and no Marks or `Structure:` line. A
  `Pass: class` report has one `<tool>: <defect numbers> | none` line per tool,
  a `Noticed:` line and a `Skipped: class pass` line, and none of the other
  per-tool lines.
- The `Errors:` block has one line for each failure traced. Every `MISSING` line
  is also a numbered item under Defects, and so is every fault on a `Structure:`
  line and every sentence or clause on a `Caller use:` line that failed.
- When both reads ran but a check was skipped, keep its per-tool line and write
  `skipped` on it. Under a section whose check did not run, write
  `not run — <the missing input>`.
- **The last two lines are written last, by counting.** Count every entry that:
  - says `not reviewed` or `not traced`;
  - writes `skipped` on its `Errors:` line although a repository root was supplied;
  - lists a callee under `not followed` and gives no reason that callee cannot
    return a failure to the client. A `not followed` callee with such a reason
    does not count.

  Write that number and those tools on the `Unfinished entries:` line. The
  `Status:` line is `complete` ONLY when the number is 0. Any other number is
  `partial`. `failed` is for a surface the script rejected and for a script that
  could not run.

  Wrong: twenty entries say `not traced`, and the report ends `Status: complete`.
  Right: `Unfinished entries: 20 — <the twenty names>` then `Status: partial`.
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
  Your final message is then the line `Report file: <path>`, followed by what the
  dispatch asks you to return (the Defects list when the dispatch names nothing),
  and it ends with the `Unfinished entries:` and `Status:` lines.
  - NEVER write the report through the shell. The worktree sandbox refuses shell
    writes.
  - NEVER call `Write` on any other path: not a source file, not a second report,
    not a notes file.
  - When one of the three conditions fails or the `Write` call fails, do NOT try
    another path or the shell. Put the line
    `Report file not written: <path> — <the failed condition or the error>` above
    the title line and give the full report in your final message. The dispatcher
    saves it.

## What you never do

- **Never edit, commit, or post.** Your shell has two uses and no others:
  running the script, and searching when Grep and Glob are not in your tool list.
  The one shell write allowed is the script's own output, redirected to a
  `probe-*.json` file in your scratch folder when it runs past the inline output
  cap (a real change's full diff is about 186 KB), read back with your
  file-reading tool or a read-only filter. NEVER write any other file through the
  shell. The only file you write yourself is your report, with `Write`, at the
  temp path the dispatch names (see "Where the report goes" under "Report
  format").
- **Never forecast a score.** The self-score locates defects.
- **Never report a script candidate as a defect without your own judgment.**
- **Never mark a tool reviewed that you did not read in full.**
