---
name: unsloth
description: Fine-tune LLMs with LoRA or QLoRA on a single GPU.
version: 2.0.0
author: Orchestra Research
license: MIT
platforms: [linux, macos]
dependencies: [unsloth, torch, transformers, trl, datasets, peft]
metadata:
  hermes:
    tags: [Fine-Tuning, Unsloth, Fast Training, LoRA, QLoRA, Memory-Efficient, Optimization, Llama, Mistral, Gemma, Qwen]
    related_skills: [trl-fine-tuning, axolotl, llama-cpp, serving-llms-vllm]
---

# Unsloth

Unsloth patches Transformers and TRL so that LoRA, QLoRA and full fine-tuning need less memory and run faster. You load the model through Unsloth and then train with the usual TRL trainers.

This page was checked against the Unsloth source and docs of December 2026 (package 2026.12.16).

## When to Use This Skill

- Fine-tuning a language or vision model on one GPU with limited memory
- Exporting a fine-tuned model to GGUF for llama.cpp or Ollama, or to merged weights for vLLM
- GRPO or preference training with TRL trainers on Unsloth models

Use `axolotl` for config-file training on several GPUs, and plain `trl-fine-tuning` when Unsloth does not support the model.

## Get Current Docs

Unsloth changes often. The files in `references/` are an older snapshot, so check the live docs for anything version-specific:

- Index for agents: https://unsloth.ai/docs/llms.txt
- Any page as Markdown: add `.md` to its URL, for example https://unsloth.ai/docs/get-started/install/pip-install.md

## Install

Use a separate environment: Unsloth pins upper limits for `torch`, `transformers` and `trl`.

```bash
uv venv unsloth_env --python 3.13
source unsloth_env/bin/activate
uv pip install unsloth --torch-backend=auto
```

This covers Linux and WSL with an NVIDIA GPU. For native Windows, AMD, Intel, macOS and Docker, follow the install pages in the docs index.

The package reports basic environment statistics through a Hugging Face download. Set `UNSLOTH_DISABLE_STATISTICS=1` before importing it to turn that off.

Unsloth Studio (the web UI) runs on this machine only with `unsloth studio`. Some docs show `unsloth studio -H 0.0.0.0`, which exposes it to the network. `unsloth studio --secure` opens a Cloudflare tunnel, which makes it reachable from the internet; ask the user before using either.

## Fine-Tune with QLoRA

Each line of `train.jsonl` holds one conversation: `{"messages": [{"role": "user", "content": "..."}, {"role": "assistant", "content": "..."}]}`.

```python
from unsloth import FastLanguageModel  # import unsloth before trl and transformers
from unsloth.chat_templates import train_on_responses_only
from datasets import load_dataset
from trl import SFTConfig, SFTTrainer

model, tokenizer = FastLanguageModel.from_pretrained(
    model_name="unsloth/Qwen3-4B",
    max_seq_length=2048,
    load_in_4bit=True,  # QLoRA; False for 16-bit LoRA
)

model = FastLanguageModel.get_peft_model(
    model,
    r=16,
    lora_alpha=16,
    lora_dropout=0.0,
    target_modules=["q_proj", "k_proj", "v_proj", "o_proj",
                    "gate_proj", "up_proj", "down_proj"],
    use_gradient_checkpointing="unsloth",
    random_state=3407,
)

raw = load_dataset("json", data_files={"train": "train.jsonl", "validation": "validation.jsonl"})

def format_chat(row):
    return {"text": tokenizer.apply_chat_template(
        row["messages"], tokenize=False, add_generation_prompt=False)}

data = raw.map(format_chat, remove_columns=raw["train"].column_names)
print(data["train"][0]["text"])  # check the template before training

trainer = SFTTrainer(
    model=model,
    processing_class=tokenizer,
    train_dataset=data["train"],
    eval_dataset=data["validation"],
    args=SFTConfig(
        dataset_text_field="text",
        per_device_train_batch_size=2,
        gradient_accumulation_steps=4,
        warmup_steps=5,
        max_steps=10,  # smoke test; then use num_train_epochs=1 instead
        learning_rate=2e-4,
        logging_steps=1,
        eval_strategy="steps",
        eval_steps=10,
        optim="adamw_8bit",
        seed=3407,
        output_dir="outputs",
        report_to="none",
    ),
)
trainer = train_on_responses_only(trainer)  # learn from the answers only

# What the model learns from the first example: this must be the answer text
labels = trainer.train_dataset[0]["labels"]
print(tokenizer.decode([t for t in labels if t != -100], skip_special_tokens=True))

trainer.train()

model.save_pretrained("lora_model")
tokenizer.save_pretrained("lora_model")
```

