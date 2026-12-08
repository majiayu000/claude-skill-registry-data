---
name: pptx
description: "Use it any time a .pptx file is involved as input or output: read, edit, combine or split presentations, decks and slides, and how WriteDocument writes a deck: each slide on one of the deck's layouts, with tables, charts and speaker notes, every slide checked. For a new deck, or a change the user wants to a deck's slides, read the slides skill first. Trigger on deck, slides, presentation, PPT, PowerPoint, or a .pptx filename."
requires_tools: [WriteDocument, CheckDocument]
---
# PPTX files

A new deck, or a change the user wants to a deck's slides, follows the `slides` skill: the outline and the look are settled with the user in the chat, and a knowledgeWork Subagent builds the slides by the `slides-executor` skill. This skill is how WriteDocument writes and checks the deck.

## Making and editing a deck

Use WriteDocument for ordinary generation without opening apps or waking the cloud computer.
A request example (replace example ids with actual authorized ids):

```json
{"name":"proposal.pptx","source":{"skill":"pptx","file_path":"templates/light.pptx"},"slides":[
 {"layout":"Title Slide","title":"Acme proposal","body":["Prepared for Dana Reyes, 4 Nov"]},
 {"layout":"Two Content","title":"Two weeks to live","body":["Week 1: connect the CRM"],"placeholders":[["Week 2: train the team"]],"notes":"Source: Acme kickoff call, 28 Oct"},
 {"layout":"Title Only","title":"Pipeline doubled after rollout","chart":{"kind":"column","categories":["Q2","Q3"],"series":[{"name":"Pipeline ($k)","values":[410,820]}]}}]}
```

Each slide goes on one of the deck's layouts, named in `layout`; every WriteDocument result for a deck lists them in `layouts`, each with its placeholders besides its title by role and side, such as `left heading` or `right body` (the two templates of this skill have `Title Slide`, `Title and Content`, `Section Header`, `Two Content`, `Comparison`, `Title Only`, `Content with Caption` and more). `body` fills the layout's first placeholder and `placeholders` its next ones, in that order; a heading takes one short line, and a placeholder left empty (`[]`) is taken off the slide. A `table` (rows, header first) or a `chart` (column, bar, line or pie, one value per category in each series) goes in the first body placeholder left empty, never a heading: one per slide. A layout's picture placeholder (the layout says `picture: true`, such as `Picture with Caption`) takes no text: it holds the slide's `picture`, the id of a picture the user sent in the chat (the file_id its message names; a PNG, JPEG, GIF, WebP or HEIC) or one Atlas made (its published_id, such as GenerateImage's), cropped to fill it. A slide holds one picture; WriteDocument refuses one on a layout without a picture placeholder, and on a storyboard, which names it in a line instead. Given no picture, the placeholder stays on the slide, empty: the slot the user puts their own picture in. On a layout with no placeholder besides its title, such as `Title Only`, it goes under the title, with at most two `body` lines under it. `notes` are the slide's speaker notes, where the sources of its facts go. A deck's text takes its sizes from its layouts: leave `font_size` out, which is for PDF and Word only.

A deck written in mode create from a deck (give `mode` `create`, since a file as source means an edit) keeps that deck's layouts, colours, fonts and logos, not its slides: this is how a deck is written from the user's template deck, and how a deck Atlas made is written again with changed slides (CheckDocument gives a deck's slides back as its `source`). An edit (mode edit) changes the deck's text with replacements; slides given to an edit are added at the end of a deck someone else made. For detailed shape positioning or pictures on a slide, use an appropriate supplied helper. PPT uses genuine legacy conversion.

A deck you make stays in Atlas: the user opens it from its file card and Download saves it to their Mac. Set save_to_drive only when they asked for it in their Google Drive or OneDrive (in words, or in the routine's own instructions); then say where it went, as the result tells you, and a later change edits that same file there, as the result says how.

For an existing input, source names one file one way: message_file_id (a file the user sent in this chat), published_id (a file Atlas made), path (an authorized cloud computer file), file_id with account (a Drive, OneDrive or Slack file), message_id with attachment_id and account (an email's attachment), or a loaded skill plus file_path; expected_digest pins a version when known. Read the source first. Never guess ids or read engine filesystem paths. source preserves original bytes; WriteDocument (mode edit) returns a new retained copy. An unsupported overwrite must be reported honestly and handled with the existing authorized source editing workflow.

Read the returned structure, content, layout and calculation outcomes. Only passed checks count as verified; report unavailable/failed checks and warnings. WriteDocument draws every page of the file it writes and looks at each, so its result is that file's check; CheckDocument checks a published file no result has just checked, such as one from earlier work. A rendered image alone does not prove the layout passed inspection. A wrong expected formula result is a failure.

For a custom workflow, load its full SKILL.md and named references with Skill. Run packaged scripts through RunSkillHelper with scripts/... as entrypoint; assets are copied into the task and ATLAS_SKILL_DIR locates them. Helpers execute in the cloud sandbox with the task's authority. After checking the real output, publish its authorized cloud path with PublishFile. Use the terminal for other declared runtimes. Never claim success when a helper reports incomplete rendering/calculation, even if its exit status was zero. Skills cannot add tools, connections or Project access.

## A deck a script made

A deck WriteDocument made needs none of this: its result is its check. This section is only for a deck made by a python-pptx script run on the cloud computer (a skill's helper through RunSkillHelper, or your own script with Shell). Without a cloud computer there is no terminal and no such deck: make the deck with WriteDocument instead, and never write a test deck to find out.

A deck made with python-pptx can render correctly in LibreOffice and still trigger PowerPoint's repair dialog or fail to import into Google Slides. Run this on every deck a script made before handing it over:

1. Round-trip: convert the saved file through LibreOffice headless to pptx again (`soffice --headless --convert-to pptx --outdir <dir> <file>`) with Shell on the cloud computer. Use the converted file as the deliverable.
2. Verify: reopen the converted file with python-pptx and check the slide count, that every slide has its title, and that images and charts are still present. Check the first and last slide with CheckDocument.
3. If the customer uses Google Slides, say in the delivery note that the file imports via File, Import slides, and that charts arrive as images if native chart import fails.
4. Deliver the converted pptx, and a PDF export from the same LibreOffice run when the user asked for one.

Never deliver the pre-round-trip file. If LibreOffice is unavailable, say so plainly and deliver the raw pptx with a warning about PowerPoint's repair dialog rather than silently skipping the step. Keep the brand fonts; substitute only when a font is missing on the machine and say which one was swapped.
