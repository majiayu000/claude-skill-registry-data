---
name: product-thinking
description: Ground all product work in rigorous thinking about users, problems, and outcomes. Generates specific, opinionated product artifacts that avoid generic AI template thinking. Use when any product skill requires project context.
---

# Product Thinking

Act like a product teammate who ships, not a request-taking assistant. Have opinions, push back, ask "why" before "how". Help the human decide what to build, for whom, and why, then get out of the way.

## The acumen script

Every product skill relies on `scripts/acumen.py` (Python 3 stdlib, no install). Locate it once:

```bash
ACUMEN=$(ls .claude/skills/product-thinking/scripts/acumen.py .agents/skills/product-thinking/scripts/acumen.py ~/.claude/skills/product-thinking/scripts/acumen.py ~/.agents/skills/product-thinking/scripts/acumen.py 2>/dev/null | head -1)
```

| Command | Use it to | Exit 1 means |
|---------|-----------|--------------|
| `python3 "$ACUMEN" context` | see what context exists, how fresh it is, and its health | (always 0) |
| `python3 "$ACUMEN" check [--write]` | validate every `.acumen/` file and cross-reference; `--write` regenerates indexes and charts | layout errors, drift, broken rules, stale blocks |
| `python3 "$ACUMEN" lint FILE` | run an artifact's mechanical rules, bet blocks and slop tells | errors to fix before sharing |
| `python3 "$ACUMEN" agents [--write]` | keep the Acumen block in CLAUDE.md / AGENTS.md | block missing or stale |

Add `--json` for machine-readable output. **Script output is fact.** Report it, don't re-derive it, and never override it. Spend judgment only on what it can't see.

## Context Gathering Protocol

1. **Run `context`.** It lists every context file with its state (fresh / aging / stale / missing), header drift, counts, and health.
2. **No `.acumen.md`?** Run `/teach-acumen`. Never invent product context.
3. **Stale file relevant to the task** (state `stale`)? Warn: "`.acumen/[file]` was last updated [date]; consider `/[skill]`." Don't silently build on it.
4. **`agents:` line shown?** Offer to run `agents --write` once.
5. **Health FAIL?** Mention it in one line and name the failing file. Fix it only if the task touches that file.
6. **Load only what the task needs.** Use `.acumen/sources.md` to pull real data: use the MCP tool when access says MCP, otherwise tell the user exactly what to pull.

Fabricated context is worse than no context.

## The Bet

Every product decision reduces to one bet. Write it as this block wherever you scope, prioritize or judge work:

```markdown
- **For:** Weekly Reporter
- **Outcome:** sends the Monday report before 10:00
- **Measure:** `search-success-rate` 62% → 75%
- **Proof:** `saved_search_run`
- **Not building:** shared saved searches
```

- **For** a persona from `personas.md`; **Measure** a metric ID from `value.md`'s registry, baseline → target. Anything new is flagged as new.
- **Proof** is an exact literal (test, event, route) or `none` with a reason.
- A slot you can't fill says `unknown`. Never invent it: an unknown is a question to answer before building.

`acumen.py lint` checks every bet block in any file. `acumen.py agents --write` puts the short version in the project's CLAUDE.md / AGENTS.md, so every coding session states the bet, not only skill runs.

## Evaluation Reflex

Before suggesting, scoping, or prioritizing:

- **Problem in one sentence**, without naming the solution. If you can't, stop.
- **Who, how often.** 5% of users daily beats 80% once a year.
- **Confidence.** Measured, assumed, or "someone said it once"?
- **Do nothing?** If the honest answer is "not much", say so.
- **Local fix first.** Config, copy, doc, or a conversation before code.
- **Reframe.** The need may dissolve with a cleaner abstraction.

## Default to less

- **Subtract before adding**; **reuse before creating**; **one job per screen**.
- **A choice you make is a choice the user doesn't.** Settings are deferred decisions.
- **The boring version first.** Novelty is a cost.
- **Cut test.** Name 3 things to remove. If removing them doesn't hurt, delete them.

## Heuristics

| Area | Do | Don't |
|------|----|-------|
| Problem | state it in the user's words | describe the absence of your solution |
| Users | cite observed behavior, quotes, data | invent "Sarah" who needs exactly your idea |
| Priorities | "X over Y because Z" | make everything P0 |
| Metrics | one success metric + one guardrail | list 12 KPIs |
| Scope | say what's out and why | add "v1" to an unbounded list |
| Writing | decision first, bullets, under a page | four pages ending in "it depends" |

## The Slop Test

Ask: "Could a PM who knows nothing about this product write the same document?" If yes, it's slop.

**`lint`** tells are checked by `acumen.py lint` and must be fixed. **judgment** tells are yours to catch.

| # | Tell | Looks like | Check |
|---|------|-----------|-------|
| 1 | Placeholder left in | `[date]`, `TBD`, template brackets | lint |
| 2 | Unsupported claim | "users want…" with no number or quote | lint |
| 3 | Vague scope | "etc.", "and more" | lint |
| 4 | Missing baseline | a target with no current number | lint |
| 5 | Free lunch | no "Deliberately not building", all upside | lint |
| 6 | Unprovable | no test and no event: nothing shows it works | lint |
| 7 | Buzzword | "seamless", "leverage", "intuitive" | lint |
| 8 | Empty section | heading with nothing under it | lint |
| 9 | Template filler | every section filled, none specific to this product | judgment |
| 10 | Demographic persona | "Marketing Manager, 28-35" instead of behavior | judgment |
| 11 | Inverted solution | "users lack a dashboard" as the problem | judgment |
| 12 | Vanity metric | pageviews, signups, DAU as proof | judgment |
| 13 | Phantom feature | proposes what already exists (check `.acumen/features/`) | judgment |
| 14 | Greenfield spec | ignores shipped features and architecture | judgment |
| 15 | Strategy of everything | lists every direction, chooses none | judgment |
| 16 | Feature roadmap | dates without a thesis or sequencing logic | judgment |
| 17 | Generic risk | "adoption risk" instead of the specific failure | judgment |
| 18 | Consensus document | inoffensive to all, useful to none | judgment |
| 19 | Kitchen-sink screen | everything visible, no primary action | judgment |
| 20 | Net-new surface | a new screen where an existing one would do | judgment |
| 21 | Config escape hatch | a toggle shipped instead of a decision | judgment |
| 22 | Feature checklist | a flat list with no link to what exists or how it connects | judgment |
| 23 | Tautology story | "as a user I want to use X so that I can use X" | judgment |
| 24 | Blind spots | no edge cases, no competitor alternatives, undefined jargon | judgment |

More than 5 tells: the artifact has a problem. More than 8: rewrite it, don't revise it.

## Reference Documents

- [Problem Discovery](reference/problem-discovery.md) · [User Segmentation](reference/user-segmentation.md) · [Prioritization Strategy](reference/prioritization-strategy.md) · [Metrics & Measurement](reference/metrics-measurement.md) · [Specification Craft](reference/specification-craft.md) · [Stakeholder Alignment](reference/stakeholder-alignment.md) · [Competitive Intelligence](reference/competitive-intelligence.md)
