---
name: knowledge-cards
description: 知识卡片：把文章或视频逐字稿里读者用得上的内容，做成一组值得收藏和转发的卡片。两种做法：课堂笔记（缺省，像学生听课时手写的笔记：荧光笔划重点，红笔批注，蓝笔写自己的理解，绿笔举例，铅笔写疑问，配手绘曲线、循环、阶梯和便签）；结构卡（16 种卡型按知识的结构选：概念、流程、对比、清单、速查表、决策树、四象限、层级、时间线、全景图、公式、误区、数据、案例、金句、模板）。4 种外观（真实感手写笔记、马克笔、黑板、精排印刷体），6 种手写纸张，4 种比例（3:4 / 4:5 / 1:1 / 9:16），附封面、总览图和发帖文案。每张卡都和原文核对摘录和数字。Use when the user wants 知识卡片, 课堂笔记, 听课笔记, 学霸笔记, 手写笔记, 手绘笔记, 手写图解笔记, 小红书图文, 轮播卡片, 速查卡, 清单图, 3:4 / 4:5 / 1:1 / 9:16 cards, Instagram carousel, X 配图 from an article, URL, transcript or an existing cards.json; also to re-render cards in another look, paper or ratio (换外观、换纸、换比例).
argument-hint: <article.md|cards.json|目录> [--look pen|marker|chalk|print] [--paper leaf|dot|grid|line|plain|kraft] [--theme 主题名] [--ratio 3:4|4:5|1:1|9:16] [--only 1,3] [--out 目录]
allowed-tools: Bash(node ${CLAUDE_SKILL_DIR}/scripts/*)
version: "3.1.0"
---

# 知识卡片（knowledge-cards）

> 路径约定：文中的 `${CLAUDE_SKILL_DIR}` 指本 SKILL.md 所在的目录。宿主没有替换这个变量时（命令里原样出现 `${CLAUDE_SKILL_DIR}`），把它换成这个目录的绝对路径再运行；`../<名字>/` 指同级的另一个 skill 目录。

读者收藏一张卡，多半是为了以后用；转发一张卡，是觉得朋友用得上。所以先找原文里**用得上的内容**，再决定画成什么样。你负责读懂、挑选和写 `cards.json`；脚本负责画图和核对。

参数：`$ARGUMENTS`

## 0. 准备
- 输入是 `article.md`（原文或逐字稿）。给的是链接、文件或视频时，先用 `article-fetch` / `video-transcript`。工作目录的约定见 `../article2media/references/pipeline.md`。
- 已有 `cards.json`、只是换外观、纸张或比例：直接跳到第 4 步，不重写内容。
- 不需要先写 content.json。已经有 content.json 时可以参考它的结构，但每张卡仍要回到 article.md 找依据。
- 第一次使用先跑 `node ${CLAUDE_SKILL_DIR}/scripts/doctor.mjs`（Node 22+、Chrome）。

## 1. 选做法
| 做法 | 样子 | 什么时候用 |
|---|---|---|
| **课堂笔记**（缺省） | 活页纸上的一页听课笔记，几种颜色的笔、荧光笔、手绘图和便签混在一页里。`type` 写 `notes` | 用户说知识卡片、手写、手绘、笔记，又没有指定别的样子 |
| **结构卡** | 一张卡一种结构，排得整齐 | 用户要速查表、清单图、决策树这类工具卡，或者要精排、要和长图成一套 |

两种可以放在同一组里：几页笔记后面跟一张速查表。做课堂笔记时，内容仍按第 2 步挑，写法看 cards-schema.md 第 5 节，不套用结构卡的字段。

## 2. 挑内容
**完整读一遍** `article.md`，再读 `references/cards-schema.md`。然后：
1. 列出读者以后会遇到的问题。每个问题要说得出：**谁，在什么时候，会把这张卡翻出来**。说不出就不做这张。
2. 一张卡只回答一个问题。结构卡按内容的结构选卡型（cards-schema.md 第 2 节），不要先挑版式再塞字。
3. 一组里至少有一张能反复用的卡（清单、速查表、决策树、模板……），原文确实没有时才免。
4. 张数由内容决定，不凑数。上限只来自平台：小红书 18 张，X 和 Instagram 20 张（含封面）。只有一个问题值得做，就只做一张，写 `"cover": false`。

## 3. 写 cards.json
写到 `article.md` 旁边。字段、字数和写法见 `references/cards-schema.md`。课堂笔记的示例在 `examples/notes/cards.json`，16 种结构卡各一张的示例在 `examples/gallery/cards.json`。
```bash
node ${CLAUDE_SKILL_DIR}/scripts/cards.mjs <目录> --check    # 只检查内容，不出图
node ${CLAUDE_SKILL_DIR}/scripts/cards.mjs --types          # 列出卡型、外观和小图的名字
```
✗ 必须修完；⚠ 逐条处理，确实不适用的才保留，交付时说明。

## 4. 出图
```bash
node ${CLAUDE_SKILL_DIR}/scripts/cards.mjs <目录>                              # cards.json 里写的外观，缺省手写、3:4；课堂笔记用活页纸，结构卡用点阵纸
node ${CLAUDE_SKILL_DIR}/scripts/cards.mjs <目录> --look marker                # 换外观
node ${CLAUDE_SKILL_DIR}/scripts/cards.mjs <目录> --paper kraft                # 手写外观换纸
node ${CLAUDE_SKILL_DIR}/scripts/cards.mjs <目录> --look print --theme quiet   # 精排，和同主题的手机长图成一套
node ${CLAUDE_SKILL_DIR}/scripts/cards.mjs <目录> --ratio 4:5 --only 1,3       # 换比例；只出第 1、3 张
```
产出在 `<目录>/cards-<外观>-<比例>/`：`card-00.png`（封面）、`card-01.png …`、`overview.jpg`、`caption.md`（推荐文字、标题候选、标签）。

外观、纸张和比例怎么选，见 cards-schema.md 第 4 节。用户没指定时用手写 3:4。课堂笔记只能手写，不能用 `print`。

## 5. 检查与修正
1. 版面检查的 ✗（溢出、重叠、字体没加载）必须修：删字，或拆成两张。⚠「偏空」补一条有用的内容，或换一种卡型；不为填满而加话。
2. **亲眼看图**：先看 `overview.jpg`，再用 Read 打开每张 PNG。逐张问：
   - 只看标题，能不能带走一个判断？
   - 手机上不放大能不能读完？
   - 线、箭头和分组，画的是不是文字说的那种关系？
   - 换一个没读过原文的人，看不看得懂？
   - 课堂笔记再问一句：像不像一个听懂了的人自己记的？只有黑字抄原文，就回去补理解、例子和疑问。
3. 只改 `cards.json` 再重新出图，不要手改 HTML 或 PNG。出图、发现问题、改稿算一轮，通常 1–2 轮。

## 6. 交付
- 每张图和总览图的绝对路径，一行大纲（每张卡的卡型和标题）；
- `caption.md` 里的推荐文字、标题候选和标签，直接贴出来；
- 外观和选它的理由，以及怎么换：`--look`、`--paper`、`--ratio` 都不用重写内容；
- 课堂笔记里的蓝笔理解、铅笔疑问和示意图是你替用户写的，列出来请用户改成自己的想法；
- 需要用户留意的：编者归纳的部分、没在原文里找到的数字、保留的提示。
