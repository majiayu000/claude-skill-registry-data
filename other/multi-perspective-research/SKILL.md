---
name: multi-perspective-research
description: "Research a question or topic for a talk, report or article. Load before any web search. Triggers: deep research, 深度调研, 调研某个产品/公司/赛道. Not for one fact. Picking an option or go/no-go → product-rd-workflow."
---

# Multi-Perspective Research

Use this skill when the user wants to research, investigate or understand a topic in depth: before writing a document, for research on a competitor, an organization or a field, to prepare a talk or a negotiation, or when a selection or assessment gate of `product-rd-workflow` needs research groundwork. A single question returns only the most popular surface consensus. This workflow asks from several perspectives in a fixed structure, which brings out disputes, interests, historical precedents and the blind spots of a field.

The method is adapted from STORM (Shao et al., "Assisting in Writing Wikipedia-like Articles From Scratch with Large Language Models", NAACL 2024; open-source implementation: `github.com/stanford-oval/storm`). In the paper's evaluation, experienced Wikipedia editors judged more of its articles to be well organized (by 25 percentage points) and broad in coverage (by 10) than those of an outline-driven RAG baseline (`aclanthology.org/2024.naacl-long.347`). Its successor, Co-STORM (Jiang et al., EMNLP 2024), adds a dynamic mind map and a moderator, which looks for blind spots by asking questions from information that was retrieved but never used. The core insight of STORM is that research quality depends on the **diversity of the perspectives that ask the questions**, not on how any one question is worded.

**What the evidence supports, narrowed after checking external sources.** Asking from several perspectives improves the *coverage, organization and discovery of blind spots* in writing and research synthesis. The evidence does **not** show that having one model play several debating personas reliably makes the facts more correct. Two independent evaluations (Smit et al., "Should we be going MAD?", ICML 2024, PMLR v235; and "Stop Overvaluing Multi-Agent Debate", arXiv:2502.08788, 2025) both found that debate between personas of the same model often fails to beat single-model baselines such as self-consistency. The dependable gains come from using different models and from real retrieval. This skill therefore uses perspectives for **questions and coverage**, and leaves correctness to the evidence rules below.

## When not to use it

- The user already has a solution and wants it questioned and stress-tested → `grill-me`.
- The request is really a delivery decision (a selection, a feasibility assessment, an evaluation of a solution) → the matching gate of `product-rd-workflow` owns the decision and its evidence standard; this skill only produces the groundwork. Judge by the wording of the request. If it **names candidates to choose from** or **asks for a verdict** ("选哪个" (which one), "要不要" or "该不该" (should we), "可不可行" (is it feasible)), use `product-rd-workflow`. If it is pure research on a topic or field, or preparation for writing, use this skill. If a decision comes up during the research (the user starts asking "那选哪个", "so which one do we pick"), hand over to `product-rd-workflow` right then.
- A simple, one-off factual question that one lookup answers → answer it directly, without this workflow.
- If the host also has another deep-research skill installed, you must still follow this workflow. That skill may serve only as a search tool and cannot replace the workflow.
- Finding the root cause of a bug or a production problem must go to `defect-diagnosis`. Reviewing finished work to extract lessons must go to `skill-extraction-workflow`.

## Core workflow

Run the coverage preflight first, then the four steps in order. Prompt templates are in `references/research-prompts.md`.

**Light mode.** For a quick overview you may run only steps 1 and 3. In this mode:

- The output **must not contain an actionable recommendation or any load-bearing conclusion**.
- Without the contradiction map, the list of findings **must not claim to be ranked by reliability**, because judging reliability depends on the contradiction map and the self-review.
- Deliver the result only as an exploratory overview, still with a `grounded` or `ungrounded` label on every finding.

Any brief that contains an actionable recommendation, a load-bearing conclusion or a reliability ranking must complete steps 2 and 4 and include a list of items still to be verified.

