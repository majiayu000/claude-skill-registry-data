---
name: gtrk-ai-short
description: AI 短片——手上没有口播工程时，把一句话想法做成一条 AI 短片：开工问一次时长、画幅、画风、声音，写故事梗概与镜头表，人设与分镜稿按 /gtrk-ai-drama 的工艺写，制片逻辑固定为人设 → 分镜稿 → 分镜图 → 图生视频（整套内置 AI 视频流程由同合云出，人设图、分镜图按张、视频按秒计费，每段先给用户看；也可选 AI 动画制片工作台或拿提示词自己出），出完用 `gtrk ai-drama lay --film` 组装成工程，再出一条 mp4。当用户想「做一条 AI 短片 / 帮我生成一条 30 秒的 AI 视频 / AI 小剧场 / 用 AI 拍个故事 / 做一条 AI 视频短片」且不是给已有口播工程配画面时使用；只要一个 15 秒以内的单镜交 /gtrk-tools，口播工程里的 AI 情景片段交 /gtrk-ai-drama。
metadata:
  in_app_agent: true
---

# AI 短片（gtrk-ai-short）

把一句话想法做成一条 AI 短片：故事、角色、镜头、画面、声音都由 AI 出，交付一个能接着改的工程和一条 mp4。

制片逻辑固定为 **人设 → 分镜稿 → 分镜图 → 图生视频**（主理人 2026-11-11 定）。本图纸只写 `/gtrk-ai-drama` 没有的部分：分流、开工问询、工作区、编剧、组装、交付。**人设、分镜稿、三段提示词、报价、「走哪条路」对比表与四选一、每段先停下给用户看、重抽先改输入，以 `/gtrk-ai-drama` 为正本**——照它的对应章节做，这里只写不同之处，不另抄一份。

> **产物落点纪律（MUST · 全文见随包 `AGENT.md` 同名一节）**：分镜稿、出片单、人设图、分镜图、片子与工程都直接写进**工作区**（见下），MUST NOT 先写 agent 自有目录再拷进去——中转本身即违规，体积不是豁免理由；引用媒体用原路径；临时文件放系统 temp、用完即删。

## 一、先分流：这句话归不归我

| 用户说的 | 交给 |
|---|---|
| 一个镜头、15 秒以内、不要求角色前后一致（「生成一段海浪拍岸」「让这张图动起来 5 秒」） | `/gtrk-tools`（`gtrk tool video_generate`） |
| 超过 15 秒、多个镜头、有角色或情节，说「短片 / 小剧场 / 故事 / 一条 AI 视频」，手上没有口播工程 | **本图纸** |
| 口播工程里派到 `AI_DRAMA` 车道的 beat | `/gtrk-ai-drama` |
| 有一段稿子要配音成片、画面用 AI | `/gtrk-voiceover`（拆分时派 `AI_DRAMA`） |
| 说不清（「帮我做个 AI 视频」） | 只问一题：单镜（15 秒内、一条命令）还是短片（多镜、角色前后一致），两项各带估价（每秒价从 `gtrk tool video_generate --prompt 估价 --duration 5 --estimate-only --json` 读，MUST NOT 写死） |

MUST NOT 为了凑长度连发几条 `video_generate` 再手拼：那样没有人设与分镜图，角色前后对不上。

## 二、开工问询：一张表一次问完

用户已经说过的项 MUST NOT 再问；没说的一次问齐，MUST NOT 分几轮碎问。

| 项 | 缺省 | 说明 |
|---|---|---|
| 时长 | 30 秒 | 超过 60 秒时先给大概价格（每秒价 × 秒数 + 生图约每镜一张），并说明一段视频要等更久 |
| 画幅 | 16:9 | 用户提到抖音、快手、视频号、竖屏、手机时预选 9:16。即剪里有打开的空工程时按工程画布、不问；画布是方的就请用户先在客户端改成横屏或竖屏（生视频只有 16:9 / 9:16 两档） |
| 画风 | 中性默认 | 栏目有 AI_DRAMA 风格资产就用它（解析方法见 `/gtrk-ai-drama`「业务分离」节）；用户一句话描述也行 |
| 声音 | 只要生视频自带的环境声 | 要不要 BGM（要了最后再加，见第八节）；要旁白或对白 → 改交 `/gtrk-voiceover`，本图纸不做配音 |
| 想法与片名 | — | 用户给了就不问 |

