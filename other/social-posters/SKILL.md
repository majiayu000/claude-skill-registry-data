---
name: social-posters
description: 图文海报：从文章或逐字稿里挑出最能让人开口、转发或收藏的那件事，做成一张 3:4 海报（1080×1440），一张图只讲一件事。14 种，每种有自己的版式和 3 套配色：锐评榜（从夯到拉）、数据故事、对号入座（你是哪种人）、改稿现场、一图一理、账单、人物志、对话实录、图鉴、拆解图、路线图、年历、头版、照片海报（把字排进照片）。原话、摘录和数字逐条和原文核对，附总览图、发帖文案和图片描述。Use when the user wants 图文海报, 海报, 锐评榜, 排行榜, 从夯到拉, tier list, 数据图, 测试图, 你是哪种人, 四象限人格, 改稿对比, 金句图, 观点图, 小票, 账单图, 人物介绍图, 对话图, 图鉴, 拆解图, 地铁图, 路线图, 日历, 放假安排图, 报纸头版, 照片海报, 新品海报, 活动海报, 封面图 for X or 小红书 from an article, URL, transcript or an existing posters.json; also to re-render posters in another palette (换配色).
argument-hint: <article.md|posters.json|目录> [类型] [--palette 配色] [--only 1,3] [--out 目录]
allowed-tools: Bash(node ${CLAUDE_SKILL_DIR}/scripts/*)
version: "3.4.0"
---

# 图文海报（social-posters）

> 路径约定：文中的 `${CLAUDE_SKILL_DIR}` 指本 SKILL.md 所在的目录。宿主没有替换这个变量时（命令里原样出现 `${CLAUDE_SKILL_DIR}`），把它换成这个目录的绝对路径再运行；`../<名字>/` 指同级的另一个 skill 目录。

知识卡片给读者以后查，海报让读者当场有反应：想争论、想认领、想转给某个朋友、想存下来。你负责找到那件事并写 `posters.json`；脚本负责排版和核对。

参数：`$ARGUMENTS`

## 0. 准备
- 输入是 `article.md`（原文或逐字稿）。给的是链接、文件或视频时，先用 `article-fetch` / `video-transcript`。工作目录的约定见 `../article2media/references/pipeline.md`。
- 用户直接给了素材（一段原稿、一组数、一份放假通知）时，把素材原样写成 `article.md`，再往下做。
- 已有 `posters.json`、只是换配色：直接跳到第 3 步。
- 第一次使用先跑 `node ${CLAUDE_SKILL_DIR}/scripts/doctor.mjs`（Node 22+、Chrome）。

## 1. 挑一件事，再选类型
**完整读一遍** `article.md`，再读 `references/posters-schema.md`。先写下这句话：**读者看完会对谁说什么。** 说不出来，就换一件事。

| 你想让读者 | 类型（`type`） | 原文里要有 |
|---|---|---|
| 想争论、想补充 | `tier` 锐评榜 | 同一类的 5 样以上东西，和你敢负责的高低判断 |
| 引用你的数 | `data` 数据故事 | 3–9 个能比大小的数，差距大到不用解释 |
| 在评论里认领自己 | `quiz` 对号入座 | 能把人分成 4 或 6 种的习惯 |
| 对照自己写的东西 | `redline` 改稿现场 | 一段真实的原稿 |
| 转给朋友：说出我想说的 | `idea` 一图一理 | 一句站得住的话，里面有大小、多少或远近 |
| 转给同类 | `receipt` 账单 | 一笔算得清的账，结果出人意料 |
| 记住一个人 | `life` 人物志 | 一生里有一样能用数量出来的东西 |
| 截图原话 | `dialogue` 对话实录 | 本身就好看的原话，2–8 句 |
| 存下来查 | `atlas` 图鉴 | 4–16 样同类的小东西 |
| 看懂一样东西 | `anatomy` 拆解图 | 4–8 层或零件 |
| 照着走 | `metro` 路线图 | 两三条并行、中间会合的线 |
| 设成壁纸 | `calendar` 年历 | 一年的放假安排，或一个月每天一件事 |
| 停下来看，记住一个名字、日期或一句话 | `photo` 照片海报 | 一件新品、一场活动或一个主题，和一张照片（没有就生成无字底图） |
| 记住你这个栏目 | `frontpage` 头版 | 同一周期里的 3–4 条消息 |

- 类型跟着内容走，不要为了用某一种去凑内容。原文里没有原话，就不做对话实录；没有数，就不做数据故事。
- 一篇文章通常值得做 1–3 张。每张单独成立，单独发也看得懂。用户点名要哪种就做哪种。
- 锐评榜和对号入座说的是东西和习惯，不评价具体的人，也不拿外貌、地域、性别、疾病开玩笑。

## 2. 写 posters.json
写到 `article.md` 旁边。字段、字数和每种的写法见 `references/posters-schema.md`。两组完整示例（各含 14 种）：`examples/set-a/posters.json`、`examples/set-b/posters.json`。
```bash
node ${CLAUDE_SKILL_DIR}/scripts/posters.mjs <目录> --check     # 只检查内容，不出图
node ${CLAUDE_SKILL_DIR}/scripts/posters.mjs --types            # 14 种类型和字段
node ${CLAUDE_SKILL_DIR}/scripts/posters.mjs --figures          # 角色、图形、零件和图标的名字
node ${CLAUDE_SKILL_DIR}/scripts/posters.mjs --palettes         # 每种类型的 3 套配色
```
✗ 必须修完；⚠ 逐条处理，确实不适用的才保留，交付时说明。

### 照片海报：先看图，再排字
顺序和别的类型不一样。先想清楚**这张图里哪一处最舍不得挡**，字放哪儿、放多大都由它定。
1. **底图**：用用户的照片，放进工作目录，写 `src`。没有照片就写 `prompt`（英文，说清主体放哪边、哪一块留空），再生成：
   `node ${CLAUDE_SKILL_DIR}/scripts/posters.mjs <目录> --paint`
   这会用用户的图像服务额度，先告诉用户。真实在卖的商品用实拍照片；底图是生成的，在 `note` 里写明。
2. **看坐标**：`… posters.mjs <目录> --grid`，用 Read 打开 `posters/grid-NN.jpg`，照着网格把主体写进 `keep`。人和动物脸朝向的空处、物体指向的空处也圈进去。改完再跑一次，看红框贴不贴。
3. **出三版**：`… posters.mjs <目录> --versions`，用 Read 打开 `posters/versions/versions-NN.jpg`。三版分别让名字、数字、一句话最大。
4. **选一版**：问自己这张图挂在哪儿、读者有几秒。品名大像招牌，价格大像招呼路人，日期大像展览。放大图看有没有撞，缩略图看还读不读得出。把选中的写进 `lead`，告诉用户选了哪版、为什么，并附上对照图。

## 3. 出图
```bash
node ${CLAUDE_SKILL_DIR}/scripts/posters.mjs <目录>                          # 全部
node ${CLAUDE_SKILL_DIR}/scripts/posters.mjs <目录> --only 2 --palette night # 只出第 2 张，换配色看看
```
产出在 `<目录>/posters/`：`poster-01.png …`、`overview.jpg`、`caption.md`（标题、推荐文字、标签）、`alt.md`（每张图的文字描述，发 X 时填进图片描述）。想长期用某套配色，写进那张的 `palette`。

出图报「等字体超时」或字体不对时，建议用户运行一次 `node ${CLAUDE_SKILL_DIR}/../article2media/scripts/fonts.mjs`。这是下载，要用户同意再跑。

## 4. 检查与修正
1. 版面检查的 ✗（放不下、叠在一起、超出格子）必须修：删字或减条目。⚠「压到线」移动站点的 `at`，或删掉一个挨得太近的点。
2. **亲眼看图**：先看 `overview.jpg`，再用 Read 打开每张 PNG。逐张问：
   - 缩到手机时间线的大小，第一眼看到的是不是最重要的那件事？
   - 图形表达的关系，是不是标题说的那种关系？
   - 不看原文的人，会不会误解？数字的单位和范围写了没有？
   - 换行有没有把一个词拆开？在标题里写 `\n` 可以自己定。
3. 只改 `posters.json` 再重新出图，不要手改 HTML 或 PNG。通常 1–2 轮。

## 5. 交付
- 每张图和总览图的绝对路径，一句话说明选了哪种、为什么；
- `caption.md` 里的标题、推荐文字和标签，直接贴出来；
- 需要用户过目的：锐评榜的排名、对号入座的分类和改稿的旁批是你替用户写的，请用户改成自己的判断；年历的日期请用户对一遍原文；
- 保留的提示，以及怎么换配色：`--palette`，不用重写内容。