0. **Coverage preflight.** Before the first search, write the coverage matrix: `research question / load-bearing claim | required evidence classes | where to search | condition for closing | status`.
   - **Evidence classes follow from the claim.** Distinguish at least four: leads from the user, first-hand or official material, independent external evidence, and counterexamples or negative evidence. Add the matching class when a claim depends on recency, scale or causation.
   - **User leads.** Mark this class `not applicable` only when the user really gave no material or leads at all, and then state the reason and how it limits the conclusion. If the user gave any material, never mark it `not applicable`. Never invent leads to fill the four classes.
   - **Closing a cell.** Close each cell with a source retrieved in this round, or state that the evidence is unavailable or not applicable and how that limits the conclusion. While the matrix is open, you may deliver only targeted or partial research and must not claim that the deep research is complete.
   - **Basis.** The external methods behind this step, and where they apply, are in `../skill-extraction-workflow/references/external-practice-controls.md#research-coverage`.
   - **Research on an organization.** State the estimand, meaning exactly which entity the figures describe: a single legal entity, the consolidated group, a brand or business unit, or a network. Give the basis and the as-of date. **If the basis is weak, call it only a "bounded working definition", and keep headcounts and ratios out of load-bearing conclusions.** For places to look, start from `references/public-disclosure-channels.md`; for fetching and parsing, see `references/public-data-acquisition.md`; for the detailed limits, see `references/evidence-controls-and-program-mode.md` §1.

1. **Perspectives.** Choose 3–6 perspectives that will give *different answers* on this topic. The default five are the practitioner (does this every day), the researcher (peer-reviewed evidence), the skeptic (the strongest opposing argument), the follower of interests (who profits from the current narrative) and the historian (precedents and patterns). Replace those that do not suit the topic, for example with a regulator, an end user or a competitor. Each perspective gives its core position, its strongest evidence, and one thing that only this perspective would say.
2. **Contradiction map.** Work out which claims of the perspectives conflict directly; which perspective has the strongest and which the weakest evidence, and why; what all perspectives agree on (probably true); what no perspective mentions (the blind spot of the field, often the most valuable finding); and which one question, once answered, would resolve the largest contradiction.
3. **Synthesis brief.** It contains:
   - A one-paragraph summary for a decision maker, with nuance rather than headlines.
   - The key findings, each marked with the perspectives that support or question it and **ranked by reliability only when all four steps have run**. Light mode gives an unranked list without these marks, because both depend on the contradiction map. Label each finding with one of three claim types: "stated by the source", "inference supported by evidence" or "author's judgment". The exemption for direct observations, and the rules that bind the whole brief, are in `references/evidence-controls-and-program-mode.md` §1.
   - One hidden connection that is visible only when all perspectives are read together.
   - One actionable recommendation for the user's role (**only when all four steps have run**).
   - One frontier question whose answer would change the overall understanding.
4. **Self-review.** Give the confidence in each finding, the weakest link, whether any perspective is over-represented, whether a sixth perspective is missing, and which conclusions are only the model's prior and not yet supported by real evidence.

## Hard rules for evidence

- **What a simulated perspective says is a hypothesis, not a fact.** Without retrieval behind it, it reflects the model's prior.
  - Label every key finding `grounded` or `ungrounded`. `grounded` holds only when a **search or fetch tool call actually made in this session** returned content that supports the finding. What counts is a tool call record that can be found in the session, not whether the citation looks right.
  - The evidence table must give the source link and the key excerpt retrieved. A URL written from memory, a source that was not actually fetched, or a finding without a citation is `ungrounded` by default. If you cannot show the trail of tool calls at all, the whole deliverable drops to an exploratory draft.
  - **This is a discipline that a reviewer can falsify, not a mechanical gate.** Each `grounded` row must quote verbatim the tool call it rests on: the search terms or URL, the excerpt retrieved, and where the call can be found in the session. The reviewer can then go back and try to refute it. A row that cannot show this is `ungrounded`.
  - **If the current session cannot search or fetch, every finding must be labelled `ungrounded`, and the whole output may be delivered only as an exploratory draft.**
  - Rows inherited in a multi-round program are the only exception. They do not pass for `grounded` in this session: they carry their own status, `grounded@round-N`. Its meaning and limits are in "Multi-round program mode".
