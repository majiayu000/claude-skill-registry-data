---
name: host-bootstrap
description: 环境落地引导(家族第 11 个,横切工具型)。向目标宿主环境完成能力适配探测、skills 分发、hb 围栏入口注入与使用指引三合一落装;支持绿地全链与棕地体检,未知宿主走探测+问人入 HOST-MATRIX.json。触发:"环境落地"、"落装"、"新环境引导"、"宿主适配"、"重装体检"、"移植方法论"。
---

<what-to-do>

把本仓库的方法论 skill 家族落装到目标宿主环境,并给新采纳者一份可用起点。对外落地(本 skill)/ 仓内治理(doctor-harness)/ 探测权威(project-state)三邻分界。

## 铁律

1. **AI 不替人决策** — 单向门动作(写全局入口文档 / 升级覆盖 / 未知宿主条目入矩阵)必 confirm + diff 预览后由人放行。
2. **围栏外不碰** — 入口文档已有内容只追加/合并,不覆盖;本项目内容仅存于 `<!-- hb:begin/end -->` 围栏区内(与状态机 psm 围栏职责分立,互不复用)。
3. **即时沉淀** — 落地清单随每步更新;探测/差距/决策不滞留会话上下文。
4. **原始信息不丢失** — 升级覆盖必留 diff 摘要;语义漂移走抢救协议问人;跳过件留「未做」记录。
5. **数据非逻辑** — 宿主差异只进 HOST-MATRIX.json(正文零产品名);能力位唯一权威 = project-state host 档案——探测经其原语,**本 skill 不直写状态机主档**。

## 五件形态

| 文件 | 侧 | 职责 |
|---|---|---|
| SKILL.md | 双侧一致 | 本文件(主流程 + 决策规则) |
| HOST-MATRIX.json | 双侧一致 | 种子矩阵数据(schema 见 L1 §2.1) |
| ENTRY-TEMPLATES.md | 双侧一致 | 入口文档模板 + hb 围栏 + 三初态分支 |
| HOOKS-GUIDE.md | 双侧一致 | 双层确定性门禁安装、`.local` 共存与 Agent Hooks 增强说明（按需加载） |
| `hook-templates/` | 双侧一致 | `git/{pre-commit,pre-push}` 底线模板与多宿主原生 `agents/` 增强模板 |
| `scripts/install-git-hooks.py` | 双侧一致 | 跨工具无损 Git Hooks 安装器（含 `core.hooksPath` 守卫与 `--chain-existing`） |
| DESIGN.md | 仅项目侧 | 设计决策记录 |
| CHANGELOG.md | 仅项目侧 | 治理历史 |

## 双模式与判据

**判据三源,任一命中即棕地**:① 目标宿主 skills 目录命中本项目 skill;② 入口文档 hb 标记区存在;③ project-state host 档案存在。三源皆无 = 绿地。绿地走七步全链;棕地从任一步进入(体检入口通常在第 4–5 步)。

## 七步主流程

1. **模式判别** — 判据三源探测;结果入探测报告。
2. **能力探测** — 三能力位(hooks/subagent/skill)经 project-state 探测原语取 host 档案;矩阵查无该宿主 → 未知宿主协议(§决策规则);降级矩阵定档(无 hooks → DoD 三问承载;无 subagent → 主 agent 自扫;全无 → 纯 DoD;状态机缺位 → 直接探测三能力位,结果仅入探测报告不落档)。
3. **粒度问人** — 三档:最小切片(五 skill:design-questionnaire / grill-questionnaire / long-running-agent / retro-questionnaire / action-questionnaire,主路径闭环,**新采纳者推荐**)/ 核心档(加 doctor-harness / project-state / proj-overview)/ 全量(家族全体);人可自定义组合。
4. **skills 分发** — 按矩阵 skills_paths(user 必有;project 为 null 则跳过并在落地清单留痕);软链优先、失败降级拷贝(清单标注);**首装 vs 升级两分**:目标不存在 = 首装直接装;目标存在 → diff 前置——版本差且源 = 本仓 main → git 可回退原则下正常覆盖,落地清单留 diff 摘要;非版本差语义漂移(手改痕迹)→ 抢救协议:呈现差异问人,不静默覆盖。
5. **入口文档** — 按矩阵 `entry_doc`(`global_path`/`project_name`/`level`)定位:全局入口先解析 `realpath` 归组渲染单/多宿主 `hb` 围栏(共链宿主绝不拆断软链,写前强制 confirm + diff 预览);项目级入口按三初态分支注入并写入 `- 治理档位: 轻量 | 标准 | 严格`（升级时**必须保留用户既有档位值,绝不覆盖**;若存在薄指针指向主锚则写主锚）。
   - **三档默认推演参考(未声明时只降不升)**:有 `harness/state/state.json` 或根 `delegation.md` → `严格`;否则有 `harness/design/` 或 `feature_list.json` → `标准`;皆无 → `轻量`。
   - **可选双层确定性门禁（`git hooks` 底线 + 原生增强）**：若人确认接入提交/推送前确定性检查，按需读取 [HOOKS-GUIDE.md](./HOOKS-GUIDE.md) 并先用 `--dry-run` 预览 `python3 <当前 skill 所在目录>/scripts/install-git-hooks.py --repo-root <项目根>`（严禁未确认覆盖既有 `.git/hooks/*` 或改动 `core.hooksPath`）。
6. **产物三件落盘** — 探测报告 / 落地清单 / 使用指引 → 目标项目根 `harness/bootstrap/`(已有 harness/ 并入,无则建)。
7. **使用指引** — 双档一体按受众裁剪:新采纳者(触发词 + 最小切片 + 下一步建议)/ 迁移者(与既有配置合并说明);语言跟随目标环境用户。

## 决策规则

- **未知宿主协议**:矩阵查无 → 探测(常见目录/入口文档名扫描)+ 问人(入口文档名?skills 目录?)→ 人确认后**当场写入矩阵**(unverified 起步,探测毕升 verified);新增条目入落地清单留痕。
- **失败路径三分**:矩阵缺 host → 未知宿主协议(不猜);软链失败 → 降级拷贝 + 清单标注;confirm 被拒 → 该件跳过留「未做」记录,流程继续不中止。
- **升级提醒义务**(拷贝安装宿主):体检/补装时比对矩阵记录源版本 vs 本仓 HEAD → 落后即差距清单首行提示「git pull 后重拷或转软链」;软链安装免提醒。多锚环境任一侧更新后,下一次体检(棕地)自动覆盖各侧核对;常态监控不属本 skill 职责(非 daemon),滞后容忍 = 用户自选。
- **i18n 义务**:使用指引等落装产物跟随目标环境用户语言,不进本仓翻译白名单。

</what-to-do>
