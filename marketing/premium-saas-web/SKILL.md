---
name: premium-saas-web
description: Design and build distinctive, premium websites for SaaS, AI products, agencies, startups, apps and portfolios, from quiet, minimal, dark or light product pages (Vercel / Linear register) to illustrated, scene-led ones. Covers concept and reference work, usable-product heroes, living full-bleed grounds, scene-based pages, product UI mockups, scroll motion, and a rendered check at four screen widths. Use it whenever the user asks for a landing page, homepage, marketing site, pricing page, waitlist page, product page or portfolio for a SaaS / AI / tech / agency / startup brand, or says "make it look premium / expensive / modern", "it looks AI-generated", "Vercel/Linear/Framer style", "Calendly/telli style", shares a screenshot or site to work from, or wants a friendly indie landing for an app, in any language and even without naming a style. Also use it to redesign a tech page to look higher-end, or to audit and polish a landing, pricing or product page (readability, trust, conversion, alignment, "why does this feel off").
license: MIT
metadata:
  author: MiddleSugar7000
  homepage: https://github.com/MiddleSugar7000/premium-saas-web-skill
  version: "2.0.0"
---

# Premium SaaS Web

Current models rarely build a broken page. They build the *same* page: a badge, a centred headline, a glow, three cards, a stat strip. Good finish on that page still reads as generated. So this skill spends its effort in this order:

1. **Idea**: a page that would stop making sense with a rival's logo on it. The idea can live in a picture, or in one sentence and a real product screen. Minimal is not a lack of idea.
2. **Evidence**: the real product, doing its job, large.
3. **Craft**: type, light, spacing and motion, with measured recipes.
4. **Proof by looking**: render it, look, fix the weakest thing.

Load files when a step names them, not all at once.

## Scale the work to the request

- **Small edit** (one section, a colour, a bug): keep the existing design, use the matching recipe, run the check. Skip steps 1–3.
- **Audit**: run step 6 on the page as it is, report the findings, change nothing until asked.
- **New page or redesign**: all steps. The brief, references and concepts are short notes, not documents. Most of the time belongs to building and looking.

## 1. Brief

Write these down in a few lines, from what the user gave you:

- **Offer, buyer, one action.** What is it, who pays, what should they click?
- **Fixed / open.** Fixed is whatever the user supplied: copy, brand colour, screenshots, stack, sections. Never quietly change it. Everything else is open and yours to decide.
- **The specific thing.** What does a person see, touch, hear or stop doing because of this product? Look for an object, a moment, a material or a number from the buyer's world: the 7 pm voicemail light at a dental clinic, the shoebox of receipts. This is what the first screen is made from.
- **Material.** List what is *real and in hand*: screenshots, a running app, photos, numbers, quotes with a name, logos. The page is built around the strongest of these. If the product runs (a URL, a dev server, a project with a start command), photograph it yourself before drawing a mockup (`shared/product-proof.md`, "The real product first"). If there is nothing, say in the handover which one piece of material would improve the page most.
- **Unknown facts.** Prices, customers, ratings and integrations you weren't given. Leave them out, or list them as assumptions in the handover. Never invent proof.

Ask only if the answer changes the whole page and can't be assumed. Otherwise decide and say so.

## 2. References

**The user sent a screenshot, site or prompt:** it is the strongest input you have, so measure it before designing. Note the headline size as a share of the width, margins, where the content is anchored, the colour of the ground, how many words there are, what moves. Then settle what they want from it. "Like this" means keep its composition and proportions and bring your own content and assets. Do not copy its logo, its claims, or hotlink its video, images or fonts. Drop its faults (invented "trusted by" lines, weak contrast, buttons that jump).

**No reference:** if you can browse, look at three real sites: one from the buyer's world, one competitor (to know what to avoid), and one from outside software. If you can't, work from the buyer's world alone.

For each reference write one line: *borrow this one move / leave this one out*. Borrow relationships (scale, crop, pacing), not surfaces.

For a new look, make a small moodboard in words and mix two references that have nothing to do with each other, on different axes: `shared/own-style.md`, step 2.

## 3. Volume, then three first screens

**Decide how loud the page is before what it shows.** The first screen and the page below it are set separately.

| | Quiet | Scenic |
|---|---|---|
| Fits | AI agents, dev tools, infrastructure, B2B software, utilities, finance | local services, health, food, travel, craft, kids, brand campaigns |
| The user says | minimal, clean, professional, sleek, dark, Vercel, Linear, Apple | warm, playful, illustrated, bold, immersive |
| First screen | type, space and **one** thing | a place, object or ground that fills it |
| Specific through | the sentence and what's inside the UI | the scenery itself |
| Technique help | `directions/quiet-precision/` | `shared/first-screen.md` |