- **Load-bearing conclusions must really be verified.** This covers numbers, attributions (who proposed or published something), versions, timelines, and any conclusion the user will act on. Where retrieval is available, verify them with real searches or first-hand sources before you present them as facts. Where it is not, say plainly that they are unverified and lower the confidence. Never pass them off as verified.
- **For an important decision, check correctness first with real retrieval plus an independent reviewer other than the same model** (another model, or a person, who challenges the result), not with more rounds of debate between personas of the same model. Such debate helps coverage but gives no reliable gain in correctness, as explained above.
- **In the contradiction map, look for blind spots the way the Co-STORM moderator does.** When you have retrieval, go through what was retrieved but not written into any perspective, and generate one or two more questions from it. Blind spots often hide in discarded search results.
- **Never invent a citation.** If you cannot give a real source that opens, do not cite one; label the finding `ungrounded` instead.
- **A full four-step deliverable must keep three layers apart:** consensus (all perspectives agree), disputes (the contradiction map) and blind spots (nobody mentions them). Blending the three into one smooth survey is the failure this skill exists to prevent. Light mode skips step 2, so mark the dispute and blind-spot layers "not analyzed (contradiction map skipped)". Do not leave them blank, which would read as "no disputes".
- **Before you publish a derived aggregate, reconcile it within its source and check its bounds.** If an aggregate feeds a load-bearing conclusion **and the source gives a control total, you must reconcile it once within the source**: the sum of the components against the total the source states, or the sum of the sub-entities against the total the parent states. If the source has only detailed records and no control total, do **an independent recalculation plus a bounds check, and state the uncertainty**. Do not reject a legitimate aggregate only because there is nothing to reconcile it with. The order of diagnosis and the ban on tuning toward a target are in `references/evidence-controls-and-program-mode.md` §2.
- **Before a negative result enters a load-bearing conclusion, show that the method can detect a positive one.** "There really is no relation" and "the measure cannot detect any relation" look the same from outside. A negative result is a finding only once the method has been shown to detect a match in a case where one is known to exist. Until then it is **untested**, and must not be written up as refuted. The positive control (self-matching without shortcuts), the null control (shuffling that preserves the distribution) and the limits of the diagnostic range are in `references/evidence-controls-and-program-mode.md` §2.
- **Compare values or draw trends only within one definition, or within a harmonized definition that has independent support.** The comparability vector, the semantic basis for a change of coding, period normalization and the need for a mapping that can be recomputed are in `references/evidence-controls-and-program-mode.md` §2.
- **Do not trust the entity resolution built into a third-party dataset by default.** Before you filter by ID, sample the raw fields and check them; record the sampling method, the sample size and the decision threshold. Where feasible, filter on the raw text fields instead, and **check both precision and recall**. Sampling for both merges and splits, the denominator for complete recall, and the ban on treating a union as a lower bound of recall are in `references/evidence-controls-and-program-mode.md` §2.
- **In research that collects public data, most of the cost is often rework, so there is a baseline order.** Define the object of study and the estimand → list the source or channel classes that apply to each load-bearing claim, without digging into any yet → rank them by yield per unit of effort → fix the definitions (period, scope, unit, revision) → fetch the data and check it on the spot → dig deeper → write last. However you reorder, **the estimand and the definitions must exist in writing before any load-bearing conclusion**: these two steps are not a preference about order but a condition for the conclusion to hold. When you may reorder, and how to rank, are in `references/evidence-controls-and-program-mode.md` §3.
- **Before you accept any "pass", prove that the checker can report a failure.** Point it at an input you know is bad and see whether it complains. If it does not, it can only ever say "pass". Five common ways checkers fail, and how to cover combinations, are in `references/evidence-controls-and-program-mode.md` §2.
- **When a channel produced nothing, say which kind of nothing it was.** The four kinds and the rules for a register that spans rounds are in `references/evidence-controls-and-program-mode.md` §4.
- Run the self-review (step 4) before delivery. A brief that skipped it may be delivered only as a draft and must not claim that the research is complete.

## Multi-round program mode

When research on one object or topic runs over several rounds or sessions, and each round builds on the last, follow this section as well as the ones above. It does not apply to a single round of one-off research. The prerequisites and the details of each point are in `references/evidence-controls-and-program-mode.md` §5.

- **At the start of a round, answer two questions before doing anything.**
  1. Where is the program-state note? It is a status record kept with the deliverables, and its **one canonical location must be registered**. It contains at least the program goal, the rounds covered so far (covered-through), the next step and the round of the last update.
  2. Are this round's estimand and definitions the same as in earlier rounds?

  Reconciliation under a single writer, recovery of half-finished work and versioning of definitions are in `references/evidence-controls-and-program-mode.md` §5.
- **Evidence passes between sessions through the evidence table, and inherited evidence does not stay fresh by itself.** In a multi-round program, a `grounded` row in an earlier evidence table (source link, excerpt retrieved, and where the call can be found in that round) is the anchor this round uses to cite that finding.
  - An inherited row carries its own status, **`grounded@round-N`**. It is not written as, and does not equal, `grounded` in this session. Older tables may carry it as `grounded@第N轮`; the status is the same.
  - The hard rules about tool calls made in this session, and about labelling everything `ungrounded` without retrieval, apply only to claims **new in this round**. Inherited rows keep the label of their original round.
  - The rules for rechecking recency and fetching again are in `references/evidence-controls-and-program-mode.md` §5.
