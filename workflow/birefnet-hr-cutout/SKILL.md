---
name: birefnet-hr-cutout
description: BiRefNet-HR 抠图：用本机 ComfyUI 的 BiRefNet-HR 模型把带纯色背景的帧动画原片抠成透明动画，2048 输入推理，再做背景补漏、Alpha 稳定和去色溢，输出逐帧时长不变的无损 WebP。用于 Meowa 等平台生成的带背景原片、边缘闪烁排查和同源对照；不生成原片，也不替用户判断美术是否合格。
---

# BiRefNet-HR 抠图

把带纯色背景的动画原片抠成透明动画。处理顺序固定为：**模型结果 → 背景补漏 → Alpha 稳定 → 去色溢**，最后输出无损 WebP，帧序和逐帧时长不变。

## 环境准备（一次性）

1. 安装 [ComfyUI](https://github.com/comfyanonymous/ComfyUI) 并能正常启动（默认 `http://127.0.0.1:8188`）。
2. 在 ComfyUI 里安装 [ComfyUI-RMBG](https://github.com/1038lab/ComfyUI-RMBG) 节点包，它提供 `BiRefNetRMBG` 节点。
3. 准备 [BiRefNet-HR](https://huggingface.co/ZhengPeng7/BiRefNet_HR) 权重，放在 `<ComfyUI>/models/RMBG/BiRefNet/BiRefNet-HR.safetensors`（ComfyUI-RMBG 首次使用时也可能自动下载到这里）。
4. 安装本技能脚本的依赖：`pip install -r requirements-cutout.txt`（仓库根目录）。
5. 设置环境变量 `COMFYUI_ROOT` 指向 ComfyUI 安装目录（或每次传 `--comfy-root`）；服务地址不是默认值时设置 `COMFYUI_URL` 或传 `--base`。

脚本不会自动安装、下载、升级或重启任何东西；缺什么会直接报错。

## 执行

先读 [references/workflow.md](references/workflow.md)（清单格式、背景算法、标注），模型和参数依据见 [references/birefnet_hr.md](references/birefnet_hr.md)。

```powershell
python skills/birefnet-hr-cutout/scripts/pipeline.py prepare --manifest work/任务/source_manifest.json --work work/任务/processing
python skills/birefnet-hr-cutout/scripts/pipeline.py infer --work work/任务/processing --check-only
python skills/birefnet-hr-cutout/scripts/pipeline.py infer --work work/任务/processing
python skills/birefnet-hr-cutout/scripts/pipeline.py finish --work work/任务/processing
```

1. **prepare**：核对原片、记录 SHA，冻结统一裁剪框、补成方形的输入、逐帧时长、实际背景色估计、后处理参数和 ComfyUI 工作流。工作目录必须是新的或空的，不覆盖旧任务。
2. **infer --check-only**：只确认服务、节点和权重文件都在，不提交图片。
3. **infer**：一帧一帧提交给 ComfyUI（2048 输入、FP16）。每帧的 `prompt_id` 都会记下来；中断后重跑同一条命令会接着处理，已成功的帧不重复提交。ComfyUI 队列里有别的任务时会拒绝开始，不和别人抢 GPU。
4. **finish**：恢复原画布，执行补漏、Alpha 稳定、去色溢，编码无损 WebP 并逐帧核对 Alpha、可见 RGB 和时长，结果和回执写在 `<work>/<动作>/final/` 与 `processing.json`。

想把成品登记到帧图工具：

```powershell
python frame_tool/library.py --creature <编号> --action <动作> --version <版本说明> --webp <final 里的 WebP> --background <原片>
```

登记只生成待确认版本。技术检查通过不等于抠图视觉通过，要在帧图工具里用黑、白、棋盘格背景播放检查。

## 注意

- **背景色**：新生成的原片请用灰、灰蓝、灰紫、灰青、白、黑这些低饱和底色（见[生成规范](../../docs/meowa_generation_guide.md#3-背景色禁用绿红按固定顺序挑)）。已有的绿、红、品红底原片也能处理，但溢色更难去干净。
- **和背景同色的身体**：模型判为不透明的同色区域不会被颜色规则删掉，会保留并在回执里计数；真要挖洞或保护某处，用逐帧标注（trimap），见 workflow.md。
- **不要用全局模糊或全帧 RGB 平均掩盖闪烁**。排查边缘闪烁先读 [references/edge_stability.md](references/edge_stability.md)。
- 默认不保存大体积的光流文件；诊断时给 finish 加 `--save-flows`。
- 默认会在模型 PNG 下载并校验后，删除 ComfyUI `output/cutout_tool/` 里字节一致的那份重复中间图（需要知道 ComfyUI 目录）；不想删就别设 `COMFYUI_ROOT`，改用 `--model-file` 指定权重。
- 可选的显存记录（仅 Windows，需要 `psutil`）：给 infer／finish 加 `--monitor-gpu`，按 `profile.json` 的 `resources` 每 0.2 秒采样 ComfyUI 进程显存，只记录、不限制。2048 推理可能用到共享显存，如实报告，不要为此自动降分辨率或精度。
- 处理中的阶段图（原片帧、模型输出、补漏、稳定 Alpha、去色溢）只在核对期间有用；成品登记、确认后可以删掉整个工作目录，保留 `processing.json` 等轻量回执即可。