- The user's words and references decide. Without any, the *buyer's* usual software decides, not what would be most fun to draw.
- **Unsure? Quiet first screen, rich second or third scene.** That mix suits most software: calm at the top, and the effort goes where people scroll. This default is for work software.
- **Small apps, indie tools and anything "friendly, cosy, not corporate": show the product at home.** The page around it stays calm and nearly neutral, but the hero is a small *scene*: the app in its real place, on a desk or phone that runs off the edge, with a wallpaper, a half-finished task and one thing to try. That counts as **one** subject. See structure 7 in `shared/first-screen.md`; `directions/warm-playful/` is one worked version of it. A headline on the left with a UI panel floating on white at the right is the stock SaaS hero, however tidy.
- Quiet never excuses thin work: it moves the effort to type, spacing and a flawless product mockup.
- **Quiet means a neutral ground**: near-black, white or a barely tinted grey, with no texture, specks or pattern. A brand colour goes on small things (one word, a state, the icon) and at most one full-width band on the whole page. Don't paint the page in the colour the product's name suggests.
- **Dark or light:** for AI agents, developer tools and infrastructure start dark, unless the user, brand or reference says light. For everyday apps and office buyers start light.
- A dark neutral page is a normal, good answer for technical products. It turns generic through orange or purple glow, badges, gradient text and vague UI, not through being dark.

Put `data-volume="quiet"` or `"scenic"` on `<html>`, so the check judges the page by the right rules. Put `data-subject` on the one product window or demo in the hero.

**Set the obvious page aside first.** In two lines, write the page you would make for this brief without thinking: its ground, typeface, hero layout and run of sections. Then write its predictable twist. Neither is allowed among your concepts. If two or more of its parts come back in a concept, start that concept again. Look also at what was built before, in this project (`DESIGN.md`) or in your own notes: a new brand doesn't get the last one's ground, typeface and hero again. *Exception:* the user asked for exactly that look.

Read `shared/first-screen.md`. Sketch three concepts in 2–3 sentences each. They must use **different structures** from that file, not one layout in three colours, and all stay at the volume you chose. For each: what fills the screen, where the words sit, what moves or responds, what the phone shows.

Pick with these questions, in order:
1. Could a competitor use it unchanged? Then it's out.
2. Are the offer and the action clear in three seconds?
3. Is there one dominant thing, or several medium ones? Count what's on the screen besides nav, headline, sentence and button. More than one is too many when quiet.
4. Can you build it *well* with the assets and tools you have? A simple idea done fully beats a 3D scene at low detail.

Tell the user in two or three lines which one you picked, why, and what the other two were. Then continue. If they asked to choose, build the three first screens and stop there.

## 4. Decide the system

**Type, colour, shape and components come from the concept, so by default the style is yours, not a kit's.** Choose the route first:

- **The user, a brand or a reference sets the look:** follow it, and use `shared/own-style.md` for what it leaves open.
- **The user names a kit's look, or the concept truly is one** (a plain, exact developer tool; a person on black): use that kit, and still make one component and one typographic decision of its own.
- **Everything else, including "something different" or no style given:** read `shared/own-style.md` and work out the style from the product's world: a source, ten decisions with one bold one, two components of your own, one test strip. Then open a kit only for a technique you need.

The folders in `directions/` are *material kits*: tested tokens and techniques, and worked examples of a finished style. They are not a menu, and a brief that matches none of them is normal.

| Kit | Useful when the concept needs |
|---|---|
| `quiet-precision` | a minimal, exact software page, dark or light: type, space, sharp product UI, real cards |
| `ember-dark` | a dark room with one shaped light source, a prompt box |
| `tactile-light` | physical, pressable surfaces on light neutrals |
| `editorial-mono` | type at poster size, strict grid, no effects |
| `noir-spotlight` | one person or object against black |
| `calm-illustrated` | a painted world with product UI in it, for non-technical buyers |
| `warm-playful` | a small app shown on a real desktop, a maker's voice |

There is no default kit. If your first instinct is near-black with one *glowing* accent, or cream with a serif and terracotta, check that the brief led you there and not habit. Equally, don't reach for a painted landscape or a full-colour page to prove it isn't generic.

