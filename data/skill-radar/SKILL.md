---
name: skill-radar
description: 多源实时检索并质检 GitHub 与 skills.sh 上的 Agent Skills（支持成熟精选与近期新星双榜、真 SKILL.md 验真、本机已安装识别、本地 0-Token 去重过滤、scripts/ 源码安检与官方安全审计验货）。当用户想找新的、好用的 skill、扩展 Agent 能力或搜索特定领域的 SKILL.md 时使用。
license: MIT
---

# Skill Radar v1.3（多源 Skill 雷达与验货器）

通过本地 Python 脚本完成 **0-Token 并发检索、真 `SKILL.md` 验真去伪、本机已安装识别、去重降噪、完整原文与 `scripts/` 源码安全扫描及官方安全审计读取**，避免普通网页搜索滞后、编造链接、推荐非标准工具库或烧 Token。

## 触发场景
- 用户询问“有没有做 XX 的 skill”、“帮我搜一下 GitHub 上最新的 XX skill”、“找个好用的 XX 插件/技能”。
- 需要对比某个领域里“最稳妥的高星/高安装量方案”与“近期新出的潜力项目”。

## 标准工作流（严格按两阶段执行）

### 第 1 阶段：关键词转译 + 本地快扫（2–5 秒）
1. 将用户的自然语言需求转译为 **2–3 个精准核心词**（第 1 个词务必是最精准的英文核心词，供 GitHub 主通道使用；其余可放英文同义词或中文词，用英文逗号分隔）。
   - 例如：“画科研论文图表” → `"scientific plotting, matplotlib, 论文绘图"`
   - 例如：“数据库迁移与 SQL 优化” → `"database migration, sql optimization"`
2. 运行本 Skill 自带的本地脚本（位于当前 `SKILL.md` 同级的 `scripts/search_skills.py`）：
   ```bash
   python "<skill-dir>/scripts/search_skills.py" search "<英文主词, 同义词>" --limit 6 --mode both --with-desc
   ```
   *(若追求极致速度可省略 `--with-desc`；若需强制刷新跳过 15 分钟缓存可加 `--no-cache`)*
3. **如实汇报，严禁幻觉**：
   - 必须如实告知脚本输出的 **通道实况**（如 GitHub 通道是否命中或因未配 Token 触发 403 限流）；
   - 保留脚本标注的 `` `[已安装]` `` 提示，避免让用户重复安装已有技能；
   - 严禁编造脚本未返回的仓库、Star 数或链接。

### 第 2 阶段：按需深度验货 + 安全安装
1. 当用户看中某 1–2 个候选（或需要你挑出最靠谱的 1 个）时，执行验货命令：
   ```bash
   python "<skill-dir>/scripts/search_skills.py" inspect "<owner/repo/skillId>"
   ```
   *(若为纯 GitHub 合集仓库，可用 `npx skills add <owner/repo> --list` 先列出内含 Skill)*
2. 向用户汇报真实验货结果：
   - 数据来源（`GitHub SKILL.md 原文` 或 `skills.sh 详情页`）与真实正文规模；
   - `skills.sh` 官方三方安全审计结果（`Gen Agent Trust Hub` / `Socket` / `Snyk`）、`SKILL.md` 本地正则扫描及 **`scripts/` 真实源码深度扫描结果**；若任一审计为 `Fail` 或出现源码/本地警告，必须明确提示风险；
   - 一键安装命令（已默认附带 `-a '*' -g`，一次安装自动链接到本机检测到的所有 Agent，可选加 `--audit` 强制安全检查）。
3. 仅在用户明确同意后执行安装。

## 进阶说明（可选）
- 纯 Python 标准库实现，零第三方依赖；内置 15 分钟本地缓存（`~/.cache/skill-radar/`）与指数退避重试，可传 `--no-cache` 强制实时刷新。
- 配置免费的**仅只读** `GITHUB_TOKEN`（或 `GH_TOKEN`）环境变量后，自动解锁 GitHub 每小时 5000 次 API 配额、`filename:SKILL.md` 单文件穿透搜索及仓库 `scripts/` 目录结构探测。
