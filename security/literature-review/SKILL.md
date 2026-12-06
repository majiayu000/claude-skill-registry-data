---
name: literature-review
description: Conduct systematic academic literature reviews, evidence matrices, thematic syntheses, and verified bibliography tables. Use for related work surveys, state-of-the-art research reviews, and structured citation synthesis.
license: MIT
source: K-Dense-AI/scientific-agent-skills
---

# Systematic Literature Review

Adapted for ApexCluster from `K-Dense-AI/scientific-agent-skills` (`skills/literature-review`, MIT).

## Purpose

Turn scattered papers, session PDFs, and live search results into a rigorous, structured, bias-aware literature synthesis with traceable citations and clear research-gap identification.

## Step 1: Scope & Inclusion Criteria

Define the review protocol before collecting or summarizing papers:

1. **Research Question(s)**: Frame 1–3 explicit questions (for example, using PICO or Problem–Method–Metric axes).
2. **Inclusion / Exclusion Criteria**: Specify target time window, venue tier (peer-reviewed journals, top conferences, preprints clearly labeled as preprints), domain scope, and language.
3. **Source Discovery**: Use session files (`session_file_list`, `document_read`) and configured search tools (`web_search` / `mcp_call`) when enabled. If live search is unavailable, explicitly state that synthesis relies strictly on user-supplied documents and never invent missing references.

## Step 2: Structured Evidence Extraction Matrix

Extract consistent fields for every included study in a structured comparison table:

| Study (Author, Year) | Venue / Status | Core Method / Design | Dataset / Sample | Key Quantitative Finding | Main Limitation |
| --- | --- | --- | --- | --- | --- |

- Separate **primary experimental evidence** from **secondary commentary or survey citations**.
- Flag preprints, small sample sizes, unverified abstracts-only reads, and conflicting results transparently.

## Step 3: Thematic Synthesis (Not Paper Summaries)

Organize the narrative around **intellectual themes, methodological taxonomies, and open debates**:

1. **Taxonomy / Landscape**: Group approaches by mechanism or paradigm and highlight evolutionary lineage.
2. **Cross-Study Comparison**: Contrast strengths, trade-offs, benchmarks, and edge cases directly across groups.
3. **Consensus vs. Contradictions**: Explain *why* two studies disagree (dataset shift, evaluation metric, confounders, experimental protocol) rather than smoothing over discrepancies.
4. **Actionable Research Gaps**: Conclude with 3–5 concrete, testable open problems directly supported by gaps observed in the evidence matrix.

## Step 4: Citation Integrity Audit

- Every cited entry must carry a verifiable source (session file reference, URL, DOI, or arXiv identifier retrieved from real tool output) or be tagged `[UNVERIFIED — REQUIRES SOURCE LOOKUP]`.
- When exporting a standalone survey document via `document_create`, include the full bibliography and evidence table, then verify the artifact via `document_read`.
