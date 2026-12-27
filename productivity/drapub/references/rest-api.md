# DraPub REST API（Agent 可用部分）

所有请求：

```bash
BASE="${DRAPUB_API_BASE_URL:-https://api.drapub.com}"
AUTH="Authorization: Bearer $DRAPUB_API_KEY"   # 也可用 -H "X-API-Key: $DRAPUB_API_KEY"
```

响应是 JSON 信封：知识库类接口为 `{"success": true, "data": ...}`，产品类接口为 `{"ok": true, "data": ...}`。先判断 HTTP 状态和信封，再读 `data`。

API Key 只能访问为它声明过的接口；越权一律 `403`。Key 绑定一个空间，不能用 `X-Tenant-ID` 切换。

## 知识库

列出知识库：

```bash
curl -sS "$BASE/v1/knowledge-bases" -H "$AUTH"
```

单个知识库详情：`GET /v1/knowledge-bases/{kb_id}`。

## 检索

混合检索（向量 + 关键词），不调用模型、不计费：

```bash
curl -sS -X POST "$BASE/v1/knowledge-search" -H "$AUTH" -H "content-type: application/json" \
  --data '{"query":"小红书标题怎么写","knowledge_base_ids":["<kb_id>"],"match_count":8}'
```

请求字段：

| 字段 | 说明 |
|---|---|
| `query` | 必填，检索文本 |
| `knowledge_base_ids` | 知识库 id 数组；省略时用 Key 可见的范围 |
| `knowledge_ids` | 只在这些文档内检索 |
| `match_count` | 返回条数 |
| `vector_threshold` / `keyword_threshold` | 相似度下限 |
| `disable_vector_match` / `disable_keywords_match` | 只用一种召回 |

`data` 是片段数组，常用字段：`content`、`knowledge_id`、`knowledge_title`、`chunk_index`、`score`。引用时用 `knowledge_title` + `knowledge_id`。

按标题/文件名找文档（跨知识库）：

```bash
curl -sS "$BASE/v1/knowledge/search?keyword=选题&limit=20" -H "$AUTH"
```

## 文档

列出知识库里的文档（分页）：

```bash
curl -sS "$BASE/v1/knowledge-bases/<kb_id>/knowledge?page=1&page_size=50&keyword=标题词" -H "$AUTH"
```

可选筛选：`keyword`、`file_type`、`parse_status`、`tag_ids`（逗号分隔）、`sort_by`、`sort_order`。

文档元数据：`GET /v1/knowledge/{knowledge_id}`。

读取全文：按分块分页读取后按 `chunk_index` 拼接：

```bash
curl -sS "$BASE/v1/chunks/<knowledge_id>?page=1&page_size=200" -H "$AUTH"
```

响应含 `data`（分块数组）和 `total`；`page_size` 最大 1000。单个分块：`GET /v1/chunks/by-id/{chunk_id}`。

原文件预览：`GET /v1/knowledge/{knowledge_id}/preview`（二进制，只在确实需要原始格式时用）。

## 空间技能

```bash
curl -sS "$BASE/v1/client-console/skills" -H "$AUTH"              # 列表
curl -sS "$BASE/v1/skills/by-key/<skillKey>" -H "$AUTH"           # 完整指令
```

列表项字段：`skillKey`、`name`、`description`、`scope`（official/custom）、`enabled`。只用 `enabled` 为 true 的技能。详情的 `instructions` 是主方法，`resources` 是附带文件。用法见 [skills.md](skills.md)。

## IP 定位

```bash
curl -sS "$BASE/v1/ip-profiles" -H "$AUTH"            # data.items：IP 档案列表
curl -sS "$BASE/v1/ip-profiles/<profile_id>" -H "$AUTH" # data.profile
```

字段：`name`、`positioning`（定位）、`audience`（受众）、`voice`（语气）、`details`（规范、禁区、栏目等）。

## 生成式问答

带引用的综合答案走 MCP 的 `ask` 工具（`scripts/drapub.mjs ask` 已封装）：它会创建 DraPub 会话并调用模型，**消耗用户额度**，只在用户要现成答案时使用，不要循环重试。

## 状态码

| 状态 | 含义 | 处理 |
|---|---|---|
| 401 | Key 缺失、无效、过期或被吊销 | 让用户在 DraPub 设置里重新创建 |
| 403 | Key 能力或知识库范围不允许 | 让用户调整 Key 范围；不要换接口绕过 |
| 404 | id 不存在或不在 Key 范围内 | 先 list 再用返回的 id |
| 429 | 限流 | 退避后重试一次 |
| 5xx | 服务端暂时错误 | 稍后重试一次，仍失败就告诉用户 |
