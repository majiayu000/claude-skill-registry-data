---
name: gtrk-library
description: 即剪素材库——用户电脑上的本地素材索引（与客户端素材库窗口、内置 AI 同一份）。检索镜头（「我有没有拍过 X」「找几段海边日落」）、读用户在素材库窗口里选中了什么、帮用户整理素材库（标签 / 收藏夹 / 人物：先出方案、用户逐项勾选后执行、整轮可撤销）、给新目录建索引、按需精细理解 / 台词转写，以及经确认的磁盘整理（建文件夹 / 移动 / 改名 / 移到回收站）。当用户想「在我的素材里找 / 我素材库里有没有 / 我选中的这几段 / 帮我整理素材库 / 给素材打标签 / 建收藏夹 / 这几个人是不是同一个 / 把这个文件夹加进素材库 / 按日期把素材归档到文件夹」时使用，驱动 `gtrk library`，别手搓检索、别自己去动用户的素材文件。
metadata:
  in_app_agent: true
---

# 即剪素材库（gtrk-library）

素材库是本机的素材索引：用户把素材目录加进去，素材引擎在后台建索引（画面理解上云、视频本体不上传）。**素材库窗口、内置 AI、外部终端 agent 读的是同一份索引**——你在这里打的标签，用户在窗口里立刻看得到；用户在窗口里选中的素材，你用 `gtrk library selection` 读得到。

素材引擎从哪来，两条路：**装了即剪客户端**就由客户端提供（客户端每次启动登记它）；**没装客户端**的机器（服务器、只装了 gtrk 的 Mac / Linux）用 `gtrk deps install --library` 装引擎，它装好后自动登记；交付目录里用 `gtrk library register --bin <引擎>` 登记。一台机器只认一个引擎管素材库：有客户端就以客户端为准，gtrk 不覆盖客户端的登记。

`gtrk library <子命令>` 把参数原样交给登记的素材引擎 `gitruck-library`（`register` 与 `derive` 是 gtrk 自己的子命令）。**每条命令都带 `--json`**：stdout 一行一个 JSON（结果带 `ok`），长任务是一行一条进度事件。

> **参数、取值与缺省以 `gtrk library <子命令> --help` 为准**——它由登记的素材引擎输出，随引擎版本变，本文件不抄写。本 skill 管 help 里没有的：回执怎么读、动磁盘前先出方案、按需理解先估价、与 `matrix --local` 的先后。

## 先认三条铁律

1. **永不绕开素材库去动用户的素材文件**：找素材用 `gtrk library search`，不要自己去翻用户的目录；动磁盘（建文件夹、移动、改名、移到回收站）**只能**走 `fs plan` → 用户确认 → `fs apply`（见 §动磁盘），永远不永久删除任何文件。
2. **改素材库先出方案、用户点头再执行**：标签、收藏夹、人物名这些改动都可撤销，但仍是用户的库——先列方案让用户勾，只执行勾了的那几项（见 §整理协议）。用户明确说了「直接给这几段打上 X 标签」这种具体指令时，直接做、做完回报撤销方法即可。
3. **花钱先估价**：完整理解建索引（`index add` 不带 `--basic`）、精细理解（`index describe`）、台词转写（`index asr`）、以图找图（`search --image`）都计费。先带 `--estimate --json` 拿价、讲给用户、等同意（见 §计费）。

## 命令速查

