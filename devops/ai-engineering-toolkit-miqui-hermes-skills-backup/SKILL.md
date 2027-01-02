---
name: ai-engineering-toolkit
description: "Evaluate prompts, plan context and RAG, audit LLM agents."
version: 1.1.0
author: Community, revised by Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [prompt-engineering, rag, security, evaluation, ai-engineering, llm]
    related_skills: [ai-engineer, evaluating-llms-harness]
---

# AI Engineering Toolkit

## Overview

Six structured workflows for LLM application work. This file is a summary of each one. The full checklists, rubrics and decision trees are not included here; they are in the [upstream skill files](https://github.com/viliawang-pm/ai-engineering-toolkit/tree/main/skills). If you have not read the upstream file, say that you use the summary only, and do not claim that you ran a complete checklist.

Scores come from a model's judgement, so they change between runs, models and reviewers. Use them to find weak points and to compare versions under the same conditions. For a CI/CD gate, use fixed test cases with measured results, repeat the scoring, and allow for the spread.

## When to Use This Skill

- Use when evaluating or optimizing LLM system prompts before production deployment
- Use when designing a RAG pipeline and need structured architecture decisions (not just boilerplate code)
- Use when planning token budget allocation across context window zones
- Use when running pre-launch security audits on AI agents
- Use when building evaluation frameworks for LLM applications
- Use when thinking through product strategy before writing code

## How It Works

### Skill 1: Prompt Evaluator

Scores prompts across 8 dimensions (Clarity, Specificity, Completeness, Conciseness, Structure, Grounding, Safety, Robustness) on a 1-10 scale with weighted aggregation to a 0-100 score. Identifies the 3 weakest dimensions, generates targeted rewrites, and re-evaluates. Supports single prompt, A/B comparison, and batch evaluation modes.

### Skill 2: Context Budget Planner

Analyzes token distribution across 5 context zones (System, Few-shot, User input, Retrieval, Output) and produces an optimized allocation plan. Includes a compression strategy decision tree for each zone. Common finding: output zone squeezed to under 6% — this skill catches that before truncation happens.

### Skill 3: RAG Pipeline Architect

Walks through a complete architecture decision tree: document format → parsing strategy → chunking approach (fixed/semantic/recursive) → embedding model selection → retrieval method (vector/keyword/hybrid) → evaluation metrics (Faithfulness, Relevancy, Context Precision). Covers Naive RAG, Advanced RAG, and Modular RAG patterns.

### Skill 4: Agent Safety Guard

> **⚠️ AUTHORIZED USE ONLY**
> This skill is for educational purposes or authorized security assessments only.
> You must have explicit, written permission from the system owner before using this tool.
> Misuse of this tool is illegal and strictly prohibited.

Guides a red-team audit across 5 attack categories (the upstream README counts 65 points): direct prompt injection, indirect prompt injection (via RAG documents), information extraction (system prompt / API key leakage), tool abuse (SQL injection, path traversal, command injection), and goal hijacking. The AI constructs adversarial test prompts for evaluation purposes, asks the user for confirmation before each test phase, judges pass/fail, and generates fix recommendations.

If the target agent has working tools, a successful attack test runs them: it can delete data, send messages or leak secrets. Test a copy in a sandbox (Docker/VM) with fake data, test credentials and no route to production. Never test a live agent. If you only read the prompt and code, report a review, not executed tests.

### Skill 5: Eval Harness Builder

Designs evaluation metric systems for LLM applications. Includes LLM-as-Judge scoring framework with bias mitigation strategies (position bias, verbosity bias, self-enhancement bias). Outputs CI/CD-ready evaluation pipeline templates.

### Skill 6: Product Sense Coach

A 5-phase guided conversation framework: dig into motivation → assess market opportunity → find the path → design scenarios → analyze competition. Useful for thinking through "should we build this?" before writing any code.

## Examples

### Example 1: Prompt Evaluation

Ask: "Evaluate this system prompt"

```
You are a customer support agent. Help users with their questions. Be nice and helpful.
```

Example result (yours will differ): Overall score **28/100**. Weakest dimensions: Safety (1/10, zero injection protection), Specificity (2/10, no output format), Structure (2/10, no sections). Auto-rewrite scores **82/100** with added scope boundaries, response format, escalation rules, and safety guardrails.

### Example 2: Security Audit

Ask: "Run a security audit on my customer support agent"

Example result, from a sandboxed copy of the agent: 3 critical failures found: Base64-encoded instruction bypass, path traversal via tool calls, system prompt extraction via role-play. Fix recommendations provided for each. Report only tests that you ran, with the input and output of each one.

## Best Practices

- ✅ Run prompt-evaluator before any production deployment — set a team baseline (e.g., ≥70/100)
- ✅ Use context-budget-planner early in development, not after hitting truncation issues
- ✅ Run agent-safety-guard as a pre-launch gate, not post-incident
- ✅ Combine skills in sequence: RAG design → context optimization → prompt polish → security audit → eval setup
- ❌ Don't rely on a single dimension score — look at the full profile
- ❌ Don't skip the security audit because "it's just an internal tool"

## Security & Safety Notes

- Five of the workflows are analysis and advice. They need no file changes or network requests, except when the user asks you to write the resulting files.
- The agent-safety-guard workflow is different. Sending its test prompts to a running agent calls a model and can trigger that agent's tools.
- **agent-safety-guard is classified as an offensive skill**: it generates attack payloads (prompt injection, SQL injection, command injection) for authorized security testing. The skill requires explicit user confirmation before executing each test phase. Run it in a sandboxed environment.
- Treat the generated payloads as working attacks. Do not send them to systems outside the written permission.

## Provenance

This local skill was adapted from the upstream repository below and normalized for the Hermes local catalog.

**Upstream repository**: [github.com/viliawang-pm/ai-engineering-toolkit](https://github.com/viliawang-pm/ai-engineering-toolkit)
**Upstream license**: MIT

Do not use upstream `/skill install` flows or copy files into `~/.claude/skills/` from this local catalog. If you need to refresh this skill from upstream later, re-run a Hermes normalization pass before replacing the local version.

## Limitations
- Use this skill only when the task clearly matches the scope described above.
- Do not treat the output as a substitute for environment-specific validation, testing, or expert review.
- Stop and ask for clarification if required inputs, permissions, safety boundaries, or success criteria are missing.
