---
name: technical-architecture-writing
description: |
  Write clear, research-paper-grade technical architecture documents modeled on Apple
  and NVIDIA engineering whitepapers. Enforces progressive bottom-up explanations,
  short complete sentences, zero slang or jargon, zero code blocks inside prose,
  zero arbitrary bold emphasis, footnote definitions for technical terms, and mixed
  Mermaid and custom SVG diagrams with numbered step-by-step explanations. Always pair
  with the humanizer skill before finalizing any document.
---

# Technical architecture document writing standard

Use this skill whenever creating or revising architecture papers, design specifications, or deep technical documentation in this project (especially under `docs/`).

## Editorial standard and tone

Write in the tradition of Apple Platform Security whitepapers and NVIDIA GPU architecture whitepapers. The voice is calm, precise, concrete, and unhurried.

1. **Assume zero prior background.** Build every concept from small primitives up to system-level mechanisms. Before introducing a higher-level subsystem, explain the lower-level operating system concept it rests on.
2. **Use industry-standard terms and plain common sense only.** Ban internet slang, workplace buzzwords, and informal metaphors (for example: no "深坑", "踩坑", "破局", "抓手", "赋能", "拉齐", "闭环", "阅后即焚", "神器", "天花板"). Use standard engineering terms such as "技术约束", "已知限制", "架构权衡", "临时沙盒", "持久化沙盒", and "故障恢复策略".
3. **Write short, complete sentences.** Avoid multi-clause run-on sentences and nested subordinate clauses. Split complex thoughts into two or three clear, self-contained sentences.
4. **Never chain terms with middle dots (`X · Y · Z`).** Anywhere in prose, headings, tables, or diagram labels, strictly forbid `A · B · C` or `X · Y` dot-chained fragments. Either keep a single crisp term/label or write a complete grammatical sentence.
5. **Write cohesive prose, not bullet-point sprawl.** Explain mechanisms in well-structured paragraphs with complete sentences. Reserve lists only for genuinely sequential steps (such as numbered diagram explanations) or brief enumerations that cannot read naturally as prose.
6. **Apply the Humanizer skill.** Before finishing any document, run a full review against `.claude/skills/humanizer/SKILL.md`: remove "not X but Y" staging, one-line dramatic closers, forced triads, em-dash overuse, inflated claims, decorative headings, and chatbot residue.

## Strict formatting rules

1. **No code blocks in prose.** Do not embed fenced code blocks (JSON snippets, registry dumps, C# fragments, XML files, or shell commands) inside document paragraphs. Express configuration fields, schemas, registry paths, API inventories, and comparisons using structured Markdown tables, Mermaid diagrams, or SVG figures.
2. **No arbitrary bolding inside paragraphs.** Do not scatter bold emphasis across words or phrases inside body paragraphs, and do not start list items with bold-label-plus-colon patterns. Keep body typography calm and uniform.
3. **Define every technical proper noun with a Markdown footnote.** On the first occurrence of every specialized acronym, Windows API, protocol, file format, or architecture term (such as Hypervisor, HCS, HCN, VHDX, HvSocket, VMBus, RAIL, RDPEGFX, GPU-PV, WDDM, WinFsp, Plan 9, Native AOT, Mica, Fluent Design), attach a Markdown footnote (`[^term]`) and collect clear, beginner-accessible definitions in the footnotes section at the end of the document.
4. **Focus on system design, never code implementation.** Explain architectural boundaries, data flow, lifecycle guarantees, and security models rather than enumerating internal C# class names, Win32 function signatures, CLI flags, or hardcoded thresholds.
5. **Markdown primary deliverable and multi-language sync rule.** Maintain bilingual pairs (`*.md` English default + `*.zh-CN.md` Simplified Chinese, with matching per-language SVGs and a top-left language switcher). Code, `docs/`, and `README*.md` may temporarily diverge during rapid feature work, but whenever a documentation or README update is made (or before a release), audit and synchronize every affected document, README, and language variant together.

## Diagramming and visual explanation rules

Mix **Mermaid diagrams** and **custom SVG diagrams** according to which medium communicates each structure most clearly:

- **Use custom SVG diagrams** (saved in `docs/assets/` and embedded via relative Markdown image links) for layered system architectures, storage disk chains, host-to-guest isolation boundaries, network packet topologies, and desktop UI structural wireframes.
- **Use Mermaid diagrams** inline in Markdown for temporal message sequences, process lifecycle state machines, and branching decision workflows.

### SVG visual design discipline (Apple whitepaper style)

- Follow Apple Platform Security and hardware architecture whitepaper aesthetics: clean flat geometry, generous whitespace, strict grid alignment, and zero drop shadows or decorative gradients.
- Restrict the palette to a monochrome neutral hierarchy (`#FFFFFF` canvas, `#F5F5F7` zone fills, `#D2D2D7` hairline strokes, `#1D1D1F` primary ink, `#6E6E73` secondary ink) plus at most ONE restrained accent color (`#0071E3` for the primary active path or focal component; dark graphite `#1D1D1F` for emphasized core layers). Never mix multiple bright pastel fills on one canvas.
- Let layout speak for itself: keep text inside SVG shapes minimal. Each component box holds only its short name and at most one brief identifier (such as a DLL name, protocol name, or port). Never cram explanatory sentences or bullet lists inside diagram boxes; place all detailed explanation in the numbered prose below the figure.
- Keep fixed `viewBox` dimensions with generous padding so labels never crowd box borders or collide with arrows.
- Embed crisp monochrome or single-accent numbered markers (`1`, `2`, `3`, ...) directly inside each SVG diagram to anchor the reader's eye along the architectural path.

### Mandatory numbered explanation for every figure

Every single diagram, whether Mermaid or SVG, must be immediately followed by a concise numbered explanation corresponding to the labeled stages or components (`1.`, `2.`, `3.`, ...). Each numbered step must be written as complete, plain-language sentences explaining what happens at that stage and why it exists.

## Final review checklist

Before finishing any document, verify every item below:

- [ ] Zero fenced code blocks anywhere in the Markdown body (only `mermaid` fences are permitted).
- [ ] Zero arbitrary bold emphasis (`**...**`) inside body paragraphs.
- [ ] Zero slang, buzzwords, or non-standard metaphors.
- [ ] Zero long convoluted run-on sentences; prose flows in complete paragraphs rather than bullet sprawl.
- [ ] Every specialized technical term has a clear footnote on first mention.
- [ ] Every Mermaid and SVG diagram has numbered markers and a matching numbered explanation immediately beneath it.
- [ ] Full pass against `.claude/skills/humanizer/SKILL.md` completed (including removing em-dashes `—` in prose and eliminating staging/inflation/triads).
