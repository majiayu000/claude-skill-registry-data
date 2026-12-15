---
name: grill-with-docs
description: One-by-one deep-dive for dependency-chained, unformed decisions. Default codebase-bound mode updates glossary/ADR/OD inline; general mode runs zero-trace dialogue; escape hatch triggers reversible de-risking.
---

> 治理历史见项目仓库本 skill 目录 CHANGELOG.md(仅项目侧持有);有意分叉见本目录 FORK-NOTES.md(无此文件 = 无规则本体级分叉)。

<what-to-do>

Interview the user relentlessly about every aspect of a plan until shared understanding is reached. Walk down each branch of the design tree, resolving decision dependencies one-by-one and recommending an answer for every question.

## 模式:绑库(默认)/ 通用(承载 grill 生态位)

本 skill 默认**绑库模式**（对照代码库领域模型并实时沉淀 `CONTEXT.md` / `harness/adr/` / `OPEN-DECISIONS.md`）。当问题属**通用型**（跨项目决策、未建仓构想、纯逻辑推演或方法论元问题）时，切换到**通用模式**：

- **可操作判别**：答案是否依赖特定代码库的领域模型、术语或代码实现？**否 → 通用模式**；依赖代码事实（如「字段可否为空」「模块职责」）→ **必须绑库**。
- **通用模式行为**：不探索代码库、不建词汇表、不自动写入项目文档——纯对话零留痕；仅在用户明确要求落盘时，遵用户全局目录约定（如生成件入 `` `~/scratch/` ``、笔记入 `` `~/notes/` ``）写入，提问与降风险方法论完全一致。
- **误判兜底**：
  1. **入口确认**：判为通用或命中「通用问题 / 不绑库 / 别写文件 / 纯逻辑」时，调用宿主结构化提问能力确认一次（无则用编号纯文本列出选项并附逃生舱，停顿等待用户回复）：「走通用模式（零留痕）？」，防止静默丢文件或误建档。
  2. **中途切回**：若过程中发现需查对代码库事实，主动提议切回绑库模式。
- **零留痕边界**：通用模式下出现值得跨会话保留的**可复用决策**时，问一次「这个决策值得落盘吗？」，由人拍板。

## 中途相变:发现批量性 → 转问卷

深钻中若识别出一批**可离线作答的独立确认点**（依赖链浅、无需即时反馈），调用宿主结构化提问能力提议转 `grill-questionnaire` 批量压测——**AI 提议、人拍板**；已结晶结论先行落盘再由 `grill-questionnaire` 复压。

## How to ask questions

For EVERY question, invoke the host's structured-questioning primitive (or list numbered plain-text options with an escape hatch and wait for user reply). See [EXAMPLES.md](./EXAMPLES.md) for option templates and prompt formatting guidelines.

- **Clear candidate answers**: Offer 2–4 concise options, placing `(Recommended)` first when preferred, plus a free-text/custom path.
- **Open-ended questions**: Offer 2–3 thinking-direction options plus free-text entry.
- **Mandatory escape hatch**: Append as the final option on EVERY question so uncertain users never have to invent an exit:
  - **label**: `"🤔 Can't decide — defer/de-risk"` (Chinese: `"🤔 我定不了 → 推迟/降风险"`)
  - **description**: `"I don't have the knowledge/experience to pick now — defer it or pick something reversible, don't force me to commit."`
- **Free-text uncertainty triggers**: Treat `"我不知道"`, `"你决定"`, `"不确定"`, `"推迟"`, `"不清楚"`, `"看你"`, `"难说"` (and `"I don't know"`, `"not sure"`, `"you decide"`, `"defer"`, `"depends"`) as firing the escape hatch. Never re-ask the same question; enter the de-risk protocol below.
- **D0 问题重定义与第一性原理前置检视（首问必做）**：不默认用户提出的初始问题定义就是正确的；发出第 1 问前，先从第一性原理分析用户真正想解决的底层需求，判断是否把表象症状误认为根本原因、或把预设手段误认为目标（XY Problem）。若存在更值得解决的本质问题或减法解法，在首问中直接并列指出供人拍板（挑战问题前提属 AI 受托义务，最终选择权仍在人）。
- **Workflow**: Ask ONE question at a time and wait for the answer → process response → update `CONTEXT.md` / propose ADR / log `OPEN-DECISIONS.md` inline → ask next question. Always check the codebase directly instead of asking facts that can be verified from files.

## When the user can't decide — the de-risk protocol

Do NOT force irreversible decisions in the dark. Convert uncertainty into a reversible choice or defer it cleanly:

1. **Assess reversibility first**:
   - **Two-way door** (name, internal structure, config flag, default) → adopt the recommended option, explain why it is cheap to change, **and still record it in `OPEN-DECISIONS.md` as provisional** with a revisit trigger so nothing is lost.
   - **One-way door** (database, public API shape, auth provider, deployment target) → continue to step 2.
2. **Try to defer or shrink the decision**: Split "must settle now" from "can settle later". Defer the full decision or settle only a minimal reversible slice using codebase evidence and plain trade-off explanations; decompose oversized questions into smaller concrete sub-questions.
3. **Last resort (must settle now AND irreversible)**: Offer an explicit recommendation with reasoning, cost to undo, and what future signal forces a revisit, dropping the user's decision burden to "accept or veto"; record as provisional with a revisit trigger.
4. **Record in `OPEN-DECISIONS.md`**: Create lazily on first deferral/provisional choice using [OPEN-DECISIONS-FORMAT.md](./OPEN-DECISIONS-FORMAT.md) (placed at `harness/` root when `harness/` exists, else `docs/`). Capture question, reason deferred, reversible placeholder, reversibility, and explicit revisit trigger.

</what-to-do>

<supporting-info>

## Domain awareness & inline updates

- **Lazy file creation**: Never create empty scaffolding ahead of time. Create `CONTEXT.md` on the first resolved term, `harness/adr/` on the first qualifying ADR, and `OPEN-DECISIONS.md` on the first de-risk entry. Multi-context repositories use root `CONTEXT-MAP.md`; layout trees are documented in [EXAMPLES.md](./EXAMPLES.md).
- **Live session checks**: Challenge glossary contradictions, sharpen overloaded words, test boundary scenarios, and verify user statements against actual code (dialogue examples in [EXAMPLES.md](./EXAMPLES.md)).
- **`CONTEXT.md` discipline**: Update immediately upon term resolution per [CONTEXT-FORMAT.md](./CONTEXT-FORMAT.md); keep it strictly a glossary with zero implementation details.
- **Three-condition ADR gate**: Offer an ADR via [ADR-FORMAT.md](./ADR-FORMAT.md) ONLY when ALL three hold: (1) **Hard to reverse**, (2) **Surprising without context**, and (3) **Real trade-off** among alternatives.
- **Track open decisions immediately**: Log deferrals/provisionals inline and delete (or promote to ADR) once resolved in later sessions.
- **按治理档位裁剪**：严格/标准档遵循上述完整 inline 沉淀与 ADR/OD 纪律；轻量档可仅在用户明确要求时写入文档或跳过完整 ADR 仪式。

</supporting-info>
