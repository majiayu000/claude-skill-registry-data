---
name: clean-comments
description: Remove redundant or obsolete code comments from selected files or changes. Bring uncertain constraints to the user for a decision.
disable-model-invocation: true
metadata:
  version: "1.0.0"
---

# Clean comments

## Establish the scope

Start with the target the user named or already agreed to in this task. **If no target was specified, ask what to clean and stop before editing.** A dirty working tree is not a scope selection. For example, “clean up the comments” on its own calls for a question: “Which files, selection, or changes should I cover?”

Use the full scope requested. A project-wide request includes unchanged files. A diff request covers only comments in the change. Read surrounding code for context. For a review or preview, report the same judgments and questions without editing.

## Read the code without the comment

What would the next maintainer miss? Above `sort_by_name(files)`, “Sort by name” repeats the call. “The first matching file wins” explains why order matters. Check where the caller selects a match.

Check who else reads the text. Leave license notices, documentation, and tool inputs intact. A field comment can supply CLI help. A suppression and its required justification can occupy separate lines. Treat comment markers inside strings as data.

## Decide what to remove

If any part of a comment claims a constraint, check it below before editing any part of that comment.

- **Delete clear noise directly.** Remove line-by-line narration, decorative dividers, commented-out code known to be obsolete, and reminders for work you can confirm is complete. If a comment mixes repetition with a useful fact, remove just the repetition when the fact stands on its own.
- **Keep useful information.** Preserve units, explanations of surprising behavior, and reasons for deliberate choices. A short overview can save readers a trip through several functions.

## Check claims about constraints

For each claimed rule, identify evidence beyond the comment that it applies today. Look where the rule matters: the consumer, a test that exercises it, a current contract, or a review decision that still applies. A local test of what the sender emits says nothing about what the receiver accepts.

Check the rule and its conditions separately. A source may confirm a limit but leave open when it applies or what counts toward it. If a missing detail could change a decision, treat the comment as unresolved and ask only about that detail.

- **Confirmed:** Keep the explanation. Flag any conflicting implementation separately.
- **Obsolete:** Remove the instruction when the evidence shows it no longer applies.
- **Unresolved:** If the only source is the comment itself, or the evidence leaves the rule in doubt, keep the whole comment intact **and ask the user**. This includes plausible claims that nothing nearby contradicts. Continue cleaning the other comments.

For example: “`jobs.py`, `submit`: the comment says the scheduler requires UTC. Our tests stop at serialization. Does the scheduler still require UTC?”

## Check the result

Review the diff for changes beyond ordinary comments. Preserve token boundaries, significant line breaks, and the code each directive applies to. If removing an explanation would require changing the implementation, keep it and point out the relevant symbol and reason. Leave the refactor to a separate request.

Summarize what you removed. For each pending decision, give the location, the possible constraint, what you found, and the specific question the user can settle.
