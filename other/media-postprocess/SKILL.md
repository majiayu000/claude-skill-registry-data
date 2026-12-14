---
name: media-postprocess
description: 用 ffmpeg 做素材后处理：转码、裁剪、拼接、抽帧、压体积、加字幕、导出平台规格。当用户要处理视频/音频/图片文件、格式不兼容、体积过大或需批量导出时使用。
description_i18n: {"en": "Post-process media with ffmpeg: transcode, trim, concat, extract frames, compress, burn subtitles, export platform specs."}
---

# 音视频后处理

一句话：**先探参数，再定命令，一改只碰一个变量**。

## 1. 先探

```bash
ffprobe -v error -show_format -show_streams input.mp4
```

记录：编码、分辨率、帧率、码率、时长、声道与采样率、旋转元数据。不清楚就动手等于盲改。

## 2. 常用任务

| 任务 | 命令要点 |
| --- | --- |
| 转码统一 | `-c:v libx264 -crf 20 -preset veryfast -c:a aac -b:a 128k` |
| 裁剪片段 | `-ss <起> -to <止> -c copy`（关键帧不齐时重编码） |
| 拼接 | 同参数片用 `concat` 分离器；否则先统一参数 |
| 抽帧 | `-vf fps=1` 或 `-ss` 定帧 |
| 压体积 | 降码率/CRF 24–28，或降分辨率，二选一 |
| 加字幕 | 硬字幕 `-vf subtitles=file.srt`；软字幕 `-c:s mov_text` |
| 抽音轨 | `-vn -c:a aac` |
| 动图/预览 | `-vf scale=640:-2` + 限时长 |

## 3. 纪律

- 输出文件名加后缀，从不覆盖原件。
- 一次只改一个参数，改完 `ffprobe` 复核。
- 批量处理前先用一个文件试跑，确认无误再循环。
- `-c copy` 只用于参数一致的容器转换；跨编码会失败或音画不同步。
- 长任务给进度输出去噪（`-loglevel error`），不要静默等。

## 4. 平台规格

导出前确认目标平台的：分辨率、长宽比、最大时长、帧率、码率、封面尺寸。不清楚就问，不按默认猜。

## 5. 自检

- [ ] `ffprobe` 复核输出参数符合目标
- [ ] 时长、音画同步正常
- [ ] 首尾无黑帧/截断音频
- [ ] 文件体积在接受范围
- [ ] 批量任务全部成功，失败项单独列出

## 边界

- 不做版权规避与去水印。
- 不修复严重损坏的源文件，说明无法处理。
- 内容创作与分镜走 `storyboard-video`。
