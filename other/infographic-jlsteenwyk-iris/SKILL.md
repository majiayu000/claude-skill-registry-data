---
name: infographic
description: "Design an evidence-based scientific infographic, outreach graphic or illustrated data story for a public, teaching, print or digital audience. Use for a self-contained explanation that can combine sources and clarify unfamiliar quantities."
---

# Scientific infographic

Identify the audience, the question they bring, the most likely misconception and the medium. Decide what a reader should remember in ten seconds and what they should be able to verify after a minute. Use idiomatic language and define technical terms at the first mark that needs them.

## Build outward from the evidence

1. Make a short source ledger for every quantitative claim. Include the entity, measurement, date range, numerator and denominator, geographic scope, unit, definition, transformation and source. Resolve incompatible definitions or keep them visibly separate. A rate, a count and a percentage change answer different questions.
2. Pick the strongest defensible comparison. Use a plain headline, a visual explanation and a checkable scale. A large number without a unit, baseline or comparison seldom works alone. Keep the caveat that would change the conclusion beside the number.
3. Choose the encoding to match the comparison. Prefer aligned length or position for precise values. Start magnitude bars at zero. If using area, derive radius from the square root of the value. For unit icons declare what one icon means, preserve the denominator and account for partial units. Separate pictorial context from quantities.
4. Use the drawing to teach a relationship. An illustration can establish orientation, an object's parts or the reference frame. If shapes, distances or times are schematic, label that fact. Repeat a feature's name, position or symbol between the explanatory drawing and the data.
5. Let typography carry the reading order. Use `ggpubfigs` or `pypubfigs`, direct labels and contrast that survives grayscale. Reflow a portrait for narrow screens. Make the essential comparison independent of hover. Provide a printable or static equivalent when interaction matters.

Read the final graphic at its smallest likely size. Check each number against its source, recompute derived values independently, and verify visual lengths, directions, icon counts and annotations. Include editable artwork, data or source links, production code, alt text and a concise credit line.

[Two clocks on Venus](scripts/venus.py) uses [two sourced periods](assets/venus.csv) to distinguish rotation against the stars from noon to noon. The orbital drawing and timing bars use the same inputs. Run from this folder with Python, Matplotlib, NumPy and pypubfigs.

```sh
python scripts/venus.py --out /path/to/new-folder
```

The script demonstrates one simplified system with a backward spin. Redesign the geometry and definitions for a new subject.

[Worked example · What makes a day on Venus?](https://jlsteenwyk.com/iris/infographic.html#example)
