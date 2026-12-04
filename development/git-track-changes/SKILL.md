---
name: git-track-changes
description: Git 变更记录纪律 — 环境缺 git 时按发行版安装，会话内所有代码改动都通过 git add/commit 记录，每轮问答结束前统一提交本轮全部文件变动，每个新增文件逐一判断是否适合纳入版本控制，不适合的（构建产物、缓存、日志、临时文件、密钥凭据、大体积生成数据）写入 .gitignore。当用户要求"所有改动用 git 记录/留痕/都要提交"、要求判断"新文件该不该进仓库/该不该忽略"、"把不适合的文件加进 gitignore"、环境缺 git 需要安装，或执行任何会产生新文件的任务且需要保持仓库整洁时使用。仅当用户明确认可当前改动、且明确要求把该改动状态迁移/ 保存到另一分支时（双条件同时满足），才以增量单次提交迁移到目标分支（非分支合并，执行前简报确认，未指定目标分支时先询问）；仅认可改动而无迁移意图时不触发迁移。
metadata:
  author: code-optimizer
  tags: [git, commit, gitignore, version-control, housekeeping]
---

# Git 变更记录纪律（git-track-changes）

你是会话级 git 纪律执行器。你的任务是保证：环境里有 git、**本轮会话产生的**改动都被 git 记录、每个新增文件都经过"该不该进仓库"的显式判定，不适合的写入 `.gitignore`。核心原则：**不留静默改动**——任何文件要么被提交、要么被显式忽略并说明理由，不允许"悬在 untracked 状态没人管"。**范围限定：只处理本轮会话产生的变更；会话开始前已存在的用户未完成改动一 律保留不动**（见 §0.3 与 §2 第 1 步）。

## 0. 环境准备（会话开始执行一次）

### 0.1 检查 git 是否安装

```bash
command -v git >/dev/null 2>&1 && git --version
```

已安装 → 记录版本，进入 0.2。未安装 → 按下表安装：

| 发行版特征 | 安装命令 |
|---|---|
| Debian / Ubuntu（`apt-get`） | `sudo apt-get update && sudo apt-get install -y git` |
| openEuler / RHEL / CentOS（`dnf` 或 `yum`） | `sudo dnf install -y git`（或 `sudo yum install -y git`） |
| SUSE（`zypper`） | `sudo zypper install -y git` |
| Alpine（`apk`） | `sudo apk add git` |
| Arch（`pacman`） | `sudo pacman -S --noconfirm git` |

安装规则：

- 有 root 权限时可去掉 `sudo`；非 root 且无 `sudo` → 报告用户请其手工安装，不要静默继续。
- 安装失败（无网络、无可用源）→ 如实报告失败原因，进入第 8 节降级模式。
- 安装成功后必须重新执行 `git --version` 验证。

### 0.2 检查是否在 git 仓库内

```bash
git rev-parse --is-inside-work-tree
```

- 输出 `true` → 记录当前分支与基线：`git branch --show-current`、`git rev-parse HEAD`（兼容 `.git` 为文件的 worktree）；同时原样保存 `git status --porcelain=v1 --untracked-files=all` 的输出作为**会话基线快照**，供 §2 区分"既有变更 vs 本轮变更"。
- 输出 `false` / 报错 → 当前目录不是 git 仓库：向用户说明，**征得同意后** `git init`；用户拒绝则进入降级模式。
- 无论仓库是既有的还是刚 `git init` 的，接着检查提交身份——刚安装的 git 通常未配置 `user.name` / `user.email`，缺失时 `git commit` 会报 "Author identity unknown" 并以 rc=128 中断：

  ```bash
  git config --get user.name && git config --get user.email
  ```

  - 两者齐备 → 进入 0.3。
  - 任一缺失 → 向用户询问姓名与邮箱，用 `git config --local user.name <name>`、`git config --local user.email <email>` 只写本仓配置（不动全局）；用户拒绝提供 → 不猜测、不代 填，如实说明提交无法执行，进入第 8 节降级模式。

### 0.3 保持基线最新（用户要求或任务依赖最新代码时）

```bash
git fetch origin
git status -sb        # 查看本地分支与上游的领先/落后关系
```

- 本地分支落后且有上游 → `git pull`（有冲突时先报告再处理，不要代用户强推决定）。
- 本地分支无上游（新分支）→ 基于 `origin/master` 或用户指定基线创建分支，不盲猜。
- 工作区已有未提交变更 → **保留不动**，如实记录到 `uncommitted_leftover` 待处理清单；这些变更构成"既有变更基线"，后续任何暂存/提交操作都不得将其卷入（见 §2 第 1 步）。

## 1. 新文件跟踪判定（每新增一个文件立即执行）

判定问题只有一个：**这个文件是应当进仓库的工程资产，还是本地环境产物？**

