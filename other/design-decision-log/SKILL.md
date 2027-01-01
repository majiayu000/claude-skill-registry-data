---
name: design-decision-log
description: Keeps a running list of the taste and design decisions the agent makes during implementation that the prompt did not specify, then outputs them with the alternatives considered so the user can override any of them. Use only when the user explicitly asks for a design decision log or invokes this skill.
disable-model-invocation: true
metadata:
  category: visual-media
---

# Design decision log

Follow this prompt from [Thariq (@trq212)](https://x.com/trq212/status/2136923689232855137) alongside the user's task:

> while implementing this, keep a running list of the taste and design decisions you run into that weren't in my prompt. Output them for me at the end, along with the other options you considered for each one.

The log shows the user choices they would otherwise have to discover. It does not set a visual direction or review quality.

## What to log

Log a choice when all three are true:

- The user's prompt, linked specs and project conventions did not settle it.
- You had a credible alternative.
- The user could notice the difference and reasonably prefer the other option.

Look at layout, hierarchy, typography, color, motion, copy, defaults, interaction, and empty or error states. API, CLI and document design count too when the choice shapes how something feels to use.

| Log | Skip |
| --- | --- |
| Opening details in a side panel instead of a new page | Using the side panel the user asked for |
| Hiding archived items by default | Reusing the project's existing button component |
| Writing "Nothing due today" for an empty list | Renaming a private helper |

## While implementing

Add each decision when you make it: the choice, the options you weighed and the reason. Keep the list in your working notes, not in the product or repository, unless the user asks for a file. Keep working; the log is not an approval gate.

If a later change replaces a decision, update its entry. If the user settles it, remove the entry.

If the skill is invoked after work has started, recover earlier decisions from the conversation and diff. Say which entries you reconstructed, and never invent alternatives to fill a cell.

## At the end

Compare the list with the finished work, then put the log in your final response. Order it by how much the user is likely to care. Use one row per decision and this exact table shape:

**Design decision log**

| Decision | Other options considered | Why |
| --- | --- | --- |
| Three-line inline preview | Hover preview, miniature editor, side panel | Immediately useful without crowding the composer. |
| Stationary orange caret | Blinking caret, paragraph highlight | Precise and visually quiet. |
| Click the excerpt to navigate | Passive excerpt, separate navigation button | One fewer control to learn. |

These rows are from Thariq's example. Match their detail: name what you built, list real alternatives, and give the reason that decided it. "Looks cleaner" is not a reason.

After the table, invite the user to name any row and the option they want instead. When they do, change the work and update the log. If nothing qualified, say so instead of padding the table.
