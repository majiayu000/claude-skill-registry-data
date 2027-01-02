---
name: avex
description: avex, Earth Species Project library for animal sound encoders (AVES2, BEATs, EfficientNet). Use when you need embeddings or species logits for animal sounds, or a probe trained on a frozen encoder.
license: CC0-1.0
metadata:
  package: pypi:avex
  version: "1.4.0"
  checked: "2026-12-23"
  example: ran
---

Load by name with `load_model()`; `list_models()` prints what exists. `esp_aves2_effnetb0_all` is small and quick on a CPU, and `esp_aves2_sl_beats_all` is the BEATs model from the README. The code is MIT, but the AVES2 weights are CC BY-NC-SA 4.0, so commercial use is out.

Audio must be mono at 16 kHz. Look labels up through `label_mapping["index_to_label"]`; the README's direct lookup returns nothing. Its example also imports librosa, which avex does not install.

```python
# pip install avex
import torch, torchaudio
from avex import load_model

wav = torch.randn(1, 48000 * 5)                          # your mono clip at 48 kHz
x = torchaudio.functional.resample(wav, 48000, 16000)
clf = load_model("esp_aves2_effnetb0_all", device="cpu")
enc = load_model("esp_aves2_effnetb0_all", return_features_only=True, device="cpu")
with torch.no_grad():
    top = int(clf(x).argmax(-1))
    feats = enc(x)                                       # (1, 1280, freq, time)
print(clf.label_mapping["index_to_label"][top])
emb = feats.mean(dim=(2, 3))                             # (1, 1280)
```

BEATs features have the shape (batch, time, 768), so average over `dim=1` there. For several layers call `register_hooks_for_layers([0, -1])`, then `extract_embeddings(x, aggregation="mean")`. Python 3.11 to 3.13.

Docs: https://github.com/earthspecies/avex/blob/main/docs/index.md
