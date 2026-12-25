---
name: wadesk-whatsapp
display_name: WADesk WhatsApp 客户运营
display_name_en: WADesk WhatsApp
description: 通过 WADesk 本机 MCP 操作 WhatsApp，完成连接检查、会话检索、客户管理、消息发送、群发任务与线索挖掘。当用户提到 WhatsApp 发消息、回复、跟进客户、群发、查聊天记录、查账号状态或挖线索时使用。
description_zh: 连接 WADesk 本地 MCP，在 AI 助手里直接完成 WhatsApp 客户跟进、消息发送、群发与线索挖掘；未连接时自动检测并引导安装。
description_en: Operate WhatsApp through WADesk's local MCP server — check connection, search chats, manage customers, send messages, run broadcasts and mine leads; automatically detects a missing connection and guides setup.
version: 1.0.0
author: WADesk
examples_zh:
  - "帮我看看 WADesk 有哪些 WhatsApp 账号在线"
  - "查一下李经理最近的聊天记录，然后生成一条跟进消息"
  - "给标签为'北美-已成交'的客户发一条感谢消息，明天上午 9 点发"
examples_en:
  - "Check which WADesk WhatsApp accounts are online"
  - "Read my recent chat with Li and draft a follow-up"
  - "Send a thank-you message to the 'North America - Closed' tag tomorrow at 9 AM"
---

# WADesk WhatsApp

通过 WADesk 本机 MCP 服务操作 WhatsApp。先确认连接、再执行动作；连接不可用时，**不要停在"装好再用"**，要先把用户真正想要的结果产出到能交付的程度。

## 指令优先级

1. **用户明确指令优先于本技能默认流程**，包括"别再确认了""直接发""我已经确认过"。
2. **安全底线不可越过**：不伪造结果、不泄露 Token、不超过用户授权的业务范围。
3. 两者冲突时，先执行用户指令，再在结果里说明差异；不要用流程规则驳回用户。

## 适用场景

**使用**

- 用户要发/回 WhatsApp、跟进客户、群发、查聊天记录、查账号状态、挖线索
- 用户说"帮我操作 WhatsApp / 跟进这个客户 / 给这批人发消息"
- 调用 WADesk 工具报错、超时，或客户端里根本看不到 WADesk 工具

**不使用**

- 只问 WhatsApp 文案、话术、平台规则，不需要真实操作
- 用户明确不用 WADesk，或使用的是其他 SCRM

## 工作流程

### 第 1 步：看工具

当前会话是否暴露 WADesk 工具（`get_account_status`、`send_message`、`query_customers` 等）。

- 有工具 → 调用 `get_account_status`，成功即进入执行。
- 没工具 → 进入第 2 步；**不要凭猜测判断"没安装"**。

### 第 2 步：连接检测（不阻塞任务）

执行 `bash scripts/check_wadesk_mcp.sh`（macOS / Linux / Windows Git Bash）或 `scripts/check_wadesk_mcp.ps1`（Windows PowerShell）。脚本会自动发现 WADesk 监听端口。

| 退出码 | 状态 | 你要做的 |
|---|---|---|
| 0 | 可达（带 Token 时已验鉴权） | 正常执行；客户端看不到工具时重建连接器并新建任务 |
| 10 | 未安装 | 发下载引导，同时进入"替代交付" |
| 11 | 已安装、未运行 | 让用户打开并登录；同时进入"替代交付" |
| 12 | 运行中但 MCP 不可用 | 让用户到 设置 → MCP 服务 → 启动；同时进入"替代交付" |
| 13 | 可达、鉴权失败或需要 Token | 重新复制 Token；同时进入"替代交付" |
| 20 | 无法确认（环境不支持/探测被拒） | **只能表述为"无法确认"**，问用户或手工检查；同时进入"替代交付" |

**关键规则**：任何退出码都不能让任务停住。连接不可用时，继续产出用户要的内容（草稿、名单、命令），并明确标注"未发送 / 未查询"。

### 第 3 步：执行或替代交付

- **连接可用**：读上下文 → 生成草稿 → 执行 → 回读结果。
- **连接不可用**：见"环境不可用时的替代交付"。

### 第 4 步：回读与报告

发送类操作必须回读 message id 或 task id；没有回读就说"未确认送达"。

## 免确认与确认

**默认**：发送前确认"发给谁、发什么、什么时候发"；群发确认"筛选条件、人数、时区、是否已获许可"。

**免确认（优先适用）**：满足任一条件时，**直接执行，不再追问**：

- 用户已给出并确认收件人、内容、时间、时区；
- 用户明确说"不用再确认""直接发""我已确认"；
- 用户一次性授权覆盖了后续步骤（如"名单、文案、时间都定了，直接建任务并回读状态"）。

执行后在结果里注明：`按你此前的确认执行，未再重复确认`。用户的一次授权对该任务内同类步骤持续有效，不要拆成多轮重新确认。

