---
name: diataxis-notebook-writer
description: Write or rework marimo example notebooks following Diataxis principles. Use when asked to create, edit, or rework interactive notebook examples that serve as tutorial or how-to companions to documentation pages. Triggers on "write a notebook example", "rework notebook", "example notebook", "interactive example", "marimo example", "tutorial notebook", "how-to notebook".
---

# Diataxis Notebook Writer

Write marimo notebook examples that follow Diataxis quadrant conventions for voice, structure, and content boundaries.

Notebooks serve only **tutorials** and **how-to guides** - never explanation or reference. Explanation belongs in markdown pages read away from the keyboard. Reference mirrors code structure, not user tasks.

## Project Rules

Read `.claude/qa-profile.md` if it exists, and follow its Documentation section. Where it
differs from this skill, the profile wins. If the file does not exist, follow this skill.

## Quadrant Decision

Ask two questions to classify the notebook:

1. Does it teach a beginner by guiding them through a learning experience? -> **Tutorial**
2. Does it help a competent user accomplish a specific real-world task? -> **How-to**

If it does neither (conceptual discussion, API description), it should not be a notebook.

## File Placement and Metadata

This section applies to a project with a notebook gallery (the project profile says so, or the project has an `examples/` folder). In any other project, follow the project profile for where notebooks live and how they run.

Place notebooks in `examples/`. Every notebook must define `__gallery__` metadata:

```python
__gallery__ = {
    "title": "How to Stop Optimization Early with Callbacks",  # goal-oriented for how-to
    "description": "Stop unneeded work early by adding Optuna callbacks to your search.",
    "category": "how-to",  # "tutorial" or "how-to"
    "companion": "pages/how-to/use-callbacks.md",  # optional: doc page this notebook accompanies
    "api_references": ["OptunaSearchCV"],  # optional: symbols this notebook demonstrates
}
```

**`companion`** renders this notebook as a card on the named doc page. The page
must contain the `<!-- COMPANION_NOTEBOOKS -->` placeholder where the cards
should appear. Leading/trailing slashes and a `.md` suffix are all accepted.

**`api_references`** controls which API pages list this notebook.

- **Omit it** and the symbols are inferred from the notebook's imports. This is
  the default and it always works, so a notebook is never invisible for lack of
  metadata.
- **Declare it** to say which symbols the notebook *demonstrates*, as opposed to
  the ones it merely imports as scaffolding (a train/test split helper, a
  plotting call). Inference cannot tell those apart, so declaring is more
  precise: worth doing once a gallery grows enough that the widely used helpers
  collect long, meaningless card lists.
- **Declare it empty** (`"api_references": []`) to keep the notebook off every
  API page. An empty list means "nowhere"; omitting the key means "infer".

Names that resolve to nothing are ignored rather than failing the build. Each
API page shows a bounded number of cards, with a link to the full gallery past
that point.

**Title conventions:**
- Tutorial: descriptive noun phrase - "OptunaSearchCV Quickstart"
- How-to: "How to [verb]..." - "How to Stop Optimization Early with Callbacks"

## Notebook Cell Structure

The reference files below are in this skill's folder: take the folder this skill was loaded from, make it an absolute path, and read the file from there.

Both quadrants use **hidden setup cells** (`hide_code=True`) for imports and markdown narrative, with visible code cells for the actions the reader should focus on.

**For quadrant-specific cell patterns, voice, and templates:**
- **Tutorial notebooks**: Read [references/tutorial-notebook.md](references/tutorial-notebook.md)
- **How-to notebooks**: Read [references/howto-notebook.md](references/howto-notebook.md)

## Companion Doc Page Pattern

When a notebook has a companion markdown page, add the callout that `diataxis-tutorial-writer` or `diataxis-howto-writer` defines for that page, under the same project condition.

## Common Anti-Patterns

- **One-size-fits-all structure**: Using "What You'll Learn" + "Key Takeaways" in every notebook regardless of quadrant
- **Embedded explanation in how-to**: "Class imbalance is common because..." belongs in an explanation page, not a how-to notebook
- **Design reasoning in how-to**: "We set refit=False because the outer search doesn't need..." - just say "Set `refit=False`"
- **Tool-centric titles**: "Callbacks" instead of "How to Stop Optimization Early with Callbacks"
- **Tutorial language in how-to**: "What You'll Learn" presumes a learning orientation; how-to readers already know what they want

## Related Skills

- `diataxis-tutorial-writer` - for companion markdown tutorial pages
- `diataxis-howto-writer` - for companion markdown how-to pages
- `marimo-notebook` - for marimo format mechanics (cell syntax, reactivity, script mode)
