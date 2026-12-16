---
name: brand-palette-studio
description: Develop distinct brand colour directions, assign functional roles and generate square HEX swatches with measured foreground and background contrast. Use for logo colour options, palette boards, brand applications and choosing usable text combinations.
---

# Brand Palette Studio

Turn a visual brief into a colour decision with a reproducible proof.

1. Establish fixed colours, audience, tone, surfaces and required uses. Preserve locked values verbatim. Identify sampled or estimated colours as provisional. Never treat a screenshot as an approved specification.
2. Unless a count is supplied, propose three directions with different value structures, temperatures or accent behaviour. Explain the design rationale and the trade-off in one sentence each. Assign **paper** (base), **ink** (primary type), **accent** (highlight) and **on_accent** (type over highlight). Reuse a colour across roles when useful.
3. For each route, describe the mark on light and dark surfaces and one realistic application. Preserve approved logo geometry. Keep a weak decorative accent separate from text. Check that meaning survives without colour. Do not silently substitute a locked colour to improve a result.
4. Use the local proof tool below. Report the measured pairs and compare unrounded values to the supplied threshold. If no target is provided, report ratios only. An opaque, flat sRGB pair cannot establish readability over imagery, gradients, transparency, or whole-product accessibility. A text target does not automatically apply to logos.
5. Recommend a route, give all HEX values, highlight prohibited pairings and propose the smallest role change for failed pairs. Recheck any proposed correction. Keep print conversions, spot matches and proof approvals pending without a specified profile and physical proof.

## Local proof

Use Python 3.11+ from this skill folder. Adapt [the example](assets/routes.json) using anonymous labels. The tool accepts one to six routes, each with a distinct name of 1 to 15 characters (English letters, digits, spaces, ampersands and hyphens, beginning with a letter or digit) and four opaque six-digit sRGB HEX values. It reads a selected JSON file and prints ratios for ink on paper, on_accent on accent and accent on paper. The last pair is informational.

    python scripts/palette.py assets/routes.json --target 4.5 --svg proof.svg

The example target is illustrative. Omit it to measure only. Omit the SVG option for read-only use. Write a new local SVG only when a proof is requested, then inspect the board. No fonts, images or links are fetched. Exit 0 means measured without target failures, 1 means a required pair missed the target, 2 means invalid input or an unavailable output. Keep project-specific boards private.
