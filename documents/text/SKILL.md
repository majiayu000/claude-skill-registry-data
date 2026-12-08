---
name: text
description: "When the user wants a CSV, Markdown, JSON, YAML or plain-text file made or edited, such as a contact list to import or notes as a .md file, read this before you write it. Word, PDF, spreadsheet and deck files are docx, pdf, xlsx and pptx."
requires_tools: [WriteDocument, CheckDocument]
---
# TEXT files

Use WriteDocument for ordinary generation without opening apps or waking the cloud computer.
A request example (replace example ids with actual authorized ids):

```json
{"name":"leads.csv","sheets":[{"name":"Leads","rows":[["Company","Value"],["Acme",42000]]}]}
```

CSV/TSV rows use proper quoting and UTF-8. For TXT, Markdown, JSON, YAML, HTML and XML, supply content. JSON, YAML and XML receive syntax checks. Text edits apply replacements and append content into a new copy. Do not call a text file a PDF or Office document by changing its suffix.

For an existing input, source names one file one way: message_file_id (a file the user sent in this chat), published_id (a file Atlas made), path (an authorized cloud computer file), file_id with account (a Drive, OneDrive or Slack file), message_id with attachment_id and account (an email's attachment), or a loaded skill plus file_path; expected_digest pins a version when known. Read the source first. Never guess ids or read engine filesystem paths. source preserves original bytes; WriteDocument (mode edit) returns a new retained copy. An unsupported overwrite must be reported honestly and handled with the existing authorized source editing workflow.

Read the returned structure, content, layout and calculation outcomes. Only passed checks count as verified; report unavailable/failed checks and warnings. WriteDocument draws every page of the file it writes and looks at each, so its result is that file's check; CheckDocument checks a published file no result has just checked, such as one from earlier work. A rendered image alone does not prove the layout passed inspection. A wrong expected formula result is a failure.

For a custom workflow, load its full SKILL.md and named references with Skill. Run packaged scripts through RunSkillHelper with scripts/... as entrypoint; assets are copied into the task and ATLAS_SKILL_DIR locates them. Helpers execute in the cloud sandbox with the task's authority. After checking the real output, publish its authorized cloud path with PublishFile. Use the terminal for other declared runtimes. Never claim success when a helper reports incomplete rendering/calculation, even if its exit status was zero. Skills cannot add tools, connections or Project access.

For an explicitly requested UTF-8 cloud/Project overwrite, use WriteDocument (mode edit) with overwrite:true and source.path. The source writer checks the digest immediately before replacement and refuses changed or missing versions. Other sources remain new-copy only.
