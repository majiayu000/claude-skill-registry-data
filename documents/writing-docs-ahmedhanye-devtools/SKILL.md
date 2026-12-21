---
name: writing-docs
description: "Write, organize, and update Engineering Docs. Use when writing, restructuring, or syncing contributor guides, READMEs, architecture, standards, testing, review, or security documentation."
---

- **Scope and shared skills.** Author contributor-facing Engineering Docs across root `*.md` hubs, `docs/**`, and workspace READMEs. Apply [unslop](../unslop/SKILL.md) to all prose, follow [domain-modeling](../domain-modeling/SKILL.md) for `GLOSSARY.md` and `docs/adr/`, and read [references/repo-layout.md](references/repo-layout.md) when organizing Engineering Docs from scratch or restructuring repository hubs.
- **Human-first contributor prose.** Write so humans and coding agents follow identical procedures. Omit agent-harness mechanics (`subagent`, `coordinator`, `prompt`, `token`, `turn`, `.scratch/`) and execution-control directives; keep orchestration rules in `.agents/`.
- **Authoring rules.**
  - **Lead with a summary.** Open every guide with one or two sentences stating what it covers and when it applies, then front-load decision tables and commands before rationale.
  - **Verify against live sources.** Read live source files, manifests, configs, and CLI `--help` output before drafting. Ban volatile literals such as patch versions, hardcoded check counts, or terminal directory trees.
  - **Keep one source of truth.** Record each contract, table, or diagram once and link elsewhere. Point to repository-relative paths (`path/to/file.ext#L10-L25`), exported symbols (`ClassName.method`), and live config files instead of pasting files; keep inline snippets to 5 to 12 lines.
  - **Use canonical vocabulary.** Reuse exact terms from `GLOSSARY.md` and replace `_Avoid_` synonyms. Reserve Title Case for glossary terms and proper nouns.
- **Structure and hygiene.**
  - **Keep root hubs thin.** Root `*.md` files act as hub-and-spoke maps with core invariants and a `When to read` table linking `docs/**` topic guides. Leave zero orphan files under `docs/**`.
  - **Co-locate and split cleanly.** Group a contract's rules and edge cases under one searchable heading; split past ~150 lines or when workflows diverge. Update every incoming link and `#heading` anchor on rename, split, move, or delete.
- **Visuals and structured data.**
  - Put CLI commands, flags, env vars, folder responsibilities, status codes, schemas, and matrices in Markdown tables.
  - Use language-tagged fenced code blocks, task lists (`- [ ]`, `- [x]`), `#heading` anchors, footnotes for secondary citations, `<details>` only for optional reference details, and GFM alerts sparingly (never nested or stacked).
  - Use Mermaid (`flowchart`, `sequenceDiagram`, `stateDiagram-v2`) capped at 10 nodes with quoted labels for special characters (`()`, `[]`, `/`, `:`), and never duplicate a diagram across files.
- **Verification.** Verify every fact, flag, default, path, symbol, link, and `#heading` anchor against live files, then run the repository docs linter and Markdown formatter from project manifests until all exit `0`.