| 想做什么 | 命令 | 说明 |
|---|---|---|
| 库概况 / 索引进度 / 有哪些目录 | `gtrk library status --json` | `status.totals` 是素材数，`sources.roots` 是已加的目录（在线 / 离线、完成 / 待处理） |
| 建索引有没有用上显卡 / 为什么慢 | `gtrk library status --json` 读 `status.decode` | 见下方「建索引的硬件加速」；只读，别自己查显卡、别改设置 |
| 统计 | `gtrk library stats [--by tag\|person\|event\|volume\|month] --json` | 不带 `--by` 是总览；整理前先看 |
| 检索 | `gtrk library search "<一句话>" [过滤] --json` | 见下表过滤参数；不给文本 = 按条件浏览 |
| 给铺 B-roll 用的检索结果 | `gtrk library search "<一句话>" --format plan --json` | 与 `gtrk matrix` 的候选同构（`source:"library"`）；铺轨直接用 `gtrk matrix --local`，它默认就从素材库取 |
| 一条素材的详情 | `gtrk library get <素材> [--transcript] [--frames] --json` | 标签、人物、收藏夹、用过它的工程、台词 |
| 以片找片 | `gtrk library similar <素材>[@秒] --json` | 用素材库里已有的画面向量，免费 |
| 用户在素材库窗口里选了什么 | `gtrk library selection --json` | `selection.items` 是选中的素材（带出入点），`query.spec.text` 是用户当前的检索词 |
| 人物 | `gtrk library people list [--suggestions] --json` · `people rename <人物> <名字>` · `people merge <并入谁> <并到谁>` | `--suggestions` 附「可能是同一个人」的合并建议 |
| 标签 | `gtrk library tags list --json` · `tags add <标签> <素材…>` · `tags remove <标签> <素材…>` | `tags add` 标签不存在会自动建 |
| 收藏夹 | `gtrk library collections list --json` · `collections show <收藏夹>` · `collections create <名> [--smart <条件文件>]` · `collections add <收藏夹> <素材[@入-出]>…` | 智能收藏夹的条件写进一个 JSON 文件再传路径 |
| 事件（按拍摄时间分组） | `gtrk library events [--from YYYY-MM-DD] [--to YYYY-MM-DD] [--assets] --json` | 同一天、相邻间隔 < 2 小时为一组；每组带 `query`，可直接做智能收藏夹的条件 |
| 批量执行整理方案 | `gtrk library apply <方案.json> --json` | 一个改动组，回 `grp`，可整组撤销 |
| 撤销 | `gtrk library undo --group <grp> --json` · `undo --turn <轮 id>` | |
| 改动历史 | `gtrk library history --json` | 谁（用户 / AI / 命令行）、何时、改了什么 |
| 加目录 / 建索引 | `gtrk library index add <目录> [--basic] [--asr] [--estimate] --json` | `--basic` 只建免费的基础索引（文件名、拍摄信息、缩略图）；完整理解计费 |
| 只加这几个文件（不拖整个目录） | `gtrk library index add --files <文件…> [--files-from <清单.txt>] [--estimate] --json` | 可见的「只收这些文件」来源；文件多时写进清单文件（一行一个）用 `--files-from`，免得命令行太长 |
| 只为某个工程理解（不进素材库窗口） | `gtrk library index add --files <文件…> --hidden --owner <工程 .gtrk> --json` | 「成片用过的素材」：同精度同价，素材库窗口看不到、侧栏「成片用过的素材」看得到；检索带 `--owner <工程>` 能命中。长期没用的由客户端回收（理解结果按内容保留） |
| 升级为素材库 | `gtrk library index promote <目录> [--estimate] --json` | 把「只收清单 / 只为成片理解」的来源变成完整可见目录；理解过的不重复计费，目录里其他文件按估价 |
| 成片前判理解范围 | `gtrk library index scope-check --files <文件…> [--owner <工程 .gtrk>] --json` | 只读不计费：`route` = `ready`（都理解过）/ `ask`（达到建议启用素材库的量级）/ `thisVideo`（只为这次成片理解）/ `privacy`（隐私模式，无法上云理解）；带两种做法的估价。`gtrk matrix --local --dirs` / `matrix index` 自动调它 |
| 阈值与成片理解档 | `gtrk library policy --json` | 建议启用素材库的阈值**只在这里定义**——别在回复里写死数字 |
| 按片段检索 | `gtrk library search "<一句话>" --group segment [--seg-min <秒>] [--seg-max <秒>] --json` | 出扁平 `segments[]`（精确起止，可直接上轨） |
| 按需理解 | `gtrk library index describe <素材…>` · `index asr <素材…>`（都先 `--estimate`） | 精细理解按帧、台词转写按分钟计费 |
| 磁盘整理改了路径后修引用 | `gtrk library redirects <旧路径…> --json` | 素材库记下的「旧路径 → 新路径」 |
| 导入 gtrk 旧本地索引 | `gtrk library legacy import [--dry-run] --json` | 同一向量空间，零成本 |
| 剪辑段判定（切子段、标废段与可用区间） | `gtrk library derive [--pending] --json` · `derive <素材…> --force` · `derive --all` | gtrk 自己的子命令：读素材库逐帧信号判，零积分、不解码；客户端空闲时会自动跑 `--pending`，平时不用手动。要求素材库命令行接口版本 ≥ 3（不够退出码 4）；**写入**判据 1.1.0 的结果要 ≥ 4——接口版本 3（客户端 1.5.0）时不判不写、汇总报 `engine_too_old_for_deriver`、已有剪辑段照用，`--dry-run` 照常判。新版客户端第一次打开素材库会迁移库结构，**迁移后退不回 1.5.0**，用户问降级时照实说 |
| 人工标注（这段废 / 这段能用） | `gtrk library marks get <素材> --json` · `marks put --json`（stdin 一行一条：`{asset, start_ms, end_ms, verdict:"waste"\|"keep", kind?, by:"agent", note?}`）· `marks delete <id>` | 用户说「这段别用」「这段其实能用」时写；进改动审计、可撤销；写完该素材自动进待判、客户端空闲时重判剪辑段（急用就 `gtrk library derive <素材> --force`）。`keep` 压得掉机器判的废段，压不掉黑帧 |

