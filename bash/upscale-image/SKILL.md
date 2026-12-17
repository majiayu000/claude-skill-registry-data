---
name: upscale-image
description: "The studio's upscaler, owned by the kernel. Vendored network architectures \u2014."
license: MIT
---

# Upscale Image — Real-ESRGAN image upscaling

The studio's upscaler, owned by the kernel. Vendored network architectures —
**no basicsr dependency** — tiled CPU inference. This is the single home for
upscaling: projects call this script with this environment; no project grows
its own upscale venv.

## Commands

Runs through the `studio` CLI, which shells to `python3` on PATH — put the
tool venv's `bin/` first on PATH (below). The Python environment lives
OUTSIDE the package (the validator rejects env symlinks inside a package).

```bash
studio upscale IN.jpg OUT.png \
  --outscale 2 --arch srvgg --weights <path-to>/realesr-general-x4v3.pth
```

- `--outscale` — the net is 4×; the output is resized to the requested scale
  (2 is the production setting).
- `--arch srvgg` + `realesr-general-x4v3.pth` — the production path: SRVGG
  compact net.
- `--arch rrdb` + `RealESRGAN_x4plus.pth` — the reference arch (official
  xinntao v0.1.0 weights). Correct but far slower than srvgg on CPU; kept for
  parity checks.

## Bootstrap (once per machine)

```bash
python3 -m venv "$VENV_DIR"          # any directory outside this package
"$VENV_DIR/bin/pip" install -r runtime/scripts/tools/requirements-upscale.txt
export PATH="$VENV_DIR/bin:$PATH"    # studio upscale now uses the venv python3
```

Versions are pinned in `runtime/scripts/tools/requirements-upscale.txt` to
the set the finishing pipeline was validated against
(torch 2.15.0+cpu, numpy 2.5.4, pillow 13.0.0; torch from the PyTorch CPU
wheel index). The weights are machine-local resources (gitignored beside the
script in `runtime/scripts/tools/`): `RealESRGAN_x4plus.pth` is the official xinntao release v0.1.0
and `realesr-general-x4v3.pth` the official Real-ESRGAN general-x4v3 release;
re-download from the Real-ESRGAN project releases on a new machine.

## GOTCHA — the srvgg weights are a residual model

The `realesr-general-x4v3` export is a RESIDUAL model: its raw output is
zero-mean (white in → ~0.009 out). The deployed graph is
`PixelShuffle(body(x)) + bilinear 4×(x)`. `upscale.py` adds the base itself
for `--arch srvgg`. Validated: DC gain ~1.009; bright-area fraction matches
source. Do not "fix" washed-out output downstream — if srvgg output looks
zero-mean, the base add is missing, and the bug is in the script call, not
the image.
