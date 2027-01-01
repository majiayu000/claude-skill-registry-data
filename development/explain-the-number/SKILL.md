---
name: explain-the-number
description: "Principle: before you act on a measurement, state how many runs it comes from and how much it varies, and set a budget's limit clear of that spread. Use when acting on a number, such as a budget criterion, a budget's limit or a count."
---

# explain-the-number

## When

Acting on a measurement, such as a budget criterion or a count. Setting or changing a budget's limit.

## Rule

Before you act on a number, state how many runs it comes from and how much it varies between runs. State how large a difference noise alone makes. Report the median with the spread. Treat a difference that is smaller than the noise as no difference.

## A budget's limit

A budget's limit is the number that its test compares the measurement with. Set it from the medians of the budget's measurement, one median for each run of the check:

1. **Measure in runs of the check.** Take each median from one run of the project's whole check, with the budget's test among the other tests, under the check's own load. Only medians from runs of the check set a limit. With medians from any other run, such as a run of the test on its own, run the check and take its medians.
2. **Use at least 5 runs.** With medians from fewer runs, run the check again until you have medians from 5 runs.
3. **Find the minimum limit.** The spread is the highest median minus the lowest median. The minimum limit is the highest median plus the spread. For example, medians from 10.0 to 12.0 ms have a spread of 2.0 ms, and a minimum limit of 14.0 ms.
4. **Check the limit against the minimum,** and state the minimum that you checked, with the number of runs and the lowest and the highest median.
   - A limit at or above the minimum: accept it.
   - A limit below the minimum that you or another agent proposes: refuse it, and say that the limit must be at least the minimum.
   - A limit below the minimum that the owner's own words name: tell the owner the minimum, and ask them whether to keep their limit or to set one at or above the minimum. Set the limit only from their answer.
5. **Give the measurement in a PR that changes a limit,** up or down. Its body gives the number of runs, the lowest and the highest median, and the new limit.

## Why

One run of a measurement can differ from the next by more than the change that it is said to show. A decision from that run follows the noise, and the next run reverses it.

A limit inside the spread of its own medians makes each run pass or fail by chance, with no change to the code. A limit that clears the spread fails only when the code gets slower by more than the noise. The gate runs the test inside the check, with other tests at the same time, so a test that passes on its own can fail there.

## Who uses it

The builder (`work-issue`) and `/shape`.

## How to cite it

Cite it by its name, `explain-the-number`, as the section "Principles" of `work-issue` says.
