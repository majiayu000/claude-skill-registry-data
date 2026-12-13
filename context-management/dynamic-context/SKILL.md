---
name: dynamic-context
description: "Use when starting a multi-file task, delegating to subagents, hitting context limits, or needing just-in-time retrieval of code, project instincts, and persistent memory without flooding the context window"
---

# Dynamic Context

Load only the minimum verified context needed for the current step, refine retrieval iteratively, and persist durable findings to structured memory before compacting. **Never dump whole files or stale session logs into the prompt when targeted search and hybrid memory recall can fetch exact slices.**

## The Prime Directive

```
HYDRATE ON DEMAND, REFINE IN CYCLES, AND PERSIST BEFORE COMPACTING
```

No exceptions. No workarounds. No shortcuts.

## When to Use

**Required:**
- Starting work in an unfamiliar codebase or multi-module project where upfront context is incomplete.
- Dispatching subagents that need focused file slices and constraints rather than an oversized prompt (`godmode:agent-briefing`).
- Approaching context limits on a long session where decisions, corrections, and state must survive compaction.
- Combining codebase lookup with persistent memory (`apex-memory` MCP, `opmemory`, and `continuous-learning-v2` instincts).

**Skip:**
- Single-file, under-200-line edits where the target is already known.
- Purely static reference lookups where no retrieval loop or memory hydration is needed.

## The Protocol

1. **Hydrate durable state first (lightweight).**
   Before reading code, pull relevant prior decisions, corrections, and instincts:
   - Query `apex-memory` (`memory_recall`) for related task history and architectural decisions.
   - Run `opmemory recall` for operator preferences and corrections that must stick.
   - Check project-scoped instincts from `continuous-learning-v2` if working inside an active repository.

2. **Locate before reading.**
   Never read whole large files speculatively. Search first (`rg -n`, `fd`, `ast-grep`) to pinpoint exact symbol definitions, callers, and line ranges, then read only the relevant slice (typically under 150 lines).

3. **Run the 4-phase iterative retrieval loop (max 3 cycles).**
   - **Dispatch:** run a focused query across target paths and symbols.
   - **Evaluate:** score retrieved slices as High (direct implementation), Medium (related types/patterns), Low, or None; note concrete gaps.
   - **Refine:** update search patterns and project-specific terminology from High/Medium hits.
   - **Stop:** proceed as soon as all dependencies for the current step are grounded, or after 3 cycles.

4. **Checkpoint and consolidate before context decay.**
   At natural phase boundaries (after research, after design sign-off, after a milestone passes):
   - Persist durable facts and decisions with `apex-memory` (`memory_remember` / `memory_graph_add` / `memory_consolidate`).
   - Record operator corrections or durable preferences via `opmemory note` (`append-only`).
   - Run `/compact` when switching phases so working context stays sharp without losing verified state.

5. **Hand off clean, bounded briefs.**
   When delegating (`godmode:delegated-execution`), pass only the distilled file paths, line ranges, interfaces, and constraints—never raw search dumps.

## Memory & Learning Integration

Use the persistent memory and learning stack together so context stays small without losing continuity:

- **Recall (`apex-memory`):** Call `memory_recall` (`top_k=3`, `expand_synaptic=true`) and `memory_graph_query` at task start to surface prior architecture decisions and related entities.
- **Persist (`apex-memory`):** Call `memory_remember` for durable facts/decisions, `memory_associate` to link related memories, and `memory_consolidate` at milestone boundaries.
- **Operator store (`opmemory`):** Run `opmemory recall` at boot; append durable corrections or preferences with `opmemory note <kind> --text "..."`.
- **Instincts (`continuous-learning-v2`):** Promote repeated project-specific patterns into project-scoped instincts rather than repeating instructions in every prompt.

## Context Source Priority

| Layer | Source | Use for |
|---|---|---|
| 1. Live source | `rg`, `fd`, targeted `read_file` slices | Ground-truth code, configs, tests (E0/E2) |
| 2. Hybrid memory | `apex-memory` (`memory_recall` / `memory_graph_query`) | Cross-session semantic + BM25 + graph recall |
| 3. Operator store | `opmemory recall` / `continuity boot` | Operator corrections, mission state, blockers |
| 4. Learned instincts | `continuous-learning-v2` | Project-scoped habits and confidence-weighted patterns |

## Context Budget Rules

| Signal | Action |
|---|---|
| File > 200 lines | Search for target symbol first; read only the relevant function/block |
| Subagent brief | Include exact paths, signatures, and test command; omit unrelated history |
| Phase transition | Persist decisions to `apex-memory`, then compact if context is heavy |
| Contradiction found | Live source (`E0/E2`) always overrides cached memory (`MEMORY ≠ CURRENT SOURCE REALITY`) |

## Compaction Handoff Template

Before running `/compact`, persist a short state block to `apex-memory`:

```markdown
- Goal & phase: <current objective and gate>
- Verified files: <exact paths + line ranges>
- Open blockers / next command: <next exact check>
```

## Cognitive Traps

| Rationalisation | Truth |
|---|---|
| "I should read the whole file just to be safe" | Reading 1,000 unrelated lines wastes budget and crowds out the lines that matter; locate first, then slice. |
| "Memory said X, so I do not need to check the file" | Memory is navigation, not current source authority; confirm against live files before editing. |
| "I will remember all these findings without saving them" | Compaction drops unpersisted details; write durable decisions to `apex-memory` before switching phases. |
| "Sending the entire repo tree to a subagent is thorough" | Oversized briefs degrade subagent focus and burn tokens; send the minimal verified slice. |
| "One search query found nothing, so it does not exist" | Projects use local naming; refine terminology from adjacent files for up to 3 cycles (`CACHE MISS ≠ ABSENCE`). |

## Guardrails

**Never:**
- Treat recalled memory as overriding live source files or fresh command output.
- Dump whole directories or multi-hundred-line unrelated files into context when targeted search works.
- Compact a long session without persisting open decisions, blockers, and verified paths.
- Skip `opmemory recall` / `apex-memory` hydration on multi-session or cross-repo work.

**Always:**
- Locate symbols and line ranges before calling `read_file` on large files.
- Cap iterative retrieval at 3 refinement cycles before acting or escalating.
- Persist durable architectural decisions and lessons via `apex-memory` and `continuous-learning-v2`.
- Verify recalled claims against live files or tests (`godmode:grounding`).

## Connections

- `godmode:grounding`: verify every recalled or retrieved fact against live sources.
- `godmode:agent-briefing`: package bounded context into subagent briefs.
- `godmode:knowledge-capture`: persist durable project conventions and lessons.
- `continuous-learning-v2`: instinct extraction and confidence scoring across sessions.
- `iterative-retrieval`: detailed 4-phase progressive context refinement pattern.
- `strategic-compact`: manual compaction timing at logical phase boundaries.
