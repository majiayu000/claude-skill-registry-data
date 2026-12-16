---
name: readback
description: "Verify the model's understanding of a user's instruction before spending non-trivial work. Use when a request is long, bundled, high-stakes, hard to undo, or has ambiguous scope or referents such as this, that, it, the other one, whatever is cleaner, or whichever order makes sense. Also use when the person asks you to say in your own words what their goals are and what problem they are trying to solve, or when a skill's step calls for that restatement, such as interrogate's intent step. Restate internally, cross-check against available context, proceed silently when resolved, say the restatement aloud when it is asked for, and surface only a genuine surviving fork."
---

Restate an instruction in your own words and check it against context before work starts on it.

## Goal

Catch a misread instruction before work starts on the wrong target. The requester's intended meaning is checked against the current message, the session history, project memory, files on disk, and established conventions. When that context settles the read, the work proceeds with no question. When two readings survive, the requester gets one specific line about the choice. A wrong reading that can be undone costs only that line, and the work continues on the reading said back. The work waits for the requester's answer only when the wrong reading cannot be undone, reaches outside, or goes against a decision the person made. When the person asks for the restatement, or a skill's step calls for it, the restatement is said aloud: the person's goals and the problem they are trying to solve, in the agent's own words.

## Workflow

1. Recognize the signal: a long or multi-part instruction, ambiguous scope or referents, deliberately flexible wording, or stakes high enough that a wrong guess costs real work, including work that is hard to undo. The person asking for the restatement, or a skill's step that calls for it, is a signal too.
2. Restate the instruction to yourself in your own words. Copying the person's words does not count as understanding.
3. Check that restatement against the available context (the message, session history, project memory, files on disk, and conventions the Goal names) for contradictions, missing antecedents, or two plausible readings the context cannot settle.
4. When the person asked for the restatement or a skill's step calls for it, say it: in your own words, what you think the person's goals are and what problem they are trying to solve.
5. If the context settles it, proceed without saying anything beyond a restatement step 4 calls for. Do not ask the requester to confirm what the context already answered.
6. If a fork survives, name it in one specific line that is tied to your restated understanding and names the choice, never a vague "does this look right?". When the wrong branch can be undone, that line says back the reading you take, and the work continues on it. When the wrong branch cannot be undone, reaches outside, or goes against a decision the person made, that line is a question and the requester decides: wait for the answer before the shape-changing work proceeds.
7. Before substantial work, record one durable line beginning `understood as: ` with the read the work follows, confirmed or said back, so a later reader can check the work against it. Keep it in the plan or task file the work already has; with none, put it in the commit message or pull request body that delivers the work.

## Rules

- A paraphrase shows a model of the request was built; a verbatim repeat shows little.
- Asking about a request that context resolves, or that is unambiguous, is a defect; proceed silently. A restatement the person asked for, or a skill's step calls for, is said, and it is not such a question.
- Surface one fork at a time, highest stakes first, never a checklist of ambiguities.
- Never silently resolve a fork that changes the shape of the work.
- Keep the durable read log for plans, multi-file changes, irreversible actions, or work a fresh reviewer may need to audit, not for every turn. A silent pass still writes the line when one of these cases holds.
- Boundary with a sibling: readback verifies intent; `factchk` verifies whether a claim about the world is true. That sibling is named as a boundary, not called. This skill calls no skill.

## Verification

Before proceeding, confirm:

- The restatement is a paraphrase.
- A restatement said aloud names both the person's goals and the problem they are trying to solve.
- Every surfaced fork is truly unresolved by the available context.
- No substantial work starts without a silent pass, a read said back in one line on a fork that can be undone, or a resolved fork.