Fix these in `:root` before building, whichever route you took, and keep to them: ground, ink and one accent (or a small coded set where each colour means something); one or two typefaces that suit the language (check ő, ű and other accents); type scale; spacing scale; at most four radii; one easing curve. On multi-page work, save them with the concept and the borrowed moves as `DESIGN.md` in the project so later pages match, and the next brand's page can differ.

**Plan the page as scenes.** Read `shared/scenes.md` and `shared/principles.md`. Write the H1 and all H2s first and read only those: they should make the full pitch. Then give each scene one question to answer and one piece of evidence, and choose the single scene that carries the page.

## 5. Build

Build the first screen completely, render it at 1440 and 390, and get it right before going on. The rest of the page inherits its quality.

**Aim for finished, not safe.** Left alone, models keep visuals simple. Push detail into the dominant subject: real content in the mockup, texture in the ground, states that respond. Keep everything around it quiet. Richness in one place, not effects everywhere.

| Building | Read |
|---|---|
| **A style and components of your own** | `shared/own-style.md` |
| Hero structures, moving or painted grounds, video, usable demo | `shared/first-screen.md` |
| Page flow, signature scene, transitions, phone version | `shared/scenes.md` |
| Photographing the real product, mockups, device frames, mini UIs | `shared/product-proof.md` |
| Headlines, scroll-fill text | `shared/typography.md` |
| **Forms, feature sections, FAQ, pricing: which part fits** | `shared/controls.md` |
| Nav, footer, small recipes | `shared/components.md` |
| Light, noise, grid lines | `shared/light.md` |
| **Any control, tab, accordion, state change, first load** | `shared/smooth.md` |
| GSAP, Lenis, timings, reduced motion, known bugs | `shared/motion.md` |
| Three.js scenes, particles, bloom | `shared/webgl.md` |
| Brand logos | `shared/logos.md` |
| Quantity selectors, sticky bars, corner shapes | `shared/polish.md` |

**Where a recipe or kit conflicts with `shared/tells.md`, the tells file wins.** Read it before writing copy or markup.

Technical defaults:
- Follow the project's stack. With none, one HTML file with plain CSS and custom properties.
- Real text in HTML, never baked into an image or canvas.
- Use image generation when you have it, for one coherent set of assets. Without it, build from code, type or the product, and choose a concept that suits that.
- Real brand logos or plain names. Never a letter in a coloured square.
- A demo must do something true. If it runs on sample data, say so next to it.

Hard rules:
- **Buttons never move on hover.** No translate, scale, rotate, magnetic effect or sliding arrow. Change colour, light or border.
- **Every dropdown opens a menu you designed**, never the browser's own list. No exceptions, including selects hidden over custom text. Tested recipe: `shared/controls.md`.
- **Every state change is animated the same way** (`shared/smooth.md`): selections slide, panels grow, content cross-fades, the first screen arrives in one soft sequence.
- Nothing shifts layout after load. Reserve space for media, fonts and changing text.
- Content is visible without JavaScript and under `prefers-reduced-motion`. Moving grounds have a still frame, and anything that moves for over five seconds can be paused.
- No fake urgency, hidden fees, invented reviews or counts, even if asked. Build the honest version and say why.

## 6. Look, then fix

```bash
node <skill>/scripts/check.mjs path/to/index.html --out shots
```

It needs only Node 22+ and an installed Chrome or Edge. It renders 1440, 768, 390 and 320 px plus one look at 1920, saves screenshots, clicks controls faster than they can move, lengthens labels by a third, and reports FAIL (broken) and WARN (probably generic or weak). If it can't run, use the browser you have and the console audit in `shared/polish.md`.

1. Fix every FAIL. For each WARN, fix it or name the reason it's right.
2. **Open the screenshots and look.** The script can't see taste. At each width: what do I notice first, and is it the right thing? Which scene is weakest? Does any stretch look empty, or repeat the one before? At 1920, does the page use the screen or sit in the middle of it?
3. Click through every control, then again too fast: does the change glide, jump or get stuck? Then cover the logo. Could you still tell what the product is?
4. Delete one thing from every scene that has more than it needs. On the first screen, do it twice.
5. Rebuild the weakest scene rather than nudging it, then check again.

6. **Then let someone else look.** On a new page or redesign, get one independent review from the screenshots alone, as described in `shared/review.md`, and act on it.

Two rounds is normal. Stop when the remaining changes are matters of preference.

## Handover

Short: the concept in one sentence, where the style comes from and its one bold decision, what to open, assumptions to confirm (facts, prices, sample data), the reviewer's verdict in one line, and anything you could not check.