**检索过滤参数**（类型、人物、标签、收藏夹、目录、时长、朝向、没用过的、排序等）：全部见 `gtrk library search --help`。

**素材引用**（`<素材>` 处都能写）：uid（`lib-0123456789abcdef`，检索结果里的 `card.uid`）· 文件路径 · 文件 id（检索结果里的 `card.fileId`）· `asset:<素材 id>` · B-roll 身份 `broll-local-<16 位>`。时间写秒：`lib-…@12.5`；区间 `lib-…@1.5-4`（入点-出点）。

**退出码**：0 成功 · 1 出错（stdout 末行 `{"ok":false,"error":…,"message":…}`）· 2 参数不对 · 3 计费动作没带确认、只估了价 · 4 素材库不可用（没有登记的素材引擎、引擎太旧、或客户端装了还没打开过）→ 照原样把报错里给的处置告诉用户：装了即剪客户端的打开一次；没装客户端的用 `gtrk deps install --library`；报错说「这份登记是 gtrk 写的」时按它给的办法重新登记。不要换办法绕过去。带 `--json` 时 stdout 另有一行 `{"ok":false,"error":{"code":"engine_unavailable","message":…},"code":<原因码>,"min_client":…}`，原因看顶层 `code`。4 也可能是登记的素材库命令行太旧、会打开错的库（顶层 `code` 为 `engine_db_mismatch` / `engine_too_old` / `engine_location_error` / `engine_abi_too_old`）：客户端写的登记请用户打开一次最新版即剪客户端让它重新登记，gtrk 写的登记用 `gtrk deps install --library` 或 `gtrk library register --bin <引擎>`；开发版重新编译素材库命令行。

## 建索引的硬件加速

素材引擎建索引时会自动用显卡解码（探测本机后端、按素材编码选车道、连续失败自动停用改走 CPU）；用不用显卡，**索引结果都完全一样**，只是快慢。用户问「用上显卡了吗」「索引怎么这么慢」时：

- 读 `gtrk library status --json` 的 `status.decode`：`backend` / `backendLabel` 是在用的后端（如 `cuda` / `NVIDIA CUDA`，`null` = 用 CPU）；`lanes` 是可用车道（`gpu` 比 `hw` 更快）；`disabled` 是本次运行被熔断停用的车道与原因；`mode` / `source` 说明是被设置还是环境变量关掉的；`probed: false` = 客户端还没开过或正在探测。照这些字段回答，**不要**自己跑 `nvidia-smi` 之类的命令去猜。
- 要开关：请用户去素材库窗口「设置 → 资源 → 硬件加速」。排障要强制关闭时，告诉用户可以自己设环境变量 `GITRUCK_LIBRARY_HWDECODE=off` 再启动客户端。**不要**替用户改设置或环境变量。
- `status` 里没有 `decode` 字段 = 素材引擎太旧，不报告硬件加速状态：如实说，建议升级即剪客户端，不要推测。

## 找素材

