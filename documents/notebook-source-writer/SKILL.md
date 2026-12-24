---
name: notebook-source-writer
version: 1.3.0
description: Turn a repository into grounded Markdown sources for Gemini Notebook (NotebookLM) video and audio overviews - one idea per doc, pipelines, code and design ideas with path:line citations, provenance labels, glossary, narrative arc, prompt pack and a stdlib validator. Use when asked to build NotebookLM or Gemini Notebook source docs, explain a repo's pipelines or code for learning, or create a repo-to-video source pack.
---

# Notebook Source Writer

Turns a repository into a small corpus of Markdown source documents that teach its pipelines, code and ideas, and that Gemini Notebook (NotebookLM) can turn into a thorough video or audio overview. It produces the corpus and the prompt pack, not the video itself.

NotebookLM answers and cites only from the uploaded sources: a vague source produces a generic video, a grounded corpus a specific one. Source design comes first, prose second.

Related skills: [explainer-designer](../../frontend/explainer-designer/SKILL.md) designs a video scene plan, [narration-writer](../../frontend/narration-writer/SKILL.md) writes controlled narration, [docs-architect](../docs-architect/SKILL.md) owns project docs, [study-artifact-builder](../../academic/study-artifact-builder/SKILL.md) builds an interactive HTML study file. Templates, prompt pack and validator reference are in [RECIPES.md](RECIPES.md); the checker is `scripts/check_corpus.py`.

## 1. Mental model

- **The corpus is the ceiling.** NotebookLM cannot explain a mechanism that no source states, and it will not cite a claim that no source makes. Every fact the video should contain must exist in a doc.
- **One doc, one idea.** One pipeline, one subsystem, one concept or one design decision per doc. NotebookLM chunks, retrieves and cites per doc; a mega-doc produces shallow coverage and vague citations.
- **Each doc stands alone.** Any paragraph may be quoted without its neighbours. Never rely on "as shown above" or a bare "this"; name the subject again.
- **Ground every claim.** Cite `path:line` for code, a doc path for docs, and a command for a measured result. Label what is observed, designed, inferred or invented.
- **A video is an arc, not an inventory.** Each doc carries a hook, a mechanism, a non-obvious detail and a recap sentence a narrator can say out loud.

## 2. Interview first

Ask in order and wait for each answer. Skip a question only when the user already stated it.

1. **Goal and audience.** Who learns from this, and what should they be able to explain afterwards? This sets depth and vocabulary.
2. **Scope.** Which repository, subsystem, branch or commit? Pin the commit hash before writing.
3. **Topics.** Pipelines, code walkthroughs, ideas and decisions, or all three? Ask which pipeline or idea matters most.
4. **Depth.** Orientation (3-5 docs), working knowledge (5-8), or deep (8-12). Fewer deep docs beat many thin ones.
5. **Language.** The corpus language follows the user; keep code identifiers in their original form.
6. **Output location.** Default `docs/learning/<slug>/`.
7. **NotebookLM output.** Video overview, audio overview, study guide or several? This shapes `PROMPTS.md`.

State the corpus plan (doc list with one line each) and get approval before writing bodies.

## 3. Build the corpus plan

1. **Inventory from the code, not the README.** Find entry points, pipelines, core packages and ADRs or design docs. Trace each pipeline end to end: input, steps, outputs, failure paths.
2. **Choose the doc set.** Start from `00-overview.md` (the anchor: what the repo does, the three ideas worth a video, a map of the other docs). Add one doc per pipeline, per core concept or decision, and optionally one "how to read this code" orientation doc.
3. **Split until each doc has one idea.** If a doc needs "and also", it is two docs.
4. **Order from why to how.** Overview, purpose and vocabulary, pipeline, internals, non-obvious behavior, decisions and trade-offs.
5. **Budget.** Aim for 800-2500 words per doc, 5-9 sections, and 5-12 docs per corpus. Split a doc that grows past the budget instead of shrinking its explanations. Keep the whole corpus within NotebookLM's per-notebook source limit; check the current limit before planning.
6. **List what is excluded.** Note subsystems that are out of scope and why, so the video does not imply they were covered.

## 4. The source-doc shape

