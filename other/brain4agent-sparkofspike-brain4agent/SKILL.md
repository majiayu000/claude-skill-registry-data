---
name: brain4agent
description: 存取 agent 的长期工作记忆——项目上下文、决策、踩过的坑。用户问「之前/上次/记得/为什么这么定」类问题，或要求记住某个结论时使用。中文优先、零模型、单文件 SQLite。不用于通用知识问答，不联网检索。
---

# Brain4Agent 长期记忆

一个本地记忆库：把对话轮次存进单个 SQLite 文件，按会话检索。检索走 BM25，
核心路径**不调用任何模型**，因此没有 API key、没有冷启动、单次查询毫秒级。

## 何时用

- 用户问「之前那个 bug」「上次说的部署目录是什么」——**先查记忆再回答**。
- **动手改一个文件、或开始一个新任务之前**——先查一次这个目录/模块的历史，
  很多「为什么这么写」的答案在里面，而用户不会主动问。
- 用户说「记住这个」「记一下」——存进去。
- 用户问「为什么当初这么决定」——查记忆里的决策记录。

**不要**用它存通用知识、网页内容、或者用户没提过的东西。它只记这台机器上
发生过的事。

## 先确认可用

```sh
python -c "import brain4agent; print(brain4agent.__version__)"
```

导入失败说明没装。从仓库根目录装：

```sh
pip install -e ".[precise]"
```

`precise` extra 会带上 jieba 词典，检索 hit@1 从 0.875 提到 0.950（屏蔽 jieba
实测 0.8750，装齐后 0.9500）。
不装也能用，只是精度低一些。

## 命令

数据库路径由 `BRAIN4AGENT_DB` 或 `--db` 指定；**同一次任务里要保持一致**，
用同一个文件。

```sh
# 存一问一答（存成一个会话）
brain4agent --db <db> exchange "用户问的" "assistant 答的"

# 存单条
brain4agent --db <db> add "内容" --session <id> --role user

# 存一个「早于你得知时点」就成立的事实（--known-from 记你何时才知道）
brain4agent --db <db> add "staging 换了机器" --valid-from 2026-01-15 \
    --known-from 2026-02-01

# 检索（-k 返回几个会话）
brain4agent --db <db> search "查询" -k 3

# 按时间问：那一刻世界是什么样，那一刻库里相信什么
brain4agent --db <db> search "查询" --as-of 2026-03-01 --known-as-of 2026-03-01

# 主动回忆：读 stdin 的提示词，输出可直接注入上下文的相关记忆
# 没有相关内容时**什么都不输出**——这是常态，不要把它当失败
brain4agent --db <db> recall-context -k 3 < prompt.txt

# 统计 / 列出会话 / 删会话 / 只留最近 N 个
brain4agent --db <db> stats
brain4agent --db <db> sessions
brain4agent --db <db> forget <session_id>
brain4agent --db <db> prune --keep 100

# 权重：抬一条、侵蚀其余、删掉跌到阈值以下的
# 最后一条默认是空跑，加 --apply 才真删；一次删过半库会被拒绝
brain4agent --db <db> reinforce <memory_id>
brain4agent --db <db> decay --factor 0.95
brain4agent --db <db> prune-by-weight --floor 0.05

# 重复：谁在反复说同一句话（只报不合并）
# 每组带条数和会话数，--min-size 调最小条数
brain4agent --db <db> duplicates

# 批量导入 JSONL（每行一个对象，content 必填）
brain4agent --db <db> import conversations.jsonl
```

`python -m brain4agent ...` 与上面的 `brain4agent ...` 等价。

## 读结果：`corpus_missing` 比分数重要

`search` 输出里的两个缺失信号含义不同，**不要混用**：

- **`corpus has no:`** —— 问题里的词，整份语料都没有。这是**事实**，
  不是猜测。看到它基本可以判断「没记过这件事」。
- **`this session lacks:`** —— 这条会话没有这个词。只说明这条不匹配，
  **不代表**没记过。

```
1 sessions for '杭州测试机上装的是什么数据库'
  corpus has no: 数据库, 机上          <- 整个库里没有「数据库」这个词
  [ 4.81 cov=0.28] c060a5294037  session lacks: 数据库, 机上
```

`coverage` 是这条会话覆盖了问题多少内容，只用来排序，**不要**当置信度阈值。

## 它的边界（实测过，别指望更多）

