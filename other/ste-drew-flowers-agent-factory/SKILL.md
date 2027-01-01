---
name: ste
description: Write or rewrite text that a person has to review with care, so that it reads one way only. Covers plans, designs, changesets, issues and their acceptance criteria, escalations, handoffs and PR descriptions. Applies the sentence rules of Simplified Technical English (ASD-STE100) and removes the shorthand that a long session leaves in text. Use before showing the owner anything they approve or decide from, and when writing for a reader who has none of this session's context. Also use when asked to simplify, clarify, disambiguate or apply STE to text. Not for creative or persuasive writing.
argument-hint: "[text or file]"
---

# STE

The owner approves text: a design, a changeset of issues, a milestone PR. The factory then builds what the text says. If a sentence reads two ways, the owner approves one reading and the factory may build the other. No later check catches that, because every check is written from the same sentence.

Simplified Technical English (ASD-STE100) is the aerospace industry's answer to the same problem. A technician reads a maintenance instruction with no author to ask. So the standard removes the two main causes of misreading: words with more than one meaning, and sentences with more than one structure. This skill applies its sentence rules to the factory's text.

A long session adds a third cause. After hours of work you write in labels you coined, point at things said many turns ago, and drop the words that seem obvious. The text still reads as clear to you, because you hold the context. The reader doesn't. The owner comes back after a break, and a builder never saw the session.

Text: $ARGUMENTS

If that's empty, the text is the draft you're about to show, post or commit. If it's a path, read the file.

## Where it applies

Pick the mode from the text and its reader.

| Text | Who reads it | Mode |
|---|---|---|
| Acceptance criteria, out-of-scope lines, bug reproductions | The owner, then a builder and a verifier who see nothing else | strict |
| Escalation comments, notifications, anything that asks the owner to decide or act | The owner, with no session open | strict |
| Experiment cards, and the invariants and parameters of a lab handoff | The owner, then `/shape` in a later session | strict |
| Design playbacks, specs, ADRs, the roadmap, changeset summaries, milestone PR bodies, lab journals | The owner | prose |
| READMEs and other documents | Anyone | prose |

**Strict** applies every rule below, including one name for one thing. Use it where a wrong reading gets built or decided on.

**Prose** applies the sentence rules in full and treats the word rules as advice. An explanation needs some range of vocabulary, and a strict rewrite changes its voice more than its clarity.

A text can mix the two. In a changeset the summary is prose and the criteria are strict, so pick the mode per section. A name still means one thing across the whole text.

Criteria keep the form that `/shape` sets.

Use neither mode on creative or persuasive writing, where voice is the point.

## What never changes

A rewrite changes only your own words. Leave these exactly as they are:

- **The owner's quoted words.** The owner's words in `LAB.md` and in a queue issue, and the symptom in a bug's goal, are quoted so the owner can recognise them. If a quote is ambiguous, ask the owner. Don't tidy it.
- **Criteria of an issue that has started.** Its tests are locked to them, and the verifier judges against them. Collect an unclear criterion for the next `/shape`.
- **Quoted evidence.** A criterion that a bug breaks, command output, log lines and error messages.
- **Text that tools or other skills read.** `factory-verdict:`, `factory-flags:`, `factory-escape:`, `factory-lesson-build:` and `factory-lesson:` lines, `Closes #N`, label names, the headings of the issue and PR formats, code, commands, paths and identifiers.
- **Marks.** `(agent)` and `?` stay attached to the item they mark. No tool reads them. They are for the owner.

## Rules

### Sentence rules

Apply these in both modes. Each one describes the shape of a sentence, so you can check it without a dictionary.

