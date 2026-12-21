---
name: visual-check
description: Compare a built UI with its reference, such as a design file, a mockup or the previous version, using matching screenshots and a fixed rubric. Use when a screen must match a design, when a UI migration must not change the look, or when the user says it does not look right.
metadata:
  stage: ui
---

# Visual check

The reference is the spec. You do not change it to make a check pass.

## Before building

1. **Find what the repo already has:** components, tokens, icons, the styling system of
   neighboring files, and how to run the screen.
2. **Write down the target:** regions, sizes, spacing, type and colors from the reference,
   each mapped to an existing token or component. Mark anything new, and why.

"Functional first, polish later" is the main way this fails.

## Compare

Capture both sides with the same viewport, theme, data and scale. Then judge each row:

| Row | Fails when |
| --- | --- |
| Theme | Light or dark does not match. Fix this before judging the rest |
| Structure | A region is missing, extra or in another place |
| Components | A look-alike was used instead of the mapped component |
| Type | Size or line height is off by more than about 1px |
| Spacing | Padding, gaps or control heights differ from the target |
| Assets | A logo or icon was redrawn, stretched or guessed |
| States | Hover, focus, disabled, loading, empty or error differs or is missing |

Any failed row means `NOT VERIFIED`. Fix the failed rows, capture again, and judge again.

## When the look must not change

Capture the baseline before the first edit, for every state. Compare with an image diff,
not by eye. Investigate every difference. If the baseline itself looks wrong, stop and
ask.

## Output

The verdict (`VERIFIED`, `NOT VERIFIED` or `INCONCLUSIVE`), the rows with their result,
and the paths of both captures. Return the evidence to the caller. Record accessibility
separately. A visual match alone cannot establish it.
