---
name: human-report
description: Format scannable human-facing Markdown session artifacts and brief chat links.
disable-model-invocation: true
---

- **Artifact storage.** Write to the platform's native session artifact directory as snake_case `<skill_snake>_<slug>.md` (with an optional kind or round suffix when required, or `<topic>.md` on direct use). Keep repository files and `.scratch/` notes out of the artifact body except as links.
- **Planning-mode outline.** When exiting read-only planning mode to write an artifact, pass a compact structured outline (decisions, options, recommendations, evidence links) so execution mode drafts and writes the Markdown once.
- **Scannable Markdown.**
  - Lead with the headline verdict, answer, or decision gate in 2 to 3 plain sentences.
  - Target <=7 items per table or section (link deeper lists in `.scratch/` or defer overflow).
  - Use `**Next:** <single reply or command>` for required reader action and `**Recommended:** <choice>` for defaults.
  - Split dense paragraphs or bullets (>400 chars), omit empty optional sections, and state each metadata item once.
  - Use compact GFM tables for comparisons, statuses, and inventories; use GFM alerts sparingly and never nested or stacked.
  - Use numbered checklists (`1. **Short check.** Action and expected result.`) instead of GFM task lists (`- [ ]`) for manual checks.
  - Reference issues and pull requests as `[#123 Short title](url)` or `[PR #123 Short title](url)` on first mention per section, then `#123` or `PR #123`; never use bare numbers without titles or links.
  - Include at most one compact Mermaid diagram (`flowchart TD`, `flowchart LR`, `sequenceDiagram`, `stateDiagram-v2`, or `classDiagram`) when visual flow beats prose, capped at 10 nodes with quoted 2 to 5 word labels (tracker prefixes like `#123 Short title` are allowed; no flags, paths, code symbols, or HTML tags; never fall back to ASCII boxes).
  - Keep raw dumps, diffs, traces, payloads, linked artifact lists, and long file lists out of main prose; put linked artifacts and optional proof inside at most one collapsed `<details>` block at the end.
- **Chat delivery.** Post only a clickable link to the artifact and 1 to 2 plain sentences stating the headline verdict or next action. Never restate tables, bullets, questions, or options from the artifact in chat.

## Notes

- Apply [unslop](../unslop/SKILL.md) to all prose, keeping tracker identifiers and version strings (`#123`, `PR #123`, `v1.2`) intact.
- Calling skill templates or format rules take precedence over these defaults.
