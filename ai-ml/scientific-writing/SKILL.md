---
name: scientific-writing
description: Draft publication-ready, evidence-traceable academic papers, abstracts, methods, and results sections with rigorous structure and zero fabricated citations. Use for academic paper writing, thesis sections, and research manuscripts.
license: MIT
source: K-Dense-AI/scientific-agent-skills
---

# Scientific & Academic Writing

Adapted for ApexCluster from `K-Dense-AI/scientific-agent-skills` (`skills/scientific-writing`, MIT).

## Purpose

Produce clear, precise, publication-grade academic manuscripts and research sections (IMRaD, CS/ML conference papers, technical reports, and grant narratives) where every quantitative claim and citation is strictly traceable to real evidence.

## Step 1: Evidence & Provenance Discipline (Non-Negotiable)

- **Zero Fabricated Citations**: Never invent paper titles, author lists, DOIs, arXiv IDs, or benchmark metrics from memory. Cite only references verified via session files, user-provided bibliographies, or configured search tools (`web_search` / `mcp_call`). Where a citation still needs lookup, insert an explicit `[CITATION NEEDED: <topic>]` marker.
- **Claim–Evidence Alignment**: Distinguish clearly between (a) observed experimental/data facts, (b) prior published findings with explicit citations, and (c) author hypotheses or limitations.
- **Reproducibility Details**: Report exact sample sizes (`n`), datasets/versions, hyperparameters, hardware/environment, statistical tests, and uncertainty intervals (CI/SD/SE) whenever available.

## Step 2: Structural Blueprint (IMRaD / Academic Standard)

1. **Title & Abstract**: Concise, specific title; structured abstract covering background gap, core method, key quantitative result, and significance (`150–250` words).
2. **Introduction**: Funnel logically from broad domain context → concrete knowledge gap → research question/hypothesis → bulleted summary of explicit contributions.
3. **Related Work**: Synthesize prior literature by *themes and methodological axes* (not a flat paper-by-paper laundry list), clearly contrasting what existing approaches miss.
4. **Methods / Methodology**: Write with sufficient algorithmic, mathematical, and experimental precision that an independent researcher can replicate the study. Define every mathematical symbol on first use.
5. **Results**: Present findings objectively in logical order, pairing concise prose takeaways with structured tables/figures (`Table 1`, `Figure 1`). Avoid over-interpreting results in the Results section.
6. **Discussion & Limitations**: Interpret *why* results occurred, compare against prior work, explicitly analyze threats to validity, negative results, and scope boundaries, and close with grounded future directions.

## Step 3: Academic Prose Craft

- Use precise, objective, active-voice prose where clearer ("We evaluate..." / "The model achieves..."); eliminate hype words ("revolutionary", "groundbreaking", "dramatically") unless backed by exact figures.
- Maintain consistent terminology, tense (past tense for completed experiments/prior results; present tense for established facts, equations, and figures), and notation throughout.

## Step 4: Self-Audit & Cross-Review Handoff

Before delivering a manuscript draft:
- Verify all section cross-references, figure/table numbers, symbol definitions, and `[CITATION NEEDED]` placeholders.
- In ApexCluster multi-agent academic sessions (`gpt-6.2-astra` + Claude Science), hand off the completed draft for independent methodological and citation audit using the `peer-review` skill.
