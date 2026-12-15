---
name: doctor-harness
description: harness 演进治理 skill——管理项目根 harness/ 区(design/questionnaires/adr)的分层权威、目录迁移、合规校验与演进留痕。harness 文件严格归 harness/ 分层不污染项目根,规则见 HARNESS-RULES.md。触发:"这个文件放哪"、harness 分层/迁移/校验、LN 制旧档迁移、存量规范化。
---

> 治理历史见项目仓库本 skill 目录 CHANGELOG.md(仅项目侧持有);有意分叉见本目录 FORK-NOTES.md(无此文件 = 无规则本体级分叉)。

<what-to-do>

处理 harness 区(`项目根/harness/`)的**演进治理**:组织规则权威化 + 迁移 + 校验 + 留痕。harness 文件**严格**归 `harness/` 父级,内部按 feature/主题分层子文件夹,**不污染项目目录结构**。

## 铁律(不可违反)

1. **AI 不替人决策** — 规则修订、迁移执行与否由人决定;agent 提供方案与校验结果。
2. **只组织,不替改** — 压测/校验产出发现与建议,不直接重排用户未授权的目录;迁移作为独立行动项带 DoD,人发起。
3. **原始信息不丢失** — 迁移只移不删,文件名不变;归档不重排存量。
4. **规则一处权威** — HARNESS-RULES.md 是唯一权威源;各 skill SKILL.md 只引用「分层见 HARNESS-RULES.md」,不内联复制。
5. **不推翻 ADR-0011** — 分层是 harness **内部**组织形态,不回归落盘根配置化;`harness/` 硬编码不动。

## 主流程

### 0. 触发与定模

- **手动触发**:「分层一下」「校验 harness」「harness 文件怎么放」;或 harness 组织混乱(design/ 混用、命名偏离、归档膨胀)时。
- **判定**:本次是要① 组织规则(落到 HARNESS-RULES.md)② 迁移执行(重组目录)③ 校验(跑脚本)④ 留痕(记录变更)⑤ 层级改造(旧三件 → LN 制迁移,按 HARNESS-RULES 第七/八节)⑥ 存量规范化(无 harness 文件项目 → 标准结构,按第八节五步流程)⑦ **治理历史布局**(历史载体 CHANGELOG/FORK-NOTES/DOGFOOD-LOG/STATUS-LOG 的建立与迁移、历史注记从规则文件剥离、增量记录五类触发,按第九节/ADR-0024)——可单独或组合。

### 1. 规则权威(组织规则)

- 读 [HARNESS-RULES.md](./HARNESS-RULES.md)(唯一权威源),确认是否覆盖当前场景:
  - **分层定义**:design/<feature>/ 判定句(feature 级 = 会被独立引用/与其它 feature 冲突 → 子目录;全局/单文件设计裸放);
  - **归属判据**:子模块有独立项目入口文档 / 独立 git / 独立发布边界 → 独立 harness,否则归主根;
  - **命名规范**:init/feature/grill/retro/confirm 各模式正则 + 豁免清单;
  - **归档规则**:新归档按 feature/主题建子目录,存量不挪,README 索引;
  - **层级设计文档规则(LN 制)**:`L<N>-<功能>.md` 命名 / feature 目录或单文件多节布局 / 头部导览块 / 存量旧三件豁免(第七节);
  - **存量结构改造流程**:盘点 → 建区 → 语义映射(迁移映射表)→ 缺项标待补不代写 → 人确认成档,DoD = 标完即成档(第八节);
  - **治理历史布局(第九节,ADR-0024)**:载体命名与粒度(skill CHANGELOG 仅项目侧/FORK-NOTES 双侧一致/DOGFOOD-LOG 仅全局侧/STATUS-LOG);历史层单侧存在规则(sync-check 类规则);索引指针要求;增量记录五类触发 + 节标题改名时的锚点更新义务。
- 规则有缺口(新场景未覆盖)→ 起草修订建议,人确认后更新 HARNESS-RULES.md + CHANGELOG 留痕。

### 2. 迁移流程(重组 + 断链回归)

有目录重组需求时(如 design/ 分层落地),执行 [MIGRATION-FLOW.md](./MIGRATION-FLOW.md) 的 7 步流程:

1. **设计新布局**(判定句逐条核对归属)→ 2. **挪文件**(git mv 只移不删)→ 3. **相对链接重算**(归档问卷层级)→ 4. **断链回归**(本次引入 0)→ 5. **跑校验**(harness-check.py 0 违规)→ 6. **规格同步**(SKILL.md 引用)→ 7. **留痕**(CHANGELOG)。

### 3. 布局合规校验

- **脚本**:`python3 <当前 skill 所在目录>/scripts/harness-check.py [--repo-root <项目根>] [--strict] [--json]`(借助全局 `hb` 围栏 `本机已落装 skills → <user-skills-dir>` 作双锚定位)——四检查(问卷命名正则 / ADR 编号连续 / 归档位置 / LN 分层 check_ln_design);0 违规时仍有 design/ 分层报告输出(无条件打印,供人工核对 ADR-0012 判定句,不计入违规)。
- **触发**:迁移作为 DoD 强制跑;之后手动/发布前可选;轻量档项目无 harness 区时不强建;不进任何 skill 每次流程。
- 违规清单 → 人决定是否修(agent 给修订方向,不擅自改)。

### 4. 演进留痕

- 每次迁移/规则修订,在项目仓库 skills/doctor-harness/CHANGELOG.md(仅项目侧)追加一条(日期 + 变更 + 原因),可回溯「harness 为什么长这样」。
- **状态机联动(若项目启用 project-state)**:治理历史三件写入(CHANGELOG/FORK-NOTES/DOGFOOD-LOG)与归档 / 迁移操作 → 触发状态批量更新(涉及文件 batch register/update,迁移 = 路径改名追踪);轻量档或无状态机项目跳过。

## 与家族的分工

| skill | 场景 | 与 doctor-harness 关系 |
|---|---|---|
| design-Q / grill-Q / retro-Q / action-Q | 生成问卷 / 压测 / 复盘 / 行动确认 | 落盘路径按 HARNESS-RULES.md 分层(引用不复制) |
| long-running | 跨会话实现 | 从 harness/questionnaires/archive/ 重建上下文,遵循分层归档 |
| delegate | 决策下放 | 横切;harness 组织决策默认不下放(规则权威在人) |

**衔接**:doctor-harness 是横切治理 skill,不锁死在线性阶段;任何 skill 落盘遇到「放哪」歧义时,按 HARNESS-RULES.md 裁决。

</what-to-do>

<supporting-info>

- harness 组织权威规则(唯一 source):[HARNESS-RULES.md](./HARNESS-RULES.md)
- 目录迁移执行流程:[MIGRATION-FLOW.md](./MIGRATION-FLOW.md)
- 演进变更记录(仅项目侧):项目仓库 skills/doctor-harness/CHANGELOG.md;全局侧外部实操明细 DOGFOOD-LOG.md(私有)
- 校验脚本:`python3 <当前 skill 所在目录>/scripts/harness-check.py --repo-root <项目根> [--strict]`(打包自包含于本 skill `scripts/`,跨仓直接传入 `--repo-root` 调用,被校验仓无需拷入脚本)
- 本 skill 设计决策记录(仅项目侧):项目仓库 skills/doctor-harness/DESIGN.md + 设计套 `harness/design/doctor-harness/`(VISION/HLD/LLD)
- 决策依据:ADR-0012(分层规则)+ ADR-0013(迁移执行)+ ADR-0011(硬编码 harness/)

</supporting-info>