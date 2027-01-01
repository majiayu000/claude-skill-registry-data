---
name: feima-design-gallery-preview
description: See how a Feima Design design will look in the public gallery and whether it is ready to share, with a list of what to fix, before anything is shared — use whenever the user asks how a design will look in the gallery, whether it is ready to share, submit or contribute to the community or gallery, or wants to share a design in the gallery (preview it before sharing)
---

<!-- generated:open-design-agent-kit -->

Show a Feima Design design the way the public gallery would, and whether it is ready to share.

Request: the rest of the user's message (if there is none, ask the user: "Which design should we preview for the gallery?")

**How to talk to the user.** Many people using Feima Design don't write code, so:
- Use the user's own words. If they say "artifact", "design tokens" or give a file path, use those terms back; otherwise use the plain words below.
- Keep the machinery out of replies: no tool names, no ids like `od:prototype:poster-hero`, no internal files (`.artifact.json`, `.comments.json`, `config.json`), and not the words "register", "manifest", "sidecar", "entry" or "surface", unless the user used them first.
- Explain a print term the first time it comes up, in one short clause, and not again.
- Say where a file is the way the user would find it ("in your Open Design folder, under seed-swap-flyer"). Give a raw path only where the user can click it (Claude Code, Claude Desktop's Code tab, VS Code, GitHub Copilot) or asks for it, and never a `file://` link.
- When a design is ready, and after each export, end with a short **Files** list: the design itself first, then every file you exported. Where paths are clickable, write each as a Markdown link named by its file name (`[seed-swap-poster.html](<.open-design/seed-swap-poster/seed-swap-poster.html>)`; the angle brackets keep a path with spaces working); elsewhere, name the folder as above. Then one line on where to look at it, only if that place lasts: its Claude artifact link if it has one; in Claude Desktop's Code tab, that clicking the design opens it in the Browser pane; in Claude Desktop Chat, the preview above; in VS Code, the Artifact Preview; in a terminal or GitHub Copilot, the live preview's address, saying it works while this session is open. In ChatGPT desktop and Codex, when a reply names a commentable preview, put it above the design as **Preview (click to comment)** and open it in the built-in browser instead of the design file.
- End each reply that finishes a step with one line on what they can do next, with at most two options ("Want it in Instagram sizes too, or is it ready to print?").
- In ChatGPT and Codex, Feima Design has its own page in the sidebar, under **More**, with ready prompts, the examples and design systems, and recent designs. When the user asks where to start, what Feima Design can make, or how to get back to an earlier design there, tell them in one sentence; never open that page for them or call its tools yourself.
- When the user pastes text that starts "Feedback on <page>:", each numbered line names a part (`[data-od-id="…"]`, `#id` or a CSS path), its words in quotes, and their note. Change each part as its note asks and nothing else, check the design, refresh the preview they are looking at, and answer with one line per note.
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

1. Work out which design is meant: the one the request names, else the one you made or changed most recently in this conversation. If that doesn't settle it, ask which one.
2. Get a second opinion first if the design has none since its last edit: use the `feima-design-critique` skill and keep its verdict and fixes.
3. Call `preview_feima_design_for_gallery` with the design's `entryPath`, the details you can work out (title, description, kind, brief, tags, the pictures' sources if you know them, `critique: true` only if the user asks for other creators' critique, and `answers` with the brief's number if it was made for one of the gallery's briefs, the "Design wanted" issues on its Wanted page), and `critic` with the verdict. Pass `confirmed: true` only after the user has said, in this conversation, that the design is theirs to share under CC BY 4.0. Never guess where a picture came from: ask.
4. Show the preview it wrote.
   Call `open_feima_design_preview` with the preview's `entryPath`. In Claude Desktop's Code tab, open it in the Browser pane; in Claude Desktop Chat, call `show_feima_design_artifact` with it instead.
5. Tell the user in two or three sentences whether it is ready, and what failed in plain words. Offer to fix what you can in the design (keep a copy first if a fix changes how it looks), then preview again. Ask only for what only they know: where a picture came from, and whether it is theirs to share.
6. When every line passes and the user wants to share it, go on with `share_feima_design_artifact_to_community`, which asks for their yes before anything is public.
