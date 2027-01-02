---
name: dsh-upgrade-guard
description: "DeepSeek Harness (DSH) post-upgrade triage, breaking-change audit, and recovery skill. Diagnoses plugin refusals, dead config references, row-ID collisions, shadowed core packages, and hidden breaking-API bugs across Desktop, npm CLI, and source installs; supports single-pass rescue (including external agents when DSH cannot boot) and optional /goal iterative upgrades. DSH 升级排障与持续维护守卫：自动排查插件拒载、新建会话不可用（Session unavailable）、配置死引用、行 ID 冲突、旧包遮蔽与隐性破坏性更新，支持单次排障、外部 Agent 离线救援与 /goal 持续迭代。"
license: MIT
compatibility: "Works with any Agent Skills-compatible host (DSH, Claude Code, Codex, OpenCode, Cursor, Gemini CLI). Automated scanner requires Python 3.10+ (stdlib only, zero dependencies); degrades cleanly to manual read-only inspection when Python is unavailable."
metadata:
  version: "4.0.0"
---

# DSH Upgrade Guard

目标：无需升级前手工建台账或跑基线快照，在 DeepSeek Harness（DSH）内核更新期间或更新后，以**数据驱动、只读优先**的方式查清并修复两类问题：
1. **确定性失效（`ERROR`）**：插件版本/平台拒载、配置死引用、行 ID 撞名导致补丁被跳过、外部客户端清单失效、缺失构建产物或断链、`Session unavailable` 破损预设；
2. **隐性契约破坏（`WARN` / 人工核读）**：插件表面 `active`，但代码或样式踩中了目标新内核删改的导出、Service、Event、Slot、CSS 令牌、配置键或执行模式契约。

## 安全底线与通用铁律

- **先查后改，零副作用扫描**：`scripts/guard.py` 100% 只读、零写盘、零外网请求（`--port` 仅连本机回环）。未获授权时只输出诊断报告，不改文件、不安装/移除包、不重启服务。
- **保护用户数据与意愿**：严禁删除或改写 `$DSH_HOME/sessions` 等用户数据；严禁直接编辑 `<profile>/node_modules/` 下第三方 registry 插件副本；对未选中/禁用清单（`Unselected / User-Disabled Bundles`）未经用户确认（或核实确为 `suspicious-bundle-drop` 误丢）不得擅自重新启用。
- **以真实事实源为准**：优先级始终为 **目标安装内 `package.json` `exports` 与 `.d.ts` 类型声明 > 目标版本 `docs/upgrade-guide/` 原文 > 在线运行态检查（如 `cordis_inspect` / `--port`） > 历史经验案例**。绝不凭旧版本记忆猜接口。
- **诚实覆盖与诚实测试**：当报告 `verdict` 为 `INCOMPLETE_COVERAGE`（未读到内核包表/指南或在线鉴权受阻）时，**严禁宣称环境已通过验证**；任何代码修复收尾后，必须重跑改动包的**完整测试套件**，按原始输出如实报告 `pass / fail / skipped`（严禁心算累加或隐瞒 `skipped`）。

## 路由：先定安装形态，再定执行模式

### 1. 识别安装形态（决定宿主如何升级、扫描器如何取证）
- **Desktop 打包版（核心位于 `app.asar`）**：宿主升级走应用内置更新器；包管理须**先完全退出 Desktop** 再用应用自带 `resources/runtime/cli/bin/dsh`（Windows 为 `dsh.cmd`）。扫描时传 `--install-dir <app.asar内CLI路径>`（如环境已设 `$DSH_INSTALL_DIR` 与 `$DSH_NODE_EXECUTABLE` 则自动通过 `ELECTRON_RUN_AS_NODE=1` 只读提取版本、包表、Slot 与指南）；若无 Electron 可执行文件，按 [排障参考](references/troubleshooting.md) 手工读取并核对覆盖范围。
- **npm 全局 / 本地 CLI（`@deepseek-ai/dsh`）**：宿主升级走包管理器（如 `npm i -g @deepseek-ai/dsh@<目标版本>`）；扫描器会自动从 `$DSH_INSTALL_DIR` 或 `PATH` 上的 `dsh` 定位安装并支持提升（hoisted）与嵌套布局；外部终端未自动定位时显式传 `--install-dir <包根目录>`。
- **源码检出（`@deepseek-ai/dsh-root`）**：宿主升级为合并指定上游发布 tag（如 `v<X.Y.Z>`；未经用户明确要求不盲跟开发分支 `main`）→ 安装依赖与全量构建 → **构建后再运行扫描器**（合并前扫描的仅是旧版指南）。未获用户同意前不自动 `git commit` 用户的未提交改动；先列出脏文件由用户决定提交、暂存或中止。

