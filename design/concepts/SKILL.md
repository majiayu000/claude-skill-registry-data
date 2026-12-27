---
name: concepts
description: "Craft skill: produce two or three genuinely different layout and art-direction concepts for the hero and the first two sections, as lightweight HTML/CSS previews screenshotted side by side at 1440 and 390 pixels, so the owner picks one before the whole site is built. Fires after art-direction or reference-board, or when the owner says 'show me some options' or 'I'm not sure about the look'."
---

# Concepts

Showing one design invites 'fine, I suppose'. Showing three different ones invites a decision. This skill makes the options, small and fast, and gets one chosen before `build` scales it out. Read `content/brief.md` and, if they exist, `content/art-direction.md` and `content/references.md` first.

Output: two or three concept previews under `content/concepts/` (private, never in `site/`) and a recorded pick.

For a brochure with public copy ready, follow [the local generator guide](../../../docs/concepts.md). Run `node tools/concepts.mjs preview`, open the returned file, switch between desktop and phone and open each page full size. Review the work as below. Use the manual route for a different brief, another tier or when all three are off target.

## 1. Make them structurally different

A colour swap is not a concept. Each one differs in at least three of: how the hero is composed, the grid, the type scale, where the photograph sits (or whether there is one), how sections alternate, and how the primary action is presented. Choose from shapes like these, whichever suit the business:

- **Editorial asymmetry**: a narrow text column against a tall photograph, offset captions, generous margins, a serif display face.
- **Typographic poster**: the headline is the picture. One enormous line set edge to edge, a single accent, almost no imagery.
- **Quiet grid showcase**: an even modular grid, small type, work and photographs laid out like a catalogue, the action in a fixed corner.
- **Full-bleed single image**: one photograph, type on paper below it, not over it.
- **Ledger**: ruled rows, tabular figures, price and hours as the design.

Write each as a name and a two-line idea ("Poster: the name is the hero, 14vw, ink on bone, the phone number is the only red"). Three concepts that all read as 'centred hero, three cards, footer' have failed.

Every concept honours the brief and the banned list: the same facts, the same primary action, nothing invented to fill a layout, the owner's photos or the design's own empty photo state. If there is no `art-direction.md`, write a four-line one per concept (palette, display face, spacing, tension) so each has a reason to look the way it does.

### Studio-grade floor (showcase and interactive tiers)

A cheap preview is not licence for a wireframe. On these tiers a concept that looks like outlined boxes on a flat fill is a failed concept, because the owner will pick on what they see and then receive something richer or, worse, the same flat thing. Each concept must show, even in about 120 lines of CSS:

- **No** flat 1px wireframe boxes as containers, empty solid-colour voids, tiny floating placeholder SVGs, or raw default browser `<select>` / `<input>` controls. If a concept has a control, it is the styled version (see `visual-review`).
- **Atmosphere and light**: one soft radial ambient glow or a warm paper grain, with a stated light direction.
- **Tonal depth**: page, raised and overlay surfaces in three tones of one hue; raised surfaces take a subtle specular top hairline and a soft two-layer shadow, not an outline.
- **A real photograph treatment**: a local, optimised `.webp` (the owner's, or the design's shipped starter image) with a directional scrim and edge vignette so display type over it reaches 7:1. If no photograph exists, the hero is a lit type or surface composition, never an empty rectangle with a label.

Check each concept's first screen at 1440 by itself, not only in the side-by-side strip; a concept that only works small is a thumbnail, not a design.

## 2. Build them cheaply

Each concept is the hero plus the next two sections, in one `content/concepts/<name>/index.html` with its own `styles.css`. Use system or self-hosted fonts, relative links and real copy from the brief. Start from the closest design in `templates/` or `showcases/`. For an interactive concept include a working example of the main visitor action.

Spend about a tenth of the effort of a full build. If a concept needs more than about 120 lines of CSS to be legible, it is too fancy for a preview.

## 3. Look at them together

Serve `content/concepts/` on its own port (never the project root; it would serve `.env`). With a browser, capture each concept at 1440 and 390 pixels, full first screen plus the two sections, and lay them out beside one another:

```
node tools/check.mjs --shots /tmp/concept-shots/<name> --design content/concepts/<name> --tier <agreed-tier>
```

If the checker will not read a concept folder as a design, take the same two widths from the browser by hand; the point is the side-by-side, not the tool.

Open the images. Before the owner sees them, cull and fix: a concept that fails the studio-grade floor above, text that is cut off at 390, a hero that needs scrolling to find the action, contrast under 4.5:1, a concept that is a recolour of another. Without image reading, serve the concepts and ask the owner to open each at a wide and a narrow window and describe what they see.

## 4. Get a crisp pick

Present in a message of its own: the name, the two-line idea, and one honest cost for each ("the poster gives up photography; the grid is slower to read on a phone"). Then ask one question: "Which of these is closest, and is there one thing from another you want to take?" Allow one blend; do not iterate to a fourth.

If none is right, ask what is wrong in their words, change the territory (not the colours), and make one more round. Two rounds is the limit.

## 5. Record and scale

Under `## Decisions` in the brief: `Concept: <name>, chosen <date>, because <their reason>`, plus anything taken from another. Update `content/art-direction.md` if the pick changed anything in it. Delete or leave the other concepts under `content/concepts/`; they are private either way.

Hand on to `build`, starting from the chosen concept's structure. Use `scroll-story`, `kinetic-type` or `motion-preferences` after `build` where the pick calls for them.
