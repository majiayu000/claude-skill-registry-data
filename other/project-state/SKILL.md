---
name: project-state
description: 项目状态机(横切基础设施)。以 harness/state/state.json 为机读主档管理实体状态(role/lifecycle/freshness)、演进状态树与宿主档案,单向投影至 TODO 与主入口文档 psm 围栏并跑机械断言。触发:"状态机更新"、"状态回填"、"状态漂移"、"登记文件"、"状态查询"、"批量登记"。
---

<what-to-do>

维护项目的统一状态模型:文件级实体状态 + 演进状态树 + 宿主档案,主档单一、投影单向、断言兜底。

## 铁律

1. **AI 不替人决策** — 状态是事实记录;判断性迁移(kill/suspend/merge 的裁决)由流程事件(层闸门/阶段收口)或人触发,AI 只执行与留痕。
2. **只记录与断言,不改源** — 不改实体文件内容;漂移修复只动载体围栏区(文件-文件漂移)或升人裁决(文件-现实漂移,ADR-0016 语义)。
3. **围栏外不碰** — 投影载体(`TODO.md` 头部 / 非指针项目主入口文档状态节)的 `<!-- psm:begin/end -->` 围栏内禁手改(断言①兜底);围栏外人写区不碰。
   - **三档治理裁剪**:严格档强制启用并校验;标准档按需启用;轻量档跳过本 skill(不强建 `harness/state/`)。
4. **即时沉淀不批处理** — 状态机更新与产生状态的事件同批发生(对齐 design-Q/long-running 既有铁律);无定期重生成概念。
5. **原始信息不丢失** — retire 是标记非物理删;树废弃分支记死亡快照;git 即版本,主档不加 events(提交即变更史)。

## 主档结构(harness/state/ 双轨)

- `state.json` 机读主档:四顶层 `meta`(schema_version/生成时间/status_line/next)/ `entities`(键 = 文件相对路径,**路径序**)/ `tree`(nodes 按 id 序 + mainline 主线指针)/ `host`(三能力位档案)。**键序稳定为硬约束**(降 git 合并冲突面)。
- `state.db` SQLite 写介质(可选轨,ADR-0029):CRUD 唯一写入口——写入口结合 `harness/state/role-rules.json` 动态校验合法 `role` 集合、CHECK 枚举(`lifecycle`/`type`/`status`)、主键唯一与悬空引用校验**机械拒幻觉值**(兼容自定义角色);state.json 由 `state-db.py` 机械导出(覆盖式,唯一主档与三重契约全部保持)。命令恒在、无显式开关:采用度由使用行为表达;`.gitignore` 承载(二进制不进 git,可从 state.json `init [--rebuild]` 重建)。
- `state.md` 人读派生:覆盖式生成(概览分布 + 需关注/非标准实体表 + 树 mermaid + host 表;全量常态实体留 `state.json` 按需查询);`role-rules.json` role 推断规则表(顺序 = 优先级,人可改)。db 轨下 state.md/围栏的重生成由 export 写后投影承担。
- freshness 不入档:机械状态从 git 实时派生;语义覆盖声明(如 PROJECT-OVERVIEW 以源文件为准)记实体 `freshness_note`。

## CRUD 原语(操作即状态迁移)

**实体组**(对象 = 文件;db 轨 = 经 `python3 <当前 skill 所在目录>/scripts/state-db.py [--repo-root <项目根>]` 受约束写入口,借全局 `hb` 围栏 `本机已落装 skills → <user-skills-dir>` 双锚定位,写后必投影三件套;未启用 db 的项目 = AI 直改 state.json,与手编兜底通道同源):
- `register <path>` 新文件登记(role 按 role-rules 推断,lifecycle 默认「生效」;文件不存在 = 幻觉路径被拒)
- `query <path|role|lifecycle>` 单实体 / 按维度过滤 / 树查询;db 轨另有 `query --sql "SELECT ..."`(query_only 只读连接,仅 SELECT)——SQL 过滤/聚合/大库扫描
- `update <path> <field=value>` 状态字段更新(含 lifecycle 迁移:草稿→生效→已收口→已退役;字段白名单 role/lifecycle/freshness_note)
- `retire <path>` 退役标记(非物理删——遗忘机制推迟,OD-29 第⑤条)
- `batch-scan` 批量回填(会话末 / 存量改造;断言③的未登记清单即输入;子代理可承载;拒绝明细进报告)
- `re-import`(db 轨)手编 state.json 后全量回流 db;db 有未导出事务时拒绝并升人(防覆盖丢写)