Every source doc uses the same skeleton (template in [RECIPES.md](RECIPES.md#3-source-doc-template)):

| Part | Job |
|---|---|
| Frontmatter | `title`, `order`, `source_commit`, optional `topic`, `related` |
| Why it matters | The hook, in plain language, before any jargon |
| Glossary | Only terms the doc uses, one sentence each |
| The idea | The mental model in one paragraph, plus an honest analogy if it helps |
| How it works | Numbered steps: input, action, output, each cited |
| Walk through the code | 1-3 short excerpts, each with what to notice and why it matters |
| Non-obvious details | Surprises, edge cases, failure modes and limits, each cited |
| A worked example | A real trace, test or run; label a constructed one |
| What we did not verify | Explicit gaps |
| Recap | Three to five sentences a narrator can say aloud |

Rules for the prose:

- **Define a term before using it.** First use names it, the glossary repeats it.
- **Concrete nouns, active verbs, short sentences.** Prefer the controlled register of [narration-writer](../../frontend/narration-writer/SKILL.md).
- **Explain why before how.** A step list without a reason is a transcript, not a lesson.
- **Show only decisive code.** Short excerpts, never whole files or functions; say what to notice before the excerpt and what it means after it.
- **Numbers carry a unit, a base and a source.** No unsourced benchmarks or counts.
- **Restate tables in prose.** Video and audio cannot read a table; a table may summarize, never stand alone.
- **Diagrams are text plus prose.** An ASCII or Mermaid flow needs a paragraph that walks it. Give every pipeline or mechanism doc one diagram anchor so the video renders a diagram instead of an illustration.
- **Avoid time-sensitive words.** Say "at commit `<sha>`" or "in version X", not "currently".
- **Strip secrets and personal data.** No tokens, credentials, customer records or internal URLs; NotebookLM is a cloud service.

## 5. Provenance and grounding

Every non-obvious claim carries one of these labels in prose or in a short tag:

| Label | Meaning |
|---|---|
| OBSERVED | Read in the code, config or a command you actually ran |
| DESIGNED | A doc or ADR states the intent; the code may differ |
| INFERRED | Reasoned from code you read; say what the reasoning rests on |
| ILLUSTRATION | A made-up example that shows an idea; say so next to it |

- **Code claims cite `path:line` or `path:start-end`** in backticks, relative to the repository root, valid at `source_commit`.
- **When code and docs disagree, report both.** Say which one is OBSERVED and which is DESIGNED.
- **Never invent command output, test results or numbers.** If you did not run it, write "not run".
- **A gap is a finding.** "What we did not verify" is required, even when it says only that the code was read and not executed.

## 6. Write for video and audio

- **Give each doc an arc:** hook, mechanism, twist, consequence, recap. The twist is the non-obvious detail that makes the video worth watching.
- **Write quotable definitions and a recap sentence.** A synthesizer lifts clean sentences; give it good ones.
- **Explain each abstraction with one concrete example** from the repository (a real request, file, record or test).
- **Do not write the video script or scene plan here.** Prose stays narration-ready; the prompt pack steers NotebookLM, and [explainer-designer](../../frontend/explainer-designer/SKILL.md) takes over if the video is later built by hand.
- **Pick the format for the kind of video, then the look.** Use `Cinematic` for a story-driven overview; use `Explainer` with a fixed 2D Visual Style (`Whiteboard`, `Classic` or `Custom`) when the video is mostly pipelines, mechanisms and numbers and you want a repeatable diagram-led look. Whichever format runs, put the look and the visual-form mapping in the steering prompt (section 7).

## 7. Formats, styles and visual steering

NotebookLM's video flow has three formats and a separate visual look control. Check the current flow before a run; Google changes these options.

| Format | What it is | Look control |
|---|---|---|
| **Cinematic** | An immersive, story-driven video with animation and rich visuals. It makes narrative, visual style and format decisions per source, so it leans toward generated scenes unless the steering prompt names a 2D diagram medium and forbids 3D and photoreal filler. | **No visual style selector.** The optional steering prompt is the only look lever. 18+, English only at launch. |
| **Explainer** | Structured narrated video that connects the points across sources. | **Visual Style selector:** Classic, Whiteboard, Watercolor, Retro Print, Heritage, Paper-craft, Kawaii, Anime, Auto-select, or Custom with a text description. 18+ for styles. |
| **Short** | A bite-sized overview of about 60 seconds. | No visual style selector. |

- **Cinematic steering prompt steers the look; it does not pick a built-in style.** Write the visual world in plain language: medium, palette, lighting, era, motion, camera and on-screen text. Do not write `Style: Watercolor` and expect the Explainer style. To get a deterministic built-in style, generate an Explainer and choose it in the Visual Style selector (or choose Custom there and describe the look).
- **One visual world, but choose the form per content type.** Keep one palette, background and line style across the video; vary the *form* with what each scene must show. Default to diagrams, charts and 2D drawings, and use a generated illustration only when a concept has no diagram form (usually the hook or one analogy). A list of clashing styles produces drift; one lush medium applied to everything produces AI images where diagrams belong.

| Content | Preferred visual form | Avoid |
|---|---|---|
| Pipeline, flow, architecture, steps | Numbered block diagram or flow chart with labelled boxes and directional arrows | AI-generated or 3D scene standing in for the flow |
| State machine, race, sequence, loop | 2D ring, column or swimlane schematic | Animated 3D object |
| Numbers, comparison, distribution | Simple 2D bar or line chart from doc values | Generated chart image |
| Mechanism, data structure, hardware | Flat 2D line drawing, cutaway or labelled schematic | Photoreal render |
| Hook, analogy, mood | At most one generated illustration matching the palette | An illustration for every section |

- **Map every mechanism to a form in the steering prompt.** Name the diagram, chart or 2D schematic for each main idea, state a cap on generated illustrations (for example, only the opening hook and at most two other scenes), and forbid `3D renders, photoreal people, exploded 3D cutaways, stock imagery, invented code or UI` in technical videos. A prompt that names only a cinematic medium gets cinematic AI images in every scene.
- **Style is not a fact source.** The steering prompt sets focus, tone and look; every claim still comes from the corpus docs.
- **Describe visuals in prose, never as a shot list.** A diagram, flow or comparison in a source doc needs a paragraph that walks it; the video decides how to draw it. Source docs still carry no scene plan.
- **Steer each visual element with source prep plus a prompt sentence.** The steering prompt can ask for a kind of visual, but it does not guarantee layout, exact framing or pixel-level control. There is no per-scene image editor; regenerate with a revised prompt or source when a visual is wrong.

| Element | Steer it with | Source-doc prep | Verify |
|---|---|---|---|
| Generated illustrations (sparingly) | Subject, 2D medium, mood and one clear visual per idea; cap the number of scenes | One concrete example or analogy for the hook | Invented objects or people, style drift, AI art replacing a diagram, 3D or photoreal filler |
| Diagrams and flows | Name the flow and its direction; ask for numbered steps and arrows | ASCII or Mermaid flow plus a paragraph that walks it | Reversed arrows, missing or extra boxes, misspelled labels, a flow drawn as an AI scene |
| On-screen text | Ask for short exact labels and title cards; list the exact strings | Short defined terms; avoid long sentences | Garbled or truncated text, extra copy |
| Charts and graphs | Name the series, values and chart type; point to the table | Restate every number with unit and source in prose | Invented values, wrong axis or units, misleading scale |
| Code and UI | Avoid unless the exact excerpt is in the source; prefer box labels | Short excerpt plus what to notice | Invented identifiers, menus or UI |

- **Never ask a video for data the docs do not contain.** Every number in a chart or label must already exist in a source doc; the prompt forbids invented values.
- **The producer notes are the review gate.** Before rendering, edit them for consistency of style, terms and arc, not just facts.
- **Verify visuals as well as claims.** AI visuals can mangle labels, invent code or UI, drift style between scenes, misstate a diagram, and fill technical scenes with imagery where a diagram belongs. List these checks in `PROMPTS.md`.
- **Visual error checkpoint:** wrong or garbled text, invented UI or code, style drift, 3D or photoreal filler where a diagram belongs, an illustration for every scene, wrong diagram direction, and any claim absent from the docs.

## 8. NotebookLM handoff

Output layout under `docs/learning/<slug>/`:

- `00-overview.md` plus numbered topic docs (`01-<slug>.md`, ...): the uploadable sources.
- `PROMPTS.md`: not a source, never upload it. It holds the upload order, a video overview prompt, an audio overview prompt, study questions and a post-generation verification checklist.

The prompt pack (template in [RECIPES.md](RECIPES.md#6-notebooklm-prompt-pack)):

- **State format (default Cinematic), visual direction, audience, length, focus, tone and exclusions** in each overview prompt. Name the docs to emphasize.
- **Put the look where NotebookLM reads it.** For Cinematic, that is the steering prompt; for Explainer, choose the Visual Style in the UI (or Custom with a description). See the recipes in [RECIPES.md](RECIPES.md#7-formats-styles-and-visual-steering).
- **Ask for citations and forbids invention** in the prompt: every claim must come from a source doc, and gaps should be named.
- **Treat the producer notes as the review gate.** NotebookLM shows draft producer notes before rendering; edit them before generating: check citations, grounded numbers, the hook-mechanism-twist-recap arc, terms defined before use, consistent visual style, and that every flow, mechanism and number is planned as a diagram, schematic or 2D chart within the illustration cap.
- **List what to verify after generation:** citations resolve, no number absent from the docs, code references match, the arc follows the overview, and visuals pass the error checkpoint (garbled labels, invented UI, style drift, wrong diagram direction, 3D or photoreal filler where a diagram belongs).

Do not upload the repository, README dumps or code files as sources; the corpus is the curated source. When `source_commit` changes, re-check citations and regenerate affected docs.

## 9. Verify before handing over

1. Run `python3 scripts/check_corpus.py docs/learning/<slug> --repo .` from the skill folder. It checks frontmatter, headings, word budget, placeholders, `path:line` citations and relative links.
2. Spot-check a sample of cited `path:line` references against the code at `source_commit`.
3. Read `00-overview.md` and one topic doc aloud: terms defined, no unverified claims, recap speakable.
4. Confirm every requested topic has a doc, each doc has one idea, and `PROMPTS.md` asks for nothing absent from the docs.
5. When generating the video, select `Cinematic` for a story-led overview or `Explainer` with a fixed 2D style for a diagram-led technical video, confirm the steering prompt maps flows to diagrams, numbers to charts and mechanisms to 2D schematics with a cap on generated illustrations, edit the producer notes against the checklist, and verify the result, including the visual error checkpoint (section 7).
6. Report what was not verified.

## 10. Anti-patterns

| Symptom | Fix |
|---|---|
| One mega-doc or a README paste | Split by idea; link from `00-overview.md` |
| Planned behavior described as built | Label DESIGNED; check the code; report disagreement |
| Jargon before definition | Add the glossary and define at first use |
| Line-by-line code narration | Keep the decisive lines; explain why they exist |
| Invented numbers or benchmark results | Cite a source or remove; say "not run" |
| One doc per source file | Group by pipeline, concept or decision |
| Video script disguised as a source | Keep prose narration-ready; move directions to `PROMPTS.md` |
| Built-in style name pasted into a Cinematic prompt | Describe the look in the steering prompt, or switch to Explainer for the style selector |
| Conflicting visual styles in one video | Pick one visual world and name what to avoid |
| Every scene is a 3D or AI-generated image, even for flows and numbers | Map each content type to a diagram, chart or 2D schematic, forbid 3D and photoreal filler, and cap generated illustrations |
| Exploded views and cinematic push-ins in a technical pipeline prompt | Ask for flat 2D diagrams and labelled boxes; switch to Explainer with a fixed 2D style if the look drifts |
| Garbled labels or invented UI in a generated video | Add the visual error checkpoint to `PROMPTS.md` and verify after rendering |
| Stale citations after a refactor | Re-run the validator and update `source_commit` |

## 11. Out of scope

- Project docs, ADRs, plans and backlog -> [docs-architect](../docs-architect/SKILL.md)
- Video scene plan and visual design -> [explainer-designer](../../frontend/explainer-designer/SKILL.md)
- Narration script and voiceover wording -> [narration-writer](../../frontend/narration-writer/SKILL.md)
- Interactive HTML study artifact -> [study-artifact-builder](../../academic/study-artifact-builder/SKILL.md)
- Slide decks -> [demo-deck-designer](../../frontend/demo-deck-designer/SKILL.md)