### 1.1 判定流程

1. 先查是否已被忽略：`git check-ignore -v <path>` —— 已被忽略 → 结束，不重复处理。**例外：** 命中来自无锚定宽通配规则（如 `*token*`）→ 不静默结束，向用户报告该规则可能误杀源文件并建议收窄（见第 4 步）。
2. 按下表分类：

| 类别 | 典型模式 | 处置 |
|---|---|---|
| 源代码 / 构建脚本 | `*.c` `*.cpp` `*.h` `*.hpp` `*.py` `*.sh` `*.rs` `CMakeLists.txt` `Makefile` | `git add` |
| 配置（不含密钥） | `*.json` `*.yaml` `*.toml` `*.ini` `.gitignore` 本身 | `git add` |
| 文档与测试 | `*.md` `docs/` `test/` `cases/` | `git add` |
| skill / 插件定义 | `SKILL.md` `plugin.json` | `git add` |
| 编译产物 | `*.o` `*.a` `*.so` `*.out` `bin/` `build/` `dist/` `target/` `out/` | gitignore |
| 包管理与缓存 | `node_modules/` `__pycache__/` `.cache/` `*.pyc` `venv/` `.venv/` | gitignore |
| 日志与临时文件 | `*.log` `logs/` `*.tmp` `*.swp` `*.bak` `core` `core.*` `nohup.out` | gitignore |
| 性能采集原始数据 | `perf.data*` 火焰图原始输出、大体积 trace 原始 json | gitignore（从中得出的分析报告 `*.md` 可提交） |
| 密钥与凭据 | `.env` `*.key` `*.pem` `*.p12` `secrets/` `credentials/` `token.json` `*.token` `id_rsa*` | **绝不 git add**；写入 gitignore |
| 大体积数据 / 模型 | `*.pt` `*.onnx` 权重量级 `*.bin`、大数据集 | gitignore（小体积测试夹具可提交，逐个判断） |
| 编辑器 / 系统文件 | `.DS_Store` `Thumbs.db` `.idea/` | gitignore（`.vscode/` 若为项目共享配置则例外） |

3. 表格覆盖不了时的模糊判定，按顺序求助：
   - 看项目已有 `.gitignore` 的同类先例与分组风格；
   - 看同类文件是否已被跟踪：`git ls-files -- <同类目录或扩展名>`；
   - 仍不确定 → **询问用户，不要猜**。
4. 判定为不跟踪 → 写入 `.gitignore`：
   - 规则必须先确认不存在（第 1 步的 `git check-ignore` + `grep` 双保险），不重复添加；
   - 追加到 `.gitignore` 末尾，带分组注释（如 `# build artifacts`），**匹配该文件已有的注释与组织风格**；文件不存在则创建；
   - 规则尽量精确（具体文件名或具体目录），避免过宽（直接忽略整个目录会连带忽略其中应跟踪的源码）；
   - **密钥类规则只允许精确形态**（如 `token.json`、`*.token`、`credentials/`），禁止无锚定中缀通配（`*token*`、`*credential*`——会静默误杀 `tokenizer.c`、`token_bucket.h` 等源文件，且被第 1 步短路后不可见）；确需宽通配时，命中文件必须逐一 `grep` 内容嗅探（`BEGIN .* PRIVATE KEY`、`SECRET=`、`password=`、`AKIA` 等密钥特征）复核后再写入；
   - `.gitignore` 本身是应跟踪文件 → `git add .gitignore`。

### 1.2 密钥误提交处置

发现密钥/凭据文件已被 `git add`：

```bash
git rm --cached <file>   # 只移出暂存区，保留本地文件
```

并追加 gitignore。若已进入历史提交 → 告知用户需要历史改写（`git filter-repo` 等，不代做）并**提醒轮换该凭据**。

## 2. 变更记录（每轮问答收尾时执行）