问完把计划用一两句复述，然后开工；这一步不花钱。

## 三、工作区

- **外部 Agent**：在当前目录新建 `<slug>-ai-short-<YYMMDD-HHMMSS>/`，`slug` 用片名的英文或拼音短名（小写字母、数字、短横线）。之后所有命令都 `--project <工作区>`。
- **即剪内置 AI**：工作区就是当前打开的工程目录。它必须是**空工程**（时间线上什么都没有）；不是空的就说明原因，请用户新建一个空工程再来，或问用户要不要改成在这个工程里加 AI 情景片段（那条路走 `/gtrk-splitter` 派单 + `/gtrk-ai-drama`）。

工作区里的东西都在 `ai-drama/` 下：分镜稿 `ai-drama/B01.md`…、出片单 `ai-drama/gen/plan.json`、三段产物 `ai-drama/gen/…`；组装后多出 `gtrk/project.gtrk`，它就是一个普通的 gtrk 工程。

## 四、编剧：从一句话到镜头表

1. **故事梗概**：30 秒约 4–6 句，每句一个画面能讲清的事；有起承转合，结尾落在一个画面上。
2. **场次**：30 秒缺省一个场次 `B01`；有明显换场（地点、时间跳开）才拆 `B02`、`B03`…，编号就是播放顺序。
3. **镜头**：每镜 3–8 秒、整数秒（生视频按整数秒出，1–15），镜数约为时长 ÷ 5。各镜秒数加起来贴近要的时长。
4. **角色**：出场角色尽量少（每镜至多 4 个能带人设图参考），换装多的角色按衣着拆成两个。

## 五、人设与分镜稿：照 `/gtrk-ai-drama`，三处不同

照 `/gtrk-ai-drama` 的「通用 craft」「工作流」「输出契约」写人设与每个场次的分镜稿，落盘前过校验：

```bash
gtrk ai-drama validate ai-drama/B01.md
```

只有三处与口播工程不同：

1. **⑤ 原文文稿写故事梗概逐句**（没有口播原文）；每镜头部的「对应原文」写梗概第几句。
2. **元信息窗口按出片单累计**：场次按编号首尾相接、从 0 起，每个场次的窗口 = 它各镜秒数之和。例：B01 六镜共 30 秒写 `- 区间总时长：track_st 0.000 → track_ed 30.000 ≈ 30.000 秒`；再有 B02 两镜共 10 秒就写 `track_st 30.000 → track_ed 40.000`。写错了 `generate` 会报错并给出应填的那一行，照改即可。
3. **出片单带 `film` 块**：

```json
{
  "film": { "title": "雨夜便利店", "slug": "rain-store", "aspect": "9:16", "target_sec": 30 },
  "resolution": "768p",
  "audio": true,
  "cast": [{ "id": "clerk", "name": "店员", "prompt": "…人设图提示词…", "n": 2 }],
  "shots": [
    { "beat": "B01", "shot": 1, "duration": 5, "cast": ["clerk"], "frame_prompt": "…", "video_prompt": "…" }
  ]
}
```

- `film.aspect` 必填（开工定的画幅）；`film.slug` 用工作区那个短名，片子文件名都以它开头；`target_sec` 写用户要的时长。
- 有 `film` 块，`gtrk ai-drama generate` 就不要口播工程、不要派单。
- 生图引擎不写就是 `gpt`（与 `/gtrk-ai-drama` 同一口径），三段提示词的写法、换装、Style Lock 复述、不写画面文字、照着分镜图写视频提示词，都照 `/gtrk-ai-drama`「写出片单」一节。

## 六、停一次：一屏给齐再花钱

梗概、人设、分镜稿与出片单都写完后，先两档各报一次整条链的价（只读，不扣费、不弹卡）；要列 bach 档（分镜图锁首帧、1080p、出境，见 `/gtrk-ai-drama` 的 `video_engine`）时加第三条；要列 happywan 档（分镜图锁首帧、1080p / 720p / 480p、一镜最长 45 秒、境内处理）时按分辨率再加（下面以 720p 为例）：

```bash
gtrk ai-drama generate --project <工作区> --stage cast --resolution 768p --estimate-only --all-stages --json
gtrk ai-drama generate --project <工作区> --stage cast --resolution 480p --estimate-only --all-stages --json
gtrk ai-drama generate --project <工作区> --stage cast --video-engine bach --estimate-only --all-stages --json
gtrk ai-drama generate --project <工作区> --stage cast --video-engine happywan --resolution 720p --estimate-only --all-stages --json
```

