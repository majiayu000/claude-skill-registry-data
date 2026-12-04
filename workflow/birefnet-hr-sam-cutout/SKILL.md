---
name: birefnet-hr-sam-cutout
description: 实验变体：BiRefNet-HR 抠图漏掉身体（浅色身体被当成背景）时，用 SAM 点／框提示找主体、用原片描边确定完整轮廓，再对补回区域做局部 Closed-Form 精修，其余流程沿用 BiRefNet-HR 的补漏、Alpha 稳定和去色溢。处理已有原片并另存对照；不替换默认抠图技能。SAM 阶段只在 Windows 上测试过。
---

# BiRefNet-HR + SAM 身体补全（实验）

默认 [birefnet-hr-cutout](../birefnet-hr-cutout/SKILL.md) 偶尔会把浅色身体误判成背景、抠出缺口。本变体在 HR 结果之后插入两步：**SAM 主体参考**和**原片描边补全**，只在检测到的身体缺块及其邻域提高 Alpha，远处正确的 HR 轮廓不动。普通抠图仍然用默认技能。

本变体带着自己冻结的一份 HR 实现（`scripts/hr_base.py` 等），改它不会影响默认技能。

## 环境

- 默认技能的全部准备（ComfyUI、ComfyUI-RMBG、BiRefNet-HR 权重、`COMFYUI_ROOT`）。
- 运行脚本的 Python 里还需要：[PyTorch](https://pytorch.org/)（GPU 版）、[segment-anything](https://github.com/facebookresearch/segment-anything)、[PyMatting](https://pymatting.github.io/)、psutil，以及 `requirements-cutout.txt` 的依赖。可以直接用 ComfyUI 自己的 Python 环境。
- SAM ViT-B 权重 `sam_vit_b_01ec64.pth`（来自 segment-anything 官方发布）：放在 `<ComfyUI>/models/sams/`，或用环境变量 `SAM_CHECKPOINT` 指向它。
- **SAM 阶段只在 Windows 上测试过**：它用 Windows 性能计数器记录显存，并用 GPU 锁保证同一时间只有一个 GPU 任务。脚本不会自动安装或下载任何东西。

## 阶段

清单格式与默认技能相同，另见 [references/sam_workflow.md](references/sam_workflow.md)。

```powershell
python skills/birefnet-hr-sam-cutout/scripts/pipeline.py prepare --manifest work/任务/manifest.json --work work/任务/processing_sam
python skills/birefnet-hr-sam-cutout/scripts/pipeline.py infer --work work/任务/processing_sam --check-only
python skills/birefnet-hr-sam-cutout/scripts/pipeline.py infer --work work/任务/processing_sam
python skills/birefnet-hr-sam-cutout/scripts/pipeline.py sam --work work/任务/processing_sam --check-only
python skills/birefnet-hr-sam-cutout/scripts/pipeline.py sam --work work/任务/processing_sam
python skills/birefnet-hr-sam-cutout/scripts/pipeline.py finish --work work/任务/processing_sam
```

- `prepare` 额外冻结 SAM 配置、原片描边配置、权重 SHA 和补全代码 SHA；改了后处理就用新目录重新 prepare。
- `sam` 会先检查依赖、权重、GPU 锁和 ComfyUI 队列；队列空闲时请 ComfyUI 释放驻留模型（`/free`），再加载 SAM。不会强制清锁或停止别人的任务。
- 同一原片、同一画布、同样 HR 节点设置的旧任务，可以在清单里写 `reuse_hr_work`，用 `reuse-hr` 代替 `infer`，逐帧核对后复用 HR 结果。
- 只改了局部后处理时，可以在新目录用 `reuse-sam --sam-cache <旧目录> --work <新目录>` 复用 SAM 候选，不重跑 SAM；回执会注明复用来源。
- `finish --save-flows` 保存光流诊断文件（默认不保存）。

## 规则与边界

- SAM 正点取自 HR 的可信内部；负点只取连通画布边缘、颜色确切等于背景的区域。HR 透明的地方不能一律当负点。
- 比较 3 个候选的 HR 覆盖率、背景误纳比例和 SAM 分数；没有合格候选就保留 HR 并记录原因。禁止取面积最大的或整帧简单并集。
- 原片描边确定完整轮廓，SAM 只用来核对主体一致性和面积；没有合格的源轮廓时记录理由，回退到 SAM 局部补全；SAM 也不合格就保留 HR，不能冒充“已恢复”。
- 近灰阴影不能只因为 RGB 接近背景就挖掉；真正的孔洞要同时满足：原片有独立闭合的强描边、内芯接近背景色、且不在可信 HR 主体内。
- 局部 trimap 分前景、背景、未知边缘，按原分辨率分块求解；恢复的可靠内部锁住，软边继续走原流程。不叠加全图收边、第二次 Alpha 稳定或整帧颜色平均。
- 实现里不允许出现角色编号、固定坐标或固定身体区域；诊断用的裁图不能当生产遮罩。

## 检查与交付

先看漏抠的帧和原本完整的帧，再处理整段。核对源帧数、画布、时长，无损 WebP 的可见 RGB 和 Alpha，原来可信的 HR 身体和真实空隙是否保留；在黑、白底和局部放大下看边缘，再整段播放。轮廓外压缩噪点形成的灰块不算身体，不要为了让诊断数字归零而膨胀遮罩。技术通过不等于视觉通过。

接入帧图工具时另存为单独的待确认版本（例如版本说明写“SAM身体补全试验”），由用户和默认结果对比后决定。说明具体补回了什么、还缺什么、资源代价，以及哪些需要用户验收。
