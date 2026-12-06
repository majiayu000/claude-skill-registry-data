---
name: peer-review
description: Perform rigorous, constructive academic peer review auditing methodology, statistical validity, logical soundness, citations, and reproducibility. Use for paper review, rebuttal preparation, and manuscript QA.
license: MIT
source: K-Dense-AI/scientific-agent-skills
---

# Academic Peer Review & Methodological Audit

Adapted for ApexCluster from `K-Dense-AI/scientific-agent-skills` (`skills/peer-review`, MIT).

## Purpose

Deliver independent, high-signal referee reports that uncover methodological flaws, statistical errors, unsupported claims, and reproducibility gaps before journal or conference submission.

## Step 1: Independent Audit Dimensions

Evaluate the manuscript systematically across six dimensions:

1. **Research Question & Contribution**: Is the problem clearly motivated, non-trivial, and accurately positioned relative to prior work? Are claimed contributions actually proven by the text?
2. **Methodological Soundness**: Inspect experimental controls, baselines, ablations, data-leakage risks, train/test contamination, confounding variables, and mathematical derivations line by line.
3. **Statistical Rigor**: Check whether statistical tests match data distributions, whether multiple-comparison corrections (Holm/Bonferroni/FDR) are applied, whether pseudoreplication or p-hacking risks exist, and whether effect sizes + uncertainty intervals accompany p-values.
4. **Claim–Evidence Traceability**: Flag every statement in the Abstract, Introduction, or Conclusion that overclaims beyond the actual reported tables, figures, or derivations.
5. **Reproducibility & Transparency**: Check availability of hyperparameters, dataset splits, random seeds, compute budgets, code/data statements, and honest limitation disclosure.
6. **Clarity & Presentation**: Audit notation consistency, figure/table legibility, caption completeness, and citation formatting.

## Step 2: Structured Referee Report Format

Structure every review clearly so authors can act immediately:

- **Summary (3–5 sentences)**: Objective summary of what the paper attempts and claims (demonstrates accurate comprehension).
- **Strengths**: 2–4 concrete, specific strengths tied to sections/tables.
- **Major Issues (Blocking)**: Numbered findings with exact section/equation/table reference, *why* it threatens validity, and a *concrete, actionable fix*.
- **Minor Issues & Presentation**: Typos, ambiguous wording, missing axis labels, notation slips, or citation mismatches.
- **Questions for Authors**: Focused clarifying questions suitable for a rebuttal phase.
- **Overall Assessment**: Clear readiness verdict (Accept / Minor Revision / Major Revision / Reject-and-Resubmit) with confidence level and explicit scope of what was verified vs. not directly checked (for example, raw code execution).

## Step 3: Cross-Vendor Review Etiquette

- Critique the work rigorously and constructively—never dismissive or vague.
- Quote exact equations, table cells, or claims from the draft when raising an objection; never fabricate numbers not present in the manuscript.
- In ApexCluster academic routing (`gpt-6.2-astra` ⇄ Claude Science), operate on a read-only view of the manuscript so review remains strictly independent of drafting.
