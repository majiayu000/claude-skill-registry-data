---
name: dino-storytelling
description: Write or retell a Dino Reader picture-book story for ages 1-9 - one action per page so every page gets its own picture, 10-18 pages, gentle endings, speaker-tagged dialogue for voices, repetition children can join in with, and a page-by-page picture plan. Use before illustrating any Dino book, when the user says "write a story", "retell <tale>", "split the story into pages", "more pages", or a book has pages that hold two actions. Then hand over to create-dino-story for the pictures.
---

# Telling a Dino Reader story

A Dino book is a picture book: the reader looks at the picture while a voice reads the page. The page
breaks are the story's beats, so where the `---` lines fall matters as much as the words.

The user reviewed the first illustrated Three Little Pigs (6 pages, Slice 119) and said each page held
two actions, the pig's act and the wolf's answer, so one picture could not show the page. The fix was 16
pages with one action each (Slice 123). Gentle-story rules (nobody gets hurt) are in `create-dino-story`
and Decision 130. Read them first: they beat the classic tale.

**Retelling a classic** (Book plan, `book-plan.md`, state `transcribed`): first save the old source text to `docs/books/<stem>/original.md` with where it came from and why it is public domain in every country. Retell from that text only, never from a film or a modern picture book, and use no trademarked character names. The owner reads the original and your version side by side.

## 1. One action per page

- **A page is one moment a picture can show.** Test each page: can you describe its picture in one
  sentence with one verb ("the Wolf blows the straw house away")? If you need "and then", split it.
- **Split what one picture cannot show.** A sequence goes on separate pages: arriving, then later leaving;
  deciding, then doing. A cause and its answer may share a page when one picture shows both at the same
  moment (the Wolf blowing while the pig runs). The Wolf knocks and the pig answers on one page; the
  house falls on the next.
- **Each place change gets its own page**: leaving home, arriving at the brick house.
- **A setup gets its own page**: each pig building a house is a page, each traveller met is a page,
  each bowl tried is a page.
- A page may hold a short dialogue exchange, as long as it all happens in one picture.

## 2. Length and rhythm

- **10-18 pages** for a classic tale; never fewer than 8. A page holds 1-4 short sentences, about 15-60
  words. A page over ~60 words is two pages.
- With the phone upright the words sit in a panel over the bottom of the picture (at most 30%,
  Slice 122), so short pages keep it small.
