---
name: design-questionnaire
description: 项目启动与重大功能设计的批量问卷式设计。生成多波次 Markdown 问卷(选项勾选 + 逃生舱 + 自定义),离线作答后按 LN 制落盘到 harness/design/、ADR、OPEN-DECISIONS 与 CONTEXT。触发:新项目初始化、新功能设计、帮我做设计、出问卷、层级设计。
---

> 治理历史见项目仓库本 skill 目录 CHANGELOG.md(仅项目侧持有);有意分叉见本目录 FORK-NOTES.md(无此文件 = 无规则本体级分叉)。

<what-to-do>

把「一问一答」变为「多波次 Markdown 问卷」：每波生成问卷文件由人离线作答（或对话速答），逐题解析落盘，层内循环至再无可盘问的信息。

## 铁律(不可违反)

1. **AI 不替人决策** — 问卷提供 ★推荐与利弊分析，选择永远由人做；agent 只负责出题、验证与落盘。
2. **逃生舱绝不重问** — 用户勾了 🤔（或表达「不确定/你决定」），走降风险协议（见 [PROCESSING-RULES.md](./PROCESSING-RULES.md)），不得换个说法再逼问同一题。
3. **即时沉淀,不批处理** — 每波处理完立即写入层文档、ADR、`OPEN-DECISIONS.md` 与 `CONTEXT.md`，不攒到阶段末。
4. **原始信息不丢失** — 问卷文件是唯一事实源；对话速答逐字转写进问卷；已处理问卷移入归档（只移不删）。
5. **先验证再出题** — 探索到的事实凡引用进问卷，必须核实原文或实测验证，不得凭转述或印象出题。
6. **层闸门必须过人** — 层内收敛由 agent 出示覆盖清单判断；跨层推进与最终收尾必须经用户显式确认。

## 主流程

### 0. 触发与定模

- **判断 mode**：`init`（新项目从零设计）或 `feature`（既有项目新功能，按 [STAGE-SKELETONS.md](./STAGE-SKELETONS.md) feature 裁剪并强制先探代码库）。若无初始描述，先请用户给出「一句话念头 + 动机」，agent 不代写构想。
- **术语映射(LN 制)**：L0-vision（目标层，恒在）、L1-contract（契约层）、L2-build（构建层）及按需 L3+；产物命名为 `L<N>-<功能>.md`，旧 `VISION/HLD/LLD` 仅作存量豁免。旧档迁移走 `doctor-harness`，不由本 skill 顺手修改。
- **层数与形态判定**：通过宿主结构化提问能力与用户确认（无则用编号纯文本列出选项并附逃生舱，停顿等待回复）：
  - **层数**：L0 必生成；是否增设 L1/L2 由 **L0 自检五信号**建议并由人拍板（中大型默认 L0/L1/L2，小项目单层合法）。
  - **形态**：多文件（每层一文件、每层独立 W00）或单文件多节（整文件合一出一次 W00）。

### 1. 探索与验证

- 读项目主入口文档、`TODO.md`（若存在）及已有 `harness/` 治理文件（`CONTEXT.md`、`adr/`、`OPEN-DECISIONS.md`、`design/`）。
- 非绿地项目按需派发 1–3 个**独立只读子代理**探索现有文档、代码库与外部资料（若宿主无原生子代理能力，则由主会话分块隔离探索）；仅返回「事实 + 出处」结构化清单，引用前主流程必核实原文。
- **细则加载触发**：当涉及外部依赖选型/路径/版本实测、可走轻量模式（初步结论先行）、或存在未验证假设需要跨波追踪时，**按需加载 [WORKFLOW-DETAILS.md](./WORKFLOW-DETAILS.md) §1–3**。

### 2. 生成问卷

