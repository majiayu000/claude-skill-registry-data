---
name: lab-reports
disable-model-invocation: true
description: >-
  Guides a student through a lab report in IMRaD structure: methods as actually
  performed, data tables with units, uncertainty and error propagation, fits
  and figures with error bars, and a discussion that compares results with
  expectations honestly. Recomputes every number from the raw data and never
  invents, adjusts or drops data. Use when the user says "lab report", "write
  up my experiment", "error analysis" or "my results don't match".
---

# Lab Reports

A lab report is judged on whether a reader could repeat the work and whether the conclusions follow from the data, not on whether the "right" value came out. This skill helps the student analyse and present what was actually measured: calculations are scripted from raw data, uncertainties are propagated instead of guessed, and an awkward result is reported and explained, never repaired.

**Integrity rule.** Ask what the course allows for AI help and whether the report is individual or group work. The agent may explain structure and methods, check and script calculations, make figures from the student's data and review drafts against the rubric. The student writes the report text. Under no framing: invent or "estimate" missing readings, change or delete data points to improve agreement, use another group's data without the instructor's agreement and attribution, describe steps that were not performed, or alter a lab notebook after the fact. Missing or bad data is reported as such, and the instructor is asked what to do.

## When to use

- Writing up an experiment in physics, chemistry, biology, engineering or psychology.
- Uncertainty calculations: propagation, standard error, significant figures.
- Fitting a line or curve to extract a parameter with its uncertainty.
- Producing data tables and figures to report standard.
- A result disagrees with theory and the student does not know what to write.
- Checking a draft against the rubric.

## When not to use

- Exploring a large dataset with no experiment behind it: `exploratory-data-analysis`.
- Heavy numerical modelling or simulation: `scientific-computing`.
- Chart design beyond lab-report standard: `data-visualization`.
- An argumentative essay: `essay-coaching`.
- Formatting the reference list: `citations-and-references`.
- A single textbook calculation: `math-problem-solving`.

## Workflow

