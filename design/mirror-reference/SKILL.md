---
name: mirror-reference
description: Adapt a design, interaction, or API from a reference outside this repository that the user points at (a URL, another repository, or a sibling checkout) into this project's own components, following it without copying it, or survey what such a reference has worth taking.
argument-hint: "<url-or-path>... [target-area]"
---

## Context

Current branch and status: !`git branch --show-current; git status --short | head`

UI or primitives directories: !`out=$(find . -name node_modules -type d -prune -o -type d \( -iname ui -o -iname primitives \) -print 2>/dev/null | head -5); echo "${out:-(none)}"`

## Instructions

**The one rule: take the pattern and leave the skin.** Never copy class strings, design tokens, colors, or names from a reference, even renamed; the result reads as native to this repository. Before reporting, open [examples/deviation.md](examples/deviation.md), and check the draft against [examples/rejected.md](examples/rejected.md).

### Process

1. **Read the ask** from `$ARGUMENTS`: one or more references (a URL, an owner/repo, or a local sibling path) and an optional target area where the pattern lands. Without arguments, infer both from the conversation.
   - An open ask that names no pattern ("what can we learn from this") starts with the survey in step 2.
   - An ask to study a reference without implementing it ends with the pattern analysis and deviation notes, and zero edits.
   - An exemplar inside this repository that a brief says to match is not a reference. Follow the brief and leave this skill.
2. **Survey, for an open ask.** Map the reference and this repository on the same axes and return three lists: what to adopt, what to skip and why, and what the reference lacks that this repository has. Each item cites files in both. Adapt only the items the user picks.
3. **Study each reference** and name the pattern that makes it work, apart from its styling. Read a repository through `gh` rather than its rendered site.
   - When its value is how it presents information, that presentation is the pattern: what it shows, how it groups and orders it, and the marks that let a person scan it, such as flags, badges, or status dots. An ask not to copy the reference exactly leaves out its styling, never its information layout.
   - For an interaction, operate the reference first. Record the gesture, how position or speed changes the response, what happens when it is interrupted, and the final state. With only a still or an excerpt, separate what you observed from what you guess.
   - With several references, each contributes one named pattern class (language, density, page skeleton, interaction grammar), stated as a take and a not-take.
   - Read a reference's recent direction from its dated git history, because current files do not show which parts are leftovers.
4. **Implement the pattern** in this repository's conventions and primitives, with the nearest siblings deciding naming, placement, and import style. Search for an existing primitive before writing a new one; a parallel implementation states what it rejected and why.
5. **Verify** with the repository's own checks, and render a UI result in a browser (`verify-ui` when installed). For each adopted interaction, compare the same gesture and its reversal on both versions while it moves, with representative data volume and input speed. Name each behavior left untested; resting states alone never support a claim that the motion matches.
6. **Write the deviation report**: where the implementation differs from the reference and why (this repository's idiom, constraints, or design system), where it matches, and which reference each adopted pattern came from.
