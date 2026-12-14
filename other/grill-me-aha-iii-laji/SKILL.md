---
name: grill-me
description: Clarify ambiguous requirements and lock down architecture/product trade-offs through focused interactive questioning before writing code or finalizing a large plan. Use when the user asks to align on a design or when key constraints are underspecified.
---

# Interactive Design Alignment (Grill-Me)

Use this skill when a request has high ambiguity, multiple valid architectural paths, or unstated product constraints where guessing would waste effort.

## Workflow

1. **Inspect First, Ask Only What Cannot Be Inferred**:
   - Before asking the user, quickly check the codebase (`builtin:grep`, `builtin:list_dir`, `builtin:read_file`) to resolve facts that already exist in the repository (tech stack, existing patterns, config conventions).
   - Never ask the user questions whose answers are already obvious in the code.
2. **Ask Focused, High-Leverage Questions**:
   - Use `builtin:ask_questions` with 1-4 concise multiple-choice questions targeting real decision forks (e.g., data ownership, backward compatibility, UX trade-offs, scope boundaries).
   - Put the recommended option first with `(Recommended)` and briefly state why in the option or question context.
3. **Converge Before Implementing**:
   - Once the user answers, summarize the locked-in decisions and constraints in a brief checklist, then proceed directly to planning or implementation without re-asking settled details.