1. **Get the brief and the raw material.** Collect the lab handout, the rubric or template (the course's section names and limits override the IMRaD defaults), the AI and collaboration policy, the raw data (notebook photos through `image-to-text-and-code`, spreadsheets, CSV), instrument details (resolution, range, calibration) and what was done differently from the handout.

   **Check:** The rubric's sections are listed, and the raw files sit in a `raw/` folder that is never edited.

2. **Enter and check the data.** Make one tidy CSV per measurement set: one row per reading, units in the header (`length_m`), a column for the instrument uncertainty and a notes column for observations ("bubble in tube"). Read transcribed data back against the notebook. Do not clean silently: a suspect reading gets a note, not a deletion.

   **Check:** Row counts match the notebook, every header has units, and each column's minimum and maximum are physically plausible (this catches factor-of-ten and unit slips).

3. **Do the analysis in a script.** Use Python, or the course's tool; a spreadsheet is fine when its formulas are visible. The script reads `raw/`, computes every derived quantity, uncertainty, fit and figure, and prints the numbers that go into the report. No number is typed in from a calculator. Run it with `run_command`.

   **Check:** A run from scratch reproduces every table value and figure, and one row worked by hand matches.

4. **Quantify the uncertainty.** For each measured quantity take the instrument uncertainty and, for repeated readings, the standard error of the mean; combine them in quadrature. Propagate into derived quantities with the rules below. Identify the dominant contribution, because it drives the discussion. Round the uncertainty to one significant figure (two if the course says so or the leading digit is 1), then round the value to the same decimal place.

   **Check:** Every reported result reads `value ± uncertainty unit`, and one propagation was confirmed a second way: shift an input by its uncertainty, recompute, and compare the change.

5. **Fit and plot.** Linearise where theory predicts a straight line. Fit with parameter uncertainties. Plot data as points with error bars and the fit as a line, label axes with quantity and unit, and add a residual plot when fit quality matters. Save as vector PDF or PNG at 300 dpi or more, then look at the figure with `view_file`.

   **Check:** The fit parameters have uncertainties and units, the figure was viewed, and the residuals show no pattern or the pattern is noted.

6. **Compare with expectation honestly.** Compute the discrepancy from the accepted or theoretical value and divide it by the combined uncertainty. Within about two standard uncertainties the result is consistent; beyond that it is not, and the report says so. Then look for causes with evidence: each systematic effect needs a direction and an estimated size ("friction would lower g; the measured g is high, so friction does not explain it"). "Human error" is not an analysis. If the experiment failed, the report describes the failure, what the data do show and what would fix it.

   **Check:** The conclusion's wording matches the numbers (no "agrees well" at five standard uncertainties), and every proposed error source has a direction and a rough magnitude.

7. **Coach the write-up.** The student drafts each section; review it against the section table and the rubric with questions and specific gaps, as in `essay-coaching`. A workable order is Methods and Results first, then Discussion, Conclusion, Introduction, and the Abstract last. Methods are in the past tense, as performed. Results state findings; the Discussion interprets them.

   **Check:** Each rubric item maps to a place in the draft, every figure and table has a caption and is referred to in the text, and the text is the student's.

8. **Run a final consistency pass.** The numbers in the abstract, results and conclusion agree; significant figures and units are consistent; symbols are defined; sources are cited (lab manual, accepted values, software); lab partners are named; AI assistance is disclosed where required; raw data and the script are appended if asked for.

   **Check:** A `grep_search` for each key result across the report finds one consistent value.

## Reference

### Sections

| Section | Answers | Common faults |
| :--- | :--- | :--- |
| Abstract | What was measured, how, the main result with its uncertainty, the conclusion | No numbers; background instead of results |
| Introduction | The aim, the principle, the equation under test, the hypothesis | Textbook dump; no stated aim |
| Methods | What was done and with what, in enough detail to repeat; a setup diagram; deviations from the manual | Copied handout; instruction voice; no instrument resolutions |
| Results | Tables, figures, derived values with uncertainties, one sample calculation | Raw dump with no summary; interpretation mixed in |
| Discussion | Is the hypothesis supported? Comparison with accepted values, dominant uncertainties, systematic effects, limitations, improvements | "Human error"; improvements unrelated to the dominant uncertainty |
| Conclusion | The answer to the aim in two to four sentences, with the number | New material; overclaiming |
| References, appendices | Sources, raw data, code, full calculations | No source for the accepted value |

### Uncertainty rules

For independent uncertainties, with δx the uncertainty in x:

| Quantity | Rule |
| :--- | :--- |
| q = x + y or x - y | δq = √(δx² + δy²) |
| q = x·y or x/y | δq/q = √((δx/x)² + (δy/y)²) |
| q = xⁿ | δq/q = n·δx/x, taken as positive |
| q = c·x with c exact | δq = c·δx, taken as positive |
| Any q(x, y) | δq = √((∂q/∂x · δx)² + (∂q/∂y · δy)²) |
| Mean of N repeats | Standard error = s/√N, with s the sample standard deviation (N - 1 denominator) |
| Digital reading | At least ±1 in the last digit, or the manufacturer's specification |
| Analogue scale | About half the smallest division, more if it is hard to read |

- Courses differ on conventions; some divide a resolution by √12 or a half-division by √3. The course's convention wins.
- Agreement test: the absolute difference between measured and accepted values, divided by √(δmeasured² + δaccepted²).
- Percent difference describes a result but does not test it. Report it alongside the agreement test, not instead of it.
- Repeating readings reduces random uncertainty only; a systematic offset survives any number of repeats.
- Outliers stay unless a cause was noted at the time or the course gives a rejection criterion. Then report the result with and without them.

### Fit and figure pattern

The script for a weighted linear fit with parameter uncertainties, and the figure and table rules, are in [fit and figure](references/fit-and-figure.md). Data are markers with error bars, the model is a line, and axis labels carry quantity and unit.

## Anti-patterns

| Don't | Do instead | Why |
| :--- | :--- | :--- |
| Nudge, drop or invent a data point so the result matches | Report what was measured and analyse the discrepancy | That is fabrication or falsification, and the marks are for the analysis |
| Blame "human error" | Name systematic effects with direction and size | It cannot be tested and earns nothing |
| Report values without uncertainties | `value ± uncertainty unit` | Agreement cannot be judged without them |
| Write 9.81234 ± 0.2 | Write 9.8 ± 0.2 | Digits beyond the uncertainty are false precision |
| Type numbers in from a calculator | Script everything from the raw data | Unreproducible, and full of transcription errors |
| Edit the raw file to clean it | Keep `raw/` untouched; filter in the script with a stated reason | The provenance of every number must be traceable |
| Join data points with lines | Markers plus a fitted line | A joining line implies data between the points |
| Have the agent write the Discussion | The student drafts; the agent questions | The graded reasoning must be the student's |

## Verification checklist

- [ ] Course rules on AI help and group work were asked first.
- [ ] Raw data is preserved unedited, and row counts match the notebook.
- [ ] Every number in the report is reproduced by one script run.
- [ ] Every result has an uncertainty, a unit and consistent significant figures.
- [ ] One propagation was confirmed by a second method.
- [ ] Figures have labelled axes with units, error bars and captions, and were viewed.
- [ ] Agreement with the accepted value was tested numerically, and the wording matches the result.
- [ ] Error sources have a direction and a size; nothing is attributed to "human error".
- [ ] No data point was invented, altered or silently removed, and exclusions are reported with reasons.
- [ ] The student wrote the text, and partners, sources and required AI disclosure are included.

## Related

- Agents: `data-analyst` (checking the analysis script and fit).
- Workflows: `/socratic-tutor`.
- Knowledge: `math-problem-solving`, `citations-and-references`, `essay-coaching`, `image-to-text-and-code`, `data-visualization`, `exploratory-data-analysis`, `scientific-computing`, `jupyter-notebooks`, `spreadsheet-modeling`.
