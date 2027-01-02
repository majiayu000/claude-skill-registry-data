---
name: axolotl
description: Fine-tune LLMs from YAML configs (LoRA, DPO, KTO, GRPO).
version: 2.0.0
author: Orchestra Research
license: MIT
platforms: [linux, macos]
dependencies: [axolotl, torch, transformers, datasets, peft, accelerate, deepspeed]
metadata:
  hermes:
    tags: [Fine-Tuning, Axolotl, LLM, LoRA, QLoRA, DPO, KTO, ORPO, GRPO, YAML, HuggingFace, DeepSpeed, Multimodal]
    related_skills: [trl-fine-tuning, unsloth, serving-llms-vllm, weights-and-biases]
---

# Axolotl

Axolotl runs LLM fine-tuning from one YAML file: SFT, LoRA/QLoRA, preference tuning (DPO, KTO, ORPO, SimPO), GRPO, reward models and multimodal models. The same file drives preprocessing, training, inference and merging.

This page was checked against Axolotl 0.22.0.

## When to Use This Skill

- Writing, reviewing or debugging an Axolotl YAML config
- Choosing a dataset `type` for SFT or preference data
- Running multi-GPU training without writing a training script

Use `trl-fine-tuning` when you need your own Python training loop, and `unsloth` for the lowest memory use on one GPU.

## Get Docs That Match the Installed Version

The files in `references/` are an older snapshot (see below). Prefer what the installed package reports:

```bash
axolotl agent-docs --list            # topics
axolotl agent-docs sft               # also: grpo, preference_tuning, reward_modelling, pretraining
axolotl config-schema --field datasets
axolotl config-schema                # every config key
```

Online: https://docs.axolotl.ai

## Install

Requires Python 3.12+, PyTorch 2.13+ and an NVIDIA (Ampere or newer for `bf16` and Flash Attention) or AMD GPU.

```bash
export UV_TORCH_BACKEND=cu130   # or cu128
uv venv
source .venv/bin/activate
uv pip install "axolotl[deepspeed]"
```

Docker: `axolotlai/axolotl-uv:main-latest`. Pin a dated or versioned tag for repeatable runs. On Windows, use WSL2 or Docker.

Axolotl sends anonymous telemetry. Set `AXOLOTL_DO_NOT_TRACK=1` to turn it off.

## Workflow

```bash
axolotl fetch examples                              # example configs for each model family
axolotl preprocess config.yml --debug               # tokenize, and print samples with their labels
axolotl train config.yml
axolotl inference config.yml --lora-model-dir ./outputs/qlora-out
axolotl merge-lora config.yml --lora-model-dir ./outputs/qlora-out   # writes {output_dir}/merged
```

Read the `preprocess --debug` output before training: check the chat template, and that only the tokens you want to train on have labels. Start from the example for your model family and change one thing at a time.

Other commands: `evaluate`, `quantize`, `export` (GGUF, needs a llama.cpp checkout and a merged model), `vllm-serve`, `merge-sharded-fsdp-weights`. Run `axolotl <command> --help` for options.

## QLoRA Config

```yaml
base_model: NousResearch/Llama-3.2-1B

load_in_4bit: true
adapter: qlora
lora_r: 32
lora_alpha: 16
lora_dropout: 0.05
lora_target_modules: [q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj]

datasets:
  - path: teknium/GPT4-LLM-Cleaned
    type: alpaca
dataset_prepared_path: last_run_prepared
val_set_size: 0.1
output_dir: ./outputs/qlora-out

sequence_len: 2048
sample_packing: true
eval_sample_packing: true

micro_batch_size: 2
gradient_accumulation_steps: 4
num_epochs: 1
optimizer: adamw_bnb_8bit
lr_scheduler: cosine
learning_rate: 0.0002
warmup_ratio: 0.1

bf16: auto
attn_implementation: flash_attention_2
activation_checkpointing: true

logging_steps: 1
evals_per_epoch: 4
saves_per_epoch: 1
special_tokens:
  pad_token: "<|end_of_text|>"
```

