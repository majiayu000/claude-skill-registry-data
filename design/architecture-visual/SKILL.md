---
name: architecture-visual
description: Structure technical proposals, system architecture designs, and deep-dive reports using Mermaid diagrams, comparison tables, GitHub Alerts, and exact file-line citations. Use when writing design docs, RFCs, or explaining complex multi-module flows.
---

# Architecture & Technical Design Documents

Use this skill when producing technical architecture proposals, refactoring plans, RFCs, or codebase deep-dive reports.

## Document Structure

0. **Long Design Docs as Artifacts (`.laji/artifacts/`)**:
   - When producing a full architecture design, RFC, or multi-phase implementation plan (> ~40 lines), write it to `.laji/artifacts/<topic>.md` (include `executable: true` in YAML front-matter if ready for `Proceed`) and link it in chat (e.g., `[topic.md](.laji/artifacts/topic.md)`).
   - **After creating or updating the Artifact, do NOT re-summarize its contents in chat** — only point the user to the link and highlight key open questions or decisions that need their input.
1. **Executive Summary & Key Trade-offs First**:
   - Lead with the conclusion, recommended option, and core trade-offs in 3-5 bullets or a comparison table before diving into implementation details.
2. **Information Layering with Alerts**:
   - Use GitHub-style Alerts (`> [!NOTE]`, `> [!TIP]`, `> [!IMPORTANT]`, `> [!WARNING]`, `> [!CAUTION]`) for critical risks or breaking changes only: **at most 2–3 short alerts (1–3 lines each)** per document, and never nest or stack consecutive alerts.
3. **Visualizing Flows & Boundaries**:
   - Use standard `mermaid` fenced blocks (`flowchart TD`/`LR`, `sequenceDiagram`, `stateDiagram-v2`, `classDiagram`, `erDiagram`) when explaining multi-component interactions, state machines, or data ownership.
   - Quote node labels containing parentheses or brackets (e.g. `id["Label (Detail)"]`) and avoid raw HTML tags inside Mermaid labels so diagrams render reliably.
   - Use GFM tables when comparing 2+ options across shared dimensions (complexity, latency, risk, migration cost).
   - Use ````carousel` blocks (separating slides with `<!-- slide -->`) when presenting before/after comparisons, multi-step walkthroughs, or alternative UI/code snapshots side-by-side in a compact card.
4. **Traceability & Grounding**:
   - Every referenced file or symbol must be verified via `builtin:grep` or `builtin:read_file` in this session.
   - Link referenced code with clickable `file:///abs/path#L10-L25` ranges (or workspace-relative paths) so the reader can jump straight to the source.
   - Explicitly distinguish verified facts from inferred behavior; never invent unverified APIs, line numbers, or test results.
