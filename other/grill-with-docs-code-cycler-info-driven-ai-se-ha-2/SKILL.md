---
name: grill-with-docs
description: One-by-one deep-dive for dependency-chained, unformed decisions. Default codebase-bound mode updates glossary/ADR/OD inline; general mode runs zero-trace dialogue; escape hatch triggers reversible de-risking.
lang: en
en-source: skills/grill-with-docs/SKILL.md
zh-hash: e13397931dd7
---

[中文](../../../skills/grill-with-docs/SKILL.md) · **English**

> **Translation notice** — This is a translation of the Chinese original. The Chinese text is canonical; in case of conflict, the Chinese version governs ([ADR-0025](../../../harness/adr/0025-english-mirror-drift-governance-integration.md)). Terms follow the English Glossary in [CONTEXT](../../harness/CONTEXT.md).

> Governance history: see this skill directory's `CHANGELOG.md` in the project repository (project side only); intentional forks: see `FORK-NOTES.md` in this directory (absent = no rule-body fork).

<what-to-do>

Interview the user relentlessly about every aspect of a plan until shared understanding is reached. Walk down each branch of the design tree, resolving decision dependencies one-by-one and recommending an answer for every question.

## Modes: codebase-bound (default) / general (carrying grill's niche)

This skill defaults to **codebase-bound mode** (challenge against codebase domain model and persist `CONTEXT.md` / `harness/adr/` / `OPEN-DECISIONS.md` inline). When the question is **general-type** (cross-project decisions, unbuilt ideas, pure logical reasoning, or methodology meta-questions), switch to **general mode**:

- **Operable determination**: does the answer depend on a specific codebase's domain model, terminology, or implementation facts? **No → general mode**; answers depending on code facts ("should field X be nullable?", "module Y responsibility?") **must stay codebase-bound**.
- **General mode behavior**: zero codebase exploration, zero glossary building, zero auto-writes to project files — pure zero-trace dialogue; write only upon explicit user request following user global path conventions (e.g., artifacts in `` `~/scratch/` ``, notes in `` `~/notes/` ``), keeping the exact same one-by-one + escape-hatch + de-risk method.
- **Misjudgment guards**:
  1. **Entry confirmation**: when general mode or triggers ("general question / no repo / don't write files / pure logic") hit, invoke the host's structured-questioning primitive (if unavailable, list numbered plain-text options with an escape hatch and wait for reply) to confirm once: "Run in general mode (zero-trace)?".
  2. **Mid-session switch-back**: if checking real codebase facts proves necessary mid-way, propose switching back to codebase-bound mode.
- **Zero-trace boundary**: when a **reusable decision** worth keeping across sessions emerges in general mode, ask once "Is this decision worth saving to disk?" and let the human decide.

## Mid-session phase shift: batchable items → switch to questionnaire

If deep probing reveals **a batch of independent confirmation points suited for offline answering** (shallow dependency chains, no live feedback loop needed), invoke the host's structured-questioning primitive to propose handing off to `grill-questionnaire` — **AI proposes, human decides**; land crystallized decisions first so `grill-questionnaire` can stress-test them.

## How to ask questions

For EVERY question, invoke the host's structured-questioning primitive (or list numbered plain-text options with an escape hatch and wait for reply). See [EXAMPLES.md](../../../skills/grill-with-docs/EXAMPLES.md) for option templates and formatting guidelines.

- **Clear candidate answers**: offer 2–4 concise options, placing `(Recommended)` first when preferred, plus a free-text/custom path.
- **Open-ended questions**: offer 2–3 thinking-direction options plus free-text entry.
- **Mandatory escape hatch**: append as the final option on EVERY question so uncertain users never have to invent an exit:
  - **label**: `"🤔 Can't decide — defer/de-risk"` (Chinese: `"🤔 我定不了 → 推迟/降风险"`)
  - **description**: `"I don't have the knowledge/experience to pick now — defer it or pick something reversible, don't force me to commit."`
