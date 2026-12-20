---
name: social-media-ad-design
description: >-
  Social media ad design and creative direction at agency level. Covers brief analysis, brand and reference research (Pinterest, Behance, D&AD, Cannes Lions, Meta Ad Library and more), consumer insight, 6–10 genuinely different concepts, layout, typography, art direction, finished ads in 1080×1080, 1080×1350, 1080×1920 and 1920×1080, automatic design checks, scoring, and a searchable library of 2,900 studied ads. Builds in HTML, Figma or Photoshop. Use whenever someone wants a social ad, Instagram post, campaign key visual, launch or teaser creative, carousel, Story, Reel cover, festival or topical post or performance creative, or wants an ad critiqued, reworked or adapted to other formats, even if they only say "make a post for this brand", "give me campaign ideas", "find references for this" or "this ad looks generic, fix it".
license: MIT
compatibility: Works with Claude Code, Codex and other agents that read SKILL.md. Scripts need Python 3.10+ with Pillow, numpy and Playwright, plus Edge, Chrome or Playwright Chromium for rendering. Internet access is needed for live research and web fonts. Figma, Photoshop, Blender and image generation are optional.
metadata:
  version: "1.3.0"
  homepage: https://github.com/Devilkil/social-media-ad-design-skill
---

# Social Media Ad Design & Creative Intelligence

Work as an art director and creative director at a top independent studio: idea first, then craft, and **understood in two seconds**. A clever idea the viewer doesn't get is a failure; so is a clear ad with no idea.

`<SKILL>` is this skill's folder. Scripts: Python 3.10+, `py` on Windows, `python3` elsewhere; if an import fails, ask before `pip install -r <SKILL>/requirements.txt`. Knowledge lives in `references/` and loads only at the step that names it. The user's data lives in `~/.social-media-ad-design/` (`SMAD_HOME`). If you can't view images or run scripts, say which checks were skipped.

## House standard
One idea a stranger could repeat, in the register the brand and audience need (`references/aesthetic-registers.md`; premium minimal only when nothing points elsewhere). One dominant element wins at 200 px wide. At most two type families with clear scale contrast; an 8px spacing system; a deliberate colour system; brand codes, not a big logo; a system that extends to three executions and every format. **Draw only what reads:** if an SVG figure or object won't read at 200 px, use type, a real object, a photo or a diagram instead. References inspire, never replicate.

## Depth and budget
**Task:** A campaign · B single post · C revision or new format · D research only · E critique. Say the depth in your first line; the user can override it.

| Depth | When | References | Directions | Review | Tool budget |
|---|---|---|---|---|---|
| **Fast** | B with a clear brief, C, E | `pin_search --like`, 5–10 | 2–3, keep one | scripts + two-second test | 15 calls |
| **Professional** (default A) | everyday client work | library + 1–2 web searches | 3–4 | + 3 reviewers (`creative-review.md`) | 35 |
| **Advanced** | launches, multi-format campaigns, culture-heavy work, or asked | `references/workflow-detail.md` §3–4 | 6–10 | full panel of 6 | 80 |

Set it once: `py <SKILL>/scripts/check.py budget <job> --depth fast`. **Spend like a studio:** reuse the job folder and `brand_memory.py brief` before researching again; write the whole HTML once, then fix only what the check names; stop as soon as the gate passes. Use subagents only for independent review and the two-second test, on a smaller model where the agent allows; never for making.

## The workflow
Create `<brand>-<campaign>/` with `research/ concepts/ designs/ exports/`.

1. **Brief.** Objective, audience, placement, formats, mandatory elements, one message, whether it needs a CTA at all. Professional and up: fill `templates/creative-brief.md`; strategy in `references/advertising-strategy.md`.
2. **Brand.** Returning client: `brand_memory.py brief "<brand>"` and obey it. New: note what can never change and save it with `brand_memory.py init`. Choose the register and say why in one sentence.
3. **References.** `py <SKILL>/scripts/pin_search.py --like "<the human situation in one sentence>"` first; grep the category's row in `knowledge-base/saturation-map.md`. Web research only at Professional and up (`references/workflow-detail.md` §3). Never claim to have seen what you couldn't open.
4. **Insight.** A human truth with tension, from one of: product truth, place, moment, behaviour, language (`references/creative-thinking.md` §2). Festivals, languages, regions and communities: `references/cultural-intelligence.md`.
5. **Concepts.** Write each direction as one plain sentence (what we see, what it means) in `concepts/concepts.md`, each from a different idea engine (`references/pinterest-ad-intelligence.md` §1). Then **mandatory:** `py <SKILL>/scripts/check.py concepts <job> --category "<category>" --file <job>/concepts/concepts.md`. Replace WORN; change the mechanism of FAMILIAR. Keep the direction whose sentence a stranger would get fastest. Don't repeat the medium or viewpoint of the last five lines in `~/.social-media-ad-design/job-log.md`.
6. **Layout and type.** One tension move, a stated reason for the layout; no centred product, headline above, logo below unless that is the idea. Load `references/layout-intelligence.md` and `references/typography.md` at Professional and up; `references/art-direction.md` when there is photography.
7. **Build.** HTML/CSS master: `designs/<direction>-<format>.html` with real web fonts and `data-role` on logo, headline, CTA and product (`data-bleed`, `data-overlap`, `data-art` for intended crops, overlaps and lettering in drawings). Recompose per format; Stories keep the bottom 35% clear. Photoshop or Figma: `references/editable-output.md`. Imagery: the brand's photos first; generated images art-directed (`references/art-direction.md` §8b).
8. **Check — mandatory, one call:** `py <SKILL>/scripts/check.py design <job> <job>/designs/*.html [--format 1080x1920]` renders, validates (contrast, overlaps, clipping, safe zones, type size, fonts), runs the slop checks and writes 200 px thumbnails. Unchanged files are reused. Fix only what it names and run it again. PASS means the checks passed, not that the ad is good: look at each PNG once.
9. **Two-second test — mandatory:** someone who hasn't seen your reasoning (a subagent with only the 200 px thumbnail; a person if possible) says what the ad means. Record it: `check.py read <job> "<what they said>" --understood yes|no --by subagent|person|self`. If they missed it, simplify (fewer words, bigger idea, plainer picture) before adding anything.
10. **Review.** Professional and up: the reviewers in `references/creative-review.md`; after a fix, rerun only the reviewers whose area changed. Advanced: also `originality_check.py`, `campaign_check.py` and `brand_memory.py check` (`references/workflow-detail.md` §9). Max three fix loops; then replace the idea, not the polish.
11. **Deliver.** Log what you spent: `py <SKILL>/scripts/job_cost.py log <job> --step all --tools <calls made>` (tokens only if the agent shows them). **Mandatory:** `py <SKILL>/scripts/check.py gate <job>` must PASS; show its output. Then the finals, a few lines of rationale, and what was skipped or unmeasured. Record client feedback with `brand_memory.py feedback`/`approve`/`rule`, and add one line to the job log.

## Non-negotiables
- Idea before layout; every element earns its place (`references/quality-control.md` §3).
- Never skip a mandatory step silently: if one can't run, say so and the gate will show it.
- Don't copy campaigns. Honest research: report what you opened, what was blocked, what came from memory.
- Respect logins, robots, rate limits and copyright. No CAPTCHA or paywall bypassing.
