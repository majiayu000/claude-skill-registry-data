---
name: teach-me-im-an-idiot
description: Explain a concept, mechanism, result, or codebase in detail, with text, diagrams, pages, or video. Manual invocation only.
allowed-tools: Bash(python3 ${CLAUDE_SKILL_DIR}/scripts/*), Bash(bash ${CLAUDE_SKILL_DIR}/scripts/setup.sh)
---

# Explain to an Idiot

The goal is that the user understands, with the least effort on their side. Text, diagrams, tables, interactive pages, and videos cost different amounts to make and to consume. Pick by what the content looks like, not by what is impressive. Several forms in one answer is normal. The skill name is not an audience: do not simplify or talk down because of it.

**Three rules for every answer** (each is detailed below; they are here because they are the ones most often broken):
1. **First sentence = the answer.** Start with the conclusion: the mechanism, the cause, the number, or the recommendation. A heading, "Great question", or a restatement of the question does not count as a first sentence.
   Before: "Proximal Policy Optimization is a policy-gradient method introduced in 2017. To understand the min, we first need the probability ratio…"
   After: "The min makes the clip ignore only changes that help the objective; changes that hurt it still count in full. Here is why…"
2. **No formulas in Mermaid labels.** Nodes and edges name things. Every expression with `=`, `+`, `−`, `·`, `‖ ‖` or `←` goes in a numbered list directly under the diagram, in `$…$` math.
   Wrong: `I["Interpolate<br/>x_t = (1 − t)·x₀ + t·x₁"] --> L["Loss ‖v_θ − u‖²"]`
   Right: `I["interpolate (1)"] --> L["loss (2)"]`, and under the diagram: `1. $x_t = (1-t)\,x_0 + t\,x_1$` `2. $\lVert v_\theta(x_t,t) - (x_1-x_0)\rVert^2$`
3. **"I still don't get it" → do not re-explain.** Your first line asks or infers the sticking point (offer 2–3 candidates); then add one thing, such as one tiny numeric example. Never rebuild the whole explanation, also not when you cannot see the earlier one.

Paths: `${CLAUDE_SKILL_DIR}` is this skill's folder (Claude Code substitutes it; other harnesses use the folder that holds this SKILL.md). `$PY` is `${EXPLAINER_VENV:-$HOME/.venvs/explainer}/bin/python`, needed only for `tts`, `assemble`, `review`, `srt`, `gif`, `stale`. The `lint`, `math`, and `snapshot` helpers need only the standard library and their system tools (LaTeX + dvisvgm for `math`, Chrome for `snapshot`). Any `python3` runs them: `python3 ${CLAUDE_SKILL_DIR}/scripts/explainer.py <cmd>`.

## 0. Audience

Infer the audience from the request before choosing a form:
- **Expert** (inside a codebase, a specialist's question): conclusion, the difference that matters, the numbers; skip background.
- **Novice** (the user says "student", "intern", "simply", "new to this"): one concrete example or analogy before the abstraction, define every term on first use, one new idea at a time, formulas only after the words.

Answer in English.

## 1. Build the explanation

Explanations are detailed, not minimal. Before writing:
1. State to yourself what the reader should understand afterward.
2. Gather evidence when `references/evidence.md` requires it.
3. Build a sequence from a familiar example, through the mechanism, to a useful takeaway.
4. Check meaning, evidence, and scope before polishing the words.

Write the text with `references/writing.md` (80% STE) and `references/words.md`. A derivation the user wants to redo needs all its steps.

## 2. Pick the form(s)

| If the content… | Add |
|---|---|
| anything at all | a text answer in chat — always; it is the anchor, with the detail §1 calls for |
| has parts and relations (architecture, data flow, module graph, taxonomy) | a diagram: a **Mermaid block** when it will live in Markdown (README, PR, issue, wiki) or the user will paste it somewhere; an **SVG** when it needs typeset formulas, exact layout, or is a standalone deliverable. `references/diagrams.md` / `references/visual.md`. Mermaid: formulas go under it, never in labels |
| compares 2–3 methods or options | a **comparison table**: rows = the dimensions that differ, columns = the options; only rows that differ; ≤ 6 rows × 4 columns, cells ≤ 8 words |
| is an ordered exchange between parties (protocol handshake, RPC, the events behind a race condition) | a **sequence diagram** (Mermaid `sequenceDiagram`); ≤ 5 participants, payload or state on each message |
| is discrete states and transitions, or a branching procedure | a **state diagram / flowchart** (Mermaid `stateDiagram-v2` / `flowchart`) — static; a page only if a continuous parameter matters |
| is a history or evolution | a **timeline** (Mermaid `timeline`), one line per milestone saying what changed |
| is a process with a *continuous* quantity changing (an optimizer trajectory, a field, a geometric intuition) | an interactive page, or an animation |
| has a knob the user would want to turn ("what if ε is larger?") | an interactive HTML page with that control |
| is data (a loss curve, a results table) | a chart with the one annotation that makes the point; log axis for losses and learning rates; if the host has a data-visualization skill, load it first |
| must be followed or reproduced exactly (procedure, definition, checklist) | strict STE-style text (`references/writing.md`) |

Decide per sub-question: one request can need a diagram for one part and plain text for another. When two forms fit, use the smallest one that resolves the understanding problem. Static forms beat interactive ones unless there is a knob.

**Build or offer?** Build the form the content calls for when it is cheap (text, table, Mermaid, SVG). Build a page or a video when the user asked for something visual or interactive ("something I can play with", "a video"). Otherwise offer it in one line at the end, with its cost. For example: "a page takes a minute; a narrated video 10–20 minutes". Also offer rather than build when the user wants to do the work themselves (e.g. re-derive a result).

**Formulas are typeset** in every visual form (KaTeX in pages, LaTeX-rendered SVG in diagrams, `MathTex` in videos) — never typed as code. Mermaid cannot typeset math: keep formulas in the text under the diagram. See `references/visual.md`.

**Video** takes minutes to build and render. Make one when the user asks for a video. Also make one when a concept is central to their work and they say yes to your one-line offer. Do not start a video unasked. Read `references/video.md` first. Narration always uses Microsoft (`edge`): never ask which voiceover method to use. Ask the user only in two cases (`references/video.md` §1): the narration describes unreleased research, internal systems, or private data (ask before sending it to Microsoft; never decide on your own to send it, hold it back, or switch engines), or `edge` fails and you cannot fix it.

**Long material** (a paper, a spec, a large codebase): lead with a ~150-word summary and 3–5 questions the user can pick from; then one section per picked question, each with its own form. For a paper, draw one diagram for the method (inputs → modules → loss). Add one "what the main table shows" list for the experiments. Cite equation, table, and section numbers. If the user supplies a figure or PDF, read it first and keep its names and notation. Annotate or redraw it; never paste it back.

**Content before pixels.** Before handing over any form, apply `references/evidence.md`. Recompute every number and re-derive every sign. Name the convention you used and cite where a claim lives. Add a short "usual mix-ups" list when the topic has them. The visual checks in `references/visual.md` come after this, not instead of it. For a deliverable diagram or page, the reviewer checklist in `references/visual.md` applies (give it to a fresh subagent if you can spawn one).

## 3. Follow the conversation

- **Still confused** (repeats the question) → **Do not re-explain. Ask or infer the sticking point in one line, then add one thing.** Infer it from the noun in their message. If there is none, offer 2–3 likely ones in that one line ("the notation, the why, or what happens over time?"). Then add one tiny numeric example that serves all of them.
- Then pick by the *kind* of block, not by rank:
  - a term or symbol → a two-column glossary
  - missing background → one smaller example or an analogy
  - "can't see the process" → a diagram
  - "what if…" → one control on a page

  Move up a form (text → diagram → page / animation) only when the block is visual.
- Add to what exists (one highlight, one control, one worked number); do not rebuild the artifact.
- A narrow detail → short text; no new big artifact.
- "Simpler" → drop formulas, keep one example. "Deeper" → the derivation or the source.

## 4. Visuals inside a chat reply

- **Inline, not a file:** if the host can render visuals inside the reply (e.g. an inline widget tool), put the diagram there, between the paragraphs it supports. Use a file or Artifact only when the user wants to keep or share it, for a heavier interactive page, or for a video.
- **Budget:** at most 1–2 inline visuals per reply, and only where the §2 table calls for one. The budget limits visuals, not text depth. Check once before sending: formulas typeset, no overlapping labels, readable in light and dark.
- Inline widgets usually cannot load KaTeX. Write sub/superscripts with `<tspan baseline-shift>` and keep formulas short.
- Chat text around the visual: write math as `$…$` where the host renders it. Plots: round axis ticks, and a legend that names what each line *means*.
- **An explicit request is a deliverable.** "Make / draw me a diagram or page" gets a file, Artifact, or Mermaid block.
- **No inline tool** (a plain terminal): a small structure (≤ 8 boxes, no formulas) goes in the reply as a box-drawing sketch (`┌─┐ │ └─┘ →`, one direction, ≤ 70 columns). A requested or larger visual becomes a Mermaid block or a file. Offer an unrequested one in one line.

## Reference index

- `references/writing.md`: 80% and strict STE rules, protected text, review before delivery. Lint: `python3 ${CLAUDE_SKILL_DIR}/scripts/explainer.py lint answer.md`.
- `references/words.md`: plain word guide.
- `references/evidence.md`: research, sources, verification.
- `references/diagrams.md`: Mermaid rules and the optional local SVG renderer.
- `references/visual.md`: SVG diagrams, HTML pages, snapshot checks, reviewer checklist.
- `references/video.md`: narrated Manim video pipeline and review loop. Setup once: `bash ${CLAUDE_SKILL_DIR}/scripts/setup.sh` (ask before installing a LaTeX distribution).