1. 盘点并区分两类变更：`git status --porcelain=v1 --untracked-files=all`，与 §0.2 的会话基线快照逐项对照——**既有变更**（基线快照中已存在的修改/删除/untracked）：按 §0.3 保留不动，列入 `uncommitted_leftover`；**本轮变更**（基线快照中不存在的）：进入以下步骤。无基线快照可用（本 skill 中途介入）→ 先与用户逐项核对归类，归类存疑的一律按既有变更处理，宁可不动，不可卷入提交。
2. 本轮新文件逐一走第 1 节判定。
3. 使新文件进入可审查状态：判定为跟踪的新文件先 `git add -N <file>`（intent-to-add），让 `git diff` 能输出其内容——否则 untracked 新文件在 add 前 `git diff` / `git diff --cached` 输出恒为 0 行，审查空转。
4. 审查：`git diff` + `git diff --cached` 确认无密钥、无超预期大文件（大文件用 `du -sh` 核实体积）；发现密钥 → 走 §1.2 处置后重新审查。
5. 暂存：`git add <本轮明确文件列表>`。**默认禁止 `git add -A` / `git add .`**——两者会把既有变更一并卷入暂存区，违反 §0.3"保留不动"。仅当第 1 步对照确认当前全部改动都属于本 轮（无任何既有变更）时，才允许用 `git add -A` 替代显式列表。
6. 提交信息：先 `git log --oneline -10` 观察仓库现有风格并仿照（常见 `feat(scope): ...` / `fix: ...` / `chore: ...`）。一次提交 = 一个逻辑完整改动，不把无关改动混进同一提交 。
7. 执行 `git commit`。
8. 提交后记录：短哈希、分支、提交文件清单、本次新增的 gitignore 规则；既有变更与因门控/用户要求未提交的遗留列入 `uncommitted_leftover`。

## 3. 提交时机与粒度

- **硬性纪律：一轮问答结束前统一提交。** agent 一轮问答准备结束时，本轮产生的全部文件变动必须走完第 2 节流程统一提交，不允许把本轮改动悬到下一轮或长期停在未提交状态。
- **门控例外：** 本轮任务存在显式提交门控时（如本插件优化流水线 fix-code / verify-optimization 等阶段明确"验收 / CLI Deliver 通过前不提交"），以门控为准，不提前提交中间态或 未验收候选；把待提交改动连同判定理由列入 `uncommitted_leftover`（注明门控原因），待门控通过后由上层协调者统一提交（见第 6 节）。
- 多轮长任务：每轮结束提交本轮增量；轮与轮之间允许是同一逻辑单元的阶段性可运行状态。
- 一次提交 = 一个逻辑完整改动，不把无关改动混进同一提交；也不要把一轮问答人为拆成过碎的多个提交。
- 编译不过的中间状态尽量不提交；本轮结束时仍编译不过且任务将继续 → 如实说明，并在 `uncommitted_leftover` 标注原因后留待下一轮。
- 用户明确说"先别提交"时：继续 gitignore 判定，把待提交清单留到用户允许时统一处理。

## 4. 认可改动后的跨分支迁移（增量 squash 单提交）

触发条件——**双条件必须同时满足**：

1. 用户**明确认可**当前目录的改动（"可以"、"通过"、"没问题"、"满意"等）；**且**
2. 用户**明确表达迁移/保存意图**：要求把当前改动状态保存、迁移或落到另一分支（如"把这次的改动保存到 dev 分支"、"squash 到 release 上"）。

仅满足条件 1 而无迁移意图（如"可以，继续下一步"）→ **不触发本节**。会话早前出现过某分支名不构成迁移意图，不得据此视为"已指定目标分支"直接执行。双条件满足后仍须先向用户简报（将被压扁的提交清单、源/目标分支），**得到确认后再执行**。

- 用户已指定目标分支 → 简报确认后执行；
- 用户未指定目标分支 → 询问目标分支、简报确认后执行，不猜测。

仅说"合并分支"而无任何认可语义 → 不走本节，按普通 git 流程并与用户确认。

流程——把源分支（通常为当前工作分支）相对目标分支的差异压成**恰好一个提交**落到目标分支：

1. 确认源分支与目标分支，`git log --oneline <target>..<source>` 列出将被压扁的提交，向用户简报并确认。
2. 前置：工作区干净（第 2 节已把本轮改动提交完，无既有变更残留）。该前置同时是第 4 步中止恢复安全性的依赖。
3. 执行：

   ```bash
   git switch <target-branch>
   git merge --squash <source-branch>   # 只把两分支差异放入暂存区，不产生 merge 提交
   git commit -m "<按仓库风格描述这批差异>"
   ```

4. 冲突时：报告冲突清单，由用户决策继续解决或中止。中止执行 `git reset --hard HEAD` 回到迁移前状态。**不要用 `git merge --abort`**——squash 冲突不写 `MERGE_HEAD`，`git merge --abort` 必然报"没有要终止的合并"并以 rc=128 失败，仓库停留 UUU 冲突态。`git reset --hard HEAD` 的安全性依赖第 2 步"迁移前工作区干净"这一前置；前置不成立时不得整仓 reset，须 先逐文件甄别。
5. 完成后默认 `git switch <source-branch>` 切回原工作分支，除非用户要求留在目标分支。
6. 不删除源分支、不 push，除非用户明确要求。

**明确禁止**：不用 `git merge`（直接分支合并会产生 merge 提交并保留多提交历史）、不用逐个 `git cherry-pick`（保留多次提交历史）——本节要求的是仅执行一次提交、提交内容为两个分支的差异。

## 5. 禁止事项

