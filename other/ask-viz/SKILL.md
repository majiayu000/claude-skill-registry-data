---
name: ask-viz
description: "Recommend a scientific visualization skill or a short sequence when someone asks which skill or workflow to use for a scientific figure, visual explanation, or figure audit. For a direct creation or revision request do the work in the appropriate skill."
---

# Choose a visualization skill

Find what the reader must be able to do. Identify the object the user has now, the intended reader, and the next decision. Recommend **one starting skill** with a one-sentence reason. Give a ready-to-use prompt using the user's own inputs. Add a next step only when it resolves a separate need. If routing alone was requested, stop there.

| Need | Start here |
|---|---|
| Plot a data table, restyle code, choose axes or draw a straightforward chart | `iris` |
| Build a CNS-style study overview, dense results plate or hybrid for Cell, Nature or Science | `iris` with its CNS workflow |
| Make a figure colorblind-friendly, repair color-only cues or compare simulated color vision views | `colorblind-friendly` |
| Build anatomical, process or mechanism artwork from references | `illustrate-science` |
| Connect a measured feature or proposed mechanism directly to its test | `integrate-evidence` |
| Reveal ties, pairs, nesting, missing observations or uncertainty hidden by summaries | `show-individuals` |
| Arrange existing parts into one page, at a given size | `compose-figure` |
| Decide among several different reading orders for the same evidence | `prototype-figure` |
| Communicate one paper's main finding at thumbnail size | `graphical-abstract` |
| Explain a concept or set of numbers to a broader readership | `infographic` |
| Harmonize multiple figures or connect a main result to a supplement | `figure-series` |
| Critique an existing figure and prioritize fixes without changing it | `review-figure` |
| Edit an existing figure, preserving the analysis | `improve-figure` |
| Trace a claim or exported mark back to source records | `verify-evidence` |
| Find edge cases in reusable plotting code with controlled changes to the input | `stress-test-figure` |
| Check a submission against placement and current venue rules | `journal-ready` |
| Capture an explicitly expressed figure convention for reuse | `learn-figure-style` |

For a plot with specified colors, use `iris` and apply the mapping. Use `colorblind-friendly` when the user wants to make a figure accessible to people with color vision differences, including requests that also need a new plot. A general figure review can flag an unreadable distinction without recommending a replacement palette.

In a full install the folders sit beside this one. Check the relevant `SKILL.md` before recommending a command. If a specialist is absent, say so and give the equivalent plain-language task. A user can still give a prompt directly to their assistant.

A request to “make this convincing” can mean two things. If the user doubts a claim, verify the underlying comparison before recommending a design change. If the claim is sound but the evidence is hard to follow, name the confusing reading and propose a revision. Never optimize a design to conceal contrary observations.

Example for two audiences. Use `graphical-abstract` for the manuscript. Carry the same comparison, caveat and source IDs into a separate `infographic` for visitors. Choose the starting point based on which deliverable the user asked for first.

[Worked example · One observation or several linked comparisons?](https://jlsteenwyk.com/iris/ask-viz.html#example)
