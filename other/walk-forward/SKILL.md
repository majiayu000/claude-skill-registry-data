---
name: walk-forward
description: Test whether tuned parameters hold on later data with walk-forward folds.
---

# Walk-forward test

Use this when parameters were tuned and the person wants to know if they will hold.

1. Pick a grid with a few values per parameter. A large grid finds noise.
2. Write the command for the person: `vth optimize -a <alpha> -d <dataset> -g name=8..16:2 --walk-forward rolling
   --window-bars <n> --step-bars <n> --embargo-bars <n> --json`. Use `expanding` when old data should stay in
   the training window. The embargo keeps bars between training and test apart. Ask for the run id.
3. Read the result with `vth runs show <id> --json`: the stitched out-of-sample return and drawdown, how many
   folds were positive, and the stability score, which says how often the chosen parameters stayed the same
   between folds.
4. Say what the numbers mean. Parameters that change at every fold, or folds that mostly lose, mean the
   edge is not stable.
5. Report the run id and the settings, so the test can be repeated.
