---
name: carbon-for-ai
description: "Use when designing, building, or reviewing AI-assisted experiences that explicitly adopt IBM Carbon, covering Carbon for AI transparency and explainability, AI label placement and revert behavior, AI styling and enabled components, and AI chat handoff."
metadata:
  author: "devcui"
  version: "1.0.0"
---

# Carbon for AI (IBM)

This skill turns the official Carbon for AI foundation page and AI label component pages read on 2026-12-25 into rules for an agent. It is this library's synthesis, not an IBM publication. Carbon for AI extends Carbon with a distinct visual and behavioral identity for AI experiences in IBM products. It owns the transparency, explainability, AI styling, and AI label rules that sit on top of the ordinary Carbon components.

## Scope and precedence

- **Use only with Carbon for AI.** Apply this skill when the product explicitly adopts IBM Carbon for an AI experience. It defines how AI presence is disclosed inside a Carbon UI; it is not a general guide to designing AI features in other systems. Do not apply its styling to `tob-*`, `toc-*`, or Spectrum surfaces.
- **Never use AI styling as decoration.** Brightness, glow, gradient, and the AI label exist only to identify AI involvement and lead to explanation. The official page is explicit that these elements are not decorative.
- **Precedence.** User requirements and the accessibility contract come first; then the installed Carbon and Carbon for AI packages and their current documentation; then this summary. `carbon-design-foundations` owns the Carbon theme and token rules, `carbon-components-and-patterns` owns the underlying component, `carbon-content-design` owns the wording, `carbon-react` or `carbon-web-components` owns implementation, `web-*` owns behavior and accessibility acceptance, and `carbon-visual-review` owns review.
- **Respect the public boundary.** Several deeper Design for AI pages and Figma libraries linked from the public page are marked IBMers-only. Do not present their contents or access as public Carbon requirements. The public guidance below is sufficient to mark, explain, and revert AI content.

## Transparency and explainability

- **Mark AI presence.** Use the AI label and AI styling wherever AI generates or recommends content, at every level from a single word to a whole page. A consistent identity lets users recognize AI presence and recall where to learn more. Make the extent of AI presence clear rather than implying that an unlabeled part of the page is also AI-generated.
- **Make explanation part of the workflow.** Do not add a separate explanation destination that breaks the task. Show an in-context summary when the user asks for it, keep distractions out of the main flow, and reveal deeper detail only as needed.
- **The AI label is the path to explainability.** It is the primary indicator that AI is present and the trigger for the explainability popover. The popover is the first layer: a quick, in-context summary for that instance, with optional interactive content and further detail. Carbon calls the label accessible, interactive, and intended to reinforce transparency, accountability, and explainability.
- **Use the provided AI styling and tokens.** Carbon for AI extends IBM Design Language with light-inspired brightness, glow, and gradients that coexist with Carbon themes. The AI color and style tokens live inside the main Carbon themes and do not need a separate theme or elements package. Use those tokens for custom AI variants and instances; do not hard-code AI colors or invent a parallel AI theme.

## AI label

- **What it is.** The AI label (formerly "AI slug") marks an AI instance and opens its explainability popover. It is not a trigger for AI actions such as regenerate; those use their own UI icons. It should never be used as decoration or as a general tooltip.
- **Variants.** Default is for most components and container-level use, for both broad and focused AI instances. Inline is only for small, focused instances and is often paired inline with text. Its anatomy is the AI indicator button that opens the popover, a translatable "AI" text label, and the popover that contains the explanation and optional interactive elements.
- **Placement.** Containers: upper right with margin, never flush to an edge. Inputs: right side, vertically centered. Icon groups: far left, except after an icon whose interaction changes its size or position, such as expandable search or sort. Data table: whole table at the top right of the table header; whole column at the far right of that column header; whole row at the far left before selection and expansion controls; single cell inline to the left of the cell text.
- **Behavior.** The label opens the popover like a toggletip. Never disable the label merely because the surrounding component is disabled or read-only. When the user overrides AI-suggested content, the AI styling is removed and the label becomes a revert icon button; activating it restores the AI content, styling, and label. Users should always be able to switch back to the original AI-generated content.
- **Keyboard and assistive behavior to preserve.** The trigger stays in the tab order. Enter or Space toggles the popover while focus stays on the trigger. If the popover has interactive content, Tab reaches its first element; with text only, or after the last interactive element, Tab closes it and moves to the next page tab stop. Escape closes it and returns focus to the trigger. Inside an input the label is an additional tab stop; deleting an AI-supplied value with Delete turns the label into a revert icon that restores the value. The accessibility page documents these interactions, while its status table lists keyboard navigation as "Not available" (missing test status). Treat them as documented expectations, verify the installed version with `web-keyboard-focus-and-dialogs`, and do not claim they were tested here.