For LoRA use `load_in_8bit: true` and `adapter: lora`. For full fine-tuning remove both the quantization and adapter keys.

## Chat Data

For conversations, use `chat_template`. This maps ShareGPT-style keys:

```yaml
datasets:
  - path: my_data.jsonl
    type: chat_template
    chat_template: tokenizer_default
    field_messages: conversations
    message_property_mappings:
      role: from
      content: value
```

Data that already uses `messages` with `role` and `content` needs only `path` and `type`.

## Preference Tuning

Set `rl:` and turn packing off; RL methods do not support `sample_packing`.

```yaml
rl: dpo               # also: kto, orpo, simpo
sample_packing: false
datasets:
  - path: fozziethebeat/alpaca_messages_2k_dpo_test
    type: chat_template.default
    field_messages: conversation
    field_chosen: chosen
    field_rejected: rejected
```

- Pairs of chosen and rejected answers: start with `dpo`.
- Short of memory: `orpo` or `simpo`, which use no reference model.
- Only good/bad labels: `kto`.
- IPO: `rl: dpo` with `dpo_loss_type: ["ipo"]`.

## GRPO

GRPO needs a Python reward module and a vLLM engine. Start the server, then the trainer in a second terminal on another GPU:

```bash
CUDA_VISIBLE_DEVICES=0 axolotl vllm-serve config.yml
CUDA_VISIBLE_DEVICES=1 axolotl train config.yml
```

`axolotl vllm-serve` listens on `0.0.0.0` by default and starts vLLM in dev mode, which adds unauthenticated control endpoints. On a single host, bind it to localhost:

```yaml
vllm:
  host: 127.0.0.1
  port: 8000
trl:
  use_vllm: true
  vllm_server_host: 127.0.0.1
  vllm_server_port: 8000
```

If the server must be on another machine, use a private network with a firewall. See `axolotl agent-docs grpo` for the full config and the reward function signature.

## Safety

- `trust_remote_code: true` runs Python from the model repository. Leave it unset unless you have read that code, and then pin the model revision.
- `hub_model_id` uploads checkpoints to Hugging Face, and `wandb_project` sends metrics and the config to W&B. Ask the user before setting either.
- Keep tokens in the environment or a login, not in the YAML file.

## Old Keys

Configs written for earlier releases, including those in `references/`, often need these changes:

| Old | Now |
|-----|-----|
| `flash_attention: true`, `sdp_attention: true`, `xformers_attention: true` | `attn_implementation: flash_attention_2` (or `sdpa`, `xformers`) |
| `type: sharegpt` | `type: chat_template` with `message_property_mappings` |
| `evaluation_strategy` | `eval_strategy` |
| `rl: ipo` | `rl: dpo` with `dpo_loss_type: ["ipo"]` |
| `dpo_beta` | `rl_beta` |
| `sequence_parallel_degree` | `context_parallel_size` |

## Common Problems

| Symptom | Try |
|---------|-----|
| Out of memory | Lower `micro_batch_size` and raise `gradient_accumulation_steps`; lower `sequence_len`; use QLoRA; set `activation_checkpointing: true` |
| Loss is 0 or NaN | Check the labels with `axolotl preprocess --debug`; lower the learning rate |
| Changes to the data have no effect | Point `dataset_prepared_path` at a new folder, or rerun `axolotl preprocess` |
| Trainer hangs at the start of GRPO | Check `curl http://127.0.0.1:8000/health` and that host and port match in `vllm:` and `trl:` |

## References

Copied from the vendor docs in late 2025 (PyTorch 2.6 and Python 3.11 era). They explain concepts well, but install steps, image tags and some keys are out of date: check keys with `axolotl config-schema`.

- [dataset-formats.md](references/dataset-formats.md) - dataset types and their fields
- [other.md](references/other.md) - FAQ, multi-GPU, inference, RLHF, quantization, config reference
- [api.md](references/api.md) - Python API listing
- [index.md](references/index.md) - file list

## Resources

- Documentation: https://docs.axolotl.ai
- Source and examples: https://github.com/axolotl-ai-cloud/axolotl
