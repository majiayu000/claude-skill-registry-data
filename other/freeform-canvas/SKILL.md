---
name: "freeform-canvas"
description: "用户指定「无边白板」或无限画布风格制作视频，比较方向，或用户没说要什么风格时加载。一块画布上，手一动，相关的东西当场跟着变，边讲边往上添。用户点了别的风格，或只要静态图时不用。"
license: MIT
metadata:
  version: "7.4.0"
  oil_video_extension: true
  style_id: "freeform-canvas"
  base_skill: oil-video-v2
  min_base_version: "9.19.0"
---

# 无边白板

先想第一眼观众会等哪件事发生，再凑近让他看见哪一下改变了局面，退远看见影响了多大一片。讲到什么再添什么，添上的留着。以平面为主，讲堆了多高、有多少时才斜一次镜头。

先读 [VIDEO_STYLE.md](VIDEO_STYLE.md)，再想画面。远近、留白、影子和手感都写在里面，参考数值在 [style.tokens.json](style.tokens.json)。真实产品保持原貌。

在 Oil Video 安装目录运行。STYLE 指向本包目录，PROJ 指向项目目录，RATIO 使用约定画幅。先套用风格，草图和动画都按说明做，什么时候给人看、什么时候出片，按 Oil Video 主流程。

```sh
node kit/oil.mjs style use "$PROJ" --style "$STYLE"
node kit/oil.mjs style cues "$PROJ"
node kit/oil.mjs deliver "$PROJ" --ratio "$RATIO" --style "$STYLE"
node kit/oil.mjs look "$PROJ/out/final.mp4"
```
