---
name: carbon-getting-started
description: "Use when starting or organizing an IBM Carbon project, choosing official or community packages and Figma kits, finding official tutorials and learning resources, or contributing a component, pattern, or enhancement to Carbon or Carbon Labs."
metadata:
  author: "devcui"
  version: "1.0.0"
---

# Carbon Getting Started and Contribution (IBM)

This skill turns the official Carbon getting-started, design-resource, community, and contribution pages read on 2026-12-25 into routing guidance for an agent. It is this library's synthesis, not an IBM publication. It owns onboarding, choosing the Carbon layer and resources, and contributing upstream. It does not own product design rules or component APIs; use the Carbon design, content, review, and implementation skills for those.

## Scope and precedence

- **Use when onboarding or contributing, not to pick a visual style.** Apply this skill only when a product explicitly adopts IBM Carbon or is contributing to Carbon itself. The visual and behavior owners remain `carbon-design-foundations`, `carbon-components-and-patterns`, `carbon-content-design`, `carbon-react`, `carbon-web-components`, `carbon-data-visualization`, `carbon-for-ai`, and `carbon-visual-review`.
- **Public versus IBM-internal.** Some official links and Figma tooling require IBM SSO. Do not make an IBM-internal tool, Figma organization, or Slack channel a requirement for an external product team. Prefer the public Figma Community libraries and public documentation linked below. When a page is marked IBMers-only, do not reproduce its contents as public guidance.
- **Precedence.** User requirements and the project's installed versions come before this onboarding summary. Recheck official pages before treating a package, kit status, or contribution rule as current.

## Know which Carbon you are using

- **Carbon Core** is the universal foundation, components, patterns, and code. Anyone may use or contribute to it. It is not a single product library.
- **Carbon for IBM Products** is the specialized React-based extension for IBM software products; it complements Core and does not replace it. Other official/ecosystem extensions include Carbon for Cloud, Carbon for IBM.com (AEM), IBMer Experience, and community-maintained Carbon for Salesforce and Carbon React Native. Use the extension that matches the product context; do not present a specialized extension as Core.
- **Official stacks in v11 are React and Web Components.** Use `carbon-react` or `carbon-web-components`. Carbon Angular, Carbon Svelte, and Carbon Vue are listed as community-supported packages; their support level is not first-party. Do not describe a community framework package as officially supported.
- **Start from the installed version.** For new work check the current official packages; for an existing project inspect its lockfile first. Follow `carbon-v11-migration` only when moving an existing v10 project to v11.

## Design resources and kits

