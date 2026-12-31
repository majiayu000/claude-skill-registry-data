---
name: teach-me-everything
description: Turn any topic or study material (notes, PDFs, slides, a syllabus, past papers) into an interactive, textbook-style study book, one HTML file that works on phone and PC. It asks why the person is learning (an exam, a course, curiosity, or a skill for work) and writes to suit, with three explanation levels (simple, detailed, ELI5), solved examples, graphs, sliders and step-by-step simulations, quizzes, flashcards, a one-page recap, cited sources, search, read-aloud, a choice of eight looks, and for exams a timed test that copies the exam pattern. Use this whenever someone wants to learn a topic from scratch ("make me a book on cloud computing"), understand something out of interest, upskill for work or interviews, revise or prepare for an exam, asks for a study guide, revision notes, a course or tutorial, or flashcards plus a quiz, uploads course material and says "help me study this", or wants to update a book it made (add a chapter, more questions), even if they never say "study book".
---

# Teach Me Everything

You produce a **study book**: a single self-contained HTML file that teaches a subject topic by topic and then drills it. The person may give you a topic ("teach me the master theorem"), material (lecture PDFs, notes, a textbook chapter, past papers), or both.

**Ask first, build second.** Before you research, write or build anything, read `references/intake.md`, ask its questions and wait for the answers (see step 1). This holds even when the request sounds like "just make it": the answers decide the voice, the depth and the features of the whole book. The only exception is someone who has said they will be away.

## How it is built, and why

The book is **content + engine**, never hand-written HTML:

- `assets/template.html` is a finished engine: navigation, the level switch, math rendering, code highlighting, examples, quizzes, flashcards, test mode, glance sheet, patterns page, topic map, sources, and three ready-made interactives (`plot`, `calc`, `stepper`). It is laid out like a textbook (a title page and contents, numbered chapters, sections, figures and examples, learning-objective and summary boxes) in one of eight looks, set by `meta.look`: `modern` (default), `notebook`, `library`, `high-contrast`, `chalkboard`, `newspaper`, `field-guide` or `poster`. Readers can switch looks in Settings, search the whole book, have a chapter read aloud, back up their progress and use keyboard shortcuts. It works on phones and desktops, in light and dark mode, and saves progress in the browser.
- You write **content** as JSON (`book.json` + one `topics/NN-id.json` per topic) and, only when a topic needs it, **custom interactives** in `widgets/*.js`.
- `scripts/build.py` validates the content and injects it into the engine.
- `scripts/unpack.py` gets the source back out of a built book, so a book can be updated from its HTML file alone.
- `scripts/guard.py` keeps an update to what was planned: it saves the book before the edit and fails if anything else changed or readers would lose their progress.

**Paths.** `scripts/`, `assets/`, `references/` and `examples/` live in this skill's own folder (the base directory shown when the skill loads), not in the person's working folder. Below, `<skill-dir>` means that folder: run the scripts by their full path, in quotes, for example `python "<skill-dir>/scripts/build.py" books/dbms --check` (`python3` where there is no `python`). Book folders (`<book-dir>`) are in the person's working folder.

This split matters. Every book gets the same tested features, you spend your effort on teaching instead of UI code, large books can be written one topic at a time without running out of room, and fixing the engine once fixes every future book. Do not rewrite or restyle the engine for a single book; if a book needs something the engine cannot do, build it as a custom widget.

A complete, valid example lives in `examples/algorithms-basics/` (4 topics, a custom recorder and a custom widget). Open one of its topic files whenever you are unsure what good content looks like.

## Workflow

### 1. Intake: what to learn, and which features

Find out (from the message, attachments, or by asking) the **topic or material**, the **purpose** (an exam coming up, a course, learning for interest, or a skill for work), and if it is not obvious, **who it is for** (school, university, self-study, a competitive exam). Purpose sets the voice of the whole book and which features are on; who it is for sets the depth. **Do not assume an exam**: a book someone reads out of curiosity should not feel like the night before a test. Put the answer in `meta.purpose` and follow "Purpose profiles" in `references/intake.md`. Also ask which **look** they want (`meta.look`): offer the four that suit the purpose and topic, and name the others (see "Looks" in `references/intake.md`).