然后**停下**，一屏给齐：

1. 故事梗概；
2. 角色（每人一句）；
3. 镜头表：每镜一句画面 + 秒数，合计多少秒；
4. `/gtrk-ai-drama` 那张「走哪条路」对比表（价格从上面两次报价的 `stages[]` 与 `billing_estimate.credits` 读，MUST NOT 写死数字）；报价回执带 `abroad_notice` 时，内置流程那一栏写明「人设图、分镜图的提示词与参考图经境外模型服务处理；生视频在境内；介意可以换 seedream」，不带就不写；
5. 同一道四选一（内置 · 768p / 内置 · 480p / AI 动画制片工作台 / 我拿提示词自己出），不标推荐。

任何 `--stage` 计费命令 MUST 在用户选定之后。用户想改故事、加减镜头，就在这里改到满意——这之前都不花钱。

## 七、出片与组装

**选了内置流程**：按 `/gtrk-ai-drama`「内置流程：三段，每段出完先停下」跑 `cast` → `frames` → `video`，命令里的 `<工程目录>` 换成工作区。每段出完先给用户看、挑定写回出片单；重抽先改输入。视频段出完，每个场次一个回轨包 `ai-drama/gen/<slug>/<beat>/`。用户点头后组装：

```bash
gtrk ai-drama lay --project <工作区> --film --package ai-drama/gen/<slug>/b01 --package ai-drama/gen/<slug>/b02 --json
```

几个场次就给几个 `--package`，缺一个会报缺哪段。镜头首尾相接铺在主视频轨，每镜按出片单秒数截掉多出的尾巴（实得时长常比请求长 0.2–0.5 秒，关键动作别放一镜最后半秒），镜头的声音单独一条音轨。没有工程就新建 `gtrk/project.gtrk`，即剪的空工程就直接填进去。

**选了工作台**：照 `/gtrk-ai-drama`「选了工作台」交代获取方式与接法，然后停下等用户；用户交回项目 id 后：

```bash
gtrk ai-drama lay --project <工作区> --film --desk-project <项目id> --json
```

**选了自己出**：照 `/gtrk-ai-drama`「选了自己出」交出 `ai-drama/gen/prompts.md` 与命名约定 `<slug>-<beat>-s<镜号>.mp4`（beat 小写），停下等用户。收到片子后逐场次打包再组装（没有派单时，`pack` 按出片单取窗口）：

```bash
gtrk ai-drama pack --project <工作区> --beat B01 --dir <片子目录> --json
gtrk ai-drama lay --project <工作区> --film --package <片子目录> --json
```

**组装之后再换某一镜**：重抽出 `-r1` 片后用 `gtrk ai-drama swap --project <工作区> --clip <clip_id> --file <新片>`（clip_id 形如 `rain-store-b01-s2`），工程结构不变。改了场次或镜数才重跑 `lay --film`；工程在客户端被改过（挪过片段、加了 BGM）时它会拒绝，确认丢弃那些改动才加 `--replace-all`。

## 八、交付

**出片前先收尾抛光**：片子定稿（不再换镜、不再重跑 `lay --film`）、要了 BGM 的铺完 BGM（见下面「可选增强」）之后，两条路都先跑这一步。⚠️ **`gtrk polish` 缺省只出计划、不写盘，带 `--apply` 才写——跟 cli 别的写命令（缺省直接写）正好反过来。**

```bash
gtrk polish --project <工作区> --json      # 只出计划：items[] 逐条列要改的，回执带 revision
gtrk polish --project <工作区> --apply --expected-revision <计划里的 revision> --json
```

- 它补镜头接缝两侧各 20 毫秒的淡变（防爆音）、片头片尾的淡变、BGM 淡入 1 秒 / 淡出 2 秒 / 接缝两侧各 200 毫秒。纯本地、零积分，不用 `--yes`。
- 各镜的声音是生视频自带的环境声：polish 只给它补淡变、不归一音量（计划里跳过原因 `ambient`）。下面按 `--volume 0.2` 铺的 BGM 算用户设的音量，计划里写「用户改过，保留」，这是正常的。
- 把计划里 `action: "set"` 的几项说给用户，`skip` 的讲原因（`user_set` 用户改过、保留）；用户点头再 `--apply`。回执带 `conflict`、非 0 退出 = 出计划之后工程被改过、一处没写，重出计划再确认。
- 幂等：连跑两次第二次计划为空；用户改过的值不碰（`--force` 才覆盖）。换过镜头、后加了 BGM，再跑一次。