- **Repetition is the point.** Keep the refrain identical every time ("Little pig, little pig, let me
  come in"). Children join in, and the translations reuse the same piece.
- Give the build-up three steps (three houses, three bowls, three goats), the last one different.
- Close with a calm page: home, together, a sorry, a laugh, bedtime. No cliffhanger.

## 3. Words

- Short sentences, everyday words, past tense. One idea per sentence.
- **Spoken, not written (Decision 152).** Write the way a parent talks to a 4-6-year-old at bedtime, in
  every language: colloquial forms, diminutives, exclamations, contractions. Never literary, old or
  written-only forms. Farsi is the worst offender: «خوک کوچولو! خوک کوچولو! بذار بیام تو!», never
  «بچه خوک بچه خوک بگذار بیایم تو» (spoken verb forms: بذار، بیام، میخوام، نمیشه; کوچولو, not بچه‌ی).
  English: "Little pig, little pig, let me come in!", "Uh-oh!", "Yay!", not "Pray let me enter".
- **Sound words are written as the story needs them**: a single "swish" or "Bang!" is fine. The old rule that
  every sound word must be repeated three times so the voice reads it long enough is withdrawn (user, 2026-11-06;
  Decision 151).
- Dialogue as `"...," said <Name>.` or `<Name> said.`, with the name spelled the same everywhere, so the
  caster gives each character their own voice. Give every character in a group a name (Pip, Pop, Pim).
- Feelings are gentle: cross, grumpy, surprised, soggy, sorry. Never terrified, hurt or crying in pain.
- **Farsi: who speaks comes first, then the whole quote, fixed when translating.** English splits a line
  around its tag (`"I'm fine," said Pim, "what about it?"`); Farsi never does. The Farsi text says
  «پیم گفت: «من خوبم. حالا چی؟»», never «من خوبم» پیم گفت «حالا چی؟». Same for quote-then-tag
  (`"No!" said Wolf.` is «گرگ گفت: «نه!»»). **The line is written whole in the book itself (Slice 491;
  user, 2026-11-29: "you write it in the text in the app! the printing apps also write it wrong").**
  Translate each piece as usual (tag, part A, part B: the narrator and the character are different
  voices, so each keeps its own clip text), then run
  `dotnet run --project tools/dino/DinoReader.BookBuilder -- speaker-first-lines <stem>`: it adds to
  `fa.json` and `ar.json` one entry per dialogue line, keyed by the line's source pieces joined with
  ` ‖ `, whose value is the whole line, tag first with its colon, the quote in « »
  (`"Yay!" said Pip.` gives the key `Yay! ‖ said Pip.` and the value «پیپ گفت: «آخ جون!»»). A reader of the
  file, the app's page and a printed book show that text as it is; nothing is reordered or marked
  at read time. Re-run it after any change to a piece; `check` (and `check-speaker-first`) fail a
  line whose entry is missing or no longer matches its pieces, and a line the join cannot put tag first
  (a tag with an action clause, "said Pim, and ran home"; a tag that does not end the quote's sentence;
  a quote that began earlier): split the English so the tag stands alone, it is listed for you. Never
  re-record a piece for this: the pieces and their clips stay as they are, and the audio still plays
  tag then quote (`SpeakerFirst.Join`, Slice 280; `BookBuilder join-audio`, then `build-audio`).

## 4. Picture plan (one line per page)

Before any picture, write the plan into the book's art record (`content/dino/<stem>/art.md`): page
number, the one action, who is in it with a count, where, and time of day. Then check it:

- [ ] Every page's picture differs from its neighbours (place, action or who is there).
- [ ] No page needs two pictures.
- [ ] Every character, whole (feet, tails and held things included), and the action fit in the top 68% of a 3:4 portrait picture (the prompt asks for 32% free at the bottom; the picture check passes at 27%).
- [ ] Each character's look is fixed in the line-up, not invented per page.

## 5. Changing an existing book

- The translations are keyed by sentence (piece). **Moving page breaks or splitting a paragraph keeps
  every existing translation**; only new or reworded sentences need translating into every language in `UiLanguage.Supported` (14 besides English)
  (`content/dino/<stem>/translations/<lang>.json`; dump the pieces with
  `dotnet run --project tools/dino/DinoReader.BookBuilder -- dump-pieces <stem>`).
- Reword a sentence only when it must change, since each reworded sentence costs 14 translations.
- A new page count needs one picture per page. Reuse an earlier picture only when it shows exactly that
  page's one action. Otherwise draw it again.
- Every book ends on a silent back cover made from `storyBy`/`retold` in `book.json` (Slice 237): credit the real original author, or `"traditional"`; never write credits into the story text.
- Raise the version with `dotnet run --project tools/dino/DinoReader.BookBuilder -- stamp <stem>` (`book.json`'s `version` and content hash) and add the old text's page
  hashes to `StarterUpdate.EarlierPageTextHashes` for a starter, so installed copies update.
  Get the old hash before rebuilding: `StarterUpdate.PageTextHash` is SHA-256 over the page texts joined
  with `"\n\n"` (two newline characters, `Story.PageSeparator`). Compute it from the currently shipped .dino's `story.json` (`Pages[].Text`), leaving out the last page, the back-cover credits page
  that the loader strips (`StoryJson.SplitBackCover`); hashing it too gives a value that never matches an installed copy.

Then illustrate it with the `create-dino-story` skill.
