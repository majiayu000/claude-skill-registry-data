---
name: pdf
description: "Before making or changing a PDF, read this. Read it before you start a knowledgeWork Task for one. Use it any time a PDF is the output: create or append PDF reports, proposals and one-pagers to print or share. Trigger on PDF or a .pdf filename."
requires_tools: [WriteDocument, CheckDocument]
---
# PDF files

Use WriteDocument for ordinary generation without opening apps or waking the cloud computer.
A request example (replace example ids with actual authorized ids):

```json
{"name":"proposal.pdf","title":"Acme proposal","blocks":[{"kind":"heading","text":"Offer"},{"text":"Annual price: 42000"},{"kind":"table","rows":[["Item","Price"],["Seats","42000"]]}]}
```

PDF supports structured paragraphs, headings, tables, images and page breaks. Edits append pages to an existing PDF; existing text replacement requires a PDF-specific helper. The tool refuses unsupported edits. Use mode "convert" with an authorized Word/slide source to produce an actual PDF.

For an existing input, source names one file one way: message_file_id (a file the user sent in this chat), published_id (a file Atlas made), path (an authorized cloud computer file), file_id with account (a Drive, OneDrive or Slack file), message_id with attachment_id and account (an email's attachment), or a loaded skill plus file_path; expected_digest pins a version when known. Read the source first. Never guess ids or read engine filesystem paths. source preserves original bytes; WriteDocument (mode edit) returns a new retained copy. An unsupported overwrite must be reported honestly and handled with the existing authorized source editing workflow.

Read the returned structure, content, layout and calculation outcomes. Only passed checks count as verified; report unavailable/failed checks and warnings. WriteDocument draws every page of the file it writes and looks at each, so its result is that file's check; CheckDocument checks a published file no result has just checked, such as one from earlier work. A rendered image alone does not prove the layout passed inspection. A wrong expected formula result is a failure.

For a custom workflow, load its full SKILL.md and named references with Skill. Run packaged scripts through RunSkillHelper with scripts/... as entrypoint; assets are copied into the task and ATLAS_SKILL_DIR locates them. Helpers execute in the cloud sandbox with the task's authority. After checking the real output, publish its authorized cloud path with PublishFile. Use the terminal for other declared runtimes. Never claim success when a helper reports incomplete rendering/calculation, even if its exit status was zero. Skills cannot add tools, connections or Project access.
