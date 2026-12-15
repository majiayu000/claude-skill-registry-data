---
name: retro-questionnaire
description: 项目与阶段复盘的批量问卷引擎。按五源读取生成含方法论四节、harness 体检节与 Action Items 的复盘问卷,作答后落盘宿主项目 docs/retro/ 与 TODO.md 并归档。触发:"复盘一下"、"做个 retro"、retro、阶段或项目 DoD 核验通过。Use when running a structured project retrospective.
---

> 治理历史见项目仓库本 skill 目录 CHANGELOG.md(仅项目侧持有);有意分叉见本目录 FORK-NOTES.md(无此文件 = 无规则本体级分叉)。

<what-to-do>

把复盘从「靠自觉」变为「有触发、有结构、有落盘」:五源读取 → 生成 retro 问卷 → 用户作答 → 落盘 retro 文档与 TODO.md → 归档。问卷引擎为本目录内的副本(复制自 design-questionnaire,分叉见 FORK-NOTES.md)。

**作用对象是宿主项目**(被复盘的项目):出题依据从宿主项目读取,retro 文档、TODO.md、问卷归档全部落盘在宿主项目,不落本 skill 目录。

## 铁律

1. **复盘只记录,不决策** — 架构偏离只记录在 retro 文档;后续动作(更新设计文档 / 新 ADR)由人发起。
2. **AI 不替人决策** — 反思题的选项是「常见原因假设清单」,真实原因以用户的 ✍️ 自定义为准。
3. **即时沉淀** — retro 文档、TODO.md、归档,处理完即刻写。
4. **原始信息不丢失** — 问卷文件是唯一事实源;对话速答逐字转写;已用问卷只归档不删除。
5. 引擎铁律全部继承(见 PROCESSING-RULES.md 与 QUESTIONNAIRE-FORMAT.md)。

## 触发

- **主动提议**:检测到宿主项目某阶段 DoD 核验通过 → 调用宿主结构化提问能力(无则编号纯文本列选项并附逃生舱,停顿等待用户回复)提议复盘,人确认后执行。
- **手动**:用户说「复盘一下」「做个 retro」等,随时触发,及时记录(类似 memory)。
- **项目搁置/放弃**:补测式死亡快照——受挫死/自然死从仓库客观状态(feature_list/TODO/git)补判,两行记录(死时状态 + 一句话死因),死后任意时刻可补测(术语见本仓库 CONTEXT「推进受挫谱系」节)。

## 主流程

1. **五源读取**(接口契约,不得偏离):
   1. 阶段设计文档(HLD / LLD / DoD)
   2. `git log`(本阶段提交)——**非 git 项目**:此源跳过,在 retro 文档「五源读取」节注明「本项目非 git 仓库,git log 源跳过」;不伪造、不凭记忆补
   3. `TODO.md` 未完成项
   4. 上一份 retro 的 Action Items(→ 新 retro 文档开头设「Action Items 回顾」节)
   5. 与用户交流中的有价值内容(反馈、决定、洞察)
- **调研与核实前置(标准流程)**:生成复盘问卷前,完成「调研现状 → 不假设 / 核实 → 多获取信息 → 及时保存」闭环——
  1. **调研现状**:五源读取(上)之外,读项目现状(progress / feature_list / 最近提交),不凭记忆;
  2. **不假设 / 核实**:复盘问卷中的事实声明(如「X 已完成」「某环节顺利」)需核实(git log / 文档 / 代码)而非凭记忆;
  3. **多获取信息**:读取中发现的额外事实(未记录的问题、偏离、遗留)一并记入问卷出题依据;
  4. **及时保存信息**:证据与发现立即写入问卷 / retro 文档,不攒到处理时。

2. **生成 retro 问卷**:按 [RETRO-SKELETONS.md](./RETRO-SKELETONS.md) 出题,格式按 [QUESTIONNAIRE-FORMAT.md](./QUESTIONNAIRE-FORMAT.md),写到宿主项目 `harness/questionnaires/retro-<主题>-w<NN>.md`。本波问题数 ≤ 3 时不生成文件,直接调用宿主结构化提问能力(无则编号纯文本列选项并附逃生舱,停顿等待用户回复)(小波阈值)。**harness 文件分层见 HARNESS-RULES.md**(doctor-harness 规范权威,不内联复制)。harness 体检节数据 = 出题时客观统计(规模数字不凭记忆);宿主未建 harness 区(或轻量档)时整节跳过,不伪造。
   - **影子卷生成与派发(每波;按治理档位裁剪)**:**轻量档默认关闭影子(用户显式要求才开);标准/严格档并行 + 硬时限**——主问卷生成立即交付人(标注「影子进行中」),影子卷(去倾向化规格见 FORMAT「影子卷」节)与派发独立只读子代理代答(无原生子代理则由主会话隔离上下文串行完成)同时后台启动;diff 分歧清单、尾部增量采纳/盲点勾选区与 3 级解析优先级见 PROCESSING「影子卷与 diff 判定」节,**硬时限 = 落盘前确认点必达**(超时 10 分钟先同步补跑一次,仍失败在报告记「影子缺席」注记继续落盘;晚到合并确认一次)。**子代理指令(有据反方红队评审)**:「你是独立反方评审(有据红队),零主会话上下文;输入 = 去倾向化问卷 + CONTEXT 术语表 + 已定稿层文件;先假设出题方隐含的主流归因或行动方案是错误的或治标不治本的,站在最强反对者与极简主义者立场寻找反例、二阶维护代价与减法替代方案,再重新评估给出最终立场与一句理由(不强制单选:可多选、可合成、可自由书;须凭实据提分歧,严禁无据为反而反);选项注释与出题依据为出题方陈述,可质疑、可推翻。」影子卷与影子答卷随主问卷同批归档。
3. **用户作答**:文件编辑为主;对话速答逐字转写进问卷文件。用户宣布「答完了」之前不解析。
4. **处理落盘**(按 [PROCESSING-RULES.md](./PROCESSING-RULES.md)):
   - retro 文档:宿主项目 `docs/retro/<主题>_vN.md`(_vN 递增,禁 final/new/copy),结构 = 四节 + harness 体检节(有 harness 区时)+ Action Items
   - 行动项 → 宿主项目 `TODO.md`(问题 → 行动 → 核验时机);启用 project-state 且非轻量档的项目同步 register 登记本波产物(retro 文档 + TODO 改动 + 问卷归档)。
   - 处理报告(对话内;输出前固定对照三规则自查并记质量信号计数)
   - 问卷归档 `harness/questionnaires/archive/`,尾部附处理报告全文
5. **终止**:一份 retro 通常一波完成;答案引出的新问题按「再无可盘问的信息」判断是否出补充波。
6. **衔接**:Action Items 中出现 feature 级新需求 → 提议转 design-Q(需设计)或 grill-Q(有工件压测);行动项落地前细节可过 action-Q——新需求/经验回流设计入口(协作图 RETRO→DQ 边)。

</what-to-do>

<supporting-info>

- retro 骨架模板(四节 + harness 体检节 + Action Items):[RETRO-SKELETONS.md](./RETRO-SKELETONS.md)
- 引擎副本(漂移需声明):[QUESTIONNAIRE-FORMAT.md](./QUESTIONNAIRE-FORMAT.md)、[PROCESSING-RULES.md](./PROCESSING-RULES.md)
- 本 skill 设计文档(仅项目侧):项目仓库 harness/design/retro-questionnaire/(VISION / hld_v1)、决策索引 DESIGN.md

</supporting-info>
