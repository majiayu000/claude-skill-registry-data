---
disable-model-invocation: true
name: codex-image
description: "Generate and edit AI bitmap images: website hero art, logos, icons, illustrations, social graphics, photo edits, background changes, variants, and transparent PNGs. Not for SVG, diagrams, charts, or HTML/CSS-native visuals."
allowed-tools: Bash(/Users/lars/.agents/skills/codex-image/img:*)
---

# Codex Image Generation

Generate and edit images through the local CLIProxyAPI over your Codex login. Single self-contained Bun script, zero dependencies, tested live against the proxy.

```bash
/Users/lars/.agents/skills/codex-image/img generate 'a red cube on a wooden table'
```

## Critical mental model

This is a stateless image endpoint, not a chat. The prompt is a creative brief. Transport settings such as model, size, quality, background, and format belong in flags. Every live call spends Codex quota. Use `--dry-run` for an unfamiliar command shape, multiple outputs, overwrite-sensitive work, or uncertain paths. Skip it for a straightforward command whose flags and destination are already clear; the CLI still validates before sending. For long prompts, use `--prompt-file`. Pair with visual-spec when an idea needs a concrete visual specification first.

Models: `gpt-image-2.5-flare` (default, fast), `gpt-image-2.5-sunburst` (slower, tighter on edits), `gpt-image-2.5` (alias of flare), plus `gpt-image-2` and `gpt-image-1.5`. Anything else is rejected before quota is spent.

## Generate

```bash
/Users/lars/.agents/skills/codex-image/img generate \
  'isometric icon of a sailboat, flat vector style, navy and white, centered, plain background' \
  --aspect square --quality medium --out ./assets/boat.png
```

Variants of one prompt (`--out` must then be a directory or contain `%d`). The CLI sends one request per variant because the backend does not reliably honor `n > 1`:

```bash
/Users/lars/.agents/skills/codex-image/img generate \
  'logo mark of a fox, minimal line art' --n 4 --out ./assets/fox-%d.png
```

## Edit

Feed the previous output back in. Repeat `--image` up to 16 inputs, optional `--mask`:

```bash
/Users/lars/.agents/skills/codex-image/img edit \
  'Change only the sail color to red. Keep the boat shape, style, palette, and background identical.' \
  --image ./assets/boat.png --out ./assets/boat-red.png
```

Each `--image` value is one literal path. Quote paths containing spaces, commas, or shell characters and repeat the flag for multiple images. If the user says "latest image," discovery belongs to the agent: find recent plausible files, inspect the best candidate, and pass its explicit path. Ask only when multiple candidates remain genuinely ambiguous. The CLI deliberately does not guess what "latest" means.

## Flags worth knowing

- `--quality`: default `medium`. Start there and escalate one step only on unmet need. `xhigh` and `max` need a 2.5 model.
- `--aspect`: preferred geometry control. The 2 and 2.5 models accept any `W:H` from `1:3` through `3:1`; aliases are `square` (default), `landscape` (`3:2`), `portrait` (`2:3`), `wide` (`16:9`), and `tall` (`9:16`). The CLI converts the ratio to valid API dimensions around the models' normal pixel budget. Legacy 1.5 accepts only `auto`, `1:1`, `3:2`, and `2:3`.
- `--size`: advanced escape hatch for explicit API dimensions; mutually exclusive with `--aspect`. The 2/2.5 models accept `auto` or custom `WIDTHxHEIGHT`; 1.5 accepts only `auto`, `1024x1024`, `1536x1024`, or `1024x1536`.
- The Codex-backed route may return different native dimensions even when the requested ratio is right, such as 1254x1254 for a square request. Preserve those native pixels by default. Use `--exact-size` only when delivery pixels matter; it resizes a matching-aspect result and refuses to distort a changed aspect.
- `--background transparent` requires `--format png` or `webp` and no `--compression`. The helper reads the real alpha channel afterward and warns if transparency was not honored.
- `--compression` 0-100 applies to jpeg/webp only.
- `--dry-run` validates and prints the plan without spending quota. Use it when the command, paths, overwrite behavior, or output count is uncertain; it is not mandatory for routine one-shot work.
- `--json` prints machine-readable metadata instead of human lines. Base64 is never printed.
- Existing files are never overwritten without `--force`. Never add `--force` speculatively; use it only when the user authorized replacing that exact path.