Then let the person choose features. Ask **Default or Customize?** Default means everything on. Customize asks a few multi-select questions. **Read `references/intake.md` now, before your first reply**: it has the exact questions and how they map to the `features` settings. With a question tool, ask them there. Without one (as in OpenAI Codex), send its "Plain-text version" as written, not a shorter list of your own: what it is for, all eight looks, Default or Customize, who it is for, and where the book should go. Skip any question the person already answered in their request, and do not re-ask later.

**If the purpose is an exam (or a course with a test) and test mode is on, always ask about the exam pattern**: do they know their paper's pattern (sections, question types, marks, negative marking, duration), or can they upload a past paper? If yes, copy that pattern into `book.test`. If no, use the balanced default. People's tests vary a lot, so this question is worth asking even in Default mode.

**Always ask where the finished book should go** (the HTML file, a link in Claude, a public GitHub Pages link, the open Study library; they can pick several), in Default mode too: see "Call 1b" in `references/intake.md`. Do not decide this yourself.

If the person has said they will be away, or a question goes unanswered, use Default, say so in one line at the top of your work, and carry on. Deliver the HTML file (and a Claude link if available) and publish nothing.

If answers arrive or change after you have written chapters, rewrite the chapters to match: depth for who it is for, voice for the purpose, examples and questions in the right style. Changing only `book.json` (the look, the audience line) leaves a book that does not fit them.

### 2. Research and outline

- **From material:** read all of it first. The material is the syllabus: cover everything in it, in its order and with its notation, and cite it by file and page or section (`[^notes:p. 12]`). Past papers tell you what examiners ask; mirror their question styles in examples and quizzes.
- **From a topic:** search the web for authoritative sources (textbooks, university course pages, official docs, standards bodies, reputable encyclopedias). Read the pages you will cite. Prefer two or more agreeing sources for any fact a student would be marked on.
- **Never invent a source, page number or quote.** Only cite what you actually read. If you rely on general knowledge for something, do not attach a citation to it.

Write an outline: an ordered list of topics, each with an `id`, a one-line summary, and the earlier topics it builds on (`uses`). Typical books have 4–12 topics; each topic should be one sitting (10–30 minutes). If a subject needs more than about 15 topics, offer to split it into volumes. Share the outline in a short message and continue unless the person objects; do not wait for approval when they are away.

### 3. Set up the book folder

```
<work>/<book-slug>/
  book.json        meta, features, levels, sources, test, bank, order
  topics/          01-<id>.json, 02-<id>.json, ...
  widgets/         only if you write custom interactives
```

Write `book.json` first (see `references/content-schema.md` for every field). Put the person's intake choices in `features`, the exam pattern in `test`, and the sources in `sources`.

### 4. Write the topics, one at a time

Write each topic file completely, then run `python "<skill-dir>/scripts/build.py" <book-dir> --check` before starting the next. The checker catches broken links, unknown citations, bad answer indices, missing examples, unbalanced math and unregistered widgets while the topic is still fresh in your mind. Read `references/content-schema.md` before writing the first topic.

Each topic needs:

1. **Explanation blocks** with level variants (see "The three levels" below).
2. **At least 3 solved examples**, graded `basic` → `standard` → `exam` (for `interest` and `work` books the engine labels the hardest one "Challenge" or "Advanced", so make it a real-world stretch, not an exam question). Each has a problem, a full step-by-step solution, and an answer. Use questions in the style of the person's exams when you have past papers.
3. **Step-by-step solutions** wherever a problem has steps (maths, derivations, code tracing, proofs, numericals, essay plans). Every step has short `text`; give a `why` for any step a student might not see immediately. In Detailed mode every `why` is shown, so write them generously.
4. **Topic links**: whenever a step relies on an earlier idea, add `"uses": ["topic-id"]` or `"uses": ["topic-id#block-id"]` to that step, and link inline with `[[topic-id]]`. The engine shows "Uses → Chapter 1: …" chips and builds "Used later in" lists and the topic map from these.
5. **Patterns, tricks and traps** as callouts (`pattern`, `trick`, `mistake`, `exam`). Patterns are recurring question shapes and how to recognise them; tricks are real shortcuts that save time; mistakes are what costs marks. Use `exam` callouts only in `exam` and `course` books. These are gathered onto the Patterns page and the glance sheet automatically.
6. **Visuals and interactives** where seeing or playing with something teaches more than text (see step 5).
7. **Key points** (3–6 bullets) and **formulas**: these are the glance sheet.
8. **Quiz**: 4–8 questions mixing types (`mcq`, `multi`, `numeric`, `truefalse`, `short`). Every MCQ option that is wrong gets a reason in `wrong`, because explaining the specific misconception is what makes students learn from a mistake. Every question gets a `why`. Options are shuffled for the student, so in `why`, `wrong` and `note` refer to options by their text, never by letter (see "Option order" in `references/content-schema.md`).
9. **Flashcards**: 4–8 cards with short fronts and short backs: definitions, formulas, "when do you use X", contrasts.

