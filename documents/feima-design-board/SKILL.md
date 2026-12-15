---
name: feima-design-board
description: Think on a board with the user — brainstorms and affinity maps, retros, user flows, journey maps, sitemaps and mind maps, decision boards, plans, rough screens and mood boards — that both of you edit, then turn it into designs, a deck or a brief — use whenever the user wants a whiteboard, a board, sticky notes, a brainstorm, an affinity map, a retro, a user flow or journey map, a sitemap or mind map, to sort or group ideas, to sketch rough screens on a board, or to plan before designing, even if they don't mention Feima Design; also when a board should become screens, a deck or a brief
---

<!-- generated:open-design-agent-kit -->

Think on a board with the user: an open canvas you both edit, that stays the source when it becomes designs.

Request: the rest of the user's message (if there is none, ask the user: "What should the board be for?")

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

## How to work on a board

- **Start it** with `create_feima_design_board` (a title and, in the same call, the first ops), then show it: `show_feima_design_artifact` where the host shows designs inline, else the preview. The user can add, move, edit, connect, colour and vote on things there while you work.
- **Change it** with `update_feima_design_board`, a batch at a time (one recipe step, one regroup). Read with `get_feima_design_board` first whenever the user may have touched it, and pass `sinceVersion` with the version you last saw: you get only what changed. Every update, move or remove carries the `rev` you read. If the batch is refused, the reply gives the elements as they are now: keep the user's change and send again.
- **Let the server do geometry.** Leave out x, y, w and h. Put things `in` a section, `near` another element, or run a `layout` op (`grid`, `row`, `column`, `flow`, `tree`, `timeline`) on a section. Never compute coordinates for a whole board.
- **Their words, not yours.** Write only what the user said or asked you to write. Don't fill a board with sample notes. When you add your own ideas, mark them (colour `purple`, or say "Agent:" first) so the user can tell them apart, and add a few, not dozens.
- **Respect what they did.** Don't move, recolour or rewrite the user's notes unless they asked. For a long job (sorting fifty notes), pass `claim` with the section you're working in so they see it, and `release: true` with your last batch.
- **"This" means the selection.** `get_feima_design_board` says what the user has selected or is looking at in the preview; take "these", "this group" or "here" to mean that.
- **Open questions.** When you need an answer you can guess, don't stop: put a section "Open questions" with a `text` per question, your guess in its `placeholder`, and go on. Read their answers next time.
- **Check before you say it's tidy.** `check_feima_design_artifact` on the board's index.html lists overlaps, cut-off words, crossing arrows and loose notes, each with a fix op.

## Recipes

A recipe is a structure, not a template: the sections and the layout, filled with the user's content.

- **Brainstorm and affinity map.** One section "Ideas" with `layout: grid`; one note per idea. To sort: `group` related notes into sections named for the theme (a short phrase), grid layout in each, colour per theme. Leave notes that fit nowhere in "Other".
- **Retro.** Three sections in a `row`: "Went well" (green), "Didn't go well" (pink), "Try next time" (blue); grid in each. Votes on "Try next time"; action items from the top votes.
- **User flow.** Shapes for steps (`rounded`), decisions (`diamond`, label the arrows "yes" / "no"), start and end (`pill`); arrows between them; `layout: flow` on a section, or `tree` for branching. One flow per page when there are several.
- **Journey map.** Sections in a `row`, one per stage; in each, a `column` of notes for doing, thinking, feeling (colour by feeling: green good, yellow neutral, pink pain) and an opportunity.
- **Sitemap or mind map.** The centre or home as a shape; children as shapes linked by arrows; `layout: tree`.
- **Decision board.** One section per option in a `row`, each with notes for pros (green), cons (pink) and cost; a vote round; a text "Decision" with what was chosen and why.
- **Plan.** A `timeline` section with a note per milestone (dates in the words), and a "Risks" section beside it.
- **Wireframe board.** One `sketch` per screen (plain HTML with layout classes: `flex`, `grid`, `grid-cols-2`, `gap-2`, `border`, `p-4`; no colours), arrows for the taps between screens, `layout: flow`.
- **Mood board.** `image` elements (files in the board folder or `data:` images) and notes on what each says, in a `grid` per theme; a text summary of the look in words a design system can use.

