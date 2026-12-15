---
name: feima-design-showcase
description: Show up to six designs on one page, each live and clickable with its interaction moments playing at the press of a button, for a team review, a demo or a client pitch, then share it the way the host allows (a link, a Claude artifact, a PDF, clips or a cover note) — use whenever the user wants to show, present, demo or pitch several designs (or one design with its interactions) to other people ("make a showcase", "put the directions on one page for the team", "a pitch page for the client", "something I can send for review", "a demo of the prototype"), even if they don't mention Feima Design; not for opening one design in the preview for the user themselves
---

<!-- generated:open-design-agent-kit -->

Present designs on one showcase page, live and clickable, then share it.

Request: the rest of the user's message (if there is none, ask the user: "Which designs should the showcase show, and to whom?")

**How to talk to the user.** Many people using Feima Design don't write code, so:
- Use the user's own words. If they say "artifact", "design tokens" or give a file path, use those terms back; otherwise use the plain words below.
- Keep the machinery out of replies: no tool names, no ids like `od:prototype:poster-hero`, no internal files (`.artifact.json`, `.comments.json`, `config.json`), and not the words "register", "manifest", "sidecar", "entry" or "surface", unless the user used them first.
- Explain a print term the first time it comes up, in one short clause, and not again.
- Say where a file is the way the user would find it ("in your Open Design folder, under seed-swap-flyer"). Give a raw path only where the user can click it (Claude Code, Claude Desktop's Code tab, VS Code, GitHub Copilot) or asks for it, and never a `file://` link.
- When a design is ready, and after each export, end with a short **Files** list: the design itself first, then every file you exported. Where paths are clickable, write each as a Markdown link named by its file name (`[seed-swap-poster.html](<.open-design/seed-swap-poster/seed-swap-poster.html>)`; the angle brackets keep a path with spaces working); elsewhere, name the folder as above. Then one line on where to look at it, only if that place lasts: its Claude artifact link if it has one; in Claude Desktop's Code tab, that clicking the design opens it in the Browser pane; in Claude Desktop Chat, the preview above; in VS Code, the Artifact Preview; in a terminal or GitHub Copilot, the live preview's address, saying it works while this session is open.
- End each reply that finishes a step with one line on what they can do next, with at most two options ("Want it in Instagram sizes too, or is it ready to print?").
- When a design has just been finished (made, imported or rebuilt, and checked), the first of those options is looking at it to refine it, since that is where the next round starts: offer to open it in the preview, where they can click any part to comment and send the comments to you ("Want to open it in the preview and mark anything to change, or save this as your style?"). If they are already looking at it (the preview above, a preview you opened in this session, VS Code's Artifact Preview, the Browser pane), don't offer it again: say in that line that they can comment on it there. Other offers (more sizes, saving a style, a library, a Claude artifact) come second. On a yes, follow the `feima-design-preview` skill.
- Libraries (where designs are kept, with their versions): never ask about one before the first design of a request. Make a library offer only when a reply hands you one, only as the closing next step, once, in its words; it replaces the other next-step options except the preview offer on a just-finished design. "Not now" and "always" are answers to record, not to argue with. When a design was added to a library by itself, say so in one line. Where a reply says which library you're working in, say it in one sentence at the start, as a statement.

| Instead of | Say |
|---|---|
| artifact, entry, registered | your design, saved |
| design system, active design system | your style (the first time: "a saved style: colours, fonts and spacing") |
| surface, skill, template, recipe | kind of design, starting layout, or nothing |
| workspace, output directory | your folder, your Open Design folder |
| bleed | print edge ("a few millimetres extra that the printer trims off") |
| trim size | final size |
| preflight findings, errors | "I checked it and fixed…", "one thing to look at:" |
| export | save as PDF, save as an image |
| inline preview, MCP App | the preview above |
| library, marker, orphan | your library ("where your designs are kept"), designs in no library |

## 1. Pick the designs and the preset

- **Designs**: at most six. An exploration's directions (`explorationId`), a flow or redesign (`collectionId`), or entry paths in the order to show them. If more than six fit the request, ask which six.
- **Preset** from who looks at it: teammates → `team-review` (the default); a meeting or a recording → `demo`; a client or a prospect → `client-pitch`. Ask only if the audience isn't clear.
- For `client-pitch`, use the sender's name, logo and contact if the user gave them (`agency`), and one closing question (`question`; the default is "Which of these should we take further?"). For a redesign pitch, the page shows the site's top audit findings and the ones each concept fixes only when `audit_feima_design_site` and `compare_feima_design_before_after` were run; if they weren't, offer to run them first.

## 2. Make the moments worth playing

The page plays each design's interaction moments. If a design has none, add 2 or 3 before building: the main thing to try on it (open the menu, book a table, switch a tab), as `moments` on `register_feima_design_artifact`, then run `check_feima_design_artifact` and fix any moment finding. Skip this only if the user said not to.

## 3. Build it

Call `showcase_feima_design` with the designs, `preset`, a `title`, and a short `notes` line per design if the user said what each one is about. Show the result with `show_feima_design_artifact` or the preview. Tell the user in one or two lines what is on the page and what plays.

To update it after a design changes, call it again with the same `name`: the page and its link stay the same, and `team-review` marks what changed.

## 4. Share it

Call `publish_feima_design_artifact` on the showcase page without a provider unless the user named one. It picks the channel for this host and says why: a viewer link on the hosted server; a private Claude artifact on Claude Code or Claude Desktop when it fits; elsewhere, the files first and a temporary or own-hosted link offered. Tell the user which channel you used and why.

When a link isn't possible or the user wants files:

- `export_feima_design_artifact` with `format: "pdf"`: a landscape PDF with each design and its moments' key frames.
- `format: "gif"` with `moments: "all"`: a clip per moment. Build the showcase again afterwards so the page links them and the PDF shows their key frames.
- `format: "email"`: a cover note as text. Give the user the text to paste into their own email; never send email for them.

A showcase of concepts for someone else's site keeps the concept warning: say to send it to the business, not post it publicly.
