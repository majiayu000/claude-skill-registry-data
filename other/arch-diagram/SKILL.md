---
name: arch-diagram
description: Use when asked to draw, make or update an architecture, system, integration, deployment, sequence, swimlane, flowchart, layer or data-model diagram, or any technical diagram people will edit later or keep in a repo or doc. Not for data charts (bar, line, scatter) or slides. Builds a native, editable draw.io file (.drawio) plus a PNG with the diagram embedded (.drawio.png) that shows on GitHub and reopens in draw.io, in one editorial house style (Geist, slate ink, one accent), checked by a script and by looking at the render.
---

# Editable architecture diagrams

**Deliverables, side by side in the user's project:**

- `<name>.drawio`: the source. Uncompressed XML with connected cells, so a person can drag a box and keep its arrows. It opens in draw.io desktop, diagrams.net, the VS Code draw.io extension and the Confluence and Jira draw.io apps.
- `<name>.drawio.png`: the image for docs, PRs and slides. It carries the diagram inside, so draw.io reopens it as the editable diagram.
- **In your reply:** one sentence of alt text about the content, the numbered steps if the diagram has them, what you assumed, and what you checked.

`<skill>` below is this file's folder. Its parts:

- `scripts/ddio.py`: the builder;
- `scripts/check_drawio.py`: the checker;
- `scripts/export.py`: export through the draw.io CLI;
- `references/`: the style, the rubric, the library and one reference per type;
- `examples/`: a built example per type, and its script in `examples/src/`.

**Needs:** Python 3.10+, draw.io desktop, and the Geist and Geist Mono fonts. Check once with `python3 <skill>/scripts/export.py --check`. If anything is missing, stop and give the user the install command it prints (also in `references/style.md`); don't install it yourself.

## Steps

1. **Collect the facts.** List what the diagram will show, each from the user's sources. A fact they don't give is an assumption: draw your best reading and list it at the end. Never add a box the sources don't support (rubric R13).
2. **Pick one reader question and its type** from the table below. If the question needs two levels (overview and detail), plan two diagrams. Tell the user the plan in one line: the type, the canvas size, and anything the budget forces out. If they are around, let them redirect; if not, go on.
3. **Build it.** Read the type's reference and `references/library.md`. Copy the closest `examples/src/<type>.py` to a scratch folder, then in the copy:
   - point `SCRIPTS` at `<skill>/scripts`;
   - replace the `__main__` block with `build().save('<project>/<name>.drawio')`;
   - replace the content, keep its layout grammar, and name the page by type and scope (`page_name='Architecture: order platform'`).

   Run it with `python3`. Never run a script inside `<skill>/examples/src/`: it overwrites the shipped example.
4. **Check it.** Run `python3 <skill>/scripts/check_drawio.py <file.drawio>`. Fix every FAIL. Fix each WARN, or say in your reply why it stays.
5. **Render and look.**
   - Run `python3 <skill>/scripts/export.py <file.drawio> <scratch>/preview.png --scale 1` and read the PNG at real size.
   - Check the rubric's "look" rules in `references/rubric.md`: clipped or overlapping text, a label away from its arrow, a line crossing a box it doesn't attach to, stacked lines, uneven gaps, an undecodable tag, a legend that misses an encoding.
   - Name at least one defect, or say why each check passes. Fix by restructuring before nudging coordinates. Re-render at most twice.
6. **Deliver.** Write the `.drawio` into the user's project. Run `python3 <skill>/scripts/export.py <name>.drawio <name>.drawio.png` beside it; a name ending in `.drawio.png` embeds the diagram. Then reply as above.

Run each command on its own. Chained commands (`cd … && …`, pipes) are often refused.

## Types

| The reader asks | Type | Reference |
|---|---|---|
| Which parts make up the system, and how do they talk? Where does data go, and which trust boundaries does it cross? | Architecture (zones for networks, accounts, machines, trust boundaries) | [type-architecture.md](references/type-architecture.md) |
| In what order do calls happen for one case, failures and retries included? | Sequence | [type-sequence.md](references/type-sequence.md) |
| Where does each part run, per environment? | Deployment | [type-deployment.md](references/type-deployment.md) |
| Who does what, where are the handoffs and the human checkpoints? | Swimlane | [type-swimlane.md](references/type-swimlane.md) |
| Which way does a decision branch? | Flowchart | [type-flowchart.md](references/type-flowchart.md) |
| What runs on what? | Layer stack | [type-layers.md](references/type-layers.md) |
| Which entities exist, and how do they relate? | ER / data model | [type-er.md](references/type-er.md) |

If a three-column table says the same thing, write the table. If two types fit, pick the dominant question.

## House rules

The checker holds some of these; you hold the rest. The full bar is [rubric.md](references/rubric.md).

- **Delete first.** Every box is a distinct idea, and every arrow carries information. The diagram is done when nothing can go.
- **Budget:** at most 9 nodes and 12 arrows; over that, split ([layout-budget.md](references/layout-budget.md)).
- **Arrow labels:** a verb phrase in sentence case, protocol in brackets: "Sends order events (HTTPS, mTLS)". Never "uses", "data", or a bare protocol. One arrow per direction.
- **Accent:** on the one or two things the reader must find, such as the focal service or the review step. Everything else is ink, muted and soft.
- **Human steps:**
  - in a flow, number the steps with `d.step(...)`: a filled badge where a person runs or approves the step, an outline where it's automated;
  - list the numbers under the diagram or in your reply;
  - in a sequence diagram, don't badge the messages: the vertical order is already the numbering.
- **Boxes:**
  - each gets a name, a sublabel with its technology or one short responsibility, and a type tag in capitals (`QUEUE`, `CDN`, `ORIGIN`) that a customer can read;
  - no vendor icons unless asked.
- **Zones** stand for networks, accounts, machines and trust boundaries. A box sits in a zone only where it really runs.
- **Connectors:** orthogonal, with explicit bend points and fanned ports. Labels go beside vertical segments, and no line passes behind a box. The rules are in [primitives-core.md](references/primitives-core.md).
- **Legend:** a strip at the bottom that lists every encoding and nothing else.
- **Look:** flat, Geist only, light skin unless asked ([style.md](references/style.md)). Every page is stamped `UPDATED <date>` top right.

## Other formats

- Dark variant: build with `Diagram(..., skin='dark')`.
- SVG: export to `<name>.drawio.svg`. It is editable and sharp, but GitHub and browsers without Geist installed draw it in a fallback font, so the PNG is the default.
- PDF: export to `<name>.pdf`.

## Editing an existing diagram

People edit `.drawio` files by hand, so never regenerate over a file that may have manual edits (look at its git history, or ask).

1. Edit the XML in place: it is uncompressed, and every cell id starts with the page slug. Or tell the user what to change in draw.io.
2. Update the date in the `<slug>-updated` cell.
3. Run the checker, then re-export the `.drawio.png`.

If the file is compressed, the checker says so: open it in draw.io and save it with File > Properties > Compressed off.

## Credits

Adapted from [drawio-design](https://github.com/MitchStares/drawio-design) by Mitchell Stares (MIT), a draw.io port of [diagram-design](https://github.com/cathrynlavery/diagram-design) by Cathryn Lavery (MIT); see `LICENSE`. The builder, checker, export script, seven type references and their examples come from there. What changed:

- one style file, sans only;
- sentence-case labels;
- a date stamp and step badges;
- embedded PNG export;
- the rubric checks in the checker;
- fewer types.
