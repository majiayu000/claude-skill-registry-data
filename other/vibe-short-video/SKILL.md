---
name: vibe-short-video
description: 将中文选题、旁白或分句录音做成带重音字幕与素材卡点的 9:16 知识短片。适合抖音 Vibe 知识大赏风格的有声改编、国风场景穿梭、科学原理演示与本地 B-roll 剪辑。用分镜、旁白和可复现的 Python 渲染交付 MP4、SRT 和封面。
---

# Vibe Short Video

把本文件所在目录记为 ROOT。用 ROOT 的 Python 环境运行工具，项目 JSON 和素材保存在用户项目内。命令示例假设工作目录为 ROOT，其他位置请给工具与项目传绝对路径。

## 从选题到画面

- 先找观众能亲眼看懂的反差。用一句话写开场、一个动作揭示原因、一个变化验证结论。文学改编分清原文、注解与新写的比喻。专业事实找一手出处，记录到项目旁的 sources.md。
- 根据素材选择 [分镜字段和镜头写法](docs/storyboard.md)。本地视频剪辑优先用 media。让 insert 在关键词响起时换入第二段画面。用一个新的主题时，同时换画面和案例数据。
- 做穿梭片时，为每一层指定远景、近处遮挡物与下一层入口。相邻几句话共用镜头路径，随旁白改变可见事实。大场景的制作入口在 examples/spring/film.json、engine/scroll.py 和 engine/lettering.py。旧片的地形、题字和数值与原题相关，换题时同步改写。车轮动画的计算与绘制在 examples/wheel/art.py。
- 写一行一口气能读完的字幕，最多 18 字。用 say 展开数字读法，text 保留易读写法，key 必须是 text 的原文片段。把关键字留给论点或动作。尽量用同一角色、物件或运动串起前后镜头。

## 制作与复核

1. 拿到分句录音后按顺序存入 voice/01.wav 等。需要本地合成或换声时，按 [配音说明](docs/voice.md) 使用 tools/speak.py。换音频要重做 key_at，时间从裁掉首尾静音后的句首算起。用 tools/align.py 查对重音并复核同音字。若采用估时，在交付时说明。
2. 运行 `python snapcut.py <film.json> --sheet --out <预览目录>` 核对画面与字幕。需要看节奏时加做 `python snapcut.py <film.json> --pilot 6 --out <试片目录>`，预览会延伸至完整分句。用户只要试片时就交付试片。要求完整成片时继续渲染。
3. 运行 `python snapcut.py <film.json> --kit --out <成片目录>` 和 `python tools/check.py <成片目录> --bpm <项目BPM>`。检查字幕是否压住动作，运动有没有跳变，人声是否被配乐淹没。切点误差针对分句计划，素材插入另看 cuts.json 中的 key_frame。
4. 交付成片与可修改的工程，标明合成音、插画来源及需复核的字音。涉及上传或公开发布时，以用户授权的账号、仓库和范围为准。