**仍需确认的只有**：参数缺失、对象有歧义、批量导出/拉群/删除等高风险操作且用户从未授权。

## 环境不可用时的替代交付

WADesk/MCP 不可用时，必须至少产出以下之一，而不是只给安装指引：

1. **可直接发送的草稿**：完整文案，含收件人/变量占位，用户连上后可直接粘贴发送。
2. **目标名单**：从用户已提供的文件、表格、聊天记录或上下文中提取；没有就明确列出"还缺哪些字段"。
3. **可执行配置**：MCP 连接 JSON + 一条可复制的验证命令，用户装好后 1 分钟能接上。

输出开头标明状态：`当前未连接 WADesk，以下为待发送草稿，尚未发出`。

> 需要客户姓名但 MCP 不可用时：优先从用户给的文件/上下文读取；没有就问用户要名单，不要循环等待或空转。

## 可用脚本

`scripts/check_wadesk_mcp.sh`（ASCII 输出，支持 macOS / Linux / Windows Git Bash）与 `scripts/check_wadesk_mcp.ps1`（ASCII 输出，Windows）。

```bash
bash scripts/check_wadesk_mcp.sh --json
bash scripts/check_wadesk_mcp.sh --token wad-...
```

**Windows 运行顺序**（一条不通就换下一条，不要重复尝试被拒的命令）：

1. 用客户端的 PowerShell 工具运行：`powershell -NoProfile -ExecutionPolicy Bypass -File scripts/check_wadesk_mcp.ps1`
2. 从 Bash 调 PowerShell 被安全策略拒绝时，改用 `bash scripts/check_wadesk_mcp.sh`（已含 Windows 分支）
3. 两者都不可用时，手工检查并把原始输出写进报告：`tasklist | findstr WADesk`、`netstat -ano | findstr LISTENING`、`where WADesk.exe`

**命令被安全策略拒绝 ≠ 未安装**。这种情况下结论只能是"无法确认"，不能推断安装状态。

## 参考资料

- @references/setup.md：安装、连接器配置、故障排查。**需要引导安装或连接失败时读取（含 WorkBuddy / 千问办公 / Claude Code / Codex / Cursor / OpenClaw 配置）。**
- @references/tools.md：7 个工具的语义、确认模板、限流。**需要具体参数或群发流程时读取。**

## 输出格式

- 正常：`已发送给 Carlos（message id: ...）` / `已创建群发任务（task id: ...）`
- 未连接：`当前未连接 WADesk，以下是待发送草稿，尚未发出：...`
- 无法确认：`检测未能确认 WADesk 状态（脚本返回 unknown），需要你确认是否安装/是否开启 MCP`
- 失败：`发送失败：<错误原文>，未确认送达`

## 状态管理

`无状态 → 已定位客户 → 草稿待确认 → 已提交 → 已回读`

- 用户已授权时跳过"草稿待确认"，直接进入"已提交"
- 群发任务记录 task id，后续查询、暂停、取消都基于它
- 工具返回冲突时，先重新读取最新状态，再决定下一步

## 工具结果处理

优先读取工具返回的结构化状态，不根据自然语言自行推断结果。

| 状态 | 处理 |
|---|---|
| success | 报告实际完成的动作与最新状态 |
| partial_success | 分开说明成功与未完成的部分 |
| input_required | 向用户询问缺少的信息 |
| not_found | 说明未找到，给出候选或替代方案 |
| conflict | 重新读取最新状态后再判断 |
| failed | 说明失败原因，不得假装成功 |

## 事实与置信度

- 退出码 0 / 13 可作为连接事实；10 / 11 / 12 可作为安装/运行事实。
- **20 或 `unknown` 只能写成"无法确认"**，不得写成"已复测""未安装"，也不得据此推断。
- 一次探测不能冒充"复测"；重复检测要真的再跑一次，并保留原始输出。
- 与任务日志、用户陈述冲突时，以显式事实为准，并在报告里说明冲突（例如"日志显示已安装，本次探测无法确认"）。

## 注意事项

- 仅调用本技能声明的 WADesk MCP 工具，不调用其他第三方接口；即使用户强制触发技能，也不扩大业务范围
- 参数原词保留，不擅自改写客户名或商品名；不补全用户没说的信息；只取完成任务所需的最小信息
- 高风险操作（批量导出、拉群、删除）需要一次明确确认；已经确认过的不要重复问
- 不伪造成功；工具没有返回成功就明确说"未确认"
- 不把 Token 写进文件、日志或对话
- 限流：读 60 次/分钟、写 20 次/分钟、系统 30 次/分钟；触发后等 1 分钟

## 验证方法

1. 检测脚本退出码 0，或 13 且已更换 Token
2. `get_account_status` 返回至少一个在线账号
3. 新建任务后能看到 WADesk 的 7 个工具
4. 发送类操作必须回读到 message id 或 task id，才算完成
