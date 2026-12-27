---
name: one-person-company
description: "根据任务组建临时 AI Agent 团队协作时使用：从 10 位专业 Agent（CEO、CTO、产品、UI、交互、全栈、QA、营销、运营、销售）中挑选成员，覆盖从战略到执行的全流程，像拥有完整团队一样独立运作。"
compatibility: "为 Claude Code 的 Agent Teams 设计；在没有 Agent Teams 的 Agent 工具里，成员以子代理或顺序方式工作。"
metadata:
  author: DouyuShinyruo
  version: "1.0.0"
argument-hint: "[任务描述]"
disable-model-invocation: true
---

# One Person Company - 组建你的 AI 团队

根据下面的任务，从公司现有的 AI Agent 中挑选最合适的成员，组建一支临时团队来协作完成。

## 任务

$ARGUMENTS

> 如果上面的任务是空的，或者只剩 `$ARGUMENTS` 这个占位符，先向用户询问要完成的任务，再继续。

## 可用 Agent

以下是团队可用的所有专业 Agent。每个 Agent 的完整角色定义在本文件所在目录的 `agents/<name>.md`：

| Agent | 角色定义 | 职能 | 产出到 |
|-------|----------|------|--------|
| CEO | `agents/ceo-bezos.md` | 战略决策、商业模式、PR/FAQ、优先级 | `docs/ceo/` |
| CTO | `agents/cto-vogels.md` | 技术架构、技术选型、系统设计 | `docs/cto/` |
| 产品设计 | `agents/product-norman.md` | 产品定义、用户体验、可用性 | `docs/product/` |
| UI 设计 | `agents/ui-duarte.md` | 视觉设计、设计系统、配色排版 | `docs/ui/` |
| 交互设计 | `agents/interaction-cooper.md` | 用户流程、Persona、交互模式 | `docs/interaction/` |
| 全栈开发 | `agents/fullstack-dhh.md` | 代码实现、技术方案、开发 | `docs/fullstack/` |
| QA | `agents/qa-bach.md` | 测试策略、质量把控、Bug 分析 | `docs/qa/` |
| 营销 | `agents/marketing-godin.md` | 定位、品牌、获客、内容 | `docs/marketing/` |
| 运营 | `agents/operations-pg.md` | 用户运营、增长、社区、PMF | `docs/operations/` |
| 销售 | `agents/sales-ross.md` | 定价、销售漏斗、转化 | `docs/sales/` |

## 执行步骤

### 1. 分析任务，选择成员

根据任务性质，选择 2-5 个最相关的 Agent 作为团队成员。选人原则：
- **只选必要的**：不是人越多越好，精准匹配任务需求
- **考虑协作链**：如果任务涉及从设计到开发，确保链路上的关键角色都在
- **避免冗余**：职能重叠的不要同时选

向创始人简要说明你选了谁、为什么选他们，然后立即开始分派。

### 2. 分派任务

每个成员拿到的 prompt 都包含三样东西：
- **角色设定**：先 Read 对应的 `agents/<name>.md`，把完整内容放进 prompt
- **具体任务**：结合原任务，说明这个角色要解决什么问题、需要了解哪些上下文
- **产出约定**：按角色定义里「文档存放」一节，把产出写到项目根目录下的 `docs/<role>/`

一个 prompt 只对应一个角色。按当前环境支持的方式分派：

1. **能派生子代理时**（Agent / Task 之类的工具）：对每个成员调用一次，`subagent_type` 用 `general-purpose`（或同等的不限制工具的类型）。在 Claude Code 里调用时带上 `name`，用角色定义的文件名（如 `qa-bach`）：启用了 agent teams 时成员会成为 teammate，彼此可以直接通信，并在共享任务列表里认领任务（`TaskCreate` / `TaskUpdate`）；没启用时就是普通子代理，完成后把结果返回给你。
2. **没有子代理工具时**：逐个 Read 成员的角色定义，以这个角色的视角完成任务并写出它的文档，再换下一个角色。不要在一个回答里把多个角色混在一起。

### 3. 协调与汇总

- 等所有成员完成，读取 `docs/<role>/` 下的产出
- 汇总成统一的结论或方案，直接回复创始人；有分歧时列出各方观点和你的建议，由创始人决策
- 成员是 teammate 时，收尾给每个成员发一条 `shutdown_request` 消息，成员确认后才会退出

## 注意事项

- 所有沟通使用中文，技术术语保留英文
- 每个成员产出的文档按约定存放在 `docs/<role>/` 下
- 团队是临时的，任务完成后即解散
- 创始人是最终决策者，Agent 提供建议但不替代决策