**树组**(对象 = 工作流单元,状态四值 = 活跃/合并/挂起/废弃):
- `fork`(开分支;worktree 开工 = fork;逻辑分支与 git 物理分支解耦)
- `merge`(并入主线,记合并点;**层闸门通过 / 阶段收口 = merge**)
- `suspend` / `kill`(废弃分支记**死亡快照**:补测式,从 git/TODO 事后可判)

多会话并发:无锁,git 合并;json 冲突本身 = 升人裁决信号(db 轨:合并后 `state-db.py re-import` 回流)。人的写通道双通道:对话发起(正道,AI 执行 update 并留痕)或手编 state.json(透明兜底,工具容忍并重排键序;db 轨经 re-import 回流)。

## 投影协议(单向:状态机 → 载体)

动态扫描项目根 `TODO.md` 及现存非指针入口文档(`AGENTS.md` / 宿主约定入口 / `GEMINI.md`,按 `realpath` 去重并跳过 `@` 薄指针)中包含 `<!-- psm:begin/end -->` 围栏的文件;若未初始化入口围栏则优先落项目根 `AGENTS.md` 或既有入口文档。围栏内固定:指针行(全量见 state.json / 人读见 state.md)+ 自声明行(生成时间戳 · 以 state.json 为准)+ 当前状态行(meta.status_line)+ 下一步行(meta.next)。投影更新与状态机更新**同事件触发**;db 轨注记:围栏(与 state.md)的刷新由 `state-db.py` 写后投影承担(三件套 = state.json 原子替换 + state.md 重生成 + 全部含围栏载体,时间戳 = generated_at 单源)。

## 断言与漂移修复

`python3 <当前 skill 所在目录>/scripts/state-check.py [--repo-root <项目根>] [--verbose]`:① 派生区一致性(阻断) ③ 会话改动登记率(提醒) ④ `feature_list`↔树映射(阻断,双路径 `harness/feature_list.json` 与 `.claude/` 共存时 exit 2 冲突阻断 <!-- compat: 兼容读既有 .claude/feature_list.json -->) ⑤ db↔state.json 一致性(含 `user_version` 核验,阻断,db 轨) ⑥ 退役实体↔`waste.log` 一致性(阻断);exit `0/1/2` = 全过/仅提醒/有阻断。漂移两分法:**文件-文件漂移**(围栏区 vs 主档)→ 状态机权威,自动修载体留痕;**文件-现实漂移**(主档 vs 项目实际)→ ADR-0016「疑似失效→暂停采用→人裁决」,暂停相关断言升人。

## 初始化三模式与能力探测

- 绿地:design-Q 落 L0 时随建(严格档必建 / 标准档可选 / 轻量档跳过);已治理棕地:doctor-harness 存量改造 + 回填(缺项 `<!-- 待补 -->` 不代写);未治理棕地:最小 = 一份状态清单。
- 探测三能力位 **hooks**(事件集+runner 实效)/ **subagent**(可派)/ **skill**(机制),宿主档案缓存 host;初始化一次探测,环境变更手动重探。降级矩阵:无 hooks → DoD 三问;无 subagent → 主 agent 自扫;全无 → 纯 DoD。**注:hooks「事件存在」≠「runner 生效」——桌面宿主可能文档列出事件而 runner 未生效,具体实测状态以目标项目 `host` 档案为准,hook 轨降级主线承载并留位复验。**

</what-to-do>
