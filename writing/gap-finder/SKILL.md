---
name: gap-finder
description: >-
  Find research gaps worth solving, in one paper or across a field, and check each is not already closed — unstated assumptions, loose bounds, missing guarantees, unjustified heuristics, unexplained results, settings no work covers. Trigger when the user shares a paper and asks for weaknesses, gaps, open problems, hidden assumptions or room to extend it; or gives a topic or set of papers and asks "find the gap", "what is still open in X", "what could I work on in X", "find me a research question". Also trigger on "lemma autopsy", "weekly referee exercise", or requests to weaken one hypothesis in a lemma and locate the first proof step that breaks before reading the authors' discussion. Do NOT use to map or summarise a literature (literature-triangulation), justify a gap already chosen (gap-motivation-builder), stress-test the user's own conjecture (theory-counterexample-hunter), write a peer review (peer-review-writer), or just find papers.
---

# Gap Finder

Read a paper, or a field's papers. Find where the theory or the evidence is thin.

The goal is not to "critique" the paper in a reviewer sense. The goal is to find **gaps worth solving** — places where someone could contribute something new, however modest. A gap is valuable when: (1) the method works empirically but lacks theoretical justification, (2) the theory exists but under assumptions that don't match practice, or (3) a natural generalization is left open.

## Mode selection

- **Field scan** (a topic or several papers): read `references/field-scan.md` and
  follow it. Steps 1–5 below are not needed unless one paper needs a close read.
- **Full gap scan** (one paper): run Steps 1–5 below.
- **Weekly lemma autopsy:** run the compact protocol below on exactly one lemma.

## Weekly lemma autopsy

Use one in-scope lemma from spectral graph theory, community detection, GNN theory,
or the user's current area. The habit is one teardown per week, not an exhaustive
paper review.

Do not read the authors' limitations, discussion, or commentary on the lemma before
the attack. Reading the theorem statement and proof is allowed; the point is to make
an independent diagnosis before borrowing theirs.

1. **Freeze the lemma.** Copy its exact conclusion and hypotheses. Name the proof's
   dependency chain in at most five steps.
2. **Weaken one hypothesis.** Make one precise change only: connected → possibly
   disconnected, positive gap → nonnegative gap, independent → weakly dependent, or
   another mathematically explicit weakening.
3. **Predict the first break.** Before calculating, commit to the exact proof line
   expected to fail.
4. **Attack it.** Construct the smallest graph, distribution, matrix, or parameter
   regime that exercises the weakened hypothesis. Distinguish:
   - proof step fails but claim may survive;
   - claim is false, with a counterexample;
   - weakening is harmless and the lemma can likely be strengthened.
5. **Only now compare.** Read the authors' discussion or appendix and record whether
   they saw the same boundary. Their diagnosis does not overwrite the independent
   one.
6. **Log the next habit.** Record the paper, lemma, weakening, first failed step,
   witness, verdict, and next due week.

Lead with one verdict:

- **BREAKS — CLAIM FALSE**
- **BREAKS — PROOF ONLY**
- **SURVIVES — HYPOTHESIS LOOKS WEAKENABLE**
- **INCONCLUSIVE — NAME THE MISSING TEST**

Then report the weakened hypothesis, first failed line, smallest witness, and
author-comparison. One autopsy should produce one concrete diagnostic, not a list of
possible limitations.

### Autopsy failure modes

- **Post-hoc laundering:** reading the authors' limitation first and restating it as
  an independent finding.
- **Vague weakening:** saying an assumption is "strong" without changing it
  formally.
- **Proof/claim collapse:** treating a broken proof line as proof that the theorem is
  false.
- **Oversized witness:** reaching for a simulation before trying the smallest exact
  case.
- **Scope tourism:** choosing a lemma unrelated to the user's live research merely
  because it is easy to attack.

### When NOT to use lemma-autopsy mode

- The target is the user's own conjecture → `theory-counterexample-hunter`.
- The user needs a formal line-by-line proof check → `theorem-and-claim-audit`.
- The goal is a venue review rather than diagnosis practice → `peer-review-writer`.
- The paper has no proof or dependency-structured claim.

## The two failure modes

1. **Fake gaps.** Pointing out something the paper already addresses (in the appendix, in a cited companion paper, or implicitly via a well-known result). Always check before reporting.
2. **Trivial gaps.** "They don't prove convergence in infinite dimensions" when the method is for finite graphs. A gap must be *relevant* — someone would care about closing it.

---

## Step 1: Extract the paper's theoretical skeleton

Read the paper and produce a structured summary of exactly these items:

**Claims.** Every theorem, proposition, lemma, and corollary — stated precisely, with all quantifiers and domains. Also include any informal claims the authors make in prose ("our method converges", "this is optimal", "the complexity is O(n log n)") that aren't backed by a formal statement.

**Assumptions.** For each claim, list:
- Explicit assumptions (stated in the theorem)
- Implicit assumptions (used in the proof but not stated, or inherited from a cited result)
- Modeling assumptions (what the problem formulation assumes about the data/graph/distribution)

**Guarantees.** What exactly does each result promise? Distinguish:
- Existence vs. uniqueness vs. both
- Exact vs. approximate (and if approximate: what metric, what bound)
- Worst-case vs. average-case vs. high-probability
- Finite-sample vs. asymptotic

