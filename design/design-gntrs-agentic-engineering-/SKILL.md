---
name: design
description: Front end design from the user's brand and real products. Invoke before styling or animating anything a person sees, or on "design this", "still ugly", "not better", "new directions", "whiteboard", "ai slop", "use our brand".
---

# design

a screen the user says yes to on the first look, not the fourth. nothing is invented: **the brand** gives the values and parts (colors, type, radius, the element kit: `brand.md`, checked by `brand-check.mjs`), **a real product** gives the structure (layout, density, row and panel pattern, motion: read by `ref-read.mjs`, gated by `ref-check.mjs`), and a fresh reader says the "no" first. neither input is optional, and a ref never brings its colors. OPEN marks the user's call: ask. under every rule:

- **less.** every element carries information or it goes.
- **alive, never gated.** motion is ambient or answers the pointer.
- **one of each.** one accent, radius (the outer one, [inner corners follow from it](references/components.md#cards-radius-inset)), face, spring, ease.
- **phone first.** people review on phones: the phone layout is the real one.
- **their words stay theirs,** per `write`.

## 1. brand first

- **`brand.md` exists:** read it, never rewrite it. `confirmed`: build to it. `draft` or `default, not chosen`: show the owner once and go on.
- **no `brand.md`:** the brand is in code, a doc or live site, or nowhere (five questions and three live looks; "just go" skips the questions, never the looks): [references/brand.md](references/brand.md#finding-the-brand), and [references/audit.md](references/audit.md) when screens disagree.
- **one color and nothing else:** `palette` works out the ui colors, light and dark, for the user to pick from.
- **the kit:** reuse `## components` first. a new element needs the owner's yes and a real product's version. every new screen draws empty, loading (a form: the action in flight), error, full.
- **who wins:** the user's fresh word, `brand.md`, the taste file, the defaults here. contrast, target size, the 12 px floor and the sweep never give. live css beats a doc when they disagree: say which and ask.
- **gaps, drift, allow:** never invent a value silently, never quiet the check to get green: [references/brand.md](references/brand.md#gaps-drift-and-allow) at the first one.

## 2. a real product behind every surface

the structure of one real product, never memory or a stock look ([references/inspo.md](references/inspo.md)):

1. **the user's own first,** then what their users use or their closest competitors, found by you on "just go".
2. **read, with evidence:** `node ~/.claude/tools/ref-read.mjs <url> --surface <name>`. never a `## sources` row nobody read.
3. **one product per surface, not a collage:** its structure and discipline, its values only where the brand has none (under `## proposed`), never its brand, logo or copy.
4. **the visual device comes from what the product is** (a thread for connection, a cloud for storage).

**the gate:** `ref-check.mjs <brand.md>` in the fast tier, `--ship` in the full.

## 3. the loop that lands

each step removes a "no" before it is said. [references/loop.md](references/loop.md) before the first brief. inside `/cook`, [its section 3](../cook/SKILL.md#3-it-reviews-itself) decides who: one piece is built by the main thread, so 5 starts no builder. 7 is no second reader: on one piece it is cook's one read of the whole diff, 6 and 9 beside it, with two or more pieces the lane review of a ui piece, and where that section gives no read it does not run.

1. **brand and refs** in place, `ref-check.mjs` clean.
2. **their words verbatim,** typos and caps kept. never soften "this looks cheap".
3. **the look is the question:** wide open, the whiteboard ([references/whiteboard.md](references/whiteboard.md)); else 2 or 3 live options on one real screen. a new screen in a confirmed brand skips to 5.
4. **the user picks.** iterate on the pick, never branch for a fix. the pick goes into `brand.md`.
5. **one fresh builder per surface,** own files, one shared brief. fresh: no earlier round to defend.
6. **the fast tier** on every change.
7. **a fresh reviewer predicts the "no"** per [the reviewer brief](references/loop.md#reviewer-brief), never told your story of the build. inside `/cook` it is `/review` on the diff with this brief added, and it returns `/review`'s block, the `read:` line on top.
8. **builders fix findings in parallel,** own files, then the fast tier.
9. **measure, look, cut.** screenshots widest first (a max width page can sit glued left on a wide monitor and pass every narrow size), then laptop and phone, frames for anything that moves, looked at by you first. what can still go?
10. **the full tier, then a preview on this machine.** a hosted one or a tunnel is a deploy: only from [the printed chain](../preship/SKILL.md#9-the-chain-then-stop), and so is a change to a link already out.

- **two "no"s on one screen: stop patching,** three directions ([references/loop.md](references/loop.md#two-nos-three-directions)).
- **models:** cook's table. the strong model reads refs too, and the picking reviewer sits on its final review row, the second family beside it when set.

## 4. taste

every reaction logged verbatim the moment it arrives and read before every brief: [references/taste.md](references/taste.md), before the first screen.

## 5. less

too much ui is the most common "no". before anything is shown:

- one view, not two. one menu, not a row of toggles. one column when two compete.
- a plain word or number over a pill, badge or status dot. color carries data or it goes.
- no label repeating its heading, no filler stats, no decorative copy.
- **one name per control:** label, placeholder and hint never say the same thing ("judge" over "pick a judge" over "pick a judge to score"). keep the one inside it; the label stays for screen readers.
- **color in balance.** no brand color: white, black, hairlines, known controls, and color in small whole pieces that mean something (a swatch per team, the chosen state), text color checked. the misses: one small orange or purple on cream to look designed, or every surface filled. loud only on request.
- **one treatment per kind of thing:** ranks, tags, statuses in one style, emphasis by weight. a colored badge for 1, black for 2 and 3, `#4` after is three styles.
- **a focus ring is for the keyboard:** `:focus-visible` on buttons and links. a field shows focus by its own border; a ring on a border reads as a blob.
- **two to five fixed choices are one segmented control:** one box, cells side by side, the chosen one filled. never a dropdown (it hides them, its menu never lines up), never tab buttons on a phone.
- **true data only:** no invented rows, kinds, metrics or numbers. a row links once its screen exists, plain text until then. sample data with no backend sits in one file marked sample. a viewer sees only what they may.
- ask "what can still go?", and cut it.

## 6. defaults

a brand or the taste file overrides any of them, except one: no character, logo or photo the user has no rights to, slipped in quietly. name the risk once, then do what they say.

- **no eyebrows** (a small uppercase label above a heading): the most copied generated look.
- **no decorative gradients,** on type or the accent. one flat value reads as a decision.
- **no reveal on scroll:** after a jump the screen sits at opacity 0. scroll motion only when scrubbed.
- **no glass cards on blurred blobs.** liquid glass only on request ([references/glass.md](references/glass.md)).
- **cards in a row are one height,** tops aligned.
- **no emoji in headings or buttons.**
- **no font picked blind:** faces go on the real screen and the user picks. serif is OPEN.

before the first token: [tokens.md](references/tokens.md). anything that moves: [motion.md](references/motion.md). small motion, offered by name and added only on a yes: [micro.md](references/micro.md). hit boxes, cards, buttons, data rows, forms, waits: [components.md](references/components.md). renders, icons, images leaving the page: [assets.md](references/assets.md). copy: `write` and the brand's `## voice`, yours short and flagged.

## 7. phone first and the size sweep

- own layout under 640 px, not the desktop squeezed.
- page overflow 0. targets 44 px under 640 wide, 24 px above, measured on the control's own box. no control outside the screen without a scroller between it and the page. text 12 px floor.
- no section over 1.2 screens on a common phone (390x844), or 1.4 on the smallest (320x690).
- **cook's two tiers, plus:** fast adds the probe at 3 sizes, the brand and ref checks, and no console errors. full is every probe size (1920 and 2560 included), chromium and webkit, every screen and state, `ref-check.mjs --ship`, and overflow, hidden sideways scrollers, small targets, tiny text, unreachable controls, console errors and `off-center` all 0.
- commands, thresholds, no browser or native: [references/verify.md](references/verify.md) before the first sweep.

## done means

the full tier clean, proposed values flagged, every surface matching its ref, nothing outside the kit without a yes, four states drawn, screenshots looked at widest first, a `record.mjs` video looked at for a scroll story or drag scene going out, the review's findings fixed or argued. the hand test names the size per step and labels unseen what headless cannot see.