- 用户说「我有没有拍过 X」「找几段 X」：`gtrk library search "X" --json`，回答时给素材名、时码区间（`segments` 的 `stMs` / `edMs`）、命中理由（`reasons`：画面 / 台词 / 文字 / 标签 / 人物）。要给用户看缩略图时，卡片里的 `card.poster` 是本机图片路径。
- 搜不到：先 `--precision loose` 再试一次；再不行看 `gtrk library status --json`——素材可能还没理解完（`pending`），或目录离线（移动盘没插）。检索结果的 `degraded` 有值 = 现在只能按文字找（断网 / 未登录），如实告诉用户。
- 用户说「用我选中的这几段」「这几个素材」：先 `gtrk library selection --json`，拿 `selection.items` 里的 uid 与出入点，不要猜。
- **用户亲手加库就是「启用素材库」**：`gtrk library index add …` 原样转发，不走两选项那一问；要从本地挑素材成片时用 `gtrk matrix --local --dirs` / `matrix index`，它们先判理解范围（达量级退出码 5 出两选项卡，见 `/gtrk-matrix` §本地素材的理解范围）。上面这些新命令要即剪客户端 1.5.7 及以上（素材库命令行接口版本 5），旧客户端会报参数不认识——请用户升级。
- 铺 B-roll：直接 `gtrk matrix --local --project <工程目录> --json`（不带 `--dirs` 就是从素材库取；用户只想用某个收藏夹时加 `--collection <名>`），细节见 `/gtrk-matrix`。
- 做过剪辑段判定的素材，检索候选带 `edit`：`usable` 是可用区间、`waste` 是废段（甩镜、过黑、过曝、冻帧、人工标废为硬废段；跑焦 `defocus`、剧抖 `shake` 是 `soft:true`，只降权）。判据 1.1.0 起还带 `smoothness`（运镜平滑度）：`grade` 是 `locked`（机位不动）/ `smooth`（平滑运镜）/ `light_shake`（轻抖）/ `heavy_shake`（剧抖，防抖也救不了）；`needs_stabilize: true` 的段（只有轻抖）用之前可以交防抖（`gtrk tool` 的视频防抖）。档位看 `grade`，别拿 `jit` 数值自己分档。铺轨只在可用区间里取窗；用户问「这条素材哪段能用」就读它，不要自己看片判。剪辑段过期（`stale:true`）照用，客户端空闲时会重判。

## 整理协议（用户说「帮我整理一下素材库」）

**① 先读库**（只读、免费），一次看全再出方案：

```bash
gtrk library stats --json
gtrk library stats --by tag --json
gtrk library people list --suggestions --json
gtrk library events --json
gtrk library collections list --json
```

**② 出方案**：按读到的东西提具体的、可勾选的条目，每条说清做什么、涉及多少素材，例如：

- 建 6 个收藏夹：「大理 2026-10」（事件 evt-20261003-1，58 条）、「上海发布会」……
- 给 340 条素材加「产品特写」标签（依据：哪些检索 / 哪个现有 AI 标签）；
- 人物 #3 和 #7 可能是同一个人（相似度 0.91），合并后叫「张三」；
- 给 12 个还没起名的人物起名——**人名只能用户给**，你只提出「这些人需要起名」。

不改用户没提到、方案里也没有的东西。

**③ 让用户逐项勾选**：内置 AI 在回复末尾写一个 a2ui 选择块（围栏语言写 `a2ui`，不是 `json`），每个方案条目一个选项、可多选；写完这一块就结束这一轮，等用户勾了再往下走：

```a2ui
{"type":"choice","question":"这些整理要做哪几项？","multiple":true,"allowOther":true,"options":[{"label":"建 6 个事件收藏夹","recommended":true,"description":"大理 2026-10（58 条）等"},{"label":"340 条加「产品特写」","description":"依据：画面检索「产品特写」"},{"label":"合并人物 #3 与 #7","description":"相似度 0.91"}]}
```

外部终端 agent 没有选项卡：列编号清单，请用户回复要做的编号。**用户没勾的一项都不做。**

**④ 把勾了的写成一个方案文件、一次执行**（一个改动组，撤销时整组回去）。方案文件写在当前工程目录里（如 `library/plan-整理-1117.json`），内容是 op 数组：

```json
{ "ops": [
  { "op": "collectionCreate", "name": "大理 2026-10", "kind": "manual" },
  { "op": "collectionAddItems", "collectionId": -1, "items": ["lib-0123456789abcdef", "lib-fedcba9876543210@1.5-4"] },
  { "op": "collectionCreate", "name": "上海发布会", "kind": "smart", "query": { "filters": { "capturedFromMs": 1790000000000, "capturedToMs": 1790020000000 } } },
  { "op": "tagAssign", "name": "产品特写", "assetIds": ["lib-0123456789abcdef", "D:/素材/产品/a.mp4"] },
  { "op": "personMerge", "from": 7, "into": 3 },
  { "op": "personRename", "personId": 3, "name": "张三" }
]}
```

```bash
gtrk library apply library/plan-整理-1117.json --json
```