- **The moment a second published copy appears, create a register of copies. When research turns into a program, go back and list the copies that already exist.** Give one row each to the local text, cloud documents, whiteboards, rendered charts and static exports: `copy | location | status (active/retired/superseded/ephemeral) | canonical source it derives from | last synced round`. Copies derive in one direction, starting from the canonical text, and never in a loop. The structural consistency checks and the steps for retiring a copy are in `references/evidence-controls-and-program-mode.md` §5.
- **Close a round according to what it exposed.** The question is not what the round did but **whether it put load-bearing conclusions or published copies in front of other people to use**. The closeout tables, the provisional channel for named recipients and the closeout of an internal round are in `references/evidence-controls-and-program-mode.md` §5.
- **Re-verify an inherited pipeline before you reuse it.** Last round's fetch scripts, parsing methods and definition mappings are hypotheses, not a trusted oracle. **Running the self-check once and confirming one known value is only a smoke test, not a completed re-verification.** The invariants to check and the coverage record are held only in `references/evidence-controls-and-program-mode.md` §3 (incremental updates); follow them there. A pass last round guarantees nothing this round.
- **When you hand over for a decision, hand over an interface and leave the decision to the reader.** Multi-round research often ends by handing over to the decision owner. Hand over three things: the list of points to decide, each with the state of its evidence and its limits; a pointer to the evidence table; and the record of conclusions changed across rounds (which conclusion was corrected or overturned in which round, and on what basis; this traceability is evidence of credibility that only multi-round research has). A research deliverable stops at what the evidence says and what is still missing. Choosing an option for the user exceeds your authority; decisions go through the entry in "When not to use it".

## Closeout

Write the brief, its tables and its labels in the user's language. Keep `grounded`, `ungrounded` and `grounded@round-N` as they are.

**Every research brief must come with two tables.** A deliverable that lacks either one is unacceptable.

1. **The coverage matrix with its closing results.** Any deliverable called "complete" or "deep" research must show all four classes, row by row: user leads, first-hand or official, independent external, and counterexamples or negatives. A missing class is an open cell; leaving its row out does not make it covered.
2. **The evidence table, finding by finding,** with one row per key finding: `finding | grounded/ungrounded | source link + excerpt retrieved, or the verification still to do`. In a multi-round program, an inherited row may be `grounded@round-N` (see "Multi-round program mode"). A `grounded` row that lacks either the source URL or an excerpt actually retrieved drops to `ungrounded` automatically.

Also include the list of perspectives with the reasons for any replacement, the main points of the contradiction map, the result of the self-review, and the suggested next step (ready to use, a list for human verification, or hand over to the decision owner).

**When the object is a specific organization**, also include:

- The **estimand statement**: whether the target is a single legal entity, the consolidated group, a brand or business unit, or a network, with the basis and the as-of date.
- The **record of channel classes walked**: which classes you went through, what boundary each search had, and which you did not try or could not get through (see `references/public-disclosure-channels.md`).

The channel record does not decide whether anything is closed. Closing and downgrading are still decided by the coverage matrix in this section, by which load-bearing claim needs which class of evidence. **Never write "blocked" or "retrieved but not enough to close" as "no match".** **Do not call a set of channels "exhausted" or "mined out", and do not write "we checked and there is none".** Write only which classes you walked, the search boundary of each and which you did not try; that can be checked.

**Downgrades:**

- If the coverage matrix has an open cell, the title and the conclusion must drop to "targeted research" or "partial research", and every gap must be written out cell by cell.
- If this session made no real retrieval call at all, the output **must carry "Exploratory draft (no retrieval, everything ungrounded)" as a banner on its first line** and must not be named or described as a research brief or research report. Valid inherited `grounded@round-N` rows in a multi-round program are exempt: they keep their original label, neither downgraded nor passed off as `grounded` in this session. The forced downgrade applies only to claims new in this round.
- A finding that is still `ungrounded` must not enter the actionable recommendation; it goes only into the list of items to verify. Every source the recommendation cites must appear in the evidence table. A deliverable that cites a source outside the table is unacceptable.

**Presentation:**

- **Keep reflection on your own process out of the deliverable.** Put corrections straight into the text and method lessons into the skill. Never append a log of rounds at the end; see `references/evidence-controls-and-program-mode.md` §5.
- **A disclaimer cannot rescue a wrong form of presentation.** When the form claims more than the evidence supports, you must change the structure. The test, which is to delete the disclaimer and see what is still claimed, is in `references/evidence-controls-and-program-mode.md` §5.
