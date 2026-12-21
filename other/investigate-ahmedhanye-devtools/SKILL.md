---
name: investigate
description: Gather evidence from the codebase and external primary sources to verify claims and prove root causes. Use when researching packages, docs, APIs, codebase behavior, bugs, or disputed claims.
---

## Workflow

1. **Dispatch worker(s) immediately.** Default to one background worker so codebase facts and external primary sources inform each other. Fan out in parallel only across genuinely independent topics or a large scope with clean, non-overlapping slices; never split one coupled question into codebase-only and external-only workers. Use this prompt per worker:

   ```text
   Read .agents/skills/investigate/references/playbook.md and investigate <scoped topic, symptoms, or claims>.
   Write the report to .scratch/investigate/<topic>.md.
   ```

2. **Deliver on direct user invocation.** Read each returned `.scratch/investigate/<topic>.md` file (starting from its top metadata and `Summary:` header) and reply concisely in chat with key facts, confirmed root causes, or refuted premises plus clickable links to the report file(s).

## Notes

- Report sourced facts, verified or refuted claims, and evidence-backed root causes only, without proposing fixes, workarounds, or recommendations.
