---
name: sharpen
description: 'Use when a task or prompt needs to become deeper rather than bigger by adding domain-expert practices, rawer primary sources, concrete methods, and independent verification before rewriting the prompt. Not for clarifying ambiguity or executing the task.'
---

# Sharpen a task prompt

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Turn a user prompt into a deeper version of the same task without making it bigger, then return the rewritten prompt. Deeper means stronger craft on the original problem: starting from rawer primary material, using domain-specific methods and tools, and checking the result against independent evidence. Bigger means adding extra features, deliverables, or adjacent goals, which stays out.

This skill is read-only. You may inspect local files or context referenced by the task to name real inputs and tools accurately, and you write nothing to disk, version control, credentials, or remote systems. Never execute the rewritten task unless the user separately asks to run it.

## Analyze before rewriting

Before rewriting the prompt, answer four questions in order, grounded in the task domain rather than generic advice:

1. Name what an experienced practitioner in this field would do on this exact task that the current prompt fails to ask for.
2. Name the rawest primary material they would start from instead of summarized, pre-processed, or secondhand inputs.
3. Name the specific methods, measurements, and tools they would apply to that material.
4. Name the independent check or observable evidence, outside both the user and the assistant, that would show the finished result is right.

This step is done when all four answers are concrete, specific to the task domain, and stay inside the original scope.

## Rewrite the prompt

Rewrite the user prompt so it asks directly for the practices, primary material, methods, and independent proof from the analysis while preserving the original objective and scope.

Separate two classes of open decisions in the rewritten prompt:

- Choices an experiment can settle: instruct the executor to prototype or measure the competing options and recommend one based on what it observed.
- Product or preference choices that no experiment can settle: leave those explicitly for the human to decide instead of guessing or fixing them silently.

Before handing back the rewrite, remove any scope expansion that adds deliverables or goals the original prompt did not ask for, and replace vague quality phrases with the concrete methods and independent check from the analysis above.

This step is done when the rewritten prompt keeps the original scope, embeds all four analysis items, routes experiment-settleable choices to prototyping, and leaves preference choices open for the human.

## Stop conditions

- No task or prompt is provided: ask one question naming what task to sharpen and stop without inventing one.
- Workspace files, tools, or metrics mentioned in the analysis cannot be confirmed from available context: state the unverified assumption plainly instead of inventing paths, commands, or numbers.
- The user also asks to carry out the task in the same message: return the sharpened prompt first. The separate execution request covers the original task only. Proceed without a second prompt within that scope and its authority limits. Hold any expansion.

## What to hand back

Return the four numbered analysis items first, followed by the rewritten prompt in one copy-ready block, and stop there unless the user also requested execution.