- **外部 Agent**：抛光后本地出一条 mp4（不出境、零积分）：

  ```bash
  gtrk render "<工作区>/gtrk/project.gtrk" --no-particles -o "<工作区>/<slug>.mp4"
  ```

  交付工作区里的 `gtrk/project.gtrk`（可用即剪客户端打开接着改）与 `<slug>.mp4`。要剪映或 PR 工程，用户要了再 `gtrk project export`（按次计费，先说价）。
- **即剪内置 AI**：片子已铺进当前工程，不另跑 `render`，但收尾抛光照样在导出前跑：上面两条命令看计划 → 用户点头 → `--apply`，再请用户在客户端预览、导出。工程在客户端开着也能跑，以内容 revision 为准；polish 看不见客户端里没保存的改动，用户在客户端改过东西就先请他保存，再出计划。
- 交付时提醒一句：「这些片段是 AI 生成的，公开发布时请按平台要求标注『AI 生成』。」只说这一句。

**可选增强缺省不做**，开工时要了才做，答「不要」就不再提：

- **BGM**：片子定稿（不再换镜）后再加，免得重铺时被冲掉；铺完再跑上面的收尾抛光。先搜候选给用户试听，选定后铺轨，音量压在环境声之下：

  ```bash
  gtrk matrix material "<情绪 调性 检索词>" --scope audio --top-k 5 --json
  #   本地曲库会一起搜（每条带 source）：本地曲附本机路径 path、MUST NOT 标「可商用」（版权由用户自己负责）；
  #   用户说只用自己的歌 → 加 --audio-source library；本地曲直接 --file <path>
  gtrk audio lay --project <工作区> --file "<选定的 BGM>" --volume 0.2 --json
  ```

- **片名卡**：交 `/gtrk-composite` 做满屏卡。

## 九、两种节奏

- **逐步推进（缺省）**：人设图、分镜图、视频每段出完都停下给用户看（主理人 2026-11-11「每段出完先给用户看」）。
- **快速成片**：用户开工就明说「你看着办 / 一口气出完」时，每段由你代挑，并逐张说明为什么挑它，然后接着跑下一段；每段的计费确认照常发生（即剪里超过 100 积分照样弹卡）。第六节那次停下照停。

## 十、丑话说在前面

在第六节那一屏里讲清，MUST NOT 等出了问题再说：

- **花费**：人设图、分镜图按张，视频按秒，数字来自报价；重抽另算。
- **等待**：一镜视频要几分钟，三镜并发，镜头多时视频段一条命令要等十几分钟以上。
- **角色一致**：靠挑定的人设图作参考，同一角色跨镜脸型、衣着基本一致，但不保证逐镜完全一样。
- **时长**：每镜按整数秒出，实得略长、组装时截掉；整片时长与要的差一两秒是常态。
- **审核**：提示词点名真人、品牌或过于暴力会被拒，积分退回，改写后再试。

## 交付前自检

- [ ] 这句话确实归本图纸（不是单镜、不是口播工程里的 AI 片段、不要配音）？
- [ ] 开工问询一次问齐，没碎问；用户说过的没再问？
- [ ] 每个场次的分镜稿过了 `gtrk ai-drama validate`，⑤ 写的是梗概逐句，元信息窗口按出片单累计？
- [ ] 出片单带 `film` 块，`aspect` 与开工定的一致？
- [ ] 计费前停了一次，梗概、角色、镜头表、两档报价、对比表、四选一一屏给齐，价格来自报价？
- [ ] 内置流程每段都先给用户看了（或用户明说过「你看着办」并逐张说明了理由）？
- [ ] 组装用的是 `gtrk ai-drama lay --film`，没有手写 `.gtrk`？
- [ ] 出片前跑了 `gtrk polish`：先看计划、用户点头才 `--apply`（它缺省只出计划），要了 BGM 的排在 BGM 之后？
- [ ] 外部 Agent 交了工程和 mp4；即剪里请用户在客户端预览、导出？
- [ ] 提醒了「AI 生成」标注？
