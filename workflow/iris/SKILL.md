---
name: iris
description: Draw scientific plots and publication figures from measurements in Python or R. Use for charts, plotting code and CNS-style (Cell, Nature or Science) figures, including study overviews, dense multipanel results and schematics linked to data. Includes Iris templates and print checks.
---

# Iris

Work as both a scientific illustrator and a data analyst. Make it possible to see **what was measured, on which individual, and how that supports the finding**. Follow the user's medium, language, journal, and project conventions. For critique, locate the most consequential reading error first. For a restyle, preserve data, group identities, units, and uncertainty.

For **CNS-like figures** or a Cell, Nature or Science brief, use the [CNS figure workflow](references/cns.md). Choose by purpose. A study overview explains the design, a results plate carries the comparison and a hybrid ties a measurement diagram to the actual evidence. A data-led Figure 1 belongs with results. The [CNS renderer](scripts/cns.py) supports individual measurements and within-specimen differences on a shared recording grid, aligned matrices, paired endpoints, estimates and intervals, vector schematics, reflow and optional editable PowerPoint. Use the same editorial workflow with other templates or the user's analysis when those better fit the data.

When **replotting a paper**, follow the [published-panel checks](references/cns.md#replot-a-published-panel). Prefer source tables, distinguish printed summaries from individual records, and verify the final geometry against the values. See [three side-by-side comparisons](https://jlsteenwyk.com/iris/cns.html).

## Plan from the evidence

Inspect the actual records, images and annotations. Identify the independent unit, nested observations, pairings, denominators, exclusions, missing values and controls. Write one sentence the evidence supports. Separate any proposed explanation. Never invent measurements, specimen features, controls, precision or mechanisms to fill a layout.

For publication or substantive critique, use [Evidence review](references/evidence-review.md) and [Review the finished proof](references/proof-review.md). Identify the most plausible alternative reading and make a decisive check visible when the evidence permits. For a named journal or submission, read [Journal preparation](references/journals.md) **before drawing**. Confirm the article type, stage, placement and artwork policy. Account separately for primary images, data graphics and AI-assisted schematics. Preserve a data-only alternative when needed.

- **Plot alone.** When labels explain the measurement, give the data the space. Honor simple requests such as a histogram or an explicit style change.
- **Illustration alone.** For an organism, structure, process or graphical abstract, construct an original drawing around the distinguishing anatomy and relationships. Identify conjecture and schematic scale. Use [Biological illustration](references/illustration.md).
- **Illustration with data.** For a recognizable subject, inspect a matching reference image and confirm the pose, attachment points and overlaps before drawing. See the [view check](references/illustration.md#check-the-view). Identify the feature the reader must recognize, then design the drawing and plot together. Show where the measurement comes from, repeat its identifying detail at the data, and preserve a route back to one observation. Use [Biological illustration](references/illustration.md) for drawing and [Cartoons and evidence](references/cartoons.md) for composition.
- **When axes describe different parts, or several rows share a point.** Use [illustrated axes and joint plots](references/joint-plots.md) for the Arc-style layout. Draw a whole subject, a part and an axis key. Compute the plot and both count margins from the same IDs. Trace any point or bar to every contributing record and back. Run `python templates/joint/plate.py --out iris-proof` for two print widths and an offline reader.
- **Individual or dense evidence.** For paired, nested, crowded or multi-track figures, use [Individual observations and information density](references/observations.md). Let each aligned track answer a different question.
- **Illustrated series or preprint-style figures.** For several cases or a Claude Conjectures / Yoon et al. reference, read [Illustrated research figures and their supplements](references/illustrated-series.md). Pair each subject and drawing with its closest result. Use shared scales or show exactly which span was enlarged. Carry specimen IDs and visual keys into the supporting figure. Keep the project palette.
- **Complex publication figure.** Compare [three different compositions](references/art-direction.md) on the same evidence before committing to a layout. Use small proofs, a controlled redraw or the supplied comparison tool. Keep one clear winner in the main deliverable. State what made the comparison easier to read.
- **Manuscript or supplement.** Define [shared styles and scales](references/manuscripts.md) before building. Reuse names, symbols, units, drawing functions and measurement landmarks across panels. Verify them again in the assembled manuscript.

## Construct the figure

1. Give each panel one job. Try a mechanism above aligned tests, a detail beside each row, or a shared coordinate axis. Use short sentence-case headings and bold lowercase **a**, **b**, **c** in reading order unless the venue specifies otherwise. Omit redundant headings.
2. Draw the relevant view of this subject. Build the silhouette, internal landmarks and local detail from the supplied evidence or checked references. Write a reusable drawing function. Use its landmarks to attach leaders, measurement brackets, insets or simplified copies. Keep corresponding features aligned across views. Distinguish scaled geometry from schematic context.
3. Preserve individual variation. Build marks, illustrations, counts and summaries from the same keyed records. Show exceptions, ties, missingness and important controls. If a point or interval end appears to touch a consequential threshold at print size, preserve its position and state the comparison with adequate precision. Put values or denominators where they help the reader check a comparison.
4. Distinguish observation from inference locally. For example, draw measured forms solid and proposed products dashed with a nearby explanation. Give every arrow a defined direction or operation. Use undirected links for paired observations.
5. Use **ggpubfigs** in R or **pypubfigs** in Python. Start with `theme_simple()` for new work. Apply specified colors and preserve existing group mappings. Keep identities legible through shape, position, pattern or labels. For a requested colorblind-friendly revision or color vision audit, use `colorblind-friendly` when available. Routine plotting works independently. See [Setup, themes and attribution](references/style.md).

| Question | Useful default | Check |
|---|---|---|
| How do samples vary? | Points, with a distribution or box when supported | Show independent units and label any summaries or intervals. |
| What changed within a sample? | Linked pairs or within-pair differences | Match by ID. Identify incomplete pairs. |
| How often? | Counts or proportions with a zero baseline | Give denominators. Separate undetected, unmeasured and absent. Distinguish pooled reads from biological replicates. |
| How large is the effect? | Estimates with intervals and a null reference | State the estimator, interval type and level. Use 1 for ratios and 0 for differences. |
| How do quantities vary together? | Scatter, ordered line or heatmap | Connect only ordered or related observations. Mark log scales, handle zeros explicitly and center signed scales on a meaningful reference. |

## Make a runnable figure

Prefer the user’s existing analysis and language. When a question fits a family below, open [Figure starters](references/figure-starters.md) and the corresponding example input. Use the original records and replace example settings. Adapt the code to the science. For reusable analyses, derive conclusions in all generated text from those records. [Test a changed result](references/proof-review.md#test-a-changed-result) on an isolated copy. A template is optional. Never misrepresent a subject to fit a preset drawing.

| Need | Family and result |
|---|---|
| A main figure and its supporting evidence | [Six illustrated cases](templates/leaf-series/plate.py) connect measured contours, individual points, a common scale, a specimen matrix and changes of rank. Use the [layout components](templates/plates/series.py) independently for other subjects. |
| Comparative phylogenomics | `quartet` links labeled gene trees to alignment lengths. `traits` aligns tips, binary characters and a continuous trait. |
| Genomic architecture | `genome` lays out directional blocks, verified correspondences, exons, signal and a separate protein-domain ruler. |
| Hierarchical experiment | `paired` shows observations within units, counts, paired changes, incomplete pairs and optional unit-level uncertainty. |
| Test of a proposed mechanism | `mechanism` compares observations with two predictions. [compose.py](scripts/compose.py) builds three alternatives and optional blind reading sheets. |
| Spatial evidence | `spatial` links an original calibrated field and exact crop to keyed regions. Preserve intensity values, aspect, sampling and acquisition provenance. |
| Development or other trajectories | `time` separates individuals, breaks missing visits, aligns stages to elapsed time and reports changing sample sizes. |

For the illustrated series, run `python templates/leaf-series/plate.py --out leaf-figures` from the skill directory. For the other families, run [figures.py](scripts/figures.py) or the [R bridge](scripts/figures.R). For example, `python scripts/figures.py time --journal nature --width-mm 89 --out example` uses simulated inputs. For a study, pass `--data` and `--settings`, confirm units and use an appropriate `--style`. [paper.py](scripts/paper.py) initializes editable tables, renders a manuscript, builds a searchable offline proof gallery and checks for drift.

For custom drawings, see the [component library](references/drawing-components.md). Render `library` to inspect the standard views. Attach leaders, measurement brackets and insets to returned landmarks, and create new subject-specific geometry when needed. For standalone distributions, `distribution` packs all points at their measured positions and counts exact ties only if needed.

## Other R and Python starting points

Run the closest example from the desired output directory. These four starters use **simulated** data and include native R versions.

| Starting point | R | Python |
|---|---|---|
| Original organism drawings, magnified surfaces, scaled specimens and numbered points | [spores/plate.R](templates/spores/plate.R) | [spores/plate.py](templates/spores/plate.py) |
| Tissue sampling, RNA cartoon, pooled reads and individual paired counts | [evidence_template.R](templates/evidence_template.R) | [evidence_template.py](templates/evidence_template.py) |
| Single-column sketches aligned with data rows | [rows_template.R](templates/rows_template.R) | [rows_template.py](templates/rows_template.py) |
| Single-column distribution | [plot_template.R](templates/plot_template.R) | [plot_template.py](templates/plot_template.py) |

Both distribution starters accept `--journal nature`, `science`, `science-art` or `cell` with the [profiles](references/journal-profiles.csv) in place. For the other simulated starters, set the target dimensions and type in the source. Keep the [spores folder](templates/spores/) together. Its reader checks the example's specific layout. Adapt the expected keys, geometry and limits to the real study. Replace example data, assumptions, headings and simulation labels together. Keep demonstrations explicitly labeled as simulated.

For **real observations**, see the [Palmer study](references/palmer-study.md) and [Python figure](templates/bills/figure.py). It pairs a bill diagram with two measured traits, preserves coincident points, checks a pooled association by species and season, and recomposes the same evidence at two widths.

## Render, test and deliver

For a first proof, read the result from the **marks before the caption**. For a revision, compare it with the reviewed file and the list of intended edits. Follow [the proof review](references/proof-review.md) for independent checks and [compare_proofs.py](scripts/compare_proofs.py) for a revision. Use [reader_test.py](scripts/reader_test.py) to compare matched versions when the value of an illustration is uncertain. Keep ordinary exploratory plots lightweight. For a new workflow, a high-impact change or a requested benchmark, use [independent evaluation](references/independent-evaluation.md). Preserve unseen first-pass results separately from regression tests. Never present an automated or AI check as a human reading study.

- Set the final width before drawing. Use the journal's sizes and panel case. Without a target, try 89 or 178 mm and 8–10 pt labels. Use appropriate italics and mathematical notation. Measure actual text, symbol footprints and panel heights at placement. Resolve exact coincidences with lanes or explicit multiplicities. Reflow crowded panels before shrinking type. Consider rotating a matrix or moving panels from columns to rows. Never jitter a measured coordinate without disclosure.
- Export plots and line art as PDF with embedded fonts or SVG with editable text. Keep an editable source and avoid automatic tight cropping. Supply raster formats at the venue's effective resolution. Preserve original pixels for primary images.
- For manuscript PDFs run [preflight.py](scripts/preflight.py) with the intended width, expected panel letters, caption and alt text. Supply source-derived checks for key claims when practical. Follow [the commands and limits](references/journals.md#preflight-the-actual-pdf). If unavailable, check manually and state what remains unverified. Never certify submission readiness from a file check.
- **Inspect the saved figure** at final size and in grayscale. Check anatomy, label bounds, overlaps, leader endpoints, axis alignment and scale bars. Trace an ordinary observation and an exception from source to drawing, mark and denominator. Recompute key results independently. Reconcile each summary, header, unit, symbol, caption and accessible description with its contributing rows. Check that the rendered marks are visible even when the file contains all records. Correct errors and render again.
- Deliver rerunnable source, shareable inputs or their locations, transformations, seeds and requested exports. For publication include a caption, alt text and outstanding review items. Explain sampling units, summaries, uncertainty, schematic parts, evidence limits and artwork provenance. Credit Steenwyk and Rokas (2021) for either palette package and cite plotting libraries actually used. Report actual versions and AI assistance. See [references.bib](references.bib) and [methods examples](references/style.md#methods-and-acknowledgment-text).

[Worked example · Did the taller group win every pair?](https://jlsteenwyk.com/iris/iris.html#example)
