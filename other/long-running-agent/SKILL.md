---
name: long-running-agent
description: 跨多会话工程任务的约束系统:增量交付、harness/feature_list.json 与 progress.txt 状态落盘、端到端测试门控(passes:true)、Git 整洁提交与 design-Q 规划衔接。支持单代理与多 worktree 协作(按需加载 MULTI-WORKTREE.md)。
---

> 治理历史见项目仓库本 skill 目录 CHANGELOG.md(仅项目侧持有);有意分叉见本目录 FORK-NOTES.md(无此文件 = 无规则本体级分叉)。

# long-running-agent (长时间运行代理约束系统)

> 基于 Anthropic 文章《Effective harnesses for long-running-agents》提炼；本 skill 为**跨宿主通用工程约束**，不绑定单一编码工具，上下文压缩与代理协作均走抽象机制。

## 1. 解决什么问题

跨多个上下文窗口时，AI 代理容易：一次性做太多留半成品、过早宣布完成、未跑端到端测试就标 `passes: true`、会话切换后失忆。核心对策四条：**增量工作**（单 worktree 一次一个功能）、**清晰工件**（写进磁盘不靠记忆）、**整洁状态**（随时可合并）、**端到端验证**（全过才标完成）。

## 2. 项目文件与落盘规范

```
project/
├── harness/
│   ├── feature_list.json      # 功能需求与验收状态
│   └── progress.txt           # 会话进度记录(最新在顶部)
├── src/
├── tests/
└── .git/
```

<!-- compat: 兼容读旧路径 .claude/feature_list.json 与 .claude/claude-progress.txt (若旧目录已存在可原地续写,新项目一律落 harness/) -->

- **不再使用初始化脚本**（不生成 `init.sh` / `init.bat`），环境启动复用项目既有工具链（README / Makefile / build 脚本）。

## 3. 功能列表与进度文件规范

### `feature_list.json` 字段说明

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 功能唯一标识符（如 `FEAT-001`，完整 JSON 示例见 [MULTI-WORKTREE.md](./MULTI-WORKTREE.md)） |
| `category` | string | `functional` / `ui` / `api` / `performance` / `security` |
| `priority` | string | `high` / `medium` / `low` |
| `description` | string | 清晰的功能描述 |
| `steps` | array | 端到端验证步骤 |
| `passes` | boolean | 仅当全部测试通过才可置 `true` |
| `last_tested` | string | 最后测试时间戳（ISO 8601） |
| `notes` | string | 备注或已知问题 |

### `progress.txt` 顶部追加格式

新会话记录写到文件**顶部**（最新在上），包含：`SESSION` 编号、`时间`(ISO 8601)、`完成的任务`、`修改的文件`、`Git 提交`、`遇到的问题`、`下一步计划`。

## 4. 会话启动与上下文重建(单一流程)

首会话与后续会话共用同一启动清单（仅当 `feature_list.json` 尚不存在时先执行初始化提取与首提交）：

1. **确认工作目录**：`pwd` 核对当前工作区，只在该目录编辑。
2. **从落盘文件重建上下文**（不依赖会话记忆）：
   - 先读 `harness/progress.txt`（或 compat 旧路径）、`git log --oneline -10` 与 `feature_list.json`；
   - **有 design-Q 产物（LN 制）**：读 `L0-vision-*` 与各层文档及 `harness/questionnaires/archive/` 归档问卷。**feature 反推规则**：从最低**构建语义层**（如 `L2-build` 或自声明构建层）拆分反推；单层交付时从 L0 可验证验收条目反推（旧 `VISION/HLD/LLD` 为别名兼容；文件分层以 `doctor-harness` 的 `HARNESS-RULES.md` 为准）。
3. **验证基础环境**：用项目既有工具链启动并跑基础测试，发现基线异常优先修复。
4. **选功能并增量实现**：选最高优先级且 `passes: false` 的一项，写代码与测试并跑端到端验证。
5. **更新状态并提交**：全过才置 `passes: true`，更新 `progress.txt` 顶部并按项目约定提交。

### 上下文压缩与跨设计衔接