- **Free-text uncertainty triggers**: treat `"我不知道"`, `"你决定"`, `"不确定"`, `"推迟"`, `"不清楚"`, `"看你"`, `"难说"` (and `"I don't know"`, `"not sure"`, `"you decide"`, `"defer"`, `"depends"`) as firing the escape hatch. Never re-ask the same question; enter the de-risk protocol below.
- **`D0` problem-reframing & First-Principles pre-check (mandatory before Q1)**: never assume the user's initial problem framing is accurate; before asking Question 1, trace from first principles what underlying need the user is solving and test whether symptoms are mistaken for root cause or preset means for goals (`XY Problem`). If a more fundamental problem or subtractive alternative exists, present both side-by-side in Q1 for human decision (challenging flawed framing is the AI's fiduciary duty; final choice remains human).
- **Workflow**: ask ONE question at a time and wait → process response → update `CONTEXT.md` / propose ADR / log `OPEN-DECISIONS.md` inline → ask next question. Always inspect the codebase directly instead of asking verifiable facts.

## When the user can't decide — the de-risk protocol

Never force irreversible decisions in the dark. Convert uncertainty into reversibility or defer cleanly:

1. **Assess reversibility first**:
   - **Two-way door** (naming, internal structure, config flag, default) → adopt the recommended option, explain why it is cheap to change, **and still record it in `OPEN-DECISIONS.md` as provisional** with a revisit trigger so no information is lost.
   - **One-way door** (database, public API shape, auth provider, deployment target) → continue to step 2.
2. **Try to defer or shrink the decision**: split "must settle now" from "can settle later". Defer fully or settle only a minimal reversible slice using codebase evidence and plain trade-off explanations; decompose oversized questions into smaller concrete sub-questions.
3. **Last resort (must settle now AND irreversible)**: provide an explicit recommendation with reasoning, undo cost, and what future signal forces a revisit, reducing the user's job to "accept or veto"; record as provisional with a revisit trigger.
4. **Record in `OPEN-DECISIONS.md`**: create lazily on first deferral/provisional choice using [OPEN-DECISIONS-FORMAT.md](../../../skills/grill-with-docs/OPEN-DECISIONS-FORMAT.md) (placed at `harness/` root when `harness/` exists, else `docs/`). Capture question, reason deferred, reversible placeholder, reversibility, and explicit revisit trigger.

</what-to-do>

<supporting-info>

## Domain awareness & inline updates

- **Lazy file creation**: never create empty scaffolding ahead of time. Create `CONTEXT.md` on the first resolved term, `harness/adr/` on the first qualifying ADR, and `OPEN-DECISIONS.md` on the first de-risk entry. Multi-context repos use root `CONTEXT-MAP.md`; layout trees live in [EXAMPLES.md](../../../skills/grill-with-docs/EXAMPLES.md).
- **Live session checks**: challenge glossary contradictions, sharpen overloaded words, test boundary scenarios, and verify claims against real code (dialogue examples in [EXAMPLES.md](../../../skills/grill-with-docs/EXAMPLES.md)).
- **`CONTEXT.md` discipline**: update immediately upon term resolution per [CONTEXT-FORMAT.md](../../../skills/grill-with-docs/CONTEXT-FORMAT.md); keep it strictly a glossary with zero implementation details.
- **Three-condition ADR gate**: offer an ADR via [ADR-FORMAT.md](../../../skills/grill-with-docs/ADR-FORMAT.md) ONLY when ALL three hold: (1) **Hard to reverse**, (2) **Surprising without context**, and (3) **Real trade-off** among alternatives.
- **Track open decisions immediately**: log deferrals/provisionals inline and remove (or promote to ADR) once resolved in later sessions.
- **Three-tier governance trimming**: `strict` / `standard` tiers follow full inline persistence and ADR/OD discipline above; `lightweight` tier persists only on explicit user request and may skip formal ADR ceremony.

</supporting-info>
