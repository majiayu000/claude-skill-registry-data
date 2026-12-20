---
name: microsoft-alpha-factory
description: An alpha factory on Microsoft's AI quant platform (microsoft/qlib) with Microsoft's agent that invents factors on top of it (microsoft/RD-Agent). Keeps a factor only if it still wins on the test years after costs. Use when the user asks for new signals, factors, alphas, "find me an edge", a qlib benchmark, or when head-of-desk needs the research desk.
---

# Microsoft alpha factory

**Runs on:** [microsoft/qlib](https://github.com/microsoft/qlib) (MIT) + [microsoft/RD-Agent](https://github.com/microsoft/RD-Agent) (MIT).

> "Qlib is an open-source, AI-oriented quantitative investment platform"
> Microsoft, README of microsoft/qlib

## Setup

1. Linux, WSL or Docker with Python [3.10]. Install qlib from source as its README says.
2. Download qlib's [US] daily data with its data scripts.

## Run

1. Run the LightGBM Alpha158 benchmark with `qrun`. Show IC, annual return and max drawdown. This is the bar to beat.
2. Install RD-Agent, set the LLM key the user gives (environment only, never a file) and run its quant factor loop on the same data for [5] rounds.
3. After each round show the new factors in plain words, their IC and whether the agent kept them.
4. Rerun the benchmark with the kept factors added and compare it with step 1 on the same test years.
5. Keep only what still wins after a [0.1%] cost on the test years. Write each survivor to `desk/ideas/` with its config so it can be rerun. Everything else is KILLED in `desk/journal.md`.

## Rules

Research and backtests only. No live orders.
