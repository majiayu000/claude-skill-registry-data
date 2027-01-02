---
name: colab-operator
description: >-
  Proactively offload compute-heavy or GPU-acceleratable tasks to Google Colab cloud GPUs (Tesla T4, 16GB VRAM) or TPUs via the `colab` CLI instead of brute-forcing on a local CPU. Activate automatically whenever a task involves ML/DL model training or inference, audio/video transcription (e.g., Whisper), image/video processing, embeddings, or scientific compute — or when running a higher-quality model on a cloud GPU beats running a degraded model locally.
---

# Skill: Colab Cloud GPU/TPU Session Operator

Operate Google Colab environments from the command line via the `colab` CLI (`google-colab-cli`): proactively provision cloud GPU/TPU sessions (`--gpu T4`), run heavy Python/AI workloads on a remote VM, pull back compact outputs, and tear down the VM immediately when finished.

## Core Proactive Policy

When working on a lightweight laptop or CPU-only machine, **do not brute-force heavy ML/AI workloads on the local CPU**. Whenever a task can be accelerated OR achieve significantly higher quality on a 16GB Tesla T4 cloud GPU:

1. **Automatically offload to `colab --auth=oauth2 ... --gpu T4`** instead of falling back to tiny/degraded CPU models (for example, run `faster-whisper large-v3` on Colab T4 instead of `tiny` on local CPU).
2. **Prefer ephemeral one-shot execution (`colab --auth=oauth2 run --gpu T4 <script.py>`)** for standalone jobs so the VM is automatically torn down on exit (even if the script fails).
3. **Always clean up persistent sessions**: when using `colab --auth=oauth2 new -s <name> --gpu T4` for multi-step work, run `colab --auth=oauth2 stop -s <name>` immediately after downloading output artifacts so free compute quota is never wasted.
4. **Route heavy/overnight workloads to Kaggle**: if a task requires `>16GB` total VRAM (multi-GPU DataParallel), unattended overnight execution (`1–12h`), or if Colab GPU quota is temporarily exhausted, switch to the companion `kaggle-gpu-operator` skill (Tesla T4 × 2 = 32GB VRAM, or TPU v5e-8).

## Cross-Platform Installation

Install `google-colab-cli` using `uv` or `pip` (works on macOS, Linux, and Windows):

```bash
uv tool install google-colab-cli
# or
pip install -U google-colab-cli
```

Ensure the installed `colab` binary is on your `PATH`, then verify with `colab --help`.

## When to Activate

- **Auto-trigger (high value on GPU)**: audio/speech-to-text (Whisper, FunASR), LLM/VLM inference or LoRA fine-tuning, batch embeddings/RAG indexing, computer vision/OCR/segmentation, image/video processing, or large-scale PyTorch/JAX/scientific workloads.
- **High-bandwidth downloads**: downloading multi-GB model weights or datasets inside Colab's cloud network and pulling only compact results back to the local machine.
- **Explicit requests**: provisioning or inspecting Colab GPU/TPU sessions, executing local scripts/notebooks remotely, or exporting session logs as `.ipynb`.

## Mental Model

- **A session equals a live Jupyter kernel on a remote VM.** `colab new` allocates a VM; `colab stop` releases it. Sessions remain alive while the kernel is active.
- **Kernel state persists across `colab exec` calls in the same session.** Each `exec` reattaches to the same kernel (cached locally) and closes only the websocket on exit. Imports, variables, and loaded models survive across calls until `colab restart-kernel` or `colab stop`.
- **Default working directory is `/content`.** Every `exec`/`run` starts in `/content`; prefer explicit `/content/...` paths for remote file operations (`upload`, `download`, `ls`, `rm`).
- **Commands are fire-and-forget.** Each CLI invocation authenticates, performs one action, and exits.

## Authentication

The global flag is `--auth={oauth2,adc}` and **must appear before the subcommand** (e.g., `colab --auth=oauth2 sessions`).

- **OAuth2 (Recommended — no `gcloud` required)**:
  - Token is cached at `~/.config/colab-cli/token.json` (with PKCE verifier at `~/.config/colab-cli/pkce_verifier.txt`) and refreshes automatically once authorized.
  - On first run, execute `colab --auth=oauth2 sessions` once interactively to open the Google OAuth consent flow and paste the authorization code.
- **ADC Alternative (if `gcloud` is installed)**:
  ```bash
  gcloud auth application-default login \
    --scopes=openid,\
  https://www.googleapis.com/auth/cloud-platform,\
  https://www.googleapis.com/auth/userinfo.email,\
  https://www.googleapis.com/auth/colaboratory
  ```
  All four scopes are required (`userinfo.email` for Colab session backend, `colaboratory` for Colab APIs, plus `openid` and `cloud-platform` mandated by `gcloud`).