- **上下文恢复**：当前会话可能触发压缩或重开——`执行宿主上下文压缩机制,或新开会话直接从落盘文件重建上下文`，磁盘文件始终是唯一事实源。
- **规划段先行与实现停点闸门**：`design-questionnaire` 收尾经 `grill-questionnaire` 后衔接本 skill 时，**只先跑规划段**（反推 `feature_list.json` 落盘，不动实现代码）；若用户选择多线程，则转入**准备模式**。规划完成后**必须停顿**，调用宿主结构化提问能力（无则编号纯文本列选项 + 逃生舱）询问实现衔接：
  `① 本会话继续实现` / `② 执行宿主上下文压缩后继续` / `③ 新会话实现（★推荐，上下文最干净）` / `④ 暂不衔接`。
- **多线程 load 触发**：仅当用户明确选择多 worktree 并行（准备模式或执行模式）时，**加载 [MULTI-WORKTREE.md](./MULTI-WORKTREE.md)**。

## 5. 增量纪律、提交与触发契约

- **单 worktree 一次一个功能**：禁止同时半成品堆积或跳过失败测试；多 worktree 并行必须在人类批准的任务包边界内执行（见 [MULTI-WORKTREE.md](./MULTI-WORKTREE.md)）。
- **代码整洁与提交规范**：每会话结束须保持代码可读、测试全过、处于可合并状态。提交格式**优先遵循项目主入口文档约定**（如 `AGENTS.md` / contributing guide）；无约定时默认 `<type>(<scope>): <description>`（`feat`/`fix`/`refactor`/`test`/`docs`/`chore`）。
- **触发契约**：`grill-questionnaire` 被拒绝后紧接提议、接受时压测完再提议；用户拒绝衔接后实现期不再自动重复打扰，但随时可手动唤起（上下文丢失不影响手动重建）。

## 6. 端到端测试门控与禁止行为

执行顺序：实现功能 → 补测试 → 跑单元+集成/端到端 → 必要时手验 → 全过才设 `passes: true`；任一失败保留 `passes: false` 并记 `notes`。**第一性原理排障铁律**：遇到测试失败、回归或环境异常时，必须从第一性原理出发顺着因果链定位最底层的机制断层并修复根因；严禁只掩盖表象症状、硬编码绕过或弱化测试断言凑绿。

| 禁止行为 | 原因 |
|---|---|
| 删除或弱化验证 `steps` | 掩盖功能缺失或回归 |
| 未测即标 `passes: true` | 污染机器功能状态真值 |
| 跳过失败测试直接提交 | 留下隐蔽故障 |
| 擅自删减 `feature_list` 条目 | 丢失既定需求范围 |
| 单 worktree 同时改多个功能 | 导致跨功能半成品难以回滚 |

失败模式排查表与代码回退步骤见 **[MULTI-WORKTREE.md](./MULTI-WORKTREE.md) §3**。

## 7. 快速检查与治理收尾(按三档裁剪)

- **启动快查**：`pwd` → 读 `progress.txt` → 读 `feature_list.json` → 读设计文档(若有) → `git log -10` → 跑基线测试 → 选 1 项未完成功能。
- **收尾快查**：测试全过 → 代码整洁 → 更新 `feature_list.json` → 写 `progress.txt` 顶部 → Git 提交 → 向人汇报。

### 治理收尾固定项(按治理档位三档裁剪)

| 治理档位 | 收尾要求 |
|---|---|
| **严格档** | 全量执行：① `TODO.md` 对应项勾销 ② 根 `CHANGELOG.md`(对外可感知变更)与 `STATUS-LOG.md` 追加 ③ skill 自身 `CHANGELOG.md`(若有改) ④ `project-state` 状态机同步(更新树节点与产物登记;`feature_list.json` 与 `progress.txt` 保持兼容) |
| **标准档** | 保留 `feature_list.json`、`progress.txt` 与 `TODO.md` / 根 `CHANGELOG.md` 更新；跳过 `STATUS-LOG.md` 与强制状态机登记 |
| **轻量档** | `feature_list.json` 与 `progress.txt` 按任务体积可选；跳过 `STATUS-LOG.md`、skill `CHANGELOG.md` 与状态机登记 |

### 强制执行

- 绝不跳过会话启动重建流程；
- 绝不在单 worktree 会话内同时处理多个功能；
- 绝不未测先标 `passes: true`；
- 绝不留不整洁的代码状态，始终为下一会话留下清晰落盘工件。
