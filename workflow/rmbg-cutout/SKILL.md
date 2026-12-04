---
name: rmbg-cutout
description: RMBG-2.0 抠图变体：用本机 ComfyUI 的 RMBG-2.0 模型（或在清单里指定 BiRefNet 的 ToonOut、Dynamic、General 对照模型）处理带背景的帧动画，后处理与 birefnet-hr-cutout 共用。用于明确指定 RMBG 或做模型对照；默认抠图请用 birefnet-hr-cutout。注意 RMBG-2.0 权重为非商用许可。
---

# RMBG 抠图（对照变体）

和 [birefnet-hr-cutout](../birefnet-hr-cutout/SKILL.md) 共用 `scripts/` 里的实现和 `profile.json` 后处理参数（模型结果 → 背景补漏 → Alpha 稳定 → 去色溢），区别只在模型：

| 清单里的 `model_preset` | 模型 | 推理尺寸 | 说明 |
|---|---|---|---|
| 不写或 `rmbg` | RMBG-2.0 | 1024 | ComfyUI-RMBG 的 `RMBG` 节点；收边 `mask_offset=-1` |
| `birefnet_toonout` | BiRefNet_toonout | 1024 | 偏卡通的 BiRefNet 权重，`mask_offset=0` |
| `birefnet_dynamic` | BiRefNet_dynamic | 1024 | 同上 |
| `birefnet_general` | BiRefNet-general | 1024 | 同上 |
| `birefnet_hr` | BiRefNet-HR | 2048 | 和默认技能相同，一般直接用默认技能 |

BiRefNet-HR 专用的细节保护引导精修只对 HR 启用，不会改变其他模型的像素行为。

**许可提醒**：[RMBG-2.0](https://huggingface.co/briaai/RMBG-2.0) 权重是 BRIA 的 CC BY-NC 4.0 **非商用**许可，用在商业游戏里需要另购授权；BiRefNet 系列权重是 MIT。

环境准备与默认技能相同；RMBG-2.0 权重默认找 `<ComfyUI>/models/RMBG/RMBG-2.0/model.safetensors`，BiRefNet 对照权重找 `<ComfyUI>/models/RMBG/BiRefNet/<模型名>.safetensors`，也可以用 `--model-file` 指定。

```powershell
python skills/rmbg-cutout/scripts/pipeline.py prepare --manifest work/任务/source_manifest.json --work work/任务/processing_rmbg
python skills/rmbg-cutout/scripts/pipeline.py infer --work work/任务/processing_rmbg --check-only
python skills/rmbg-cutout/scripts/pipeline.py infer --work work/任务/processing_rmbg
python skills/rmbg-cutout/scripts/pipeline.py finish --work work/任务/processing_rmbg
```

`prepare` 冻结所选模型和工作流；之后不会静默换模型。清单格式、背景算法和检查方法见默认技能的 [references/workflow.md](../birefnet-hr-cutout/references/workflow.md)。做对照时用同一份原片，结果另存为不同版本，由用户在帧图工具里比较。