### 2. 选择执行模式（按当前 Agent 能力自适应）
- **模式 A · 单次排障 / 外部 Agent 离线救援（默认）**：适用所有支持 Agent Skills 的宿主（DSH、Claude Code、Codex、OpenCode、Cursor、Gemini CLI 等）。按下方「前置分流 → 4 步闭环」执行；无 Python 3.10+ 时直接走 [排障参考](references/troubleshooting.md) 的零 Python 救援步骤。
- **模式 B · Goal 持续迭代升级（仅当宿主提供 `get_goal`/`update_goal` 等持久化目标工具且用户明确要求持续升级时）**：
  1. **读取目标与预算**：先调 `get_goal` 取得精确 `goal_id`、`revision` 与剩余 `maxGoalRounds`；若处于 `paused` 状态，提示用户执行 `/goal resume`（模型不可绕过人工恢复）。
  2. **多轮收敛**：`Round 1（源码版保全/合并/构建；打包或 npm 版直跳 Round 2）` → `Round 2（扫描 + 并发只读深审）` → `Round 3..N（分批最小修复 + 重跑完整单测）` → `最终关卡（重启交接与复验）`。冲突解决、Git 索引操作（验证 `git ls-files -u` 为空且 `git diff --cached --check` 通过）与包管理在主上下文**串行**执行；并发只读子代理（按宿主能力，如 DSH `subagent`、Claude Code `Task`；无并发能力则串行）仅做互不重叠的只读审计或独立文件修改。
  3. **重启与收口边界**：重启宿主会中断会话并使 Goal `activation` 变为 `disarmed`（`phase` 仍保持 `active`）。只要 `meta.live.preRestart` 为 `true`、`stale-process` 仍在、或 `verdict` 为 `ACTION_REQUIRED` / `INCOMPLETE_COVERAGE`，**严禁提前把 Goal 标为 `complete`**。重启前完成所有磁盘门禁并交出旧 PID 与复验命令；重启后用户回复“继续”或 `/goal resume` 时，用 `--after-pid <旧PID>` 完成终验与冒烟，再调用 `update_goal({ goal_id, revision, action: "complete" })`。
  4. **阻塞纪律**：正常剩余轮次不标 `blocked`；仅当同一硬阻塞连续 3 轮无进展、接近 `maxGoalRounds` 上限、或需要人工授权（不可逆存储迁移、歧义冲突、缺少凭据/重启许可）时，调用 `update_goal({ goal_id, revision, action: "blocked", blocked_reason: { code, message } })`。

## 前置 30 秒分流（先排除非内核原因）

动手排查内核破坏性变更前，先快速排除 4 类高频误判：
1. **外部 CLI / 供应商自更新**：独立模型或 ACP CLI 自行更新引起模型列表、参数或上限变化，与 DSH 内核无关；
2. **改了磁盘未编译 / 未重启**：核对 `stale-build` 与 `stale-process` / `meta.live.preRestart`；
3. **用户主动停用或配置档错位**：核对 `Unselected / User-Disabled Bundles`、`$DSH_PROFILE` 与补丁里的 `disabled: true`；
4. **运行环境或运行期协议缺陷**：如 Windows 子进程缺少系统环境变量，或重启触发长连接重连暴露的插件既有逻辑问题（先核对对应内核模块是否确有变更）。

## 4 步排查与修复闭环

### 第 1 步：运行只读扫描器

设 `S` 为本 Skill 根目录，优先使用 `--json` 获取结构化结果（或默认 Markdown 供人工审阅）：

```bash
S="<本 Skill 所在目录>"
python3 -B "$S/scripts/guard.py" --since <旧版本号> --json
```

- **退出码契约**：`0` = 无达到阈值的故障（不代表无 `WARN` 或无覆盖缺口，必须检查 `verdict`）；`1` = 存在 `ERROR`（或 `--fail-on WARN` 下的 `WARN`）；`2` = 参数、配置或指定 profile 路径无效；`3` = 扫描器内部异常。
- **常用参数**：`--since <旧版>`（强烈建议，精确扫 `since < v <= runtime` 增量指南）；`--profile-name <名>` / `--profile <目录>` / `--all-profiles`；`--home` / `--repo` / `--install-dir` / `--electron-bin`；`--port <回环端口>` 与 `--after-pid <旧PID>`；`--include-tests`（同时扫 `tests/` 与 `lab/`）；`--config <JSON>`（声明式忽略已核实误报）；`--list-codes`（查看全部稳定 rule `code`）。
- **重要边界**：Desktop 档无法用普通 CLI 执行 `--dump-config`；`guard.py` 只做静态词法与已知模式检查，不会执行插件代码或解析任意 YAML 表达式。