| Rule | Write | Not |
|---|---|---|
| Active voice, with the actor named | "The verifier runs the locked tests." | "The locked tests are run." Use the passive only when the actor is unknown or doesn't matter. |
| One instruction or one fact per sentence | "Open the PR. Read the Flags section." | "Open the PR and read the flags, then check whether #13 needs you." |
| Sentence length | At most 20 words for an instruction. At most 25 words for a description or a criterion. | A long sentence with stacked clauses. |
| No semicolons | Two sentences. | Any semicolon: the standard bans the mark. It allows the em dash, but an em dash often marks a sentence that should be two. |
| No phrasal verbs | "Remove the label." "Start the job." | "Take off the label." "Spin up the job." The two words together mean something the parts don't predict. |
| Short noun stacks | At most three nouns in a row: "retry queue depth". | "job retry queue depth alert threshold" |
| No dropped words | "The product retries a failed job three times." | "Retry 3x on fail." Keep the subject, the verb and the article, even when the sentence gets longer. A list item can be a noun phrase when its heading completes it, as under `## Out of scope`. |
| Condition before result | "If the check fails, stop." | "Stop, unless the check passes." |
| Keep modality | "The export may fail on files above 2 GB." | "The export fails on files above 2 GB." A hedge states how sure the author is, and that is content. |
| Paragraphs | One topic, and at most six sentences. | A paragraph that covers several topics. |
| Lists for sequences | A numbered or bulleted list for three or more steps or conditions. | A sequence inside one sentence. |

### Word rules

Enforce these in strict mode.

| Rule | Write | Not |
|---|---|---|
| One name for one thing | Choose "issue" and use it every time. | "issue", "ticket", "task" and "item" for the same thing. The reader can't tell whether they are one thing or four. |
| One verb for one action | Always "check". | "check", "verify" and "confirm" in turn for the same action. |
| Verb, not noun | "Review the changeset." | "Perform a review of the changeset." The noun hides who acts. |
| Measurements, not quality claims | "The check runs in 40 seconds." | "robust", "seamless", "fast". Remove the word or give the number. In a criterion, a word such as "properly" stands for a requirement nobody wrote. Don't remove it. Ask what it requires. |
| The factory's own terms | owner, milestone, issue, criterion, verdict, gate and flag, as the other skills use them. | A new name for one of these, such as "ticket" or "epic". If the product has its own owner or issue, give that one a fuller name: "the team owner". |
| Defined terms | Keep a technical term the reader needs. Define it once if it isn't common English. | Jargon with no definition. |

### Tenses

Use the simple tenses: "we received the report", not "we have received the report". Keep a compound tense only where it carries something the simple tense can't. "The job has completed" says the output is there now, and "may have failed" holds a hedge. When the tense rule and the modality rule conflict, modality wins.

## Scan

Before you rewrite, look for these habits. You can point at the exact words that show each one.

### What machine-written English does

1. **Synonym rotation.** One thing gets several names ("the user", "the customer", "the client"). Choose one name.
2. **Hedge stacks.** Qualifiers pile up until the sentence claims nothing: "it is important to note that this may potentially help to improve". State the claim with its one real hedge, or remove the sentence.
3. **Nominalisation.** An action frozen into a noun: "perform an analysis of", "provides assistance to". Use the verb.
4. **Quality claims.** Seamless, robust, powerful, effortless. Remove the word, or give the measurement.
5. **Run-ons.** Several ideas joined by semicolons, em dashes or "and". One idea per sentence.
6. **Soft phrasal verbs.** Spin up, reach out, dive into. Use the plain verb: start, contact, read.

### What a long session does

In your own text, fix each of these, because you know what was meant. In text from a session you didn't see, you can't know what a label stood for or who decided a thing. Quote the words and ask.

1. **Coined labels.** A name made up during the session: "option B", "the fast path", "the retry thing". Write what it stands for. If the text needs the name more than twice, define it at first use.
2. **Pointers into the conversation.** "As discussed", "the earlier approach", "per your feedback". The reader may not remember, and a builder never heard it. State the thing itself.
3. **Code names in place of behaviour.** "`handleRetry` now covers the 429 case" tells the owner nothing they can judge. Say what the product does: "When the server answers 429, the client waits and sends the request again."
4. **Notes in place of sentences.** Arrows, abbreviations and missing verbs: "3 fails → DLQ, no retry". Write the sentence. Keep notation only in a diagram or a matrix that defines it.
5. **Promoted guesses.** A choice you made hours ago now reads as agreed. Each statement in a plan is one of three things: the owner decided it, you assumed it, or nobody knows yet. Keep the three apart, and keep `(agent)` on what you invented. This is the modality rule applied to a plan.
6. **Buried asks.** The decision the owner must make sits in the third paragraph. Put it first, one ask per item. Give the options, and what you'll do if they don't answer.
7. **Overturned statements.** A sentence written before a later decision changed it. Check each statement against the latest decision, not the first one.

