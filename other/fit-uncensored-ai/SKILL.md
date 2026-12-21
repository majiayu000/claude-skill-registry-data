---
name: fit-uncensored-ai
description: Hardware-aware local AI model recommendation and Ollama setup assistant powered by Lainholic/fit-uncensored-ai. Inspects GPU VRAM, RAM, or Apple Silicon unified memory, recommends up to 3 fitting GGUF models, configures context length, and runs a 3-question language test in Korean, English, or Japanese.
---

# fit-uncensored-ai (Hardware-Aware Local AI Setup Skill)

A lightweight agent skill wrapper for [**Lainholic/fit-uncensored-ai**](https://github.com/Lainholic/fit-uncensored-ai) — a beginner-friendly, hardware-aware local LLM selector and Ollama setup workflow supporting Korean, English, and Japanese (`--lang ko|en|ja`).

## Companion Repository
- **Repository**: https://github.com/Lainholic/fit-uncensored-ai
- **Requirements**: Python 3 + [Ollama](https://ollama.com/download) (for pulling and testing models).

## Workflow (Agent Procedure)

### Step 1: Inspect Hardware Specs
- Check local GPU VRAM, system RAM, or Apple Silicon unified memory before recommending any model.
- Determine the safe model file-size ceiling (e.g., ~3.5 GB for 8 GB CPU-only/base Mac, ~8.7 GB for 16 GB RAM, GPU VRAM-matched tiers).

### Step 2: Present Top 3 Candidates & Confirm
- Present at most **3 fitting model candidates** with exact model name, HuggingFace/Ollama ID, file size (GB), and recommended context window (`num_ctx`, e.g., 8K–32K).
- Wait for explicit user approval before downloading multi-GB model weights.

### Step 3: Pull, Configure Context, and Smoke-Test
- Pull the approved model via Ollama, set the safe context length (`num_ctx`) so the machine does not swap/freeze, and run a 3-question smoke test in the user's chosen language (`ko`, `en`, or `ja`).

## Honest Limitations & Verification Checklist
- **Known limits**: Model catalog snapshots evolve over time; actual generation speed depends on memory bandwidth and background apps.
- **Required output summary**: Always report (1) detected hardware specs, (2) chosen model ID, file size, and context limit, and (3) 3-question smoke-test pass/fail status.