## Design quality

Ground the art direction in the subject, audience, and asset's job. When the brief is vague, choose one concrete concept and commit to it. Spend boldness in one memorable element; keep everything else quiet and disciplined.

Do not translate a genre label into its usual AI defaults. "Tech" does not automatically mean neon gradients, circuit traces, glowing stages, glass cards, or floating symbols. "Premium" does not automatically mean dark blue, soft bloom, or 3D chrome. Use any of these only when they express the subject.

Avoid fake detail. Tiny pseudo-interface rows, random glyphs, generic icons, ornamental stars, and unreadable controls make polished scenes look sloppy. If interface content is required, make a few large elements semantically coherent and legible; otherwise omit it. Decorative elements must reinforce the central concept, not fill space.

For graphics with text, treat typography as the composition rather than text placed over a generated backdrop. Specify the exact quoted strings, hierarchy, alignment, margins, line breaks, width, case, and spacing. Ask for no other text. If exact glyphs or professional typesetting are non-negotiable, generate the background or illustration only and add type with HTML/CSS or a vector tool.

Examples:

- Weak: `bold tech-conference graphic, neon gradient, circuit lines`
- Better: `one oversized shipping manifest as the poster grid; SHIP WEEK is the destination stamp, date is the tracking line; black, safety orange, and paper white; no stage, neon, circuit traces, or filler symbols`
- Weak: `password manager hero, glass UI panel, floating security icons`
- Better: `one machined vault key catching polar light on wet stone, right aligned with the left half empty for HTML copy; no interface chrome, text, floating symbols, or decorative icons`

## Choose the workflow

### Fast path

Use for simple comedic transformations, one-property edits, background changes, and other low-risk requests with one clear source and destination. Inspect the source, make one flare request at medium quality, inspect the result, and stop if it works. Add a dry run only when the command or paths are uncertain. Iterate only for a visible defect.

### Design path

Use for new branded assets, heroes, campaign graphics, typography, complex compositions, or work where one failed generation costs more than an extra review step.

1. **Plan:** state one subject-specific visual concept, its focal element, hierarchy, palette, and what must stay quiet.
2. **Validate when useful:** dry-run an unfamiliar, multi-output, or overwrite-sensitive command.
3. **Draft:** use flare at low quality, choose `--aspect` for the destination, and save under `/tmp`.
4. **Critique:** read the image. Check the brief, composition, exact text, generic filler, malformed symbols, fake interface detail, and anything that should be removed.
5. **Final:** fix conceptual problems before raising quality. Do not rerun a weak composition unchanged at higher quality. Use medium or higher; switch to sunburst only after a clearer prompt still leaves rendering or edit-fidelity defects.
6. **Iterate:** make one change per edit call and restate invariants, since repeated edits drift.

## Prompt schema

Write prompts as specs: asset job, audience, one visual concept, subject, composition and hierarchy, medium, lighting, 4-6 color palette, exact quoted text with typography and placement, constraints, and a short avoid list tied to plausible failure modes. For edits, number the input roles (`Image 1 is the subject, Image 2 is the setting`) and state what must stay identical.

## Save policy

Always pass `--out`: previews go under `/tmp`; accepted assets go to a versioned workspace path. Never overwrite without being asked; the tool enforces this with `--force`.

## When not to use

SVG or vector work, diagrams and charts, HTML or CSS visuals, exact production typography, or edits to assets that already exist in an editable native format. Generate bitmaps only when a bitmap is the deliverable.
