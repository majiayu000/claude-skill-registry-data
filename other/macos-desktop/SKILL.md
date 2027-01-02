---
name: "macos-desktop"
description: "用户指定「macOS 风格」（原名玻璃桌面）或 macOS 桌面风格制作视频或比较方向时加载。"
license: MIT
metadata:
  version: "1.6.0"
  oil_video_extension: true
  style_id: "macos-desktop"
  base_skill: oil-video-v2
  min_base_version: "9.19.0"
---

# macOS 风格

名字只说明画面像哪一类界面，与 Apple 公司无关。

坐在自己电脑前，看一件事被办成。窗里是正在用的真东西，动一处，别处跟着变。每件事的画面现想现写，这里只带桌面、窗口焦点、指针和拖把手这几样难写对的。

先读 [VIDEO_STYLE.md](VIDEO_STYLE.md)，再想画面。镜头、留白、质感和手感都写在里面，颜色与尺寸的确切数值在 [style.tokens.json](style.tokens.json)。真实产品保持原貌。六种摆法也有文字版，还拿不准才翻 [scenes.jpg](scenes.jpg)。

在 Oil Video 安装目录运行。STYLE 指向本包目录，PROJ 指向项目目录，RATIO 使用约定画幅。先套用风格，草图和动画都按说明做，什么时候给人看、什么时候出片，按 Oil Video 主流程。

```sh
node kit/oil.mjs style use "$PROJ" --style "$STYLE"
node kit/oil.mjs style cues "$PROJ"
node kit/oil.mjs deliver "$PROJ" --ratio "$RATIO" --style "$STYLE"
node kit/oil.mjs look "$PROJ/out/final.mp4"
```