Run 10 steps first. If the printed labels are empty or cut off, fix the template or `max_seq_length` before the full run. Compare the tuned model with the base model on held-out examples; a falling loss alone does not show that it got better.

For vision and newer multimodal models, use `FastVisionModel` or `FastModel` in place of `FastLanguageModel`, and start from the notebook for that model: https://unsloth.ai/docs/get-started/unsloth-notebooks.md

## Run the Result

```python
from unsloth import FastLanguageModel

model, tokenizer = FastLanguageModel.from_pretrained(
    model_name="lora_model",  # the base model is downloaded automatically
    max_seq_length=2048,
    load_in_4bit=True,
)
FastLanguageModel.for_inference(model)

inputs = tokenizer.apply_chat_template(
    [{"role": "user", "content": "Route this request: I was billed twice."}],
    add_generation_prompt=True,
    tokenize=True,
    return_dict=True,
    return_tensors="pt",
).to(model.device)
output = model.generate(**inputs, max_new_tokens=128)
print(tokenizer.decode(output[0, inputs["input_ids"].shape[1]:], skip_special_tokens=True))
```

Use the chat template from training. A different template is the usual cause of poor output after export.

## Export

```python
# Merged 16-bit weights, for vLLM or Transformers
model.save_pretrained_merged("merged_model", tokenizer, save_method="merged_16bit")

# GGUF, for llama.cpp, Ollama or LM Studio. This fetches llama.cpp to convert the model.
model.save_pretrained_gguf("gguf_model", tokenizer, quantization_method="q4_k_m")
```

`push_to_hub`, `push_to_hub_merged` and `push_to_hub_gguf` upload to Hugging Face. Ask the user first, log in with `hf auth login` instead of writing a token in the script, and check whether the repository should be private. Keep the adapter even after merging: it is small and can be merged again.

## GRPO

Load the model with `FastLanguageModel`, add the LoRA adapter as above, and pass it to TRL's `GRPOTrainer` with your reward functions. `fast_inference=True` in `from_pretrained` uses vLLM for generation; set `max_lora_rank` to at least your `r`. vLLM is not available on native Windows. The tutorial has a complete script:

https://unsloth.ai/docs/get-started/reinforcement-learning-rl-guide/tutorial-train-your-own-reasoning-model-with-grpo.md

## Safety

- `trust_remote_code=True` runs Python from the model repository. Leave it off unless you have read that code, and then pin `revision`.
- Do not copy `jupyter notebook --ip=0.0.0.0 --allow-root` from the older references on a shared network.

## Common Problems

| Symptom | Try |
|---------|-----|
| Out of memory | Lower `per_device_train_batch_size` and raise `gradient_accumulation_steps`; lower `max_seq_length`; keep `load_in_4bit=True` |
| GPU not found although `nvidia-smi` lists it | PyTorch is a CPU-only build: reinstall with `--torch-backend=auto` in a new environment |
| Dependency conflicts | Do not upgrade `transformers`, `trl` or `torch` separately; recreate the environment |
| Good in Python, poor in Ollama or llama.cpp | Check that the exported model uses the same chat template |

## References

Copied from the vendor docs around November 2025. Good for background, out of date for versions, install steps and model lists. The files are very large: search them instead of reading them whole.

- [llms.md](references/llms.md) - table of contents of the old docs
- [llms-txt.md](references/llms-txt.md) - main documentation text
- [llms-full.md](references/llms-full.md) - the same documentation in one export; overlaps with llms-txt.md
- [index.md](references/index.md) - file list
