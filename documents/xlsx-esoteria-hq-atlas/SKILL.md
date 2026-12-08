---
name: xlsx
description: "Before any spreadsheet work, read this. Read it before you start a knowledgeWork Task for one. Use it any time a spreadsheet is involved as input or output: create, read or edit .xlsx workbooks, with formulas, calculated comparisons and tables. Trigger on spreadsheet, sheet, Excel, workbook, or a .xlsx filename."
requires_tools: [WriteDocument, CheckDocument]
---
# XLSX files

Use WriteDocument for ordinary generation without opening apps or waking the cloud computer.
A request example (replace example ids with actual authorized ids):

```json
{"name":"revenue.xlsx","sheets":[{"name":"Revenue","rows":[["Price","Seats","Total"],[120,3,"=A2*B2"]],"expected":{"C2":360},"charts":[{"kind":"bar","range":"A1:C2","position":"E2","title":"Revenue"}]}]}
```

Use rows for new data and cells for explicit updates, for example {"B2":4}. Supply independently known expected cell values. The engine uses LibreOffice for genuine cached calculations and refuses formula errors. Missing recalculation is reported as unavailable. Never patch or invent formula cache values, even when a manually computed total looks right. For a custom cloud workbook, use WriteDocument with mode convert, an output name ending in .xlsx, and source.path naming that workbook; this makes a genuinely recalculated new copy without changing the source. Inspect reports on the retained bytes and does not repair them. Volatile formulas and their dependents have unavailable retained-value comparisons because separate calculations can legitimately differ. Native source conversion/inspection requires a validated XLSX package; legacy or unsupported spreadsheet inputs need an authorized custom conversion workflow, while their original bytes remain downloadable. External/executable formulas and macro templates require a separately authorized custom workflow. Supported charts are bar, line and pie. XLS requires actual legacy conversion; never rename XLSX bytes.

A workbook you make stays in Atlas: the user opens it from its file card and Download saves it to their Mac. Set save_to_drive only when they asked for it in their Google Drive or OneDrive (in words, or in the routine's own instructions); then say where it went, as the result tells you, and a later change edits that same file there, as the result says how.

For an existing input, source names one file one way: message_file_id (a file the user sent in this chat), published_id (a file Atlas made), path (an authorized cloud computer file), file_id with account (a Drive, OneDrive or Slack file), message_id with attachment_id and account (an email's attachment), or a loaded skill plus file_path; expected_digest pins a version when known. Read the source first. Never guess ids or read engine filesystem paths. source preserves original bytes; WriteDocument (mode edit) returns a new retained copy. An unsupported overwrite must be reported honestly and handled with the existing authorized source editing workflow.

Read the returned structure, content, layout and calculation outcomes. Only passed checks count as verified; report unavailable/failed checks and warnings. WriteDocument draws every page of the file it writes and looks at each, so its result is that file's check; CheckDocument checks a published file no result has just checked, such as one from earlier work. A rendered image alone does not prove the layout passed inspection. A wrong expected formula result is a failure.

Keep the workflow bounded. Fix incorrect data, broken formulas and unreadable or missing content. A cosmetic print-layout warning alone does not justify repeatedly generating new workbook versions unless the user requested print-ready output; retain the useful workbook and disclose that warning without claiming its layout passed. Reuse verified research instead of revisiting sources for formatting work. For a new result, choose an unused name with overwrite disabled; inspect the existing target before any requested replacement.

For a custom workflow, load its full SKILL.md and named references with Skill. Run packaged scripts through RunSkillHelper with scripts/... as entrypoint; assets are copied into the task and ATLAS_SKILL_DIR locates them. Helpers execute in the cloud sandbox with the task's authority. After checking the real output, publish its authorized cloud path with PublishFile. Use the terminal for other declared runtimes. Never claim success when a helper reports incomplete rendering/calculation, even if its exit status was zero. Skills cannot add tools, connections or Project access.
