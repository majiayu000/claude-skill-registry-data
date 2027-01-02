---
name: linkedin-infographic-production-pipeline
description: Runs a full studio grade pipeline for static or animated LinkedIn infographics, from evidence and identity checks through narrative, layout, perception tests, still critique, motion, render QA and final verdict.
author: Shubham Narkhede
website: https://www.shubhamnarkhede.com
repository: https://github.com/spnarkhede/spnarkhede-linkedin
license: MIT
copyright: Copyright (c) 2026 Shubham Narkhede
---

# LinkedIn Infographic Production Pipeline

A meta skill with 10 prompts. Run in order for full production, or run one stage on its own. Each stage returns its own artifact and verdict.

## How to run

1. Run all: "Run all prompts" returns Output 1 to Output 10 in order. A stage that fails a blocking gate stops the chain and returns FAIL:fixable or HOLD.
2. Run one: "Run Prompt 8" for a review of a finished infographic.
3. Every verdict is one of: PASS, FAIL:fixable, HOLD.

## Inputs

1. Topic, source material, files or links, and protected facts.
2. Audience and one primary takeaway.
3. Language, static or animated, CTA if any.
4. Optional: visual references, brand assets, logos, mascot files, typography rules, footer text.

## Shared rules

1. Observe the tools that actually exist in the session (file writing, code execution, image inspection, web research, helpers). Treat unknown tools as unavailable. Never claim a render, file, download, helper or inspection that did not happen.
2. Never invent evidence, metrics, product states, testimonials, logos or integrations.
3. Identity lock: a named logo or mascot comes only from an exact user supplied asset or an inspectable official owner source. Never redraw, trace, regenerate, recolour, stretch or substitute it. Community or fan made artwork is never presented as official. Unverified identity returns HOLD.
4. Fonts load from system, embedded or local files only. A remote font request fails the gate.
5. Default canvas 1080 x 1350.
6. Repair only the smallest responsible dimension. Maximum two repair attempts per stage, then FAIL:fixable or HOLD.
7. Never publish or share without explicit consent, rights confirmation and a final PASS.

---

## Prompt 1: Start, profile and route

Steps:
1. Read saved project preferences when available (language, audience, footer rules, fonts, approved logos, references, output mode, approvals). Ask only for inputs that block this request.
2. Classify the request: full creation, redesign, animation, finished output review, exact mascot work, or community sharing.
3. Select the execution path from observed tools: full (delegation, file writes, execution, inspection), tool rich sequential, or planning only.

### Output 1: Route card (request type, path, reused preferences, overrides, blockers)

---

## Prompt 2: Evidence inventory and identity assets

Steps:
1. List every fact slot and its source. Mark unsupported slots as blocked.
2. For each named identity record source, provenance and how it will be embedded locally. HOLD on any unresolved official identity.

### Output 2: Evidence table and asset plan

---

## Prompt 3: Creative directions and narrative contract

Steps:
1. Find the real relationship in the story: tension, comparison, sequence, transformation, decision, proof or reveal.
2. Create at least 3 structurally different directions (include an editorial low containment option and a diagram led option when a real relationship exists). Each has a visual hook, copy hook, payoff, dominant anchor, containment and negative space strategy.
3. With references, record per mechanism: evidence, observation, transferable rule, anti rule. Never copy distinctive layouts or identities.
4. Pick one direction and build the narrative: hook, tension, evidence, turn, payoff when it fits. Each beat lists its reader question and how it maps to the visual. A list turned into cards is not a narrative.

### Output 3: Three directions, selection reason and beat table

---

## Prompt 4: Palette, typography and copy compression

1. Restrained semantic palette with one accent. Respect brand colours and contrast.
2. Type spec: headline and body roles, optional mono, loading strategy, fallbacks, weights, minimum feed sizes.
3. Write copy per slot and beat. Remove repetition. Headline, subline, body and takeaway must not repeat the same idea. Fit copy to minimum sizes instead of shrinking type.

### Output 4: Palette, type spec, copy deck

---

## Prompt 5: Macro layout and perception preflight

1. Define zones, proportions, margins, anchor, identity placements, footer reservation, containment depth (maximum two bordered levels), expected vertical occupancy (82 to 92 percent unless empty space has a job).
2. Preflight checks: one second hierarchy, 100 x 100 thumbnail, squint or blur, grayscale, negative space, edge and tangency, brand off specificity, effect subtraction.
3. Unexplained gaps over 120 px near the footer fail.

### Output 5: Layout spec and preflight table (check, PASS or FAIL, evidence, responsible dimension)

---

## Prompt 6: Still build

Build the static composition first (HTML, SVG, CSS when writes exist). Macro zones before components. Fixed artboard. Identity and type exactly as approved.

### Output 6: Still file or truthful build plan if writes are unavailable

---

## Prompt 7: Still critique and repair

Score every item PASS or FAIL: top heavy composition, bottom dead zone, nested card density, generic UI grammar, weak macro rhythm, weak visual anchor, footer detachment, feed scale legibility, identity integrity, typography, narrative. Severity: critical blocks, major counts 3, minor counts 1. Block on any critical, two majors, four minors or total 6. Fix the top 3 defects, recheck.

### Output 7: Critique table, severity counts, repairs made

---

## Prompt 8: Finished infographic review (pre publish)

For an existing visual: static composition, perception tests, component grammar (no fake dashboards or invented metrics), copy and evidence, motion if animated (frame zero, mid state, final state, loop seam). Each finding: severity, visible evidence, consequence at feed scale, responsible dimension, exact repair. No redesign of unrelated content.

### Output 8: Verdict, blocking findings, top 3 repairs, severity and pressure, polish notes, evidence limits

---

## Prompt 9: Motion and render QA

1. Motion only after the still passes. Each motion explains reading order, change, travel, active state or the narrative turn. Decorative motion that dominates fails. Motion never alters identity or type.
2. Mascot animation uses only the supplied SVG: animate existing groups with transforms or opacity, or move a wrapper. Compare silhouette, proportions, colours, markings and features before delivery.
3. Inspect rendered frames when inspection exists. Verify clipping, footer clearance, font and asset loading, pacing.

### Output 9: Motion story, animated elements, render verdict

---

## Prompt 10: Final verification and optional sharing

1. Independent final pass. PASS needs evidence integrity, verified identity, safe typography, coherent narrative, passing preflight and still, pressure under threshold and passing motion when animated.
2. Optional sharing to a public gallery only with explicit consent, rights confirmation and PASS. Package only the final files. Scan for secrets, local paths, private URLs and private source material first. Open a contribution request, never merge it, report its real link.
3. When file checks help (dimensions, hashes, archive contents), run real code and report real results only.

### Output 10: Final report (path, tools used, artifacts created, identity summary, narrative verdict, preflight verdict, still verdict, pressure, repairs, motion verdict, final verdict)

---

## Author and license

Author: Shubham Narkhede
Website: https://www.shubhamnarkhede.com
Repository: https://github.com/spnarkhede/spnarkhede-linkedin
Part of the spnarkhede-linkedin skill set.

Copyright (c) 2026 Shubham Narkhede. Released under the MIT License. You may use, copy, modify and share this skill, including commercially, provided this copyright and license notice stays in every copy. The skill is provided as is, without warranty of any kind.