**What the method actually does vs. what the theory covers.** Many papers have a gap between the algorithm (which does X, Y, Z) and the theory (which only analyzes X under idealized conditions). Map this gap explicitly.

---

## Step 2: Probe each assumption

For each assumption in the skeleton, ask:

1. **Is it necessary?** Would the result fail without it, or is it a convenience assumption the proof uses but the result doesn't need? (If you suspect it's unnecessary, that's a gap: proving the result under weaker assumptions.)

2. **Is it realistic?** Does the assumption hold in the settings where people actually use the method? Common offenders:
   - i.i.d. data when the application is temporal/spatial
   - Connected graphs when real networks have isolates
   - Bounded degree when real graphs are heavy-tailed
   - Smoothness/Lipschitz when the function is learned by a neural net
   - Known number of communities when it's unknown in practice
   - Stationarity when the process is evolving

3. **Is it tight?** Could the result be strengthened by replacing the assumption with something weaker? Is there a known hierarchy of assumptions in this area, and where does this paper sit in it?

---

## Step 3: Probe each guarantee

For each guarantee, ask:

1. **Is the bound tight?** Is there a matching lower bound? If not, is the gap between upper and lower bounds large? A loose bound is a gap.

2. **Is the rate optimal?** For convergence results: is this the best achievable rate, or could it be improved? For complexity results: is there a lower bound that matches?

3. **Does the guarantee match the loss function / metric people actually care about?** Theory often proves something in L2 when practitioners care about L∞, or proves expected risk when high-probability bounds are needed.

4. **Is the asymptotic regime realistic?** A result that kicks in at n > 10^8 when datasets have n = 10^4 is technically correct but practically useless. Check if the paper's experiments are in the regime where the theory applies.

---

## Step 4: Identify the structural gaps

These are often the most valuable kind — not a weakness in a specific theorem, but a missing piece in the paper's overall theoretical architecture:

**Theory-practice gap.** The method includes a component (a heuristic, a hyperparameter choice, an initialization scheme) that has no theoretical justification. The experiments show it matters, but there's no theorem explaining why or when.

**Missing generalization.** The result is proved for a special case (e.g., undirected graphs, homogeneous networks, static settings) but the method is applied more broadly. The generalization to the broader setting is open.

**Missing connection.** The paper's technique resembles or could be connected to a known framework (optimal transport, spectral theory, information geometry, etc.) but the connection isn't made. Formalizing it could yield a cleaner proof or stronger results.

**Computational-statistical tradeoff.** The paper proves a statistical guarantee and separately proves a computational guarantee, but doesn't analyze whether achieving the statistical optimum is computationally feasible, or vice versa.

**Robustness.** The method is analyzed under clean conditions but not under noise, adversarial perturbation, or model misspecification. How do the guarantees degrade?

---

## Step 5: Rank and report

Not all gaps are worth pursuing. Before reporting a gap, check the paper's
appendix and any later work you can reach: mark it `closed by X`, `partly closed
by X; what remains: ...`, `not found closed` (say what you checked) or
`unchecked`. Never claim it is open on memory alone. Rank each gap by:

- **Evidence.** Shown by a counterexample or a theorem that visibly misses the case, or only suspected?
- **Tractability.** Is there a plausible proof strategy, or is this a known hard open problem?
- **Relevance to the user's research.** (If context is available — e.g., the user works on random walks, GNNs, spectral methods — flag gaps that connect to their tools.)

Output format:

### Paper skeleton
The structured summary from Step 1, kept concise.

### Gaps found
For each gap, state:
- **What's missing:** one sentence
- **Why it matters:** one sentence
- **Closure:** status and what was checked
- **How hard it looks:** easy extension / moderate / hard open problem / unclear
- **Proof strategy hint:** if one exists — what tool or technique might work
- **Connects to:** related work or frameworks the user could leverage

Order gaps by strength of evidence, then tractability, best first.

### What's solid
Briefly note what the paper *does* prove well — both for fairness and so the user knows which parts to build on rather than attack.

---

## Principles

- A gap you construct a counterexample for is worth ten gaps you merely suspect. If you can build a small example (a graph, a distribution, a function) where the paper's theory doesn't apply but its method is used, say so.
- Distinguish "the authors didn't prove X" from "X is false." The former is a gap; the latter is a flaw. Both are useful, but they lead to different research programs.
- Check the appendix and supplementary material before reporting a gap. Many papers address limitations there.
- If the paper cites a companion paper or technical report for proofs, note that the gap might be closed there — but flag it as "unverified" unless you can check.
- Be concrete. "The assumptions are strong" is not a gap. "Assumption 3 requires bounded spectral gap, but Barabási-Albert graphs have unbounded spectral gap, so the theory doesn't cover the most common synthetic benchmark" is a gap.

## Hand-offs

- Turn a suspected failure into a systematic counterexample search →
  `theory-counterexample-hunter`
- Audit the exact algebraic or analytic step → `theorem-and-claim-audit`
- Develop a surviving extension into a formal theorem → `flow-idea-to-proof`
- Write a venue-facing review of the paper → `peer-review-writer`