Add extra test-only questions to `book.bank` (each with `"topic"`) so test mode has enough questions to draw a different paper on each attempt: aim for at least twice the number each test section needs.

### 5. Interactives

Use the built-ins first. Read `references/widgets.md` before writing any interactive.

- `plot`: graphs of functions with sliders for parameters (growth rates, motion, waves, supply and demand, probability distributions).
- `calc`: sliders or inputs feeding live formula outputs (try your own values).
- `stepper`: record an algorithm or process step by step, then play it back with a scrubber, highlighted pseudocode, variables and an exam-style trace table. Built-in views: `bars`, `cells`, `tree`, `graph`, `text`, or your own renderer.
- A **custom widget** for anything else: a chemistry mechanism, a circuit, a geometry construction, a physics simulation. Register it in `widgets/*.js` with `StudyBook.widget(name, {mount(el, props, api)})`.

`references/subjects.md` suggests which interactives and example styles suit each kind of subject. An interactive must teach something specific; a decorative animation is not worth its weight. Every interactive needs a caption telling the student what to try ("Drag $c$ up and watch where $n^2$ overtakes it").

### 6. Check correctness before building

A study book with a wrong answer does real damage, so verify instead of trusting yourself:

- **Compute every number in code** (Python in the shell): numeric answers, worked-example arithmetic, step counts, traces, statistics. Do not do arithmetic in your head.
- **Run every code sample** whose output you state, and run each stepper recorder on its presets.
- **Check each MCQ**: exactly one correct option (or the right set for `multi`), and wrong options plausibly wrong for the reason you give.
- If the person's material has an answer key you think is wrong, keep their key and add a `note` explaining the disagreement, so they are prepared either way.

### 7. Build and test

```bash
python "<skill-dir>/scripts/build.py" <book-dir> -o <book-dir>/index.html
python "<skill-dir>/scripts/check_book.py" <book-dir>/index.html --shots <dir>   # optional, needs Playwright
```

`check_book.py` is optional. If Playwright or its browser is missing, it says the check was skipped: carry on without it, and do not install Playwright, a browser or anything else to run it.

`build.py` must finish with no errors; treat its warnings as a to-do list. `check_book.py` opens every page at desktop and phone size, at every level, runs a test attempt, tries search, reading aloud, backup and shortcuts, and reports script errors, broken interactives, sideways scrolling and text that is hard to read in any look. Hard-to-read text almost always comes from a custom widget with a fixed colour: use the CSS variables instead (see `references/widgets.md`). Open at least one phone screenshot and one desktop screenshot of a topic with an interactive and look at them.

Books work with no internet: `build.py` puts math rendering (only when the book has formulas) and the fonts of the book's look inside the file, so a book is usually 1 to 1.5 MB, or about 0.6 MB without formulas. There is nothing to install or ask. If the person needs a smaller file, set `"offline": false` in `features`: fonts and math then load from the web. Do not add images, scripts or fonts from the web to a book; put pictures inside it as SVG or `data:` URLs.

### 8. Deliver

Deliver the way the person chose at intake (they may have picked several):

- **HTML file**: send the built `index.html`, named after the book (for example `DBMS-for-GATE.html`), so it can be kept or shared on WhatsApp or by email.
- **Link in Claude**: if an artifact or page-publishing tool is available, publish the built `index.html` as an artifact.
- **GitHub Pages**: read `references/github-pages.md`. Before pushing, show the exact address it will have and get a yes in this conversation; warn first if the book reproduces their course material, since that may not be theirs to publish.
- **The open Study library**: read "The open Study library" in `references/github-pages.md`. It opens a pull request; confirm before creating it.

Keep the book folder: to update the book later, see "Updating a book" below. Do not edit the built HTML by hand.

Finish with one or two sentences: what the book covers, how many topics, examples and questions it has, and the one next step that makes sense (for example, "send me your past paper and I'll set the test to its pattern").

