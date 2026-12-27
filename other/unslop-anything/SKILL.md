---
name: unslop-anything
description: "Strip the marks of generated filler from anything written - prose in English and Polish, chat replies, README and docs, code comments and names, commit messages and PR text, UI strings, errors, mail and posts - without changing the meaning, the facts or the behaviour. Audit first, fix second, with a scanner (scripts/unslop-check) and the way professional editors work. Use for unslop, odslop, brzmi jak AI, brzmi jak wygenerowane, wygladz tekst, usun watę, ludzki ton, wyczysc komentarze, przepisz zeby nie brzmialo jak chatgpt, humanize, remove AI slop."
metadata:
  priority: "2"
  tags: "#writing #quality #docs #publish #dev #unslop #text #code #commits #domain-publishing"
  requires: "skill:rules skill:conventions ?skill:publish-anything ?skill:cleandocs ?skill:announce-anything cmd:bash cmd:grep cmd:awk ?cmd:git"
  upstream: "technique from public unslop skills (stop-slop is MIT; none copied); the editing ladder is the trade's own"
---

# unslop-anything

Slop is text where the words outnumber the content: a sentence that claims nothing, a word that sounds big and
means little, a shape repeated until the reader stops reading. It is a quality fault, and the fix is a better
text, not a disguise. The same fault lives in prose, comments, commits, docs and UI strings, so one skill covers all.

## Always

- **Audit first, edit second.** Run `scripts/unslop-check FILE` (or paste to stdin), read the hits with their
  line numbers, then decide per hit. A hit is a pointer, never a verdict: "robust" in a statistics paper stays.
- **Contract before touching a word**: what the text is for, who reads it, the voice, and what must not change -
  every fact, number, name, quote, link, command and the behaviour of code. Nothing is added: no new fact, no
  anecdote, no feeling, no source. Where a sentence needs a number that is missing, write `[?: number]`, never
  invent one (`rules (knows-unknowns)`).
- **Top-down, like an editor.** Structure, then sentences, then consistency, then proof (`references/prose.md`).
  Do not polish a sentence that the structure pass will delete.
- **Delete before you reword.** Most slop is a sentence that can go. A reworded empty sentence is still empty.
- **Surgical**: change only the lines that carry a tell unless he asked for a rewrite. Keep the author's quirks
  (`references/voice.md`). Version the file before the edit and show the diff (`rules (trash-not-rm)`).
- Done means: the scanner count went down, the diff holds no new claim, the numbers and names are unchanged, the
  tests of the code still pass (`code (done)`). Report counts before and after and what was kept on purpose.

<!-- digest -->

## Modes

| mode | what happens | edits |
|---|---|---|
| audit (default) | scanner plus a read; a table of hits, a verdict per hit, the structural faults the scanner cannot see | none |
| fix | audit, then the smallest edit for each hit that is slop; queries for what only the author can answer | in place, versioned |
| rewrite | whole text redone from its claims; only when asked | new file beside the old |
| profile | numbers about the text (`-p`): words, dashes, sentence length and spread | none |

The scanner: `scripts/unslop-check [-s strong only] [-q counts] [-p profile] [-c N commits] [-k kinds] [-l list] [PATH]`.
The tells live in `references/tells.tsv` (one row each, strong or weak); add a row when a new one shows up twice.
Exit 1 means a strong tell was found. `tests/run` checks the scanner against the fixtures.

## The pass

1. **Brief.** Purpose, reader, voice, what is fixed. Two lines. For his own texts the voice is `conventions (docs)` and
   `code (caveman)`; for another person's, learn it from samples (`references/voice.md`).
2. **Scan.** Run the scanner with `-p` on prose. Read the whole text once, because rhythm, repeated shapes and empty
   claims have no pattern the scanner can match.
3. **Per sentence, one question: what does it claim, and who could check it?** Nothing: delete. Something vague: get the
   specific from the source or mark the gap. Something specific: keep, in the plainest words.
4. **Fix** by kind (parts below), smallest edit first.
5. **Rescan, reread aloud** (or as the reader would), diff against the original: no claim added, none lost by accident.

## The faults, in the order they matter

1. A claim with no content ("improves the experience", "ensures high quality") or an authority with no name ("studies
   show", "experts agree").
2. Padding: opener ("Certainly!", "In today's world"), closer ("I hope this helps"), a summary that repeats the text.
3. A false contrast ("it's not X, it's Y"): say Y.
4. Inflated words for plain ones (leverage, utilize, delve, tapestry, kluczowy, warto zauważyć).
5. One shape repeated: every paragraph the same length and ending, lists of three, bold lead-in on every bullet.
6. Decoration: emoji as bullets, headings for two sentences, banners, bold for emphasis everywhere.
7. Hedging on everything, or certainty on everything.

## Parts

- [prose](references/prose.md) - English prose and the editing ladder; rewrite pairs.
- [polish](references/polish.md) - Polish: the tells, the calques, the office-speak, pairs.
- [code](references/code.md) - comments, names, dead defensive code, docstrings, logs; behaviour must not change.
- [commits](references/commits.md) - commit messages, PR text, changelogs.
- [docs](references/docs.md) - README and docs; hands over to `cleandocs` for facts and links.
- [copy](references/copy.md) - UI strings, errors, mail, posts, and my own chat replies.
- [voice](references/voice.md) - keep an author's voice; measure a sample; his house style.
- [tells.tsv](references/tells.tsv) - the patterns the scanner uses.

## Rules

- This skill makes text better and honest. It is not a way to pass a detector: detectors are unreliable in both
  directions, and a rule about disclosure of AI help (a school, a journal, a platform) still holds after the edit.
- Never add a "human touch" that is made up: a personal story, a number, a quote, a hedge the author did not make.
- A quoted text, a legal text, a log, a licence and the words of another person are not touched.
- A tell in his own old text is shown, not fixed behind his back, unless he asked for the fix.
- Facts in a text are `cleandocs` and `rules (knows-unknowns)` work; this skill only checks that the edit kept them.
