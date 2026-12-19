---
name: planners-board
description: 商业视觉画布与可换肤图表/架构图工作台。用于制作单页商业图（架构图/信息图/海报）、承接逐页稿或结构化大纲生成多页提案 Deck，或在工作台改字换肤后按需导出可编辑 PPTX 与矢量 PDF。
---

# Planner's Board (`planners-board`)

> 来源：阿祖不看 TVC · [demyth.info](https://demyth.info) · `Lawyif@163.com`。署名保留在 Skill 与审阅工作台，不写入客户最终 PPTX、导出 PDF/SVG 或 PNG。

领域术语见 [GLOSSARY.md](GLOSSARY.md)，架构裁决见 `docs/adr/`。

## 目标与职责边界

- **目标**：以标准 SVG 画布（`N >= 1`，默认 `1920×1080`）为唯一真源，按需挂载消费视觉造型语法（Surface Grammar）的 `diagram` / `chart` 插槽，默认交付浏览器 **Workbench** 并按需导出原生可编辑 PPTX 或矢量 PDF。
- **职责分工**：受 `Text Guard` 与 `Asset Guard` 保护的确认正文、工作台手改文字与冻结图片完整保留；结构性提案撰稿与独立事实核查归属 `planners-bypage` 与 `planners-fact-check`，Word 解包委派 `/docx`。

## 工具（CLI Seams）

`<B>` 为本 Skill 根目录；统一入口 `python3 "<B>/scripts/board.py" <subcmd>`，完整参数以 `<subcmd> --help` 为唯一真源：

| 子命令 | 职责与调用时机 |
|---|---|
| `init` | 初始化 `N >= 1` 项目（受控 `by-page.md`、`pages.json`、平铺图片目录或 `--title`）及声明画幅。 |
| `state` / `get` | 读取页序、修订版、待办、`theme_visual_audit` 与 `session_lease`；`get` 查单页源码与历史。 |
| `commit` / `add-page` / `delete-page` | 提交 `slides/<page_key>.svg` 工作视图变更，或增删画布页面。 |
| `update-copy` / `sync-upstream` | `update-copy --confirmed-by-user` 原子更新确认基线；`sync-upstream` 复核并重绑修订后的 `by-page.md`（同步清理移除页）。 |
| `asset` | `add` / `list` 登记新图、绑定页并查像素尺寸与安全 `slice` 比例范围。 |
| `theme` | `list` / `apply` / `extract` / `pack` / `verify` / `audit-done` 管理解耦 `Theme`、共享 `Golden Layout`、参考风格提取与换肤巡检清零。 |
| `slot` | 编译 `diagram` / `chart` `Slot Spec` 注入画布（字段表与示范见 [slots.md](references/slots.md)）。 |
| `check` | 原子入库、执行非对称 `Text/Asset Guard` 与原生 PPTX 可编辑门禁并渲染 PNG；并行子代理加 `--lint-only` 只读预检。 |
| `review` / `wait` | `review` 打开或挂载 `Workbench`（DSH 传 `--surface-only`）；`wait` 持 `Session Lease` 阻塞监听唤醒。 |
| `resolve` / `export` | `resolve` 结项待办（默认绑定各页头修订版，换肤巡检完毕加 `--audit-done`）；`export` 仅在显式要求时基于冻结快照输出 PPTX / PDF。 |

## 统一主线（`N >= 1` Playbook）

单页商业图（`N = 1`）与多页提案（`N > 1`）共用同一条主线；已有项目先 `state` 定位续接：

1. **接收与定调（`Intake & Deck Blueprint`）**：文案未确认时先在对话中对齐拟上屏正文并**停顿等待用户确认**；随后按 [workflow.md](references/workflow.md)（接收契约、非对称守卫、主题解耦与偏好回流）准备严格声明式输入（`by-page.md` / `pages.json` / 图片目录 / `--title`，Word 先经 `/docx` 解包）并运行 `init`（确认稿附 `--copy-confirmed` 与 `--mode 讲|读`），选定并 `theme apply` 目标 `Theme`（有参考稿先 `theme extract` 目检），确立 `Deck Blueprint`。
   - **Completion Criteria**：项目已 `init` 或 `state` 恢复、目标 `Theme` 已应用、拟上屏文案获用户确认、源图与参考样张均已登记目检，且 `Deck Blueprint` 明确。
2. **画布与插槽制作（`Canvas & Visual Slots`）**：开画前读 [design_craft.md](references/design_craft.md)（构图重力、双密度、令牌与局部降级边界），绘制拓扑或图表前读 [slots.md](references/slots.md)（字段表与双轴样式）。在 `slides/<page_key>.svg` 直接编排构图与 `var(--token)`，图表/拓扑经 `slot` 注入；确认正文与人工手改保持原样，画布新增文本限于极短结构引导词，发现疑似错别字或需增改论断/数字时先在对话中确认并走 `update-copy --confirmed-by-user`（受控 `by-page.md` 经 `planners-fact-check` 复核后 `sync-upstream`）。
   - **Completion Criteria**：`slides/<page_key>.svg` 已更新、全部 `Visual Slot` 编译通过，受保护正文与冻结图片完整无损。
3. **门禁与看图自检（`Check & Visual QA`）**：运行 `check` 入库校验并渲染高清 PNG（`N > 1` 同步出总览拼图）；实际打开每张新增或修改页的单页 PNG（多页同步看总览图）完成 `Visual QA`（核对排版比例、图片叠字对比度与标签清晰度，优先调优 `Slot Spec` 重编），并复核报告中的 `added_text` 清单。
   - **Completion Criteria**：`check` 零门禁硬错误与零守卫阻断，所有改动页单页 PNG（及多页总览图）均已实际目检通过，所有 `added_text` 均为必要短引导词。
4. **交付 `Workbench`（默认终点）与唤醒**：有待办时先经 `resolve` 结项，再运行 `review` 交付或刷新 `Workbench`，并在答复中透明明列本轮全部 `added_text` 短词供核阅；无侧栏宿主后台挂起 `wait` 监听唤醒（DSH 侧栏自动接管租约）。
   - **Completion Criteria**：所有待办已 `resolve`（若有）、全部 `added_text` 已在交付答复中明列、`Workbench` 已刷新交付，无侧栏宿主已挂起 `wait`。

### 按需分支

- **换肤兜底（`theme_visual_audit`）**：唤醒或对话巡检前用 `state` 检查 `theme_visual_audit.pending`；为真时先跑 `check` 看总览图并逐张打开异常页单页 PNG 调优，完毕后显式执行 `resolve --audit-done`（随任务）或 `theme audit-done`（独立对话）清零。**Completion Criteria**：受换肤影响页面全部目检修清，`theme_visual_audit.pending` 已显式清零。
- **按需导出（`export`）**：仅在用户明确要求导出或工作台触发导出时运行 `export --format pptx|pdf|both`；超出 DrawingML 原生边界的局部复杂插槽显式标注 `data-slot-export="image"`（见 [design_craft.md](references/design_craft.md)），外围文字保持 100% 可编辑。**Completion Criteria**：`export` 退出码 `0`，目标文件与冻结 `snapshot.json` 校验通过。
- **完结后偏好回流**：收尾时按 [workflow.md](references/workflow.md) 将用户拍板确认的通用视觉偏好写入 `.planners/preferences.md`，单主题边界写入对应 `SPEC.md`。**Completion Criteria**：仅经确认的偏好落入对应单一真源且零冲突。