## Process

1. **Name the reader and pick the mode.** Know what the reader has seen: this text and the files it names, nothing more.
2. **Read the text once for meaning.** List what it must still say afterwards: each fact, condition, number and scope limit, and who decided each thing.
3. **Scan** it against the rules and both lists. If `python3` is installed, run the [linter](#linter) for a mechanical first pass.
4. **Rewrite each flagged sentence** and keep the meaning exact.
   - Keep each hedge at its strength. "May have failed" doesn't become "failed", and "I assumed CSV" doesn't become "the export is CSV".
   - Add no fact. A rewrite that supplies a cause, a number or a decision the source didn't state is a different claim. The source is the whole text, so "7 days" in one section can replace "after a while" in another.
   - Don't choose between two readings of someone else's text, and don't fill in what it leaves out. Leave the sentence as it is. Directly after it, add a line that starts with `?` and asks the question.
   - Keep the longer sentence when a shorter one would lose a condition, an exception or a number.
5. **Read it cold,** as someone who has only this text. Every name must be defined in the text or in a file the reader has read. After a long session you can't fully judge this, because you can't forget the context. For a gate, give the text alone to a fresh agent. Ask it to say what will be built and what the owner must decide. Don't ask it to review. Where its answer differs from what you meant, fix the sentence.
6. **Output** it.

## Output

- **Your own draft, before you show or post it:** the rewritten text only. Don't report that you rewrote it.
- **Text someone gave you:** the rewritten text and nothing else. Add no preamble, no summary of changes and no offer to explain. Two additions are allowed. A line that starts `Kept as-is:` names a phrase you left long, and the precision a shorter one would lose. A `?` line asks about a sentence you could read two ways, or one that leaves out a fact.
- **A file:** edit it in place, with each `?` line in the file after the sentence it asks about. Then say in one line what changed, and repeat the questions.
- **When asked for the reasons** ("show the diff", "which rules did it break"): a table of rule, original and rewrite. Add one line on anything you left alone on purpose.
- **Text that is already clear:** say so, and change nothing.

## Linter

```bash
python3 ${CLAUDE_SKILL_DIR}/tools/ste-lint.py <file>      # or pipe text on stdin
```

A hard finding makes it exit 1. It never flags a hedge.

It can't see anything in [What a long session does](#what-a-long-session-does), the 20-word limit for instructions, or noun stacks. It also can't tell your words from the owner's. A finding inside a quote, or in text that tools read, is not yours to fix. So exit 1 is not a failure when every hard finding left is in such text. A clean run means only that the sentence shapes passed. `--baseline <N>` accepts N hard findings, `--disable <rule>` silences a rule, and `--json` gives structured output.

## Limits

- **It fixes form, not substance.** "The form handles bad input properly" has no clear rewrite, because the facts are missing. Leave the sentence as it is and ask the owner for them with a `?` line. Don't polish it.
- **Clear isn't short.** A rewrite is often longer than its source. Stop when the sentence reads one way, not when it's shortest.
- **It isn't certified STE.** The standard's dictionary of approved words can't be redistributed, so the word rules here follow its principle, not its list. See `references/rules.md`.

## References

- `${CLAUDE_SKILL_DIR}/references/examples.md`: before and after, for a criterion, a gate summary and an escalation.
- `${CLAUDE_SKILL_DIR}/references/rules.md`: what the standard is, which of its rules this skill uses, and sources.

Adapted from [danyuchn/asd-ste100-skill](https://github.com/danyuchn/asd-ste100-skill). See `UPSTREAM.md`.