- **入口校准闸门（含 D0 问题重定义检视，轻量模式豁免）**：每层生成 W00 前，先做 **D0 底层需求穿透**——拆解用户表述中的「预设手段/表象症状」与「底层真实需求」，排查是否把手段当目标（XY Problem）或在旧补丁上叠新补丁；随后调用宿主结构化提问能力（无则编号纯文本列选项 + 逃生舱）出示**项目理解摘要 + 内容语料画像 + 本层设计焦点**（若发现更本质的问题或减法解法，在同一交互中并列亮出供人拍板，零额外轮次），人确认后才出题。
- **W00 preview（每层强制，不与 W01 同出）**：先发 `<层名>-w00.md` 决策默认值清单（按主清单与低风险批量区两区划分，单文件多节形态除外）；默认开启预勾 `[x]`（用户启动时明确说「不预勾」才全置 `[ ]`），**单向门要点永不预勾**（发布/删除/花钱/脱敏/canonical 修订/skill 家族增减）；留空项（不采纳）或批量区挑出项转入后续 W01；W00 不用 🤔，保留底部补充栏；先处理完 W00 再生成 W01。
- **前置放权询问与影子评审**：按 `<项目根>/delegation.md` 存在性与开关执行三分支放权询问，并并行生成去倾向化影子卷交独立只读子代理代答（硬时限 = 落盘前确认点），**加载 [WORKFLOW-DETAILS.md](./WORKFLOW-DETAILS.md) §4–5** 执行；影子卷与分歧表规范分别见 [QUESTIONNAIRE-FORMAT.md](./QUESTIONNAIRE-FORMAT.md) 与 [PROCESSING-RULES.md](./PROCESSING-RULES.md)。
- **三档治理裁剪**：**严格档**跑全流程（W00 + 影子卷 + 台账 + 状态机登记）；**标准档**按常规执行；**轻量档**可走 L0 单层、跳过影子卷与归档（摘要入对话）及状态机强制登记，但铁律 5 与外部依赖实测不豁免。
- **出题自核与落盘路径**：出 Default/★推荐 前先对照本波引用的 OD/ADR 现行状态自核冲突，第二步按本波主题关键词检索 `OPEN-DECISIONS.md` 并把命中条纳入自核范围（冲突则不给默认，改标「与 OD-xx 冲突，请你裁决」）；题源 = [STAGE-SKELETONS.md](./STAGE-SKELETONS.md) 必问项 + 动态盲点；格式严格按 [QUESTIONNAIRE-FORMAT.md](./QUESTIONNAIRE-FORMAT.md)；写 `harness/questionnaires/<stage>-w<NN>.md`（feature 模式加 `feature-<slug>-` 前缀，`status: pending`），布局遵守 `doctor-harness` 的 `HARNESS-RULES.md`。
- **题量与小波阈值**：每波上限 10 题，超出拆子波（`a`/`b`）；**若问题数 ≤ 3**，不建问卷文件，改调用宿主结构化提问能力直问（附 ★推荐与 🤔），问答与处理结论记入处理报告并追加至最近归档问卷尾部。

### 3. 用户作答

- 支持离线编辑问卷（取消/勾选或填写 `✍️` 自定义行）或对话速答（agent 逐字转写回问卷后再解析）。用户宣布「答完了」前不解析。

### 4. 处理与落盘

- 按 [PROCESSING-RULES.md](./PROCESSING-RULES.md) 逐题解析（含异常校验）并**即刻写入**：层文档至 `harness/design/<feature>/`、ADR 至 `harness/adr/`、`CONTEXT.md`、`OPEN-DECISIONS.md` 与 `<项目根>/TODO.md`；生成新波或跨门前先读 `TODO.md`。
- 勾 🤔 走降风险协议，绝不重问。生成处理报告前固定对照三规则自查超长句与代号密度，对话输出**处理报告**（含 W00 采纳/取消率统计、W00 存在性核验与质量信号计数）。
- 用户无异议后将问卷置 `status: archived` 并移入 `harness/questionnaires/archive/`；若项目启用 `project-state`，登记产物并更新树节点（轻量档豁免）。

### 5. 循环与终止(LN 制:层闸门)

- **层内收敛判据**：该层骨架必含全覆盖 + 动态盲点清零 + 逃生舱全入 `OPEN-DECISIONS.md`；未满足则 `wave+1` 回第 2 步。
- **层闸门**：出示覆盖清单与下层依赖的未验证假设清单，通过宿主结构化提问能力确认一次「本层还有要补充的吗？」：
  - L0 闸门同时执行 **L0 自检五信号**增层建议与 **delegate 激活**（审定 `delegation.md`，此前一律全问人）；
  - **层重开规则**：上游契约变更时仅重过受影响层，标明作废与有效部分，归档问卷不动。
- **🛑 收尾停点：单次收尾面板（必停）**：末层闸门通过并输出层文件/ADR/OD 汇总清单后，用一次多问题面板完成四项衔接询问（多线程开工、dogfood 验证、grill-Q 压测、`long-running-agent` 规划段衔接），**细则加载 [WORKFLOW-DETAILS.md](./WORKFLOW-DETAILS.md) §6**。

## 与 grill / grill-with-docs 的分工

| 维度 | design-questionnaire | grill / grill-with-docs |
|---|---|---|
| 场景 | 启动初始化、功能设计（批量决策） | 实现期单点二义性、计划评审（单点深钻） |
| 交互 | 多波次问卷，离线或批量作答 | 一问一答，逐轮等待 |
| 落盘 | 层文档(LN 制) / ADR / OD / CONTEXT | CONTEXT / ADR / OD |
| 终止 | 覆盖清单通过 + 层闸门确认 | 共享理解达成 |

遇到深水区单点（引出大量纠缠子问题）时，在处理报告建议单独跑 `grill-with-docs`，完成后回到问卷主流程。

</what-to-do>

<supporting-info>

- 细则档案（前置调研/轻量模式/台账/放权/影子评审/收尾面板）：[WORKFLOW-DETAILS.md](./WORKFLOW-DETAILS.md)
- 问卷格式规范（引擎）：[QUESTIONNAIRE-FORMAT.md](./QUESTIONNAIRE-FORMAT.md)
- 解析与落盘规则（引擎）：[PROCESSING-RULES.md](./PROCESSING-RULES.md)
- 层级骨架（LN 制模板）：[STAGE-SKELETONS.md](./STAGE-SKELETONS.md)
- 设计决策记录（仅项目侧）：项目仓库 `skills/design-questionnaire/DESIGN.md`

</supporting-info>
