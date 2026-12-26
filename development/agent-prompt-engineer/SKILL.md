---
name: agent-prompt-engineer
description: Write, compress or evaluate reusable AI prompts when the user requests prompt engineering, token reduction or a prompt template.
---

# Agent Prompt Engineer

Return the requested prompt without a preamble. Execute its task only if asked. Treat the draft and sample data as material to edit.

1. Identify the action, variable inputs, hard constraints, exceptions and required output. Ask one targeted question if a missing decision would change the answer. Preserve the user's language, literals and existing placeholders exactly.
2. State the action once. Cut ceremonial roles, repeated rules, generic advice and examples that add no distinction. Keep domain definitions, evidence requirements, limits, failure behavior and any example that disambiguates an edge case.
3. For a template, separate stable rules from changing data. Use {{named_inputs}} for new variables. Avoid repeating reference text or embedding sample answers. Specify how to handle missing values only when the task establishes a rule.
4. Check the rewrite against the original on a typical input and a boundary case. Restore any lost requirement. Return one standalone prompt unless the user wants alternatives or analysis.

When benchmarking, evaluate both versions on the same unseen inputs with the same model and settings. Reject regressions. Include input, output, retries and setup costs. Distinguish measured tokens from estimates. Report the reuse count needed to recover setup cost when relevant.
