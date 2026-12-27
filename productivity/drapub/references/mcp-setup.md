# 用 MCP 连接 DraPub

DraPub 提供 Streamable HTTP MCP 服务：

- URL：`https://api.drapub.com/v1/mcp`
- 鉴权：`Authorization: Bearer $DRAPUB_API_KEY`

配置时**引用环境变量**，不要把 Key 明文写进项目里的配置文件（例如仓库里的 `.mcp.json`、`.cursor/mcp.json`）。如果宿主只支持明文，就写进用户级配置（家目录），不要写进项目目录。

## Claude Code

```bash
claude mcp add --transport http drapub https://api.drapub.com/v1/mcp \
  --scope user --header "Authorization: Bearer ${DRAPUB_API_KEY}"
```

`--scope user` 把配置存到用户级，不进项目仓库。检查：`claude mcp list`。

## Codex

`~/.codex/config.toml`：

```toml
[mcp_servers.drapub]
url = "https://api.drapub.com/v1/mcp"
bearer_token_env_var = "DRAPUB_API_KEY"
```

Codex 运行时从环境变量读取 Key。较老的 Codex 版本若不支持远程 MCP，就直接用 `scripts/drapub.mjs`。

## Cursor

`~/.cursor/mcp.json`（用户级）：

```json
{
  "mcpServers": {
    "drapub": {
      "url": "https://api.drapub.com/v1/mcp",
      "headers": { "Authorization": "Bearer ${env:DRAPUB_API_KEY}" }
    }
  }
}
```

## 其他 MCP 客户端

任何支持 Streamable HTTP 和自定义请求头的客户端都可以：URL 同上，加 `Authorization: Bearer <key>`（或 `X-API-Key: <key>`）。只支持 stdio 的客户端可用 `npx mcp-remote https://api.drapub.com/v1/mcp --header "Authorization: Bearer ${DRAPUB_API_KEY}"` 桥接。

## 工具

| 工具 | 作用 |
|---|---|
| `list_knowledge_bases` | 列出 Key 可见的知识库（先调它拿 id） |
| `search_knowledge` | 语义 + 关键词混合检索 |
| `grep_chunks` | 精确关键词匹配 |
| `list_documents` | 列出知识库里的文档 |
| `read_document` | 读整篇文档 |
| `ask` | 生成带引用的答案（消耗额度） |
| `wiki_index` / `wiki_search` / `wiki_read_page` | 浏览知识库生成的 Wiki |
| `list_skills` | 列出空间技能 |
| `get_skill` | 取回某个技能的完整指令（参数 `skill_key`） |
| `get_ip_profile` | 读取 IP 定位（参数 `profile_id` 可省略） |

用 API Key 连接的 MCP 不提供写工具（新增、修改、删除文档）。工具只接受原始 id，名称要先通过 list 类工具解析。
