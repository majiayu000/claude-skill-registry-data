---
name: kaggle-gpu-operator
description: >-
  Offload long-running, overnight, multi-GPU (32GB total VRAM via Tesla T4 x2), or TPU v5e-8 ML/CV/DL batch jobs to Kaggle's free weekly cloud compute (up to ~30h/week GPU, up to 12h/run) via the official `kaggle` CLI. Activate automatically whenever a workload exceeds single-T4 16GB VRAM, requires unattended offline execution (1-12h), or when Google Colab T4 quota is exhausted.
---

# Skill: Kaggle Cloud GPU/TPU Batch Operator (Official CLI)

Use Kaggle's official CLI (`kaggle >= 2.2`) to push, monitor, and pull outputs from private cloud GPU/TPU batch jobs — **100% official API, zero browser scraping, zero ToS violation risk**.

## Colab vs. Kaggle Routing Matrix

- **Use `colab-operator` (Single Tesla T4, 16GB VRAM)** for: interactive debugging, quick 1–20 minute inference/transcription jobs, and low-latency one-shot scripts.
- **Use `kaggle-gpu-operator` (Dual Tesla T4 × 2 = 32GB VRAM, or TPU v5e-8)** for:
  1. Workloads needing **>16GB total VRAM or 2-GPU DataParallel/DDP** (e.g., dual-backbone vision pipelines, large VLM inference, LoRA fine-tuning);
  2. **Long or overnight unattended runs** (up to **12 hours per run**; execution continues on Kaggle servers even if the local laptop sleeps or shuts down);
  3. **Seamless fallback** when Google Colab free GPU quota is temporarily exhausted.
- **Queue expectation**: Kaggle free GPU batch jobs can wait in `QUEUED` for a few minutes during peak hours. Treat Kaggle as an **asynchronous batch compute queue**, not an instant interactive REPL.

## Cross-Platform Prerequisites & Auth (Never Hardcode Secrets)

- Install or upgrade the official CLI:
  ```bash
  python -m pip install -U kaggle
  ```
- Configure authentication locally (never commit or sync credentials):
  - Place your API token in `~/.kaggle/access_token` (or legacy `~/.kaggle/kaggle.json` with `0600` permissions), or run `kaggle auth login` via OAuth.
  - Ensure your Kaggle account has **phone verification enabled** in account settings (required by Kaggle to unlock GPU/TPU accelerators).
- Verify your active username dynamically:
  ```bash
  python -c "from kaggle.api.kaggle_api_extended import KaggleApi; api=KaggleApi(); api.authenticate(); print(api.config_values.get('username'))"
  ```

## Standard Push → Monitor → Pull Workflow

### 1. Prepare a Clean Job Directory with `kernel-metadata.json`

Always set `"is_private": true`. Use `"machine_shape": "NvidiaTeslaT4"` for **Dual Tesla T4 × 2 (32GB total VRAM)**, or `"TpuV5E8"` for **TPU v5e-8** (note: `NvidiaTeslaP100` is retired).

```json
{
  "id": "<your-kaggle-username>/<job-slug>",
  "title": "<Readable Job Title>",
  "code_file": "run.py",
  "language": "python",
  "kernel_type": "script",
  "is_private": true,
  "enable_gpu": true,
  "enable_tpu": false,
  "enable_internet": true,
  "machine_shape": "NvidiaTeslaT4",
  "dataset_sources": [],
  "competition_sources": [],
  "kernel_sources": [],
  "model_sources": []
}
```

### 2. Write Output Artifacts to `/kaggle/working/`

Any files written to the working directory (`/kaggle/working/` — model checkpoints, `.json` metrics, `.csv` tables, `.png` plots) are automatically persisted upon job completion (up to 20GB per run).

### 3. Push, Monitor & Download Results

```bash
# Push and launch unattended cloud execution
kaggle kernels push -p ./job_dir

# Optional explicit accelerator flag
kaggle kernels push -p ./job_dir --accelerator NvidiaTeslaT4

# Check execution status (QUEUED -> RUNNING -> COMPLETE / ERROR)
kaggle kernels status <your-kaggle-username>/<job-slug>

# Download persisted outputs + execution logs once COMPLETE
kaggle kernels output <your-kaggle-username>/<job-slug> -p ./outputs
```

### 4. Reusable Private Datasets for Large Inputs (>50MB)

When multiple experiments share the same dataset or weights (>50MB), upload them once as a private Kaggle Dataset so they mount read-only at `/kaggle/input/<dataset-slug>/` with zero repeated upload overhead:

```bash
kaggle datasets init -p ./data_dir
# Edit dataset-metadata.json -> set "id": "<your-kaggle-username>/<dataset-slug>"
kaggle datasets create -p ./data_dir
```

Then add `"<your-kaggle-username>/<dataset-slug>"` to `"dataset_sources"` in `kernel-metadata.json`.

## Quota, Privacy & Troubleshooting Guardrails

- **Weekly free quota**: ~30 GPU hours/week (resets weekly; check Kaggle Settings for current accelerator accounting rules).
- **First-run `QUEUED` hang fix**: brand-new Kaggle accounts may remain stuck in `QUEUED` on their very first headless CLI GPU push until one interactive web **Draft Session** with GPU has been started once in the browser (to initialize GPU quota) and any stale queued events are cancelled in *Active Events*. After that one-time activation, `kaggle kernels push` transitions to `RUNNING` normally.
- **No aggressive polling**: do not hammer `kaggle kernels status` in tight shell `sleep` loops; check periodically or let multi-hour overnight runs complete cleanly before pulling outputs.
- **Strict privacy**: always keep `"is_private": true` on both kernels and datasets, and never bundle API keys, tokens, passwords, or unredacted personal data into job folders.
