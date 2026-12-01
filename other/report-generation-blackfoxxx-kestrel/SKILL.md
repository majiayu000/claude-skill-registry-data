---
name: report-generation
description: "Report generation: assemble findings into a client deliverable"
---

# Report Generation (Editable Content)

This skill stores the **editable content of penetration-test reports** for the generation pipeline of "Report Management" to read. Changes **take effect immediately on the next generation** — no restart or recompilation needed; if any file is missing or corrupted, it automatically falls back to the built-in defaults.

## Structure

- `prompts/report-level.tmpl` — the AI prompt for report-level narrative (background / service outcomes / remediation conclusions / matched test items).
- `prompts/vuln-narrative.tmpl` — the AI prompt for rewriting a single vulnerability (description / reproduction steps / risk / remediation / CVSS).
- `skeleton/<language>/methodology.json` — 2.2 Testing process: `{intro, phases:[{name,desc}]}`.
- `skeleton/<language>/checklist.json` — 2.3 Testing checklist: `[{category,name,desc}]`. Items the AI determines to be matched are rendered as "Failed".
- `skeleton/<language>/tools.json` — 2.4 Testing tools: `[{name,desc}]`.
- `skeleton/<language>/standards.json` — 2.5 Reference standards: `["..."]`.
- `skeleton/<language>/personnel.json` — 2.1 Default values for testers: `[{name,role,contact}]` (if the user fills these in under report settings, those take precedence).

Language directories: `zh-CN` (Simplified Chinese) / `zh-TW` (Traditional Chinese) / `en-US` (English).

## Prompt Template Variables

The prompts are Go `text/template`, using `===USER===` to separate the system and user sections:

- Report level: `{{.Company}}` `{{.Project}}` `{{.Client}}` `{{.FindingsList}}` `{{.LangDirective}}`
- Vulnerability level: `{{.Company}}` `{{.VulnClass}}` `{{.Severity}}` `{{.Summary}}` `{{.PoC}}` `{{.LangDirective}}`

`{{.LangDirective}}` injects the target-language directive (Simplified / Traditional / English), so the prompt itself is language-independent and a single copy is shared across all three languages.
