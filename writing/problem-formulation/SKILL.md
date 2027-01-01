---
name: problem-formulation
description: >-
  Turn data and a goal, even a vague one, into a precise research problem, then justify the method from that formulation. Use whenever the user says "formulate my problem", "help me write the problem statement", "I have the data, what exactly is the task", "does my method fit this problem", "why this method and not a simpler one", "how do I justify this method", or a supervisor or reviewer says the methodology is not convincing, even if a method has already been chosen. Delivers a formulation, the difficulty that a method must handle, a check that could show a simple method is enough, and a method argument. Not for judging whether a gap is worth studying (gap-motivation-builder), attacking an idea's novelty and risks (research-idea-stress-test), vague business problems with stakeholders (industry-problem-framing), writing a paper's method section (method-section-writer), or restating an already formal idea in another formalism (theory-formalism-translator).
---

# Problem Formulation

A method can only be called suitable for a problem that has been stated precisely. Good scores do not make up for a method that has no reason to be there: a reviewer asks why this method answers this question, and the answer has to come from the problem.

So work in one direction: formulation, then difficulty, then requirements, then method. When the user arrives with a method already chosen, set it aside until the requirements are written, then check it against them. Writing the requirements while looking at the method bends them to fit it.

Where information is missing, state an assumption and carry on. Mark it so the user can correct it, and say which assumptions would change the design if wrong.

## 1. Formulate

- **Goal**: the decision or knowledge wanted, and what changes once it exists.
- **Sample**: what one unit is.
- **Inputs and output**: what is known at the moment of use, and what must be produced.
- **Definitions**: give every term the goal depends on a rule someone else could apply and get the same result, with its measure or threshold. A word that names the thing being studied needs a rule for recognising it, and, if it is followed over time or across sources, a rule for when two observations are the same one. If a threshold has no principled value, give a starting value and say it must be varied.
- **Assumptions**: how the data arose, what is missing, unlabelled or selected, and how each assumption could be checked.
- **Success**: the measure, the baseline, and a result that would count as failure. Without ground truth, say how a finding could still be shown wrong.

Say plainly if the data cannot support the goal, and what would have to be collected.

## 2. Find the difficulty

Name the simplest method a competent person would try first. Then name the property of *this* problem that would make it fail, and the mistake it would make.

A property that sounds hard is not yet a shown difficulty. Give the check that settles it: what to run or measure, and which result means the simple method is enough. If no difficulty can be named, say so and recommend the simple method. That is a good outcome, not a gap to fill.

## 3. Justify the method

List the requirements that follow from the formulation and the difficulty. Then give the method as a table:

| Part of the method | Requirement it serves | What shows it is needed |
|---|---|---|

Every part serves a requirement and every requirement is served. Remove a part that has no requirement, however standard or fashionable it is. "What shows it is needed" is a comparison or ablation whose result could go against the choice.

For a method the user brought: say which requirements it meets, which it misses and which of its parts nothing asks for. If it follows from a failure they have already observed, say it is justified and keep it, adding only the checks still needed.

## Output

Keep it to about a page: formulation, difficulty and its check, method table, then the assumptions that matter most. Lead with a sentence that says whether the method is justified now, or what has to be shown first.
