---
name: birefnet-hr-cutout-no-holes
description: BiRefNet-HR 抠图的对照变体：外侧背景照常清理，但不自动补扣身体内部的封闭区域（例如腿和身体之间的缝）。用于默认抠图把身体内部的浅色部分误当成背景挖掉时做对照；其余参数和流程与 birefnet-hr-cutout 完全相同。
---

# BiRefNet-HR 抠图（内部不补扣）

和 [birefnet-hr-cutout](../birefnet-hr-cutout/SKILL.md) 用同一份实现和参数，只有一处不同：背景补漏只处理**接触原画布边缘**的连通区域，身体内部封闭区域的 Alpha 保持模型结果。

什么时候用：默认抠图把身体里和背景颜色接近的部分（浅色腹部、眼白、高光）当成“封闭的背景洞”挖掉了，想看看不补扣会不会更好。它是可选对照，不是默认流程。

- 模型本身认定的透明洞不会被填回来。
- 显式的逐帧标注（trimap）仍按标注执行：真要挖的洞可以用标注指定。
- 实际背景模式、外侧清理和去色溢参数不变；后面的引导精修、Alpha 稳定和去色溢会随输入 Alpha 变化，参数本身不变。
- 这个设置在 prepare 时冻结进任务目录（`closed_region_repair=false`）。之后的 infer／finish 请继续用本入口；用默认入口准备的任务交给本入口执行会被拒绝。

环境准备、清单格式和检查方法都和默认技能一样，命令只换入口：

```powershell
python skills/birefnet-hr-cutout-no-holes/scripts/pipeline.py prepare --manifest work/任务/source_manifest.json --work work/任务/processing_noholes
python skills/birefnet-hr-cutout-no-holes/scripts/pipeline.py infer --work work/任务/processing_noholes --check-only
python skills/birefnet-hr-cutout-no-holes/scripts/pipeline.py infer --work work/任务/processing_noholes
python skills/birefnet-hr-cutout-no-holes/scripts/pipeline.py finish --work work/任务/processing_noholes
```

对照时用同一份原片，分别跑默认技能和本变体，在帧图工具里用黑、白、棋盘格背景对比；结果另存为不同的待确认版本，由用户决定用哪个。