- Figma is IBM's primary design kit. Install the base libraries together: the **(v11) Carbon Design System** main themes library, **(v11) Carbon Type Sets**, **IBM Color Library**, **IBM UI Icon Library**, and **IBM Pictogram Library**.
- Public [v11 Carbon Design System](https://www.figma.com/community/file/1157761560874207208), [Carbon Type Sets](https://www.figma.com/community/file/1127113732861637625), [IBM Color Library](https://www.figma.com/community/file/1089055766693968230), [IBM UI Icon Library](https://www.figma.com/community/file/1089055340263947620), and [IBM Pictogram Library](https://www.figma.com/community/file/1089047716352012639) community files exist for teams outside IBM. Duplicate the file to your workspace and publish it as a library; an external team still needs its own Figma licence. IBMers can add the libraries from the IBM Figma organization through the Libraries modal.
- Supporting kits are explicitly earlier-stage: an Alpha Carbon Charts Library Kit, a Beta Carbon Native Mobile kit, the IBM Accessibility Design Kit, a Beta Carbon Mid-Fidelity Kit, and Carbon UI Builder. Do not present Alpha or Beta kits as stable core assets. IBM-specific design-to-code tools and Figma plugins (for example Figma Code Connect, Carbon v11 Coverage Plugin, and IBM Carbon Design to Code) are internal to IBM product teams.
- v10 and v11 Figma libraries are separate. v10 is frozen and does not track current updates; use the v11 library for new work and follow the migration guidance for existing files. Do not use a v10 palette archive as current v11 token evidence.
- The design kits are a design aid, not proof of implementation parity. Validate rendered behavior, tokens, and accessibility against the installed code and the Carbon skills.

## Learning resources

- The official tutorials are optional learning paths, not API references. The React tutorial builds a Carbon React app with Next.js and Yarn; the Web Components tutorial uses vanilla JavaScript, HTML, and pnpm. Both walk through installation and UI Shell, pages and the grid, components, consuming external data into a data table, custom components, and deployment. Check the installed versions before following an old tutorial step.
- The Designing overview connects Carbon to IBM Design Language, IBM Style, IBM Accessibility, and Figma. `ibm-design-language` owns the brand context; `carbon-content-design` owns copy; the `web-*` skills own behavior and accessibility acceptance.
- The "Additional resources" page lists internal IBM design-to-code tools. Treat them as optional internal accelerators, not Carbon Core requirements.

## Contributing to Carbon

- **Who this applies to.** Anyone may report a bug or propose an enhancement; contributing code, design, or documentation is open beyond IBM. A team consuming existing Carbon does not need the contribution lifecycle or component checklist. Use the contribution process only when changing Carbon itself; a product-specific extension belongs in the appropriate extension or Carbon for IBM Products, not Core.
- **Small fixes and enhancements.** Search the Carbon backlog and issue templates first. Work items are labelled `needs: community contribution`, `needs: design contribution`, or `needs: code contribution`; comment to volunteer. Refine scope, feasibility, design-spec needs, collaborators, and definition of done before starting. Code is reviewed in a PR; contributors push follow-up commits and maintainers squash-merge when approved. Design-only changes go through the Carbon team rather than a code PR. A Contributor License Agreement is required before a code contribution can be reviewed and merged.
- **Product Development Lifecycle.** Discovery has **Draft** and **Preview candidate**; Delivery has **Preview** (formerly experimental), where breaking changes are still possible; Launch and scale has **Stable**, which meets the definition of done. Only the Carbon team can move an asset from discovery into delivery or prioritize it. Not every proposal or asset type becomes Core, and Carbon does not own full applications, third-party tooling, or shared services.
- **Stable definition of done (abridged).** Design specifications use only available tokens with annotated spacing, states, responsive behavior, and accessibility (contrast, focus flow). Code uses typed, localizable, composable APIs, tokenized styles, responsive behavior, Storybook stories and long-form docs, and supplies codemods when consumers need migration. Testing includes unit and interaction coverage, a Percy visual-regression test, IBM Equal Access checks on default and complex states, and manual screen-reader checks. Design kits match the spec in Figma.
- **Carbon Labs is experimental.** Labs is the incubation space for design-system-related concepts and shared utilities in Draft or Preview candidate status. It has its own repository, Storybook, and Figma space; assets should move to a maintainer library such as Core or Carbon for IBM Products when they reach Preview. Inactive Labs projects are archived. Never present a Labs component as stable Carbon or use it for production without acceptance under the same review and testing gates. The Labs Figma editing team is IBM-only; do not tell external contributors they can edit it.

## Related skills

- `ibm-design-language`: IBM brand principles and visual direction.
- `carbon-design-foundations`: the design foundation, tokens, themes, and visual rules.
- `carbon-components-and-patterns`: component and pattern choice.
- `carbon-data-visualization`: chart and dashboard guidance.
- `carbon-for-ai`: AI transparency, explainability, and AI labels.
- `carbon-content-design`: interface copy.
- `carbon-react`, `carbon-web-components`: official implementation stacks.
- `carbon-v11-migration`: migrating an existing v10 project.
- `carbon-mcp`: looking up current Carbon documentation through the official MCP server.
- `carbon-visual-review`: rendered review procedure.
- `testing-strategy`, `ui-evidence-and-recheck`: validation and evidence.

## Sources

Official Carbon pages read on 2026-12-25 (Asia/Shanghai):

- [About Carbon](https://www.carbondesignsystem.com/getting-started/about-carbon), [Designing overview](https://www.carbondesignsystem.com/getting-started/designing/overview), and [Design resources](https://www.carbondesignsystem.com/getting-started/designing/design-resources)
- [Developing overview](https://www.carbondesignsystem.com/getting-started/developing/overview), [Community frameworks](https://www.carbondesignsystem.com/getting-started/developing/carbon-core/community), [React tutorial overview](https://www.carbondesignsystem.com/getting-started/developing/react-tutorial/overview), [Web Components tutorial overview](https://www.carbondesignsystem.com/getting-started/developing/web-components-tutorial/overview), and [Additional resources](https://www.carbondesignsystem.com/getting-started/developing/additional-resources)
- [Contributing overview](https://www.carbondesignsystem.com/getting-started/contributing/overview), [Product Development Lifecycle](https://www.carbondesignsystem.com/getting-started/contributing/product-development-lifecycle), [Component checklist](https://www.carbondesignsystem.com/getting-started/contributing/component-checklist), [Enhancing components](https://www.carbondesignsystem.com/getting-started/contributing/enhancing-components), and [Carbon Labs](https://www.carbondesignsystem.com/getting-started/contributing/carbon-labs)

These pages were updated between 2026-08-11 and 2026-10-01. Community support levels, kit status, and contribution processes can change; recheck the current pages before relying on them.