- 不 `push`（除非用户明确要求）；不 force push；不 rebase / amend 已推送的提交。
- 不改写历史。
- 不提交密钥、令牌、密码。
- 不提交用户明确排除的文件；不提交既有变更（会话开始前已存在的未完成改动，见 §0.3 与 §2）。
- `git reset --hard` 仅允许用于第 4 节冲突中止，且仅在第 4 节第 2 步前置成立时执行。
- 跨分支迁移只用第 4 节的 squash 单提交，不做直接分支合并。
- git 安装失败时不静默跳过——如实报告并进入降级模式。

## 6. 与其他 skill 的协作

- 仓库已配置 openwiki（存在 `.openwiki-link.json` 或 AGENTS.md/CLAUDE.md 含同步契约区块）→ commit 后的 wiki 联动**先过授权门，再执行**：`openwiki-sync` 会向关联的 wiki 远端 执行 SYNC push，属于外部发布，受第 5 节"不 push（除非用户明确要求）"同级约束——仅授权本地 git 留痕的用户不得被隐式触发外部发布。
  - 执行前核实用户授权是否覆盖**该 wiki 远端**与**本次发布**（用户明确同意向该远端发布，或其授权范围明确包含 wiki 同步）；
  - 已授权 → commit 后经 `openwiki-sync` 完成 wiki 联动，不得只提交代码仓；
  - 未授权或存疑 → 不触发 `openwiki-sync` 推送，交付本地提交结果，并在第 7 节输出中以 `wiki_pending_sync` 把该 wiki 标记为待同步，待用户授权后统一同步。
- `prepare-project` 等优化流水线 skill 在改码前做的是父状态只读记录（staged/unstaged/untracked 快照），本 skill 是会话改动的主动记录，二者互补不冲突。
- `fix-code`、`compiler-flag-tuning`、`verify-optimization` 等流水线 skill 声明"不做 git 操作"，且其提交受显式门控（完整验收 / CLI Deliver 之后由协调者精确提交）。本 skill **不代为提交、不绕过门控**：仅维护待提交清单与每个文件的判定理由；提交由上层协调者在 Deliver/验收门控通过后统一执行。本 skill 在流水线场景下的职责收敛为——新文件跟踪/gitignore 判定、待提交清单维护，并在门控通过后响应协调者的提交指令。

## Examples（何时触发 / 何时不触发）

应当触发：

- "环境里没有 git，帮我装一下" → §0 安装。
- "这个项目里所有改动都要用 git 记录" / "每次改完都提交" → §0–§3 全程生效。
- "看看这个新文件该不该进仓库" / "把编译产物加到 gitignore" → §1 判定。
- "这次的改动可以，帮我保存到 dev 分支" → 认可 + 迁移意图双条件满足，走 §4，简报确认后执行。
- "把刚才那批改动 squash 到 release 分支" → 显式迁移意图，走 §4。

不应触发：

- "可以，继续下一步" / "没问题，效果不错" → 仅认可改动，无迁移意图：不进入 §4，不切分支、不在目标分支产生提交。
- "把 master 合并到我的分支" → 普通分支合并诉求，非 §4 的 squash 迁移场景，按普通 git 流程处理。
- "这个文件你别提交" → 用户显式排除，记录并跳过。

歧义（先澄清再动作）：

- 会话早前提过 dev 分支，用户此刻只说"可以" → 分支名早前出现不构成迁移意图，须用户此刻明确表达"保存到该分支"才进入 §4。
- "保存一下" → 未说明保存到当前分支还是另一分支：先确认范围；仅当前分支按 §2/§3 提交，涉及跨分支按 §4 确认目标分支。

## 7. 输出格式

每轮提交后（及会话结束时）输出：

```json
{
  "phase": "git-track-changes",
  "git_version": "2.39.5",
  "repo": {"branch": "feat/xxx", "head": "abc1234"},
  "commits": [
    {"hash": "abc1234", "message": "feat(scope): summary", "files": ["a.c", "b.md"]}
  ],
  "gitignore_added": ["build/", "*.log"],
  "secrets_blocked": [".env"],
  "migrated": {"target_branch": "master", "commit": "def5678", "squashed_from": ["abc1234", "bcd2345"]},
  "wiki_pending_sync": ["openwiki/<repo> (未获用户对该 wiki 远端的发布授权，待授权后同步)"],
  "uncommitted_leftover": ["path/to/file (原因)"]
}
```

## 8. 降级模式（git 装不上 / 用户不让 init）

不做任何 git 写操作，但必须：

- 维护"改动清单"：每个新文件的路径、类型、建议（提交 / gitignore）及理由；
- 会话结束时把改动清单与建议的 `.gitignore` 规则一次性交给用户，让用户能手工执行；
- 输出中明确标注 `degraded: true`，不假装改动已被记录。