- **同主题、不同事实的会话无法区分。** 库里如果有三段「根因在 X 文件」的对话，
  问「根因在哪」，它分不清你指哪个。这类问题要靠上下文说明具体是哪次，
  比如「keywords.py 那次」。
- **答案里没有具体值的题，检索帮不上忙。** 问「当时怎么处理的」，答案是
  「改了一行」这种，词面上区分不出来。
- **所以：返回多个结果时，读前三个，不要只看第一个。**

这些限制的完整数据在仓库的 `docs/decisions.md`，D-020 与 D-021。

## 供 agent 直接调用（MCP）

不需要 CLI 时可以配成 MCP server，一共十个工具：

- `b4a_remember` —— 存一轮对话，返回 session id；`valid_from` / `known_from`
  分别是「何时为真」与「何时得知」。`writer` 是你自己的 agent 名（默认按你署名的名字填），
  供多 agent 共用的库分辨每条记忆是谁写的。
- `b4a_recall` —— 检索；`as_of` 问那一刻是否成立，`known_as_of` 问那一刻
  是否已被相信，两者同时给出则要求既为真、也已被知道。`writers` 可只留指定
  agent 写的记忆（精确匹配 writer 列）。
- `b4a_ask` —— 检索并直接作答，要 `BRAIN4AGENT_LLM_KEY`，没配就明说没模型。
- `b4a_session` —— 按 id 读一整条会话。
- `b4a_supersede` —— 把一个旧记忆指向它的更正；`valid_to` / `known_to` 可在
  事实比记录更早改变时显式指定。
- `b4a_unsupersede` —— 撤销那条替代链接。
- `b4a_stats` —— 轮/会话/词计数，用来确认连的是哪个文件；另带一行 `writers:`
  按写入者统计（无名行算作 `(unnamed)`）。
- `b4a_reinforce` —— 抬一条记忆的权重（一步 +0.03），只收 `memory_id`。
  server 环境里设 `BRAIN4AGENT_REINFORCE=1` 时，检索自己会调它 —— 权重
  才会跟着「实际被用过的记忆」变化，而不是永远停在 0.5。
- `b4a_forget_decayed` —— 按 `factor`（默认 0.95）乘一遍权重，跳过检索
  返回过的记忆，然后数一数或删掉跌到 `floor` 以下的。**不加 `apply: true`
  就是空跑**，只报告会删几条。三道守卫的存在理由是：默认 0.5 的权重按 0.95
  叠下去，第 45 次正好跌到 0.05 —— 44 次删 0 条，45 次删光整个库（D-055）。
  所以一次删超过 `max_fraction`（0.5）就拒绝（CLI 用 `--force` 才是故意
  绕过），且库不足 10 条时守卫停用，免得「只有 1 条」被判成删了 100%。
  这是权重侵蚀式的遗忘，不是归并：不合并、不摘要（D-056）。
- `b4a_duplicates` —— 说同一句话的记忆分组，每组带条数与会话数（`min_size`
  默认 2）。**只报不合并**：两行字一字不差也可能是不同项目的事，合不合由你
  定（D-028）。真实库 2999 行里 1013 行（33.8%）落在 45 组，最大一组 140 条；
  相似度聚类只多捞 36 行，精确文本分组已是重复能支撑的全部（D-057）。
- `b4a_grave` —— 删掉了什么，按时间倒序，带原因与时间戳。所有删除路径都在
  删之前把整行归档，所以这是事后查「那次 prune 到底拿走了什么」的入口。
- `b4a_restore` —— 把删掉的记忆放回去，`session_id` 与 `memory_id` 二选一。
  行带着原 id、权重、访问次数和标签回来，所以恢复的是同一条记忆，而不是一条
  需要重新积累历史的副本（D-060）。
- `b4a_compact` —— 回收删除后残留的磁盘空间。删行不会缩小 SQLite 文件，WAL 模式下
  删除还会堆在日志里，所以 prune 过的库可能比 prune 之前更大。报告前后字节与
  回收量，**不带 `apply` 就是空跑**（D-063）。

```json
{"mcpServers": {"brain4agent": {
    "command": "python",
    "args": ["-m", "brain4agent.mcp_server"],
    "env": {"BRAIN4AGENT_DB": "/path/to/brain.db"}
}}}
```

`b4a_` 前缀是刻意的：`remember`、`recall` 这类名字会和别的记忆服务撞车。

## 回答用户时

查到东西就**引用具体内容**，别只说「我记得有这件事」。查到 `corpus has no`
就直说「没有记录过 X」，不要把「没找到」说成「没有」——这两者对用户是不同的。
