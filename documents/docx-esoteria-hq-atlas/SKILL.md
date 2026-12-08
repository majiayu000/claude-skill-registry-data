---
name: docx
description: "Before any Word document work, read this. Read it before you start a knowledgeWork Task for one. Use it any time a .docx file is involved as input or output: create, read or edit Word documents such as reports, proposals, memos, letters and one-pagers, from scratch or from a supplied template. Trigger on Word doc, Word document, .docx, or a document the user will print, send or attach as a file."
requires_tools: [WriteDocument, CheckDocument]
---
# DOCX files

Use WriteDocument for ordinary generation without opening apps or waking the cloud computer.
A request example (replace example ids with actual authorized ids):

```json
{"name":"proposal.docx","source":{"published_id":"published-template-id"},"replacements":{"{{customer}}":"Acme"},"blocks":[{"text":"Annual price: 42000"}]}
```

Word preserves existing paragraphs, tables and styles, replaces text within runs (body, tables, headers and footers) and appends new content. A replacement changes every place the text appears or nothing: if any place spans styled runs, the edit is refused rather than flattening styles, and the finished file is read back to confirm the old text is gone. For tracked changes or complex layout edits, use a suitable supplied helper. DOC outputs are genuinely converted through LibreOffice; prefer editable DOCX unless DOC was requested.

A document you make stays in Atlas: the user opens it from its file card and Download saves it to their Mac. Set save_to_drive only when they asked for it in their Google Drive or OneDrive (in words, or in the routine's own instructions); then say where it went, as the result tells you, and a later change edits that same file there, as the result says how.

For an existing input, source names one file one way: message_file_id (a file the user sent in this chat), published_id (a file Atlas made), path (an authorized cloud computer file), file_id with account (a Drive, OneDrive or Slack file), message_id with attachment_id and account (an email's attachment), or a loaded skill plus file_path; expected_digest pins a version when known. Read the source first. Never guess ids or read engine filesystem paths. source preserves original bytes; WriteDocument (mode edit) returns a new retained copy. An unsupported overwrite must be reported honestly and handled with the existing authorized source editing workflow.

Read the returned structure, content, layout and calculation outcomes. Only passed checks count as verified; report unavailable/failed checks and warnings. WriteDocument draws every page of the file it writes and looks at each, so its result is that file's check; CheckDocument checks a published file no result has just checked, such as one from earlier work. A rendered image alone does not prove the layout passed inspection. A wrong expected formula result is a failure.

For a custom workflow, load its full SKILL.md and named references with Skill. Run packaged scripts through RunSkillHelper with scripts/... as entrypoint; assets are copied into the task and ATLAS_SKILL_DIR locates them. Helpers execute in the cloud sandbox with the task's authority. After checking the real output, publish its authorized cloud path with PublishFile. Use the terminal for other declared runtimes. Never claim success when a helper reports incomplete rendering/calculation, even if its exit status was zero. Skills cannot add tools, connections or Project access.