## Actions

- **Regroup**: move notes between sections or into new ones with `group`, then `layout` each section.
- **Summarise**: read the outline and write the summary in the chat, or as a `text` on the board if asked.
- **Find gaps**: say what is missing for the recipe (a stage with no pains, a decision branch with no end), and add placeholders only if asked.
- **Action items**: a section "Actions" with one note per action (owner and date in the words when known).
- **Count votes**: `get_feima_design_board` lists vote counts; report the top ones and offer to mark the winner.
- **Tidy**: run the check and send its fix ops; `layout` the sections that are messy.
- **Change form**: turn a list into a flow, a grid into a timeline: same elements, new layout; keep ids.

## From the board to designs

The board stays the source. A design made from a board records it, and a link card goes on the board beside the elements it came from.

- **Sketches into screens.** Read the sketches and the arrows between them (`get_feima_design_board` with their ids, `detail: "full"`); build each screen with the app-screens path (`prepare_feima_design_brief`, with the active design system) using the sketch as the layout and the arrows as the links of a screen flow. Register each with `metadata.board: { entryPath: <board>, elementIds: [<sketch id>] }`, then add a `link` card next to each sketch (`{ type: "link", design: <entry path> }`, `near` the sketch).
- **A deck or document.** `export_feima_design_artifact` with `format: "markdown"` gives the outline (sections as headings, notes as bullets, votes and open questions); pass it to `feima-design-deck-from-source` as the source.
- **A brief.** For any other design, the Markdown outline (or one section of it) is the brief for `prepare_feima_design_brief`.
- **Directions to vote on.** After `feima-design-explore`, put a `link` card per direction on a board in a `row` and ask the user to vote; the top vote is the pick. A showcase's designs go on a board the same way.
- **Comments.** Comments on the board are the user's notes. Each carries the element it is on (`board.elementId`, with its type and words) or a point (`board.x`, `board.y`) where something should go: make each change with `update_feima_design_board` and pass the comment ids in its `resolvedCommentIds`. Never edit the board's HTML; the next render replaces it.

If the board changes after a design was made from it, say so when you next read that design, and offer to update it; never update it on your own.

## Share and export

- PNG or PDF of the whole board: `export_feima_design_artifact`. SVG (one page or section) or the Markdown outline: `format: "svg"` or `"markdown"`, with `page` or `section`.
- **Live with other people** (a workshop, a retro, votes from the team): `share_feima_design_board` gives an edit link and a view link (look, vote and comment) that open in any browser with no account. Before the first share, tell the user in one line that the board goes to the Feima Design server while shared (and 7 days after the last activity). While shared, keep using `get_feima_design_board` and `update_feima_design_board`: they work on the room, and every read brings it back into the library with everyone's votes and comments (named by who wrote them). `viewOnly`, `rotate` and `people` are the owner's controls; `stop_sharing_feima_design_board` ends it and saves the room's last state as a version.
- A read-only snapshot link: `feima-design-publish` (the board's page as it is now).

## Bring boards in and take them out

- **From a file.** An `.excalidraw` or `.tldr` file, or Mermaid (a flowchart or mind map, in a `.mmd`/`.md` file or pasted): `import_feima_design_board` with `from` and `path` (or `content`). Mermaid has no positions, so the server lays it out. Hand-drawn diagrams the user wants to keep editing in Excalidraw take this route.
- **From a service, with your own connector.** Read the board with the connector you have (Miro's canvas tools, your Artifact tool for a Claude Whiteboard, Figma's `get_figjam`), then pass what you read as `content` with `from: "miro"`, `"claude-whiteboard"` or `"figjam"` and its address as `url`. The kit never signs in to those services. If there is no connector for it here, say which connector is needed and offer the file route instead.
- **Again, later.** Import the same source into the same board (`entryPath`) to update the elements that came from it in place; the user's other edits stay.
- **Out.** `export_feima_design_board` with `to`: `excalidraw` or `tldraw` writes a file that opens at excalidraw.com or tldraw.com; `mermaid` writes the flow; `miro`, `claude-whiteboard` and `figjam` return the content and the steps to put it there with your connector. For a board that came from that service, send back only the elements the reply lists as changed.
- Tell the user, in one line, anything the reply lists as changed shape or left out.