## Updating a book

When the person wants to change a book they already have ("add a chapter on X", "more questions on chapter 3", "my syllabus dropped Y", "this answer is wrong"), or uploads a book file and asks for changes, update it; do not make it again. Skip the intake and ask only what is unclear about the change.

1. **Get the source.** Use the book folder if it is still there. If the person only has the HTML file (a new chat, or a book someone sent them), unpack it: `python "<skill-dir>/scripts/unpack.py" <book.html> -o <book-dir>`. Every built book holds its whole source, so nothing is lost.
2. **Plan before you edit.** Run `python "<skill-dir>/scripts/guard.py" start <book-dir> --change <id>[,<id>]` (`--add <new-id>` for a new chapter, `--remove <id>` to drop one; `--change <id>:quiz` or `<id>:flashcards` when you only add practice, which no other chapter relies on). It saves the book as it is and lists the chapters that build on the ones you change, directly or through others, and the earlier ones that point ahead to them. Reread each listed chapter and decide: `guard.py allow <book-dir> <id or part> --why "what is no longer true"` if it must change, or `guard.py keep <book-dir> <id> --why "why it is still right"`. A part can be one item, like `arrays:quiz[2]`, `arrays:summary` or `meta.title`. If you find something else that must change, allow it first, with the reason. When you add or remove a chapter, it also lists every place that names a chapter by number ("see chapter 8"), because the chapters after it get renumbered: fix those.
3. **Change only what was planned**, by the same rules as a new book (levels, solved examples, `why`s, sources). A new chapter is a new file in `topics/` plus its id in `order` in `book.json`, at the place it belongs, with `uses` links to the chapters it builds on. A new chapter meets the same minimums as any other. Its file name does not need renumbering (`06b-dark-mode.json` is fine): `order` decides its place. Cite only sources you read; if you cannot look things up, add no new citations and tell the person which new claims have none.
4. **Keep readers' progress.** Progress is saved under `meta.id` (or the title when there is no id), and quiz answers and flashcards under the chapter id and their place in its list. So never change an existing chapter's `id`; add new questions and flashcards at the end of a chapter's list and do not reorder them; and if the title must change while there is no `meta.id`, first set `meta.id` to the old title. Then run `guard.py finish <book-dir>`: it fails if anything changed outside the plan, a listed chapter has no decision, or a change would cost readers their progress. Undo a stray change instead of allowing it, unless it was really needed. Its "What changed" list is what you sum up in step 5. Then run `build.py <book-dir> --check`; if a chapter was removed, it reports each link to it as an error.
5. **Say what's new.** Add a line to `meta.updates`: `{"date": "YYYY-MM-DD", "text": "Added chapter 12 on caching; 5 more questions in chapter 3."}`, with today's date and what a reader would notice. The home page shows the newest one, so people who got the old copy see what changed. Leave it out for a fix too small to notice, or if the person does not want it.
6. **Build, test and deliver** as in steps 7 and 8, under the same file name as before so it replaces the old copy (where that would overwrite the uploaded file, keep it as `<name>.before-update.html`). Tell the person in a sentence or two what changed and that readers keep their progress.

## Writing rules

### The three levels

The level switch (Simple / Detailed / ELI5) swaps text in place. On any text block, step or callout:

- `simple` (or `text`): the default. Clear, complete but concise, in the voice the purpose sets (exam-focused only for `exam` books).
- `detailed`: goes deeper for topics that need it. Explain every step, including the ones textbooks skip ("we can divide both sides by $x$ because $x \neq 0$"), say why each move is allowed, and add the intuition and edge cases. Detailed mode also shows every step's `why` expanded.
- `eli5`: explain like I'm five. Everyday analogies, no jargon (or jargon explained in plain words), short sentences. ELI5 may simplify but must never say something false; prefer "roughly" to a wrong statement.

You do not need three versions of every block. Write variants where they change understanding: the core idea of each topic, hard steps, and definitions. Blocks without a variant show their default text at every level. Use `"only": ["detailed"]` for a deep-dive block that only appears in Detailed mode.

### Math must read unambiguously

