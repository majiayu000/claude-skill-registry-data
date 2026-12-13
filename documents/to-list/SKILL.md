---
name: to-list
description: "Turn redlines, handwriting, sticky notes, comments or any scribbles on a drawing, photo, scan or PDF into a clean numbered to-do list. Says what each mark asks for, where it is, and whether it can be done as drawn or needs a question first, and flags every mark it cannot read with \"?\" instead of guessing. Saves the list as markdown and as one phone-size picture. Use when the user types /to-list, or says \"read these redlines\", \"what do these markups say\", \"turn these comments / notes / scribbles into a to-do list\", \"make a punch list from this markup\", or hands over a marked-up drawing or photo."
license: MIT
metadata:
  title: "To List"
  summary: "Turn every markup on a drawing into a clean, numbered to-do list"
  discipline: "construction-admin"
  tags: "Review, Documentation"
---

# to-list

Marked-up image or PDF in, clean to-do list out.

A markup is a conversation that happened without you. Some marks tell you to do
something, some ask, some are someone thinking out loud, and one is a circle with
no words. If you guess which is which, the guess gets built.

## The one rule

Never guess a mark. If you cannot read it, write `?` and describe what you see
("? scribble above '2 HR WALL HERE?', can't read"). An unread mark is fine. A
guessed mark is not.

## What you need

- The file: a photo, scan, screenshot or PDF. Anything someone wrote or drew on.
- Python with `Pillow` and `playwright` (and `pymupdf` for PDFs). Install only what
  is missing.

Scripts are in this skill's `scripts/` folder. Call them by full path.
Work in a folder `<file name>-todo/` next to the input.

## Steps

### 1. Find every mark (script)

```
python scripts/find_marks.py "<file>" "<out>/work"
```

It saves `overview_boxes.jpg` (the sheet with every coloured-ink group boxed and
numbered), a full-size close-up of each group (`ink_NN.jpg`), six overlapping
full-size tiles (`tile_rRcC.jpg`) for pencil or black ink, and for PDFs every typed
comment word for word (`annotations.json`).

### 2. Read the marks yourself

Open `overview_boxes.jpg`, then every `ink_NN.jpg`, then each tile. Do not stop at
the boxes: pencil, black pen and sticky notes are not boxed. Go over the sheet top
to bottom, left to right, and number marks in that reading order. Never renumber.

One ink group can hold more than one mark (a circle, its note, and a second note
nearby). Split them. A circle, cross, arrow or tick with no words is a mark too.

For each mark write down:

- **Words, as written.** Copy them exactly, spelling and all. Mark unsure letters
  with `?` (e.g. `relocate art w?ll`). If you cannot read it at all: `?`.
- **What it asks**, in plain words, as a short task ("Flip the door swing").
  Do not tidy the meaning into something it did not say. "Check dim" is a check,
  not "change the dimension".
- **Where**: sheet number and title if you can see them, then the room name and
  number, grid lines or the nearest printed label you can actually read.
- **Status**, one of:
  - `do`: clear and complete, can be done as drawn.
  - `ask`: legible but missing something (by how much, which one, what it means),
    or it is a question, or a mark with no words.
  - `unreadable`: you cannot read it. Task starts with `?`.
- **Question** for every `ask`: the one thing you need answered.

Do not decide what a colour or symbol means (red does not always mean delete).
If it matters, add it as a question.

### 3. Count, then check yourself

Count marks, `do`, `ask`, `unreadable`. Look at the overview once more and make
sure every mark you can see is on the list. Check that nothing on the list is
invented: each item must point at a mark you can find again.

### 4. Save (script)

Write `<out>/todo.json`:

```json
{"title": "A101 Floor Plan", "source": "A101-redlines.jpg",
 "items": [{"n": 1, "task": "Add a sink and dishwasher", "words": "ADD SINK + D/W",
            "where": "Break Room 3C05", "status": "do"},
           {"n": 2, "task": "Red circle, no words", "words": "", "where": "Column at grid D/2",
            "status": "ask", "question": "What should change here?"}]}
```

The card is read on a phone at a glance, so keep it short: `title` is the sheet
number and title only (e.g. `A101 Floor Plan`), `task` under about 7 words,
`where` under about 8, `question` under about 10. Put the longer explanation of
a question in `todo.md`, not on the card.

```
python scripts/make_card.py "<out>/todo.json" "<out>/todo.png"
```

That makes a 1080 x 1920 phone-screen picture. Open it and check it reads well.
If the script warns the text is small, or any line wraps to a second line, shorten
the lines and run it again.

Also save `<out>/todo.md` with the same list:

```
# To-do from markups: <title>
<N> marks: <a> do as drawn, <b> need a question, <c> can't read

| # | To do | Words on the sheet | Where | Status |
|---|---|---|---|---|

## Questions to send back (one message)
1. ...
```

### 5. Reply

Counts first, then the numbered list (task, where, status), then the questions to
send back as one list, then the paths to `todo.md` and `todo.png`.
If you were not told who marked it up or which revision is underneath, add one
line asking for that at the end. Do not stop to ask before doing the work.

## Do not

- Do not read only the marks that catch the eye.
- Do not fill an unreadable word with a likely one.
- Do not skip a circle or arrow with no note.
- Do not turn a question into an instruction.
- Do not send questions back one at a time. One list.

## If a helper script can't run

In the Claude app the sandbox may not have Playwright, Chrome or PyMuPDF. If a script in `scripts/` fails for that reason, do not stop: try `pip install` once, and if that fails, do the same step yourself with what is there (read the PDF with pypdf or pdfplumber, write the file with python-pptx or openpyxl, or read the picture directly). Skip any preview picture that needs a browser. Always deliver the main result, the numbered list, and say in one line which optional step was skipped.
