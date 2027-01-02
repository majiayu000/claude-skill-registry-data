---
name: birda
description: birda, a single-binary command line for bird sound detection with BirdNET 2.4 and Perch v2, written in Rust. Use when running detection without Python, on a server, or from another program through JSON.
license: CC0-1.0
metadata:
  package: github:tphakala/birda
  version: "1.8.1"
  checked: "2026-12-23"
  example: read
---

birda suits batch jobs and services where a Python environment is a burden. It reads files or whole folders, resamples for the model, and streams results as JSON lines for other programs.

The README on the main branch describes unreleased features. The registry in 1.8.1 offers `birdnet-v24`, `perch-v2` and `bsg-fi-v44` (Finland); the final BirdNET 3.0 models, regional models and bat classifiers come later, so read the docs at the v1.8.1 tag.

```bash
curl -L https://github.com/tphakala/birda/releases/download/v1.8.1/birda-linux-x64-v1.8.1.tar.gz | tar xz
./birda models list-available            # keep libonnxruntime.so next to the binary
./birda models install birdnet-v24 --default     # in a terminal, asks you to type accept
./birda recordings/ -o results/ -c 0.5 --lat 60.17 --lon 24.94 --week 24
./birda recording.wav --output-mode ndjson
./birda clip results/*.csv --base-dir recordings -c 0.7 -o clips --pre 3 --post 5
```

`clip` looks for the audio beside each results file, so give `--base-dir` when the results went to another folder.

There are Linux x86-64, Windows and Apple silicon builds, and CUDA bundles for the first two; for other machines build with `cargo build --release --no-default-features`. The BirdNET 2.4 weights are non-commercial. A file whose output exists is skipped unless you add `--force`.

Docs: https://github.com/tphakala/birda/tree/v1.8.1
