---
name: iris-discovery
description: Audit or improve SEO, AI answer visibility, example citations and release links for the Iris scientific visualization gallery and its science-skills entry points. Use for gallery maintenance, migrations and release checks.
---

# Iris discovery

Start from the Iris checkout. Run `python tools/check_collection.py` and `python tests/test_discovery.py` using the dependencies in `tests/README.md`. Check the public links from a sibling checkout with this skill’s [release checker](scripts/check_release.py).

```sh
python tools/maintainer/iris-discovery/scripts/check_release.py --science-skills ../science-skills
```

If the skill is installed elsewhere, run its copy of the script from the Iris checkout. Omit the sibling argument if that repository is unavailable and report that gap. Append `--live` after deployment to compare the public gallery and downloads with the local build. Check for a newer release before diagnosing a mismatch as a stale copy.

## Follow a reader’s question

1. Pick a concrete task such as showing a missing visit or calculating type at one-column width. Inspect the static HTML and the page with JavaScript enabled. A reader should be able to reach a question, a bounded answer, an example and the supporting source. Follow a link from the distributed skill too.
2. Check the number or statement most likely to be repeated out of context. Trace it from the figure and published data through its unit, denominator and exception. Keep observed, simulated and schematic evidence distinct. For accessibility, keep a useful image description separate from the visible takeaway. For each published study, align the static data table, figure, paper DOI, Dataset metadata and CSV download. Verify the study pages, reader and source kit against `examples/published-studies/verify.py`.
3. When two pages answer the same question, improve the stronger one and link to the specific section. Put width variants of a project together. Preserve existing paths and inbound fragments. Verify both sides of a rename, including old links outside the repository when available.
4. Edit `tools/cases.py`, `tools/captions.py`, `tools/methods.py`, `tools/atlas_pages.py`, `tools/print_tools.py` or `tools/build_gallery.py` for visible content. Keep citations, canonicals, share previews and sitemap entries consistent through `tools/discovery.py`. Rebuild with `python tools/build_gallery.py`. Refresh affected covers with `node tools/cover.cjs`. Use `--viewers` for just the three interactive readers. Their first views, source links and alternative text are built in `tools/viewer_pages.py`. The CSS and browser scripts live directly in `docs/`.
5. Recheck downloads, controls, mobile widths and the portable kit with `node tests/gallery.cjs`. Run `node tests/discovery.cjs` for script-free views and anchors into the CNS tables. Inspect changed pages and shared images visually. For a new layout, match each PDF to its editable project at both widths. For a new scientific example, review the exported result independently of the generator.

Report the reader impact, affected URL, evidence, change and remaining limitations. Separate local work from publication. A successful fetch establishes availability. Claims about ranking, click-through rate or AI citations need observations over time. For a requested AI answer comparison, preserve the exact prompts, source links, date and assistant, and note when the answer misstates the science.
