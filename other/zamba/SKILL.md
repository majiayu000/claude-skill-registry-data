---
name: zamba
description: Zamba, command line tool that names species in camera-trap images and videos. Use when classifying African, European or worldwide camera-trap footage, running SpeciesNet, or fine-tuning on your own labels.
license: CC0-1.0
metadata:
  package: pypi:zamba
  version: "2.7.2"
  checked: "2026-12-23"
  example: ran
---

Since 2.7.0 the base install has no image or video support. Install one extra per environment: `pip install "zamba[image]"` or `pip install "zamba[video]"`. The two extras need conflicting `protobuf` versions, so asking `uv` for both fails unless you add the overrides file from the install page. Python 3.11 to 3.13 is required.

```bash
pip install "zamba[image]"
zamba image predict --data-dir photos --save-dir out --model lila.science -y

# in a second environment
pip install "zamba[video]"
zamba predict --data-dir videos --model time_distributed --save-dir out -y
```

`zamba image` exists only when the image extra is installed; `zamba predict` alone means video. Weights download on first use.

Image models are `lila.science` and `speciesnet`, a conversion of Google's SpeciesNet added in 2.7.0. Video models are `time_distributed`, `slowfast`, `european` and `blank_nonblank`. Image prediction runs MegaDetector first, then writes `out/zamba_predictions.csv` with one row per box and one score column per species. Boxes around people and vehicles get species scores too, so keep only rows where `detection_category` is 1 (animal). An image with no box above 0.2 confidence has no row at all; compare the CSV with your file list to count blanks. `--results-file-format megadetector` writes JSON instead. Video work also needs FFmpeg above 4.3 and below 5.

Two bugs in 2.7.2 are fixed on the main branch only. `zamba image train` ignores `--batch-size`, and the JSON output writes class IDs as numbers while the keys of `classification_categories` are text, so convert them before a lookup.

Docs: https://zamba.drivendata.org/docs/stable/