## AI-enabled components and assets

- **AI components keep their normal behavior.** Carbon components with AI presence adopt the AI visual style when the AI label is turned on but still function like the standard component. The official Carbon for AI page lists Checkbox, Data table, Date picker, Dropdown, Form, Modal, Number input, Radio button, Select, Tag, Text input, and Tile.
- **Every AI component requires the embedded AI label and explainability popover.** Do not ship an AI-styled component without its label and path to explanation. The same revert behavior applies: after a user overrides AI content, the default variant returns and a revert-to-AI control restores the original.
- **Figma.** In the "(v11) All themes" library, take the normal component asset, then choose Change variable modes → AI presence → All AI elements. Do not create an AI-looking asset by manually applying colors.
- **Code.** AI styling is available through the Carbon components' AI style mixin in React and Web Components; the official page points to the React and Web Components Storybooks for AI label usage. Use installed types and `carbon-react` or `carbon-web-components` rather than inventing props.
- **AI chat.** Carbon describes AI chat as a conversational framework between a user and an AI for tasks, insight finding, and document tracking. The public repository is carbon-design-system/carbon-ai-chat and the package is `@carbon/ai-chat`; the deeper chat pattern and component library links are IBMers-only. Do not claim internal chat guidance as public.

## Accessibility review

- Ask whether the user knows AI is being used. Mark AI presence and explain whenever an explanation exists. Keep AI labels reachable and operable; check the popover's focus return, Escape behavior, and interactive contents with `web-keyboard-focus-and-dialogs`.
- Carbon states that the AI style elements and components were tested against its existing contrast, color, and type standards, and that glow is kept at container edges with limited spread to preserve readable contrast. Still verify rendered contrast and forced-colors behavior under `web-accessibility-and-themes`; do not accept decoration as evidence.
- Review AI surfaces under `carbon-visual-review`: look for unlabeled AI content, decorative use of AI styling, missing explainability, unreachable labels, missing revert paths, and AI-styled components that no longer behave like their standard counterparts.

## Related skills

- `carbon-design-foundations`: themes, layers, and token ownership.
- `carbon-components-and-patterns`: the underlying components and patterns, and standard component behavior.
- `carbon-content-design`: AI copy, labels, explanations, and error wording.
- `carbon-react`, `carbon-web-components`: AI label and style implementation in the chosen official stack.
- `carbon-visual-review`: rendered review.
- `web-accessibility-and-themes`, `web-keyboard-focus-and-dialogs`, `web-forms-and-recovery`: accessibility and keyboard acceptance.
- `carbon-data-visualization`: AI-assisted charts and dashboards.

## Sources

Official Carbon pages read on 2026-12-25 (Asia/Shanghai):

- [Carbon for AI](https://www.carbondesignsystem.com/building-blocks/foundations/carbon-for-ai)
- [AI label guidelines](https://www.carbondesignsystem.com/building-blocks/core/components/ai-label/guidelines) and [AI label accessibility](https://www.carbondesignsystem.com/building-blocks/core/components/ai-label/accessibility)
- [Carbon AI Chat repository](https://github.com/carbon-design-system/carbon-ai-chat) for the public `@carbon/ai-chat` implementation

These pages were updated on 2026-08-12 and 2026-11-03. Carbon for AI is still evolving; recheck the current page, installed packages, and Storybook before relying on a component state or API.