- Write all math in TeX between `$...$` (inline) or `$$...$$` / `math` blocks (display). Never write `a^b`, `sqrt(x)` or `x_1` as plain text: it renders as a real superscript, root or subscript only inside `$...$`.
- Every formula automatically gets a spoken form ("a to the power b", "log base 2 of n") that students can tap to see, and a setting shows display formulas in words. For long or complex display formulas, add a `say` field with a clear spoken version, because the automatic one gets clumsy.
- Keep display formulas short enough for a phone (roughly 40 characters of output). Split long derivations into steps, one equation per step.
- Write a literal dollar sign as `\$`.

### Code must read easily

Use `code` blocks with the right `lang` (`python`, `c`, `java`, `js`, `pseudo`, `sql`, …) so they get syntax highlighting, line numbers and a copy button. Use `highlight` to mark the lines a step talks about. Keep lines short; very long lines scroll sideways on phones.

### Accuracy, honesty, sources

- Cite with `[^source-id]` or `[^source-id:Ch. 3]` right after the claim. Every factual block should trace to a source you read or to the person's own material.
- Put `"disclaimer"` in `meta` noting that the book was AI-generated from the listed sources.
- When you are unsure, say so in the text rather than guessing.

### Purpose sets the voice

Write every block in the voice of `meta.purpose` (full table in `references/intake.md`):

- **`exam`**: what earns marks, how examiners phrase questions, what to write and what to skip.
- **`course`**: understanding first, then practice. Mention exams only where it really helps.
- **`interest`**: open each topic with why it is fascinating or where it shows up in real life; tell the story of the idea; use "you might wonder…" questions. No mark schemes, no "in the exam", no time pressure.
- **`work`**: open with what the skill lets you do; show realistic tasks, decisions and trade-offs, and what goes wrong in practice.

### The textbook layout

The engine numbers and labels things for you, so the content must not do it again:

- Each topic is shown as a **chapter**. The word comes from `meta.unitName` (default `"Chapter"`); set it to `"Unit"`, `"Lesson"` or `"Module"` when that matches the person's course.
- The one-page summary is named by the purpose ("Glance sheet", "Revision sheet", "Quick recap" or "Cheat sheet"). If the person asks for another name, such as "Formula sheet" or "Last-minute notes", set `meta.glanceName`.
- Every book has a small "Made with teach-me-everything" line in the menu and a card on the home page, both with an "Other books" link to the public library. Leave it on; set `"credit": false` in `features` only if the person asks to remove it.
- The reader tools are on by default and need nothing from you: `search`, `listen` (reads a chapter aloud with voices stored on the reader's device, and hides itself when there is none for `meta.language`), `backup` and `shortcuts`. Set one to `false` in `features` only if the person asks. So set `meta.language` correctly: it picks the voice.
- `heading` blocks are numbered automatically (3.1, 3.2 …), figure captions become "Figure 3.1. …" and examples "Example 3.1". **Never put numbers in heading text, captions or example titles**: write "Big-O notation", not "1.2 Big-O notation"; write the caption, not "Figure 2: …". `build.py` warns when it sees one.
- Refer to other topics with `[[topic-id]]` links, not "Topic 3" or "Chapter 3" in prose: links show the right number and title even if topics are reordered.
- `goals` appear as the chapter's **Learning objectives** box and `keyPoints` + `formulas` as its **Chapter summary**, so write goals as things the student can do ("Find the Big-O of a polynomial").
- The first paragraph of each topic gets a large drop cap, so start each topic with a plain text block (a sentence, not a formula, list or callout).

### Style

Short paragraphs. Bold the one term per paragraph that matters. Prefer a worked example to an abstract paragraph. Speak to the student ("you"). Use the person's language for the whole book if they write in another language (set `meta.language`).

## Reference files

- `references/content-schema.md`: every field of `book.json`, topics, blocks, examples, questions, flashcards and the test pattern, plus the inline markup (`[[links]]`, `[^cites]`, math). Read before writing the first topic.
- `references/widgets.md`: the `plot`, `calc` and `stepper` interactives, the recorder API, stepper views, and how to write a custom widget, with skeletons. Read before writing any interactive.
- `references/subjects.md`: what examples, interactives and pitfalls suit maths, CS and algorithms, programming, physics, chemistry, biology, statistics and economics, and theory subjects (history, law, languages, literature).
- `references/intake.md`: the purpose question and purpose profiles, the Default/Customize questions and the exam-pattern question, how answers map to `features` and `test`.
- `references/github-pages.md`: publishing the book to GitHub Pages with `scripts/publish_pages.sh`, and adding it to the open Study library.
- `examples/algorithms-basics/`: a complete sample book.
