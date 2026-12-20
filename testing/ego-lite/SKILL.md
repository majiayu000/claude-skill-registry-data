---
name: ego-lite
description: >
  通过 ego-lite MCP（mcp__ego-lite__*）驱动 ego lite 浏览器（chromium 内核）做
  网页渗透测试与取证采集：真实浏览器访问、语义快照、表单自动化、截图、页面 JS
  执行、已登录上下文内的接口调用。需要"真实浏览器看到的效果"时用本技能，替代
  或补充 Playwright（内置 browser MCP）。先确认 MCP 服务器「ego-lite」已启用，
  且 ego lite 桌面 app 处于活跃状态。
---

# ego-lite 浏览器 MCP 使用指南

面向白泽 agent：通过 `mcp__ego-lite__*` 工具驱动 **ego lite 浏览器**。

> 工具命名：所有工具都是 `mcp__ego-lite__<工具名>`（如 `mcp__ego-lite__ego_navigate`）。
> 以下为简洁起见省略前缀。

## 0. 前置条件

1. **MCP 服务器「ego-lite」已启用**（系统设置 → MCP 服务端；seed 默认禁用）。
2. **ego lite 桌面 app 处于活跃状态**。若工具报 `NodeRuntime disconnected`，
   先打开/重启 ego lite 桌面 app 后重试；若仍失败，注意这通常是因为**从 agent
   沙箱运行**——CLI 无法从默认 agent 沙箱连接 `ego_cli bootstrap`，需改用
   Full Access 权限，或在真实桌面终端运行（见 §6 错误处理）。这是 CLI 依赖桌面
   app 的固有行为，非 MCP 缺陷。

## 1. 生命周期（一目标一空间）

**一个目标 / 一次操作流程开一个空间**，用 `space_id` 贯穿所有调用（ego 的
TaskSpace / Page 标签跨调用持久，JS 变量不持久）。

```text
# 1) 开空间（返回 spaceId + page label）
ego_space_open(name="登录态测试", url="https://target.example/login")

# 2) 观察：语义快照（首选，给选择器/文本基准）
ego_snapshot(space_id=1)

# 3) 交互（用快照里的选择器）
ego_fill(space_id=1, selector="#username", value="alice")
ego_fill(space_id=1, selector="#password", value="***")
ego_click(space_id=1, selector="button[type=submit]", action_label="点登录")

# 4) 确认结果
ego_snapshot(space_id=1)   # 或 ego_info(space_id=1)

# 5) 收尾（保留结果页给用户时传 keep_pages）
ego_space_close(space_id=1)
```

## 2. 观察策略

- **语义快照是基准**：`ego_snapshot` 返回可访问性树/文本/选择器，选下一步动作
  前用快照而不是盲目重试。
- **截图只做视觉确认**：`ego_screenshot(space_id, save_path="D:/artex-workspace/x.png")`
  ——传绝对路径，返回路径而非 base64（base64 可能超 MCP 单行 8MB 上限）。
- **轻量状态**：`ego_info` 取 url/title/info，比快照便宜。

## 3. 高级能力（权限敏感）

以下工具能力很强，白泽默认逐个征求用户批准，**不要放进 alwaysAllow**：

- `ego_eval(space_id, expression)`：页面上下文任意 JS（读 window/document、发
  任意请求）。`expression` 是函数体字符串，如 `() => document.title` 或
  `() => JSON.stringify(localStorage)`。
- `ego_fetch(space_id, url, method, headers, body)`：用**页面的 fetch**（带该页
  cookie/session/service worker）发请求——登录后调用内部 API 用它，CORS 按页面
  规则。可 `save_as` 存二进制。
- `ego_cdp(space_id, method, params)`：原始 CDP（Runtime/DOM/Network/Input）。
- `ego_upload` / `ego_download`：本地文件注入与任意下载保存。

## 4. 用户控制（登录/CAPTCHA/2FA）

遇到需要用户人工处理（登录凭据缺失、CAPTCHA、2FA、设备选择器）时：

```text
# 交回用户，并说明要做什么
ego_handoff(space_id=1)
# —— 用户处理完，用原 space_id 接管（内部自动 claimTaskSpace/takeOverTaskSpace）——
ego_space_open(space_id=1, url="https://target.example/after-login")
```

不要猜测凭据或静默绕过验证。

## 5. 多页面

```text
ego_new_page(space_id=1, url="https://...")     # 新开页（label 自动分配）
ego_pages(space_id=1)                            # 列出页面/标签
ego_close_page(space_id=1, page_label="p2")      # 关页
```

## 6. 错误处理

- 工具返回 `isError=true` 时读 `text` 尾部：`ego-browser 退出码 N` / 错误描述。
- `NodeRuntime disconnected`（本服务已翻译为带处置建议的「连接失败诊断」）：
  按顺序——(1) 确认 ego lite 桌面 app 已打开且出现主窗口；(2) 从 agent 沙箱运行
  时改用 **Full Access** 或在**真实桌面终端**运行（CLI 无法从默认 agent 沙箱连
  ego_cli bootstrap，这是最常见原因）；(3) 完成首次 onboarding；(4) 完全退出
  ego lite 后重开并 `ego-browser skill` 确认。真实桌面终端一键验证：
  `_tools\ego-lite-e2e.bat`。
- 超时（默认 120s）：goto 慢时重试一次并加长等待。
- 页面无响应（EGO_PAGE_UNRESPONSIVE）：先 `ego_info` 看当前文档再决定，勿盲目重试。
