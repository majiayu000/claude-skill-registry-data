---
name: model-routing
description: choose a model and reasoning effort for any task or sub-agent
---

- codex: astra (`gpt-6.3-astra`), sol (`gpt-6.2-sol`)
- claude: opus (`claude-opus-5-5`), fable (`claude-fable-5-2`)
- for important work, use only medium, high or extra high (`xhigh`) reasoning effort
- standard writer: astra in codex or opus in claude, high effort

use the latest release of each family on the target subscription

## delegation

- choose any model at or below your tier
- when delegating to the same model, use equal or lower reasoning effort
- explicit user or workflow choices can go higher
- if needed, use `/cross-harness-sub-agent` for independent reviews, second opinions, help getting unblocked, etc.

cheaper models suit lookups, prototypes, experiments, hill climbing, throwaway code, drafting very mechanical production changes, etc.

## code for merge

- only the latest astra, opus or fable may write code for merge, including tests and tooling
- if you're on another model, delegate the final implementation or rewrite to one of them