- **Verify auth in one shot**:
  ```bash
  colab --auth=oauth2 sessions
  colab --auth=oauth2 whoami
  ```
  If any call returns `401`/`403`, run `whoami` first to inspect active scopes and expiry.
- **Important distinction**: `colab auth` injects *VM-side* GCP credentials into the remote kernel (for BigQuery/GCS inside Python code); it does **not** authenticate the `colab` CLI itself.

## Standard Workflow

### 1. Ephemeral One-Shot Jobs (Preferred)

`colab run` combines `new` + `exec` + `stop` in a single command:

```bash
colab --auth=oauth2 run --gpu T4 train_or_infer.py --input data.json
```

- **Exit codes propagate**: uncaught exceptions or `sys.exit(N)` return non-zero exit codes cleanly.
- **Clean stream separation**: `[colab]` status chatter goes to `stderr`; script output goes to `stdout` (`colab --auth=oauth2 run --gpu T4 job.py > out.txt`).
- **Fast validation**: a missing local script path exits non-zero *before* allocating a VM.
- **Keep VM on demand**: append `--keep -s <name>` only when you need to inspect or download additional files afterward (remember to run `colab stop -s <name>` when done).

### 2. Multi-Step Persistent Sessions

```bash
# Always pass -s <name> so session names stay deterministic
colab --auth=oauth2 new -s work-gpu --gpu T4

# Install Python packages into the remote VM
colab --auth=oauth2 install -s work-gpu faster-whisper torch

# Upload task-essential input files
colab --auth=oauth2 upload -s work-gpu ./input_bundle.zip /content/input_bundle.zip

# Execute a local Python script on the remote kernel (no manual upload of script needed)
colab --auth=oauth2 exec -s work-gpu -f ./process.py

# Or run a Jupyter notebook cell-by-cell (writes <name>_output.ipynb locally)
colab --auth=oauth2 exec -s work-gpu -f ./experiment.ipynb

# Download compact output artifacts
colab --auth=oauth2 download -s work-gpu /content/results.json ./results.json

# Tear down immediately after retrieving outputs
colab --auth=oauth2 stop -s work-gpu
```

- **Supported accelerators**: `--gpu`: `T4`, `L4`, `G4`, `H100`, `A100`; `--tpu`: `v5e1`, `v6e1`. Availability is tier-gated; free accounts typically have CPU and `T4`.
- **Gotcha**: an unrecognized `--gpu` string can fall back to `A100` and fail on free accounts. On HTTP `400`, fall back to `--gpu T4` or CPU.
- **Piped snippets & images**: `echo "import torch; print(torch.cuda.get_device_name(0))" | colab --auth=oauth2 exec -s work-gpu`; capture matplotlib/PIL plots via `--output-image <path>`.
- **Batch shell**: `echo "nvidia-smi" | colab --auth=oauth2 console -s work-gpu` (pipe stdin only; never launch `repl`, `console`, `auth`, or `drivemount` interactively from an automated agent because they block waiting for a TTY).

### 3. Inspect, Export & Isolate

- `colab --auth=oauth2 sessions` — list active server assignments and auto-prune stale local entries.
- `colab --auth=oauth2 status -s <name>` — inspect hardware, IDLE/BUSY state, and last execution.
- `colab --auth=oauth2 log -s <name> -n 20` — view recent structured execution events for debugging.
- `colab --auth=oauth2 log -s <name> -o summary.ipynb` — export full session history to `.ipynb`, `.md`, `.txt`, or `.jsonl`.
- `colab --auth=oauth2 url -s <name>` — print a browser URL attached to the live CLI session.
- **Parallel isolation**: pass `--config /tmp/agent-colab.json` to keep concurrent agent runs from colliding on `~/.config/colab-cli/sessions.json`.

## Privacy, Safety & Recovery Guardrails

- **Never upload secrets**: never upload API keys, OAuth tokens, `.env` files, SSH keys, or passwords to a cloud VM.
- **Upload task-essential data only**: confirm with the user before uploading personal photos, voice recordings, or private documents.
- **Always release idle VMs**: call `colab --auth=oauth2 stop -s <name>` as soon as results are downloaded.
- **Pruned VM (`404`/`401` on `exec`)**: run `colab --auth=oauth2 sessions` to prune stale state, then re-create with `colab --auth=oauth2 new -s <name> --gpu T4`.
- **Wedged kernel / OOM**: run `colab --auth=oauth2 restart-kernel -s <name>` (keeps the VM) or `stop` + `new`.
