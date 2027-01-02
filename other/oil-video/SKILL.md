---
name: oil-video
description: 做视频时使用，画面和做法由你自己定，做完用它看片、听声音、查错，改好再交付。也可以只检查一条现成的视频。不用于静态图文或普通网页开发。
license: MIT
compatibility: 需 Node.js 22+、ffmpeg、ffprobe 与 Chrome。认屏上的字和给视频抠图另需 macOS 14 与 swiftc，没有时前者跳过。照片三个系统都能自动抠，精细抠图第一次要联网下载约 250 MB 的模型。
metadata:
  version: "9.19.0"
---

# Oil Video

**画面由你定，这里给你自己做不到的：算准的镜头和动作、真声音、看片点名、稳定出片，用户点名要 3D 时还有真立体的光影。** 你凭第一反应做的，别的 AI 也会做成一样。

1. **先写半页 `导演.md`，照[这一页](references/direct.md)。** 写清大多数人会怎么拍，再想三个故事不一样的方向，选一个，写节奏表。
2. **分镜和草图。** 写进工程里的 `board.json` 或 `分镜.md`，每幕一张接近成片的草图，运行 `node kit/oil.mjs board 工程目录`，见[脚本画布](references/board.md)。长片先画连续三五幕。连起来看，每次回到同一个例子，观众能多看出什么？
3. **搭起来。** 运行 `node kit/oil.mjs new 工程目录`，默认是平面的无边画布，[镜头和动作](references/shots.md)、声音都接好，画面放手自己做。用户点名要 3D，才整条做成[立体实景](references/solid.md)。口播讲解默认用平面。用户的素材、真实界面和 logo 先找原件，见[素材](references/media-sourcing.md)。画面默认隐去域名，列工具时配各自的图标。无边画布上换到邻近分镜，让观众看见[鼠标怎么把画布拖过去](references/interaction.md#指针抓取与无限画布)。
4. **看带声粗片**，改好再出成片。

新片先让用户挑方向，他没说过要什么风格，就[在同一次里一起问](references/direct.md#和方向一起问风格)。再给他看分镜和粗片，每次给链接，问“照这个继续，还是哪里要改？”，没回话不算同意。只改现成片子的一小处不用。用户要求才配音。

**用户说全自动、不用问我、直接做完**，都不等他，风格也不问，没说过就用默认的。分镜和粗片各新开一个不知道前文的子 Agent [看一遍](references/review-and-collab.md)，交片时简述反馈、改动和哪次没请到人。别的 Agent 派你来做，照它说的模式；没说就做到该看的那一步，交回链接和下一步。

在本 Skill 目录运行，工程和成片写完整路径。出成片后带声再查一次，mp4 都行。

```bash
node kit/oil.mjs look 工程目录              # 先看粗片，改完再跑同一句
node kit/oil.mjs look 成片.mp4              # 找可疑的地方，结果在成片旁的 look-片名/
node kit/oil.mjs look 改前.mp4 改后.mp4      # 改完对比，看毛病还在不在
```

先看 `00-overview.jpg`，再看点名的图。

- **屏上的字** `00-text.jpg`：下半张是手机上的大小，读不清就放大或删掉。
- **声音图** `00-sound.png`：柱子越高声音越重，红条是画面大变却没声音。
- **可疑时刻**：黄色时间码是出问题那一帧。写“像是”的多半是真的，写“请看”的看图再定，附的代码照抄就行。

它量不出好不好看、事实对不对，你自己看图。编出来的数字、界面、前后对比会让人当真，在旁边标“示意”。做前后对比时，原样保留改前已经做得好的地方。报“太平了”“像幻灯片”，改的是怎么演。报别的只修那几帧，别把动作改小、改慢，有意的就留着。改一到两轮就停，交付前从头看一遍。

**用户点了某种风格，或想挑一种**：用 `node kit/oil.mjs style list` 查看，再读那一套的 `SKILL.md`。用户没说风格，挑方向时一起问，只列这条命令里有的，他没挑就用默认的。

想要时再看：[修动效](references/debugging.md)、[声音节奏谱](references/craft-and-flow.md)、[网页动画引擎](references/api-cheatsheet.md)、[查网页出片慢在哪](references/render-performance.md)、[内置配乐与音效](references/troubleshooting.md)。
