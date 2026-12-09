---
name: brier-score-evaluator
description: Quadratic scoring rule methodology calculating Brier Score on probabilistic model predictions.
---

# Brier Score Evaluator

## Objective
Measure the accuracy of probabilistic agent forecasts using the strictly proper Brier scoring rule.

## Formula
$$\text{BS} = \frac{1}{N} \sum_{t=1}^N (f_t - o_t)^2$$
Where $f_t$ is the forecast probability ($0.0 \le f_t \le 1.0$) and $o_t \in \{0, 1\}$ is the actual binary outcome.

## Evaluation Bounds
- $\text{BS} = 0.0$: Perfect deterministic foresight.
- $\text{BS} = 0.25$: Baseline uncalibrated random coin flip.
