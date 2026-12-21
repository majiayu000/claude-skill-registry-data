---
name: settings
description: Opens a popup with the CatKit settings of this project, so you pick what to change instead of reading a list.
disable-model-invocation: true
argument-hint: "[setting value]"
---

Request: $ARGUMENTS

The settings come from `node "${CLAUDE_PLUGIN_ROOT}/scripts/settings.mjs"`; never invent one or edit the files by hand.

**Do not print a table or a list of settings.** The owner chooses in a popup. Your first action, before any text, is to load
the question tool with ToolSearch (`select:AskUserQuestion`) if it is not already available.

With a request naming a setting and a value: run `set <key> <value>` without `--apply`, say in a line what changes and
where, and after a yes run it with `--apply`. Otherwise:

1. Run `settings.mjs menu all` **once**. It prints every popup as JSON: `root` (the areas) and, for each area, its pages in
   order. From now on run no command until the end, so nothing asks for approval between two popups.
2. Call the question tool with `root.questions`, unchanged. The answer names an area.
3. Call it with the first page of that area (`groups["<area>"][0].questions`), unchanged. Each page has up to 3 setting
   questions (`keys`, in order) and a last question, "Go to", that has no key. Keep each setting answer you get in a list of
   `{key, answer}` (a later answer for the same key replaces the earlier; "Keep current" adds nothing). Then follow "Go to":
   **Next page** and **Previous page** show that page of the same area; **Back to areas** goes to step 2 (answers so far are
   kept); **Save and finish** goes to step 4.
4. Save the list in one run: `settings.mjs answers` with the JSON list on standard input (a quoted heredoc, so quotes in
   an answer are safe). It reports each setting in a line; say each result in one line. If one fails, show its reason and go
   on. Choosing in the popup is the yes.

If the owner closes a popup (Escape), stop: save the answers collected on earlier pages, not those of the page that was open,
and say so. Never save one setting at a time.

Say where a change lives: a setting that is a fact goes into `CLAUDE.md`, which the whole team gets once committed (you
never commit); session notes stay on this computer. If saving notes as local reports files that are already committed, ask
separately before running the `git rm --cached` command it prints. `fable` may need paid usage credits.

If the question tool is missing or the run is not interactive, run `settings.mjs` without arguments, show that list and stop.
