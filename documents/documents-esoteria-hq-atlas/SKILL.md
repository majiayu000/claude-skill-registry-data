---
name: documents
description: "When the user asks you to read, summarize, review, write or revise a document, report, PDF, spreadsheet or deck, or to pull facts from files they shared, read this before you open or make the file; it picks the format and ties each finding to its page. The docx, pdf, xlsx, pptx and text skills give each format's steps."
---

# Documents

## Find the file and choose the format

- Start from the user's question or audience. Find the existing file before making another copy, and keep its format, comments and collaboration features when the task depends on them.

- Choose the format for what the reader will do with it. Word suits text someone will keep editing, PDF a fixed layout for printing or sharing, a spreadsheet numbers people will change, a deck a story told slide by slide, and Markdown text that needs easy revision or pasting elsewhere.

- Use `WriteDocument` for a new file and `WriteDocument` (mode edit) to revise one. `WriteDocument` builds the file from structured content (headings, paragraphs, tables and images; sheets with formulas; slides of a title and bullets) and checks it. A file it makes is shown in the chat, and a spreadsheet, document or deck also goes into the user's drive. Its result is that file's check: it draws every page and looks at each. Use `SearchPublishedFiles` to find a file Atlas made and `CheckDocument` to look at the rendered pages of one no result has just checked.

- Each format's skill gives `WriteDocument`'s request shape: Word documents (the `docx` skill, with `document/GUIDE.md` as a reference), PDFs (the `pdf` skill, with `pdf/GUIDE.md`), spreadsheets (the `xlsx` skill, with `spreadsheet/GUIDE.md`), presentations (the `pptx` skill, with `presentation/GUIDE.md`) or Markdown (the `text` skill, with `markdown/GUIDE.md`). Read a guide yourself when you need its rules to plan or explain a file.

- For a layout `WriteDocument` can't express, write a generator script in the terminal as the format's GUIDE describes, check the output, then keep it with `PublishFile` and put `MEDIA:<path>` on its own line.

## Read with evidence

- Work from extracted text with source locations instead of loading a whole document at once. [Extract document evidence](references/pipelines.md) covers the bundled PDF, DOCX and XLSX extractors and how to cite their output.

- Split a long, multi-file or high-stakes review between a coordinator and extraction tasks, as [Review several documents](references/orchestration.md) describes.

- Tie every quotation and finding to a file and its page, section, slide or cell. Inspect rendered pages when scans, charts or layout affect the answer.

- A failed extraction does not mean the source lacks the information. Say which parts could not be read.

## Write and revise

- Lead with the point the reader needs. Use headings that explain the structure, concrete language and claims the evidence supports. Keep assumptions and recommendations apart from source facts.

- When editing, preserve the user's meaning, wording and requested scope. Keep formulas, sheet names, slide order and other structure unless changing them is the request.

- Keep an editable source for every file so later revisions start from it rather than from a rendered copy.

## When sources disagree

- Before adding facts to a deck, plan or tracker, read what email, Slack and Notion say about them. Email is most accurate for dates, pricing, commitments and partner replies; prefer the latest message in the thread. Slack carries decisions, internal alignment and open asks; Notion, meeting notes, goals and planning notes.

- If sources disagree, email wins for factual commitments (dates, dollars, seats, contract language). Use Slack and Notion for context, framing and open questions, and call out the conflict to the user.

- When the fact is material, give a short overview of what each source said (1 to 3 bullets each), then put the email-backed fact into the deliverable. Never invent dates or partner commitments that aren't in email.

## Check and deliver

- Verify consequential names, numbers, dates, calculations and links against the source. Check the actual output, including its page or slide layout.

- Use `WriteDocument`'s `convert` mode for supported exports. Return the finished artifact or file.

- Sharing beyond this conversation is a separate action: attach the file with `DraftExternalMessage`, or share a Drive or OneDrive file through `RunGoogleMethod` or `RunMicrosoftMethod`.

## Available connectors

- Google Docs (the `using-google` skill) for reading and editing the user's documents in place.

- Google Drive (the `using-google` skill) for finding the user's files and saving finished ones.

- Google Sheets (the `using-google` skill) for editing a live workbook without replacing it.

- Google Slides (the `google-slides` skill, through the `using-google` skill) for reading a deck or putting a finished deck into Google Slides.

- Canva (the `using-canva` skill) for designed layouts, brand templates and exports in the user's Canva account.

- Use `GetDynamicTools` to find other connectors and `Skill` to find related skills.

- If nothing here fits, offer an app on the Connectors page with `AskToConnect`; a hosted MCP server the user finds, they add on the Connectors page under Custom MCP connections (the `using-custom-mcp` skill).

### When available

- These connectors depend on the user's channel or devices. `GetDynamicTools` shows which ones this session has.

- Studocu (the `using-studocu` skill (missing)) for the user's study materials and study projects.

- Gamma (the `using-gamma` skill) for generating and exporting presentations and documents in Gamma.

## Websites

- [Microsoft 365](https://www.microsoft365.com/) for Word, Excel and PowerPoint files whose comments, tracked changes or macros must survive. Use a computerUse Subagent through Task in the user's signed-in account, name the exact file and the change, and have the task report what it saved.

- [Overleaf](https://www.overleaf.com/) for an existing LaTeX project the user keeps there.

- [Adobe Acrobat online](https://www.adobe.com/acrobat/online.html) for a PDF operation the local tools cannot do, only when uploading the file to Adobe fits the user's request.

## Alternatives for better results

- A short memo, a checklist or a few annotated pages often answer the question better than a long report.

- Edit a cloud document in its own app when downloading and rebuilding it would lose comments, tracked changes or live formulas.

- A local file is a complete option when the user does not want to connect an account.