### 第 2 步：分级裁决（先清 `ERROR`，再深挖隐性 `WARN` 与覆盖缺口）

读取 JSON 中 `verdict`、`summary`、`meta.coverage` 与 `findings`（每个条目用 `findings[].code` 标识类别，`severity` 为 `ERROR` / `WARN` / `INFO`）：

1. **清零 `ERROR` 确定性故障**：
   - 版本与包完整性：`incompatible-version`、`broken-package`、`missing-build`、`missing-profile`；
   - 补丁与清单：`invalid-patch`、`dead-patch-reference`、`patch-row-name-mismatch`、`dead-client-manifest`（`external`）、`dead-kernel-import`；
   - 在线运行态：`restart-check`、`live-plugin-inactive`、`live-preset-broken`、`live-preset-row-failed`、`live-rpc-failed`、`live-unreachable`、`live-model-failure`（全空时）。
2. **并发核实 `WARN` 与人工核读指南（隐性 Bug 主战场）**：
   - 按插件分组（支持并发子代理时并行，否则串行），对照对应 `guide.md`（中文可并读同目录 `guide.zh.md`）与目标内核 `.d.ts` 核查：`upgrade-guide-hit`、`unknown-core-slot`、`ptc-compat-review`、`bundle-row-id-collision`、`dead-client-manifest`（`inject`）、`exempted-version`、`stale-exemption`、`shadowed-core-package`、`stale-build`、`crash-recovery-backup`、`suspicious-bundle-drop`、`startup-log:*`、`live-pre-restart-inactive`、`live-auth-required`、`live-default-model-missing`、`incomplete-coverage`。
   - **0 命中 ≠ 安全**：扫描器无法静态判定动态入参改形、负空间遗漏（新增必需行/流式端点/字段）、时序与并发竞态、TypeScript 声明合并或 CSS 继承。对 `meta.guidesManualReview`（以及 `meta.guideVersions` 中涉及插件已用命名空间的增量指南），必须逐篇核对原文；同时检查 `meta.skippedLargeFiles` 是否有大文件或 250 文件上限被截断。
   - 若插件状态正常但某功能静默失效，按 [排障参考](references/troubleshooting.md) 的 6 个通用契约维度逐项排查。

### 第 3 步：输出清单并按来源最小修复

先给出清晰诊断表：`插件/配置 | 结论（明面失效 / 隐性 Bug / 非内核原因 / 已兼容） | 根因与文件:行号 | 修复方案`。经用户授权后再按来源分流实施：

- **本地 `link:`/`file:` 插件或自改源码**：在真实源码做最小双版本兼容适配（核对预发布 `engines.dsh` 范围），重新构建产物，同步适配 `tests/` 与 `lab/`。
- **第三方 npm / 市场插件**：优先升级官方兼容新版；升级后复检是否覆盖了用户自定义的外部兼容补丁；上游未适配时如实说明受影响 API（版本豁免属于风险接受而非修复，禁止用豁免掩盖运行期崩溃）；清理 `stale-exemption` 中的过期/孤儿/冗余条目。
- **配置冲突、死引用与旧包遮蔽**：最小化移除或修复 `cordis.patch.yml` 死行（恢复 `.bak-*` 时**替换**空模板 `[]` 而非追加）；调整 `dsh.profile.bundles` 顺序或分离顶层行 `id` 解决 `patch-row-name-mismatch`；对 `shadowed-core-package`，先确认实际模块解析路径，再通过升级/移除引入旧副本的上层依赖解决。

### 第 4 步：两段式回归验收

1. **重启前**：针对目标档重跑 `python3 -B "$S/scripts/guard.py" --profile-name <目标档> --since <旧版> --json`，确认 `summary.errors == 0`、`stale-build` 清零；重跑所有修改过的插件与内核包的**完整测试套件**，如实汇报原始 `pass / fail / skipped`。
2. **重启后**：重启宿主并执行 `python3 -B "$S/scripts/guard.py" --profile-name <目标档> --port <端口> --after-pid <旧PID> --since <旧版> --json`（如宿主开启认证且无法在线查询，按宿主内 `cordis_inspect` 或运行检查补齐在线证据），确认新 PID 接管、`verdict` 不为 `ACTION_REQUIRED` / `INCOMPLETE_COVERAGE`、`stale-process` 消除，再对受影响插件执行一次最小只读调用确认恢复。