op 速查（字段名照抄）：`tagAssign {name, assetIds}` · `tagUnassign {tagId, assetIds}` · `tagCreate {name}` · `tagRename {tagId, name}` · `tagMerge {from, into}` · `collectionCreate {name, kind: "manual"|"smart", query?}` · `collectionAddItems {collectionId, items}` · `collectionRename {collectionId, name}` · `personRename {personId, name}` · `personMerge {from, into}` · `personHide {personId, hidden}` · `setRating {assetIds, rating}`（0–5）· `setFlag {assetIds, flag}`（1 选用 / -1 废弃 / 0 清除）· `setNote {assetId, note}`。

- 素材处写引用串（uid / 路径 / 文件 id），标签 / 收藏夹 / 人物处写名字或 id，执行前自动换成 id；任何一条引用对不上，整批不执行、报第几条。
- `collectionId` / `tagId` 写 **`-n`** = 本方案里第 n 个新建的收藏夹 / 标签（`collectionCreate` / `tagCreate`），这样「建收藏夹并放进素材」在一个组里完成。
- 智能收藏夹（`kind: "smart"`）的 `query` 照抄 `events` 输出里每个事件的 `query`。

**⑤ 回报**：做了哪几项、各涉及多少素材，以及改动组 id 与撤销方法——「可以在素材库窗口的『改动历史』里撤销，或在这里点『撤销这轮』（内置 AI）；命令是 `gtrk library undo --group <grp>`」。内置 AI 这一轮对素材库的全部改动都记在这一轮名下，「撤销这轮」会连带撤掉。

## 动磁盘（建文件夹 / 移动 / 改名 / 移到回收站）

用户要「按日期把素材归档到文件夹」「把这些挪到 D:\归档」「重命名成 日期_机型」这类**改动磁盘上的文件**时：

1. 先出计划（只读，不动盘）：把整理要求写成计划文件（工程目录里，如 `library/fs-归档.json`），再 `gtrk library fs plan library/fs-归档.json --json`，拿到计划 id 与预览（改动前后目录树、受影响文件数、被哪些工程引用、冲突与跳过）。
2. 把预览摘要讲给用户：动多少文件、从哪到哪、哪些工程引用了它们（工程不会断链：客户端会提示一键重连）、有没有跳过的。
3. 用户同意后执行：`gtrk library fs apply <计划 id> --json`。内置 AI 执行时宿主**每次都会**弹磁盘整理确认卡（不受本轮任何自动放行影响），用户在卡上点了才真动盘；外部终端 agent 要先得到用户明确同意，再加 `--yes` 执行。
4. 回报结果与撤销入口：`gtrk library fs undo <grp>`、素材库窗口「改动历史」、内置 AI 的「撤销这轮」。

- 删除只会进回收站，**永远不永久删除**；跨盘移动是「复制 → 校验 → 源文件进回收站」。
- **绝不**用任何别的办法移动、改名、删除用户的素材文件——即便看起来更快。素材库要靠自己的记录保住标签、收藏夹和工程引用。
- 这组命令要客户端支持磁盘整理（较新版本）；`gtrk library fs --help` 报不认识就如实告诉用户需要升级即剪客户端。

## 计费

| 动作 | 命令 | 计价 |
|---|---|---|
| 完整理解建索引 | `gtrk library index add <目录> --estimate --json` 先估 | 按抽帧数（`billing_estimate.basis` 写明帧数与视频时长）；已在库里的文件不重复计费 |
| 精细理解 | `gtrk library index describe <素材…> --estimate --json` | 按帧（每个镜头一帧，做过的不算） |
| 台词转写 | `gtrk library index asr <素材…> --estimate --json` | 按分钟（转过的不算） |
| 以图找图 | `gtrk library search --image <图片> --estimate --json` | 按张 |
| 基础索引、检索、以片找片、整理、撤销 | — | 免费 |

- 估价结果在 stdout 末行的 `billing_estimate: {credits, basis}`；不带 `--yes` 又没带 `--estimate` 时命令只估价、退出码 3，什么都不执行。
- 内置 AI：照常写命令（**不要**自己加 `--yes`，会被剥掉）；宿主先估价，超过免确认额度时弹计费确认卡，用户同意后由宿主补 `--yes`。用户拒绝就换办法或说明情况，不要重试同一条。
- 外部终端 agent：把估价讲给用户，得到明确同意后再加 `--yes` 执行。
- 用户只想先能搜文件名、拍摄时间：`index add <目录> --basic`（免费），以后再升级完整理解。
- 建完索引不用等：客户端开着时在后台处理；客户端没开时可加 `--run` 在命令里前台跑完（客户端正在处理时 `--run` 只加作业、提示「客户端正在处理」）。
