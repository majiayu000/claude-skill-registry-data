---
name: mobe-ops
description: 显式选用的 mobe 运维参考。涵盖 daemon、adapter、组织网络、GUI、PAC 和 agent 管理，也保留消息 CLI 排障命令。
---

# mobe-ops 能力面索引与运维

此路径保留给显式选择 `mobe-ops` 的配置。操作员命令的用法只写在公开 skill `skills/mobe/`
（安装登录、agent 与模型、消息、飞书、PAC）；本文件只写运维细节，并按路径指向那里。
受管会话的消息结算、PAC 请求和 OrgFS 交接见 [mobe-agent](../mobe-agent/SKILL.md)。

## 查询当前命令

**凭记忆断言"mobe 没有这个能力"之前,必须先枚举命令面**:

```sh
mobe help [--json]          # Typer 注册树生成的一级清单(含隐藏一级入口)
mobe --help                 # 面向人的可见顶层域
mobe <域> --help            # 该域全部可见子命令
mobe <域> <子命令> --help   # 参数面
```

`mobe help` 不维护第二份手写快照；命令组注册进 Typer 后会自动进入清单。

实案(2026-08-26):只查了 `adapter add`(要现成凭据)就断言"创建飞书 App 只能
人工在后台做";实际 `adapter add` 默认流程就能自动创建 App。
**--help 是权威,记忆和本文件都只是索引。**

## 命令组迁移（0.5.5.2）

使用 `org service`、`org fs`；
`host` 保持顶层。旧顶层路径不是别名：退出 2，stdout 为空（含 `--json`），
stderr 只输出 `moved: mobe <旧参数>  →  mobe <新参数>` 一行。
裸命令组显示帮助并退出 2；例外为 `init`（初始化）、`daemon upgrade`、
`agent tiers`、`routine templates`（默认报告）。

## 能力面地图(按域)

### daemon 生命周期与诊断
- `mobe init`、`mobe login`、`mobe logout`、`mobe doctor` 的用法见公开 skill `skills/mobe/references/setup.md`。
  运维要点：`mobe init` 已含平滑重启逻辑，**不登录**，没有账号的 home 上只启动 bootstrap daemon。
- 输出约定(所有命令):`--json` 时 stdout 恰好一个 JSON 对象且必带 `ok`;`ok:false` 退出码为 1
  (`doctor` 有 fail 项、`adapter scopes check` 缺必需 scope 时也是),参数错误退出 2;进度、提示、确认
  只在 stderr,不要从 stdout 截取设备码或链接。
- `mobe daemon status [--json]` — daemon 运行状态（原一级 `ps` 的 daemon 段；`ps` 已随 R7 退役）
- `mobe daemon service install|uninstall|status` — 管理当前用户的 launchd/systemd daemon 服务。
  install/uninstall 需交互确认或 `--yes`；Windows 返回 `SERVICE_PLATFORM_UNSUPPORTED`。
  wheel/`uv tool install` 没有 post-install hook，首次安装用 `mobe init --service`，或 init 后
  显式 install。已接管的 `daemon restart`/upgrade 只经 supervisor 重启。macOS 已安装的旧
  `Background` plist 不自动迁移；运行 `mobe daemon service install --yes` 会短暂重启 daemon
  并写入 `Interactive`，新安装无需额外命令。自动安装路径保留已有优先级。`mobe daemon service status`
  和 `mobe doctor` 会说明 Background 优先级可能限速磁盘 I/O 并给出该命令；`mobe doctor --fix`
  也会应用新优先级。launchd 安装或修复会检查当前服务环境和进程 ancestry，确认命令在 daemon
  进程树内时拒绝；无法判断时也会要求从外部终端重试。systemd、uninstall 和被重新挂到其他父进程的
  子进程不受这一项 launchd 检查覆盖。
  socket pid 必须等于 supervisor 报告的新 job pid。`restart.supervision` 为
  `supervised|unsupervised|lost`，`lost`
  是失败。plist/unit 及其目录必须属于当前 uid，且不能由 group/world 写入。label 已加载但文件
  缺失时不得回退为非托管重启；先按 doctor 提示人工卸载旧 label。`doctor --fix` 可修复可归属的
  游离 daemon 和模板漂移并保留旧文件备份；外国 plist/unit 一律不改。
- `mobe agent list [--json]` — agent/connector 运行状态（原 `ps` 的 connector/session 段）
  Cell diagnostics: `agents[].runState` is the additive local run observation;
  select the canonical `uri`, not a short name. `mobe agent top [--wide] [--json]`
  shows the same projection under `actors[].runState` (canonical `actor`). Human
  output includes reason, measured turn age, base state, certainty, scope, health
  and permission capability. Top's `LEGACY` column is the prior log/contact
  heuristic, not run state; JSON `state/stateDetail` retain their prior meaning.
  Missing runState means `unknown (unsupported)`, never idle. Failed agent queries
  return an error, not an empty fleet. `daemon status` is still daemon-only, not
  an agent-status substitute; do not restore the retired root `ps` command.
- cell 运行时排障（cell authority 为 `user:u.<sub>`）：无头消息一直 pending、`agent.attach` 的
  `cell.state` 为 `deferred` 时，先检查 `<MOBE_HOME>/settings.json` 是否含 `userId`（缺则运行 `mobe login`）并查 daemon 日志（`state/logs/daemon.jsonl` 或 `mobe log`）里
  `cell.runtime_unavailable` 的 `reason`（`keys` 为不符的键名）：`authority-uid-missing`＝没有 uid（用 `MOBE_OWNER`
  部署的补设 `MOBE_USER_ID`，登录态 home 缺 `userId` 的按登录线文档重新登录，再
  `mobe daemon restart`；uid 每个 serving 代只解析一次）；`cache-identity-mismatch`＝
  `state/cells.sqlite3` 属于旧版本或另一身份；`cache-unreadable`＝读不出（只有 `-wal/-shm`、
  文件损坏，或 daemon 正在 checkpoint，可重试）。日志 `cell.document_blocked`＝OrgFS 上该路径
  有本机不采纳的文档（旧写法、他人改写、另一身份的副本），本机在该 space 的写出被阻塞，其他 space
  照常。代码从不删除、改写或迁移这些文件与文档，也没有修复命令：一律照
  `docs/guides/migration-cell-authority-uid.md` 人工处理（停机后离线备份并移走 cache 三文件、`mobe org fs rm` 移走
  本人的旧文档），文档移走后下一个 pass 自动写出并记 `cell.document_unblocked`。
  `carrier-deliveries` is not whole-terminal coverage. `permission=unsupported`
  means `coverage.permissionWait=false`, not "no permission wait". `turn-age=-`
  is unknown, not zero. `suspected-stuck` is a warning, never proof of deadlock;
  it does not kill/restart a process or approve/deny a request. Provider blocks
  remain separate from permission waits, including on a stopped agent.
  No remote run-state or Lark notifications are added. `scope=carrier-deliveries`
  means the producer did not negotiate whole-session coverage: the row is
  unknown/partial, not idle. Claude Channel, Pi attach and the interactive
  Codex carrier negotiate coverage on the member relay and refresh their current
  open run (`agent.member.turn.refresh`) when they find a new daemon epoch, so a
  disconnect, a lost end pulse or a daemon restart is replaced by the real
  current state without extra inbox traffic. A refresh is observation only: no
  turn event, no fetch/ack/reply.
  Codex whole-TUI and permission evidence require separate E2/E3 acceptance;
  CLI goldens are not native acceptance. See
  `contract/daemon-lifecycle/run-state.md` and
  `contract/daemon-lifecycle/interactive-turn-refresh.md`.
  UUID addressing: 人类视图每行以 `display(a.<id>)` 开头（显示名，否则 actor 名，括号里是
  不可变的 agent id；无 id 的旧记录只显示名字）；`--json` 行新增 `agentId` 与 `displayName`
  （null 表示显示名就是 actor 名），其余键不变。地址取 `uri` 字段，不要手拼
  `agent:<owner>:<machine>:<actor>`。id-form 开关打开后，官方地址是
  `agent:<owner>:<machine>:a.<id>`；开关打开前 `uri` 仍是名字形态。见
  `contract/identity/agent-naming.md`。
- `mobe agent rename` 的用法见公开 skill `skills/mobe/references/agents.md`。改回 actor 名会清空 `displayName`；
  目前任何能调用 daemon 的人都可以改名（裁定 U2）。错误码：`AGENT_NOT_FOUND`（目标不存在）、
  `AGENT_EXISTS`（名字被在用 agent 占用）、`INVALID_AGENT_NAME`（不是合法的裸名字）；
  已销毁 agent 的名字可以再用，新建的是一个新 agent（新 id，不继承旧 agent 的任何东西）；`AGENT_ERROR` 的消息以底层码
  开头，`DOMAIN_COMMAND_TIMEOUT` 表示结果未知，先 `mobe agent list` 复查再重试。
- `mobe log --name <worker> / --actor / --since / --conversation / --correlation-id`
  — daemon 结构化日志查询;原始日志 `~/.mobe/state/logs/daemon.jsonl`
- `mobe daemon upgrade` — 只升级脚本安装（install.sh / install.ps1，`installKind=script`）：
  读安装轨道（安装回执 `~/.config/mobe/install.json`）的清单：macOS/Linux 读
  `dl.hyprial.com/wheel/<track>/SHA256SUMS`，Windows 读
  `dl.hyprial.com/wheel/<track>/SHA256SUMS.v2`（404 时回退到 `SHA256SUMS`，若回退到的
  Windows 条目旧于当前版本则按降级拒绝，不安装也不破坏现状），选本平台 wheel。摘要相同或完整版本相同默认跳过，显式 `--force` 可重装。
  核对 SHA-256 后用 uv 在隔离目录安装，自检通过才切换，切换后复查并重写回执，再
  平滑重启 daemon（操作员显式动作，不受 autoUpgrade 开关约束）。包索引、git、本地/可编辑安装是开发者
  安装，返回 `skipped:true` 与 `skipReason` 提示自行升级（退出码 0）。清单 wheel 比已装版本旧时返回
  `declinedDowngrade` 并跳过；确需回退用 `--allow-downgrade`。`--no-restart` 只安装。
  换轨用 `mobe config set updateTrack stable|nightly|internal`，同一安装的所有 home 下次升级生效；
  用 `mobe config get updateTrack` 读回（`mobe config get` 列出全部设置）。
  重启成功只由新 daemon 的 ping 事实裁定：结果中的 `restart.before/after` 都带
  `{pid, epoch, version}`，PID 与 epoch 必须同时变化，after.version 必须等于已安装版本。
  直接启动或 supervisor 托管的替代进程都使用同一 120s 硬上限，不把 30s 无阶段进展
  误报为失败；只有替代进程退出、硬上限耗尽或旧 pid/epoch/version 仍在回答才发失败告警。
- 手机配对（`mobe mobile pair|status|confirm|revoke`）见公开 skill `skills/mobe/references/setup.md`。短码最多可用 5 次；用户明确同意后，电脑上的 Agent 可以执行 `mobe mobile confirm`，手机上不执行；不得替用户决定是否允许。
- `mobe version --json` — 除版本外报告 `installKind`（`script` / `developer-index` /
  `developer-vcs` / `developer-local`）、`track`、`persistentUpdateSource`（脚本安装为轨道 URL）与
  `installOrigin`（PEP 610 当前安装来源）。
- `mobe config set autoUpgrade true|false` — 自动升级开关（2026-12-10 owner 裁定：脚本安装未设置时
  **缺省 = 开**，开发者安装恒为关且拒绝修改开关或轨道）。两个设置每次只改一项，回执不明先查状态。daemon 调度器每日 03:17 / 15:17 安装新 wheel 但不立即重启，
  随后按 `top.snapshot` 判断：没有 agent 打开的 turn、没有排队消息时才自动 `daemon upgrade apply`
  重启，否则留到下一次调度。隐藏的 `daemon upgrade run` 只供 daemon 调度器使用，不能用它做本地升级。
  旧 launchd/systemd 单元由 `daemon upgrade` 或 `doctor --fix` 的升级步骤移除，daemon 启动只报告
  pending。`mobe daemon upgrade status --json` 读出 `autoUpgradeEnabled`、`installKind`、`track`、
  当前/可用版本与 pending restart。用户或 agent 要关自动升级就走这条命令，不要手编 settings.json。
- 楔死排障(doctor 超时但进程活着):看 daemon.jsonl 的 `reconcile_overrun`
- `mobe org service expose <port> --target unix:/绝对路径|tcp:127.0.0.1:<port> [--proxy-protocol v2|none]`
  —— 通过 mobe-tailcat 边车（Tailcat，随 wheel 分发）把本机服务暴露给组织内的设备；默认 PROXY v2，
  首帧带来源地址和对端设备的 nodekey（TLV 0xE0），服务端再经边车的有效成员表把 nodekey 映射为用户，不读组织目录做准入。
  v2 只允许 unix target（本机任何进程都能连 tcp 回环端口并伪造头）；查不到来访者身份时直接断开，
  不会转给后端。tcp target 必须显式 `--proxy-protocol none`，此时不带任何身份。
  `org service unexpose <port>` 删除；`org service exposures [--json]` 查看 daemon 持久 desired set；
  `org service whois <ip:port> [--json]` 只查对端 nodekey（R7 由 `network peer-key` 改名）。unix target 的父目录必须属于当前用户且
  权限恰为 0700。不要绕过 daemon 直接写 sidecar stdin。
- 组织网络：`mobe org create <org>` 建组织。超时或出错后，用错误里给出的 `--space-id <UUID>` 加上相同的名称和 `--parent` 重试。daemon 会按创建者专属 intent 恢复，不会重复建 space；不带 `--space-id` 重跑会新建另一个组织。
  只有显式 `creating` / `partial` 状态表示创建未完成。生命周期标记缺失、缺少 state 或 JSON 损坏时按 ACL 绑定回退：有绑定为 `legacy-active`，无绑定为 `partial`。JSON 损坏、未知状态及无效/内容未到达的设备行会出现在 `org network --json` 的 `dataProblems` 与 doctor 警告中；设备行问题不阻断同一空间的其它有效设备。
  设备发布失败时，create 输出 `published:false`、`ok:false` 并退出 1，可带输出里的 `spaceId`（`--space-id`）重试。`org network` 的不可用原因是 `creating`、`partial` 或 `policy-denied`。
  `mobe org repair [org]` 默认只读列出不完整创建。显式 `--apply` 才恢复当前 owner 的候选。不得用生产运行做测试。加入、切换与邀请（`org join`、`org use`、`org list`、`org invite`）的用法见公开 skill `skills/mobe/references/setup.md`。
  运维要点：`org invite` 只生成核验账号和设备的 `mobe://join#v4…` 长链接，受邀人需要 0.5.7 或更新版本；不再接受 `--user`，
  `--json` 不含 `user` / `member` / `aclMember` / `short` / `shortLinkReason`（短链服务已退役）。
  `org network [<org>]` 查看网络状态。已退出或被移除的设备目前不能重新加入该组织，须在执行退出或移除前向操作者确认。
  `org use --clear` 清除默认组织。
  `org leave <org> --yes` / `org remove <org> <u> --yes` 显式确认退出或移除；
  不带 `--yes` 时交互确认，非交互调用拒绝。预览列出设备、tailnet、authority、断连影响及该设备目前不能重新加入的提示。
  确认绑定预览的 operationId 和原始 deviceIds，CLI 自动携带这两个字段；直接 IPC 不能只传 confirmed=true。
  `REMOVAL_CONFIRMATION_STALE` 表示确认缺失或预览已变，须重新预览；旧确认不会移除重新入网的设备。
  已完成操作的旧确认也被拒绝，不重复退出副作用。重新预览且没有新目标时，CLI 直接返回原回执。
  目录与 ACL 分别幂等移除，任何一步失败都不提交上层回执。
  先改 OrgFS，再撤销 tailnet；待确认/待 authority/网络失败均不等于已移除。
  `REVISION_CONFLICT` 后重跑同一命令：先看新 revision、仍待移除/已移除/新增但未选中的设备，
  再显式确认。操作 ID 和原始目标不变，不重做 OrgFS；新增设备不会自动纳入。
  已被其他操作移除的目标跳过；目标换了身份 incarnation 时拒绝，须独立新操作。
  未知结果/丢回包仍精确重放原请求，禁止改回执或删 journal 强制重做。
  `org delete` 拒绝隐式删除最后 authority。
  设备 key 在 `mobe login` 时生成；
  `mobe doctor` 的 `tailcat-sidecar`、`device-key` 两项缺失时为 warn，存在但无效时为 fail。
- Tailnet 升级：daemon 与边车须同时升级到 stdio v8 与对端控制协议 v2（同机 daemon 与边车须同批升级），
  步骤见 `docs/guides/migration-sidecar-protocol-v8.md`；维护窗口先升级固定 authority；
  不支持混合版本或自动选举。旧邀请（含 v1 及带受邀人的 v2）会被拒绝，须重新签发 v3。
  成员表只由边车维护；Directory 是发布副本，不是准入来源。一次性离线迁移遇到
  `MIGRATION_AUTHORITY_MISSING` 时补齐明确的 owner 设备 pin，禁止任意选择设备（0.5.5.1.1）：
  先 `mobe org migration-status --json` 看每个 org space 的 pin/回执/accepted-rejected-dropped/
  lastError、skipReason 与检查失败的 `skippedSpaces`；查询在 daemon 运行或停止时均为只读。
  停止 daemon 后再运行 `mobe org pin-authority <spaceId> --device <deviceId> --yes`，
  确认期间持有 daemon 状态锁，`daemon.lock` 缺失时由锁机制创建。确认后写入 settings.json 的 pin。
  边车成员表已存在时拒绝 `MEMBERSHIP_ALREADY_INITIALIZED`，此时用 `org repin`。设置完成后启动 daemon，authority 设备先起。
  成员节点同样要先 pin（authority 是本机事实，远端 owner 行哪怕只有一行也不自动选用）。
  0.5.5.1 留下的 `pending` 回执每次启动都按当前本地文件重算并改写（旧请求在
  `diagnostics.supersededParams`），该跳过的空间回执改为 `skipped`；只有 `complete` 回执是权威的。
  错误信息里列出候选 deviceId（不含地址/密钥）。可选 `forwarding.tailnet.authorityDefault:"self"`
  让本机在多设备 owner 且无 pin 时自选为 authority（默认关闭，不要在成员节点打开）。
  已删除的 org（`directory/org.json` state deleted）、已离开的 org、零设备行的探针 org 会被跳过，
  各记一条 `membership.migration.skipped {spaceId, org, reason}`，不再导致启动失败。
  重命名主机留下的同密钥旧行按 `updatedAt` 保留最新一条，丢弃项写进回执 `diagnostics.droppedDeviceIds`；
  损坏的 `updatedAt` 不再拒绝整行。回执 `lastError:{code,at}` 保存边车最后一次拒绝码。
  启动失败事件 `daemon.start.failed` 带 `code`、`attempt`、`backoffMs`；连续失败计数在
  `state/daemon-start-failures.json`（`mobe doctor` 的 `daemon-start-failures` 行），受管（launchd/
  systemd）daemon 在第 2 次起失败后按 5s·2^(n-1)（上限 60s）退避再退出，SIGTERM 可打断；`daemon.ready` 清零。
  已完成迁移后丢失成员文件须人工恢复备份；不要删迁移回执来触发重新导入。
  authority 失联时有效 roster 租约最多 300 秒；到期关闭现有业务连接，只保留控制通道，恢复后刷新。
  重启普通成员不能续用磁盘中的旧租约。分别检查 sidecar/control/member/zenoh/orgfs readiness；
  恢复 authority 时 member 可以立即为 true，普通成员须重新获取租约。就绪字段不等于消息已送达。
  首次 create/join 探测空成员表使用不带 tailnetId 的 status；未知 tailnet 的定向 status
  返回 `MEMBERSHIP_NOT_INITIALIZED`，不要把任意成员表错误当作空表。
  OrgFS 检查候选供方节点时，须能解析其设备归属，且所属主体须是目标 space 的当前成员。
  处理同步和 blob 请求时，服务端检查请求中的 author 是否为该 space 的成员。已移除的 author
  只能同步该 space 的 `meta` 文档（可包含后续成员变更），不能同步 `tree` 或内容文档，也不能获取 blob。
  re-pin 使用 `mobe org repin <tailnetId> --authority <deviceId> [--control-port 7448] --yes`。
  先停止所有节点的写入与 daemon；命令持有本地 daemon ownership fence，运行中拒绝
  `NETWORK_NOT_QUIESCENT`。这里“离线”只指各节点业务停用，不是零网络：边车仍开 control/peer
  listener 并 refresh/announce；本地 fence 不是全网写锁。预览列出旧/新 authority 和受影响设备；
  不带 `--yes` 须交互确认。
  命令由边车保存变更前备份，然后更新 pin；不删除旧 authority 的成员身份。结束必须重启，
  先启新 authority，再启其它节点。命令不复制跨机表；转移前须把完整 authority 表及操作回执
  通过备份恢复到新节点，不能用普通成员的部分状态替代，也不能手改 JSON 重建。
  lost response/中断后以相同 tailnet/device/port 重跑；待决操作不能换目标，禁止删回执强行重做。
  这不是在线转移、自动选举或自动回滚。维护协议与验收见仓库
  `docs/design/tailcat-cycle-fix-contract-2026-10-27.md`。
- worker 的上游代理不再由 mobe 管理(owner 2026-11-27 第 21 条):`workerProxy.*` 设置与 `mobe config set workerProxy.*`
  已删除,settings.json 里残留的 `workerProxy` 段不再读取。worker 沿用 daemon 自己环境里的代理(含 all_proxy 派生);
  绑定逻辑模型的 worker 经本机 Magpie 网关,启动时 `NO_PROXY`/`no_proxy` 自动含网关地址与回环名,访问上游的代理由 Magpie 自己负责。
  ⛔ 重启生产 daemon 时不要剥掉代理变量。
- `mobe config set dispatch.reminder "<text>"` —— `workflow plan` / `workflow run` 附带的派单 tier 提醒
  (Allen 2026-09-28 定:执行节点用 fast、规划设计节点用 strong;只是提醒,不改派单)。
  文本存在 `<MOBE_HOME>/dispatch-policy.json`,文件缺失时用出厂默认;置空字符串即关闭。
  `mobe agent tiers --json` 的 `reminders` 显示当前生效值;文件损坏时 plan/run 照常派单,
  只在 `reminderError` 里报原因,而 `agent tiers` 会直接报错,用这条 `config set` 覆盖写即可修复。

### 应用安装（已退役）
- 应用安装体系已于 2026-10-03 退役（Allen 裁决）：catalog、制品下载、manifest 命令挂载均已删除。
- `mobe socialware install ...` 保留占位入口，接受并忽略全部参数与选项（`--yes/--check/--force`），
  统一返回错误码 `COMING_SOON`、消息 "mobe socialware install is coming soon"、退出码 1；**不会静默成功**。
- 不要把退役的一级 `mobe install <app>` 当作别名；安装能力会在未来版本重新加入。

### GUI 工作空间
- 启动方式、`--with-dev-tools` / `--live-source` / `--gui-home`、`--stdin-stop`、单 host 进程、退出码与
  当前 NOT_RUN 项只写在 `docs/guides/gui-dev-mode.md`；升级冒烟（`dev_upgrade_smoke.py apply --gui`）见
  `scripts/ops/README.md`。`mobe gui` 先确保 daemon（stderr `gui-daemon-ensure`），关闭 GUI 不停 daemon，要停用 `mobe daemon stop`。
- 远程使用（SSH 隧道）：`mobe gui --no-open --json` 的 `handoff_path` 指向 0600 的 `launch.url`，内含带一次性
  `#grant=…` 的 URL（handoff 完成起 60 秒内有效、只能用一次）。隧道本地端口等于远端端口，浏览器用 `127.0.0.1`：
  `ssh -N -L <port>:127.0.0.1:<port> <host>`。
- agent 代用户启动 GUI、而用户要从另一台机器打开时，必须在回复里立即、直接把 handoff 文件里的 URL 交给该用户，
  不得写入日志、工单、提交信息或共享频道：这 60 秒内它就是登录凭据。不得把 fixture、mock、空白页或 HTTP 200
  当作真实登录/会话验收。

### adapter(飞书网关)生命周期 —— 全部自动化,无需人工建应用

- 0.5.5.1 起，adapter 使用独立 desired-state 集合（schema 3），不再是 harness。
  旧状态中的同名 agent/adapter 会迁入各自集合；新建仍拒绝同名。pins 不迁移、不改名。
- **降级先恢复状态，再装旧版本**：先停止 daemon，用新版执行
  `mobe adapter downgrade-state --json`，成功恢复 schema 2 后再安装、启动旧版。
  此命令持 daemon 独占锁并校验首份迁移前备份的 SHA256；备份不存在、摘要不符或
  迁移后 desired intent 已变更时拒绝。失败时保留新版、状态和备份，请运维核对；
  不手改 schemaVersion，不删除状态。恢复后不要先启动新版，否则会再次迁移。
  备份在状态 SQLite 的 `adapter_model_backup` 表中，重复迁移不覆盖；pins 和 inbox 不回退。
  新建 home 没有旧备份，不能用此命令降级。旧版直接读取 schema 3 会明确拒绝。
- 接入飞书 App 的操作员步骤（`adapter add`、`scopes authorize|check`、`status|start`、`route candidates|add`、
  绑定 agent、往返验证）见公开 skill `skills/mobe/references/lark.md`。以下是运维细节。
- `mobe adapter add <name> [--new]` 成功后自动尝试热加载到运行中的 daemon，结果见 `daemonReload`。
  设备授权流需 TTY：无人值守时用伪终端代跑以获取授权链接并发给人点批准。
  `adapter add <name> --app-id ... --secret-file ... --route <name>=<chat_id> --force` 覆盖同名 adapter 并补路由。
- 已知缺失 scope 时,用可重复的 `mobe adapter scopes authorize <name> --scope <scope>`
  只生成 `open.feishu.cn/page/scope-apply` 预选权限链接;它不调用飞书写接口,也不改
  App 已声明能力。请人开权限一律给这个预选页,不要给需要用户自己查找权限的开发者后台页。
  当前「对未声明 scope 有效」的实证样本数仅为 1,不可据此断言它总有效。
  `--scope` 与 `--interactive` / `--capability` 互斥;缺失 scope 无法可靠解析时不猜,
  保留命令给出的开发者后台兜底及原因说明。
  运行时配置为 Larksuite 且权限错误未带官方链接时,不生成 Feishu 预选页;
  输出 `authorizationUrlReason=larksuite_console_url_missing` 说明原因。
- `mobe adapter reload` — **增量热加载**新/改 adapter 进运行中 daemon
- `mobe adapter start/stop/status/list/remove`;`remove` 成功后也会自动尝试热加载，
  `list` 的 `agent` 列显示当前绑定
- 入站绑定写在 agent 的 cell 文档里（步骤见 lark.md 第 4 步）；去掉该成员即解绑。一个 agent 可绑多个
  adapter；同一 adapter 被多个 agent 声明时路由失败关闭（无人接收）。
  旧的 pin/unpin 与 authority 子命令已退役,见 `docs/guides/cell-authority-migration.md`
- `mobe adapter user-auth check|complete` — lark-cli 用户凭据检查与设备流收尾
- `mobe adapter identities` — 平台身份 ↔ mobe owner 映射(白名单校验源)
- 本机 agent 与 adapter 不得同名。adapter create/add/onboard/start 与 agent create/start
  会拒绝冲突；例如 agent 用 `worker`，adapter 用 `worker-feishu`。`--force` 不绕过此检查。
  旧配置中的冲突由 `mobe doctor` 报 warn；`doctor --fix` 不改名，需人工重建 adapter。

### PAC workflow 与 routine
- `workflow plan|run|inspect|list|cancel` 的操作员用法见公开 skill `skills/mobe/references/workflows.md`；complete/fail 携带当前 request-id 与 reason-ref。
- `mobe workflow gc --dry-run [--json]` 只读预览下一次有界回收会删除的 workflow-owned
  worker agent；不带 `--dry-run` 会拒绝。选择规则与 daemon 内独立 PAC GC 服务相同，
  借用 actor（即使名字以 `wf-` 开头）、未关闭图、清理未完成、在线或 cell 绑定了 adapter
  (cell runtime 不可用或 cell 未加载时按已绑定处理,报 `adapter-bindings-unknown`)的 worker 都不会删除；`mobe doctor` 的 `pac-gc` 项显示上次 pass 与当前 backlog。
- `workflow-worker-cleanup` 的 `attention` 不是终态：daemon 在兜底扫描中自动重试（新 lifecycle
  operation id），本 actor 自己的旧实例（PAC 标记指向本图本节点，或无标记但 entity token 与回执一致）
  会被停掉并收敛到 `complete`；只有外来标记/外来 entity token 持续 attention，需人工核对。
  失败重试按 attempts 指数退避（5 分钟起翻倍，上限 6 小时）；扫描每 30 秒一轮，在途（含 graph authority effect 池）+新放行的重试最多 2 个；只限重试，首次评估（部署时约 186 个回填）、
  worktree-cleanup、expansion-preflight 不计入，开放图不保证有空闲 effect 线程。
  `worker_in_use`：agent 的 cell 绑定了 adapter（绑定未知按已绑定），或有已注册交互会话且在线（presence 缺失/报错按在用处理；
  已接线但未就绪的重启窗口读作离线，可能被 stop、不会被删），GC pass 报告如实记录 destroy 复核拒绝原因，
  cleanup 不停、GC 跳过、destroy 复核拒绝（`worker-in-use`），`lastObservation.inUse` 说明原因；
  释放（从 cell 去掉 adapter 成员/退出会话）后下一轮自动继续，否则由人决定。
- 工作流 YAML format 2 使用 name/nodes/edges/workers/defaults/on_failure。旧 targets/await/retry/report_to 执行格式已退役。
- 节点默认独立临时 worker，显式 worker 键共享上下文，owner 全 URI 显式借用已有 actor。
- 图结束回收所属 worker；借用对象不被接管或停止。完成是显式 flag，不解释回复文本。
- on_failure 为 terminate（默认整图失败回收）、continue（独立分支继续）或 hold（等待负责人处理）。
- 相对 timeout 在派图时确定固定截止，等待依赖计入预算；不自动顺延或重试。报告需显式节点。
- routine format 2 显式选择 mode: scheduled/source。定时模式串行、跳过重叠与错过周期，source 模式按任务 UUID 去重。
- routine 默认创建并持有常驻协调 agent，也可执行工作；rm 回收自己拥有的 actor，pause 不回收。
- `mobe routine pause <name>` 停止新派单。已接纳的任务沿用原 request ID 和截止时间，暂停或 daemon 重启后仍可提交结果。正常调度中对同一在途图按 8–60 秒退避复查，暂停期间至多每分钟复查一次。worker 离线或读取失败时保留原图，以 PAC 的终态和原截止为准；`resume` 从下一个调度时段继续，跳过暂停期间错过的时段。
- routine 的 `launch` 决定其常驻协调 agent 的运行时；省略时 schema 默认 `{tier: fast}`，会解析成 fast 档第一候选 **codex/gpt-5.6-luna**，而不是所属 agent 的 harness/model。注册自驱 routine 时必须显式写与所属 agent 一致的 `launch`（字段与 CLI 的 `--provider/--model` 同名同义；如 `launch: {harness: claude, provider: deepseek, model: deepseek-flash}`，`tier` 与显式 harness/provider/model 二选一）。`routine add --template` 没有 launch 参数，需用带 `launch` 的 routine YAML 执行 `routine add <file>`，或注册后用 `routine set <name> <file>` 替换。
- `mobe workflow list [--all]` / `mobe routine list [--all]`：不加 --json 时输出人读的表格。agent 默认只看到自己派的（或自己拥有的），加 --all 看本节点全部，不需要额外授权；主人在终端里直接运行，默认就能看到全部。--json 每行带 `lastProgressAtMs`（该图最新一条 journal 事件的时间；显式心跳命令 `workflow progress` 尚未提供，计划中，见 #1210）、`currentNode {nodeId,state}`（按依赖顺序第一个未完成的节点）（workflow），以及 `lastDispatchAtMs`、`lastOutcome`（routine）。判断是不是卡住，看这两个字段，别只看 state=running。
- `mobe workflow gc --dry-run [REPO ...] [--all]`：只读检查本机 Git worktree；目录或其 gitdir 链接已丢失、有未提交文件或有未推送提交都算 leftover。它只为已合并且干净、且 24 小时内没有活动的树建议 remove(刚从 origin/dev 新建、还在被 worker 用的树看起来和已完成的一样，所以按该树自己的 index/HEAD 修改时间排除)，建议前会提示先确认没人在用；只为 git 标记为 prunable 的树建议 prune；默认同时按 origin/HEAD、origin/dev、origin/main 判断是否已合并，不会执行这些命令。
- `mobe workflow overview show|publish <space>`：PAC 总览页。`publish` 把本机的任务线、Workflow 和 Routine 写成 orgfs 空间里的 `pac-overview/nodes/<节点>.js`（blob，只在内容变化时写），维护工作项视图资产 `pac-overview/work_items_view.js`，并维护合并所有节点的 `pac-overview/index.html`；它还会拉取其他节点尚未到达的文件、刷新本机 checkout，最后输出可以直接用浏览器打开的 `file://…/index.html`。页面每分钟自动重载。图数据只包含运行这条命令的调用方看得到的图，节点输出会脱敏并截断；页面另带 org 的全部工作项（状态、负责人/指派人、清单、验收标准、依赖、最近 20 条日志、打开/关闭时间；日志、验收与清单文本脱敏并截断），发布到某个空间即对该空间的读者可见。⚠️ 信任边界：空间里任何有写权限的成员都能往页面上放脚本，所以只发布到所有写入者都可信的空间；`publish` 会开启并保持本机对该空间的只读 checkout（`mobe org fs space checkout <space> --disable` 关闭）。
- workflow history list/status 只读查询旧任务。切换会终止并归档未结束旧任务；空 home 也有旧写入屏障，不代表存在历史任务。

最小任务书示例（先替换工作目录与任务，再 plan/run）：

```yaml
version: 2
name: example
on_failure: terminate
defaults:
  launch: {tier: strong, cwd: /absolute/worktree}
  timeout: 1h
nodes:
  - {id: work, task: Complete the approved work and record verifiable evidence.}
```

定时协调示例：

```yaml
version: 2
mode: scheduled
name: coordinate
role: dispatch
schedule: {interval: 15m}
launch: {tier: fast}
task: Check current work and dispatch necessary child workflows without duplicating accepted tasks.
on_task_timeout: {action: escalate, escalate_to: 'user:owner'}
```

### Workflow 图与公共订阅
- Plan, run, inspect, list and cancel: see `skills/mobe/references/workflows.md`.
- `mobe workflow complete/reset GRAPH NODE` uses the current request and evidence;
  reset is explicit rework and never an automatic retry.
- `mobe workflow worker stop|restart GRAPH ACTOR` controls only graph-owned workers.
  Stop fails unfinished work immediately. Restart retains unfinished work.
  After a system timeout in a held graph, the graph owner can restart the worker
  to rearm the expired relative timeout on the next request. Inspect existing
  work first. Wait for the new request ID before completing. Live deadlines,
  absolute deadlines and parent limits still apply.
- `mobe workflow notify resend GRAPH` retries only undelivered notifications, and
  `workflow migration status` reports schema-8 owner migration.
- `mobe workflow events GRAPH --snapshot --json` reads one snapshot cursor;
  `workflow events GRAPH --after CURSOR --journal-id ID [--follow] --json` provides
  strict cursor-based resumption. `workflow inspect GRAPH --node NODE --context --json` is read-only,
  uses one cursor, and never reads reference bodies or inbox messages.
- Cursor resync, immutable refs, assignment projection, follow termination, and
  stderr-only stream errors retain the public contract in the contract documents.

### agent / worker / 消息
- **主 Agent**：每台已登录设备一个（默认名 `mobe`），登录后由 daemon 创建、不带 harness。`mobe agent list --json` 中带 `"main": true`
  的那一行就是它，`mobe agent list --main --json` 只列这一行。可改名、停止和 `mobe agent reset`，不能删除（`MAIN_AGENT_UNDELETABLE`），
  也不能搬到别的设备。reset 适用于任何 agent，清掉 harness、模型绑定、启动设置、harness 参数与工作目录，
  保留地址、名称、头像、记忆、会话、群组与主 Agent 标记。用法见公开 skill `skills/mobe/references/agents.md`「Rename, reset or delete」。
- **Agent 会话以用户身份行事**：本机同一系统用户的调用方（含 agent 会话）都视为本机运维者，可直接运行设备、用户密钥、本机模型账号、
  `mobe agent model`、`mobe agent reset`、`mobe agent destroy`、`mobe adapter remove`、`mobe message retry-member-delivery`、
  `mobe daemon proxy` 等命令。不是从本机 IPC 来的请求（手机、组织对端与转发）以 `LOCAL_OPERATOR_REQUIRED` 拒绝。daemon 不检查用户是否同意：
  删除、重置或改动账号前，先在对话里说明将执行什么并等用户同意，不擅自加 `--yes`。普通成员 agent 的受管 Claude 会话仍拒绝
  `mobe agent destroy`、`mobe daemon`、`mobe init` 与 `mobe org fs`，受管 Codex 会话的沙箱会拦住 daemon 连接；
  主 Agent 没有这两项限制（它在 Codex 下的命令不受沙箱限制，用户在启动参数里指定沙箱除外）。被拒时不要绕过，把完整命令交给用户运行。
- Codex `skills/list` 的技能加载错误只产生提醒，不阻止 agent 启动；有错误的技能不会加载。
  查看启动结果的 `warnings` 或 daemon 日志的 `codex.skills.load_warning`，按脱敏后的错误原因修复。
  Squire 缺少 YAML frontmatter 时，没有自动修复命令。由用户手工补齐 frontmatter；自定义技能也须手工修复。
- `mobe agent start codex|claude --name <name> --effort <level>` 在 `--` 前设置推理强度；支持交互、headless 与 resume。Codex 接受 `none|minimal|low|medium|high|xhigh|max|ultra`，Claude 接受 `low|medium|high|xhigh|max`；模型支持集由原生 harness 决定。不传时，DeepSeek/mobe 模型厂商显式注入 Codex `high`、Claude `max`；原生 OpenAI/Anthropic 不注入值。不与尾随原生 effort 参数混用。详见 `docs/reference/harness-model-providers.md`。
- P2 DeepSeek 的启动环境缺少有效 agent key 时立即拒绝启动；补齐授权 grant 后显式重启，不靠重连修复，也不回退宿主 key。此处是启动授权检查，不新增运行中撤权保证。
- `mobe agent attach <name> --json` / `mobe agent detach <name> --json`
  — 把一个不由 daemon 托管的外部 harness（如云端 Claude Code 会话）接成 agent：登记身份，
  记录 `custody=external`，agent cell 只有这一个 harness 成员。daemon 不启动、不恢复、不停止它，
  也不绑定默认 routine；`mobe agent start <name>`（及 lifecycle 启动/恢复/routine 唤醒）对它一律
  `INVALID_ARGUMENT` 拒绝；`agent create` 不接受 `custody` capability（只有 attach 能写）。
  消息照常进它的收件箱。同名重复 attach 不变（`changed:false`）；
  已被 daemon 托管的同名 agent 拒绝（`AGENT_EXISTS`）。detach 只移除 harness 成员，
  身份、id、收件箱与历史保留，消息继续排队到再次 attach；它不是 stop/destroy。
  cell 成员以 agent 记录为准：手工加进这个 cell 的成员会在下次对账时被移除。
  OrgFS 不可用时 attach/detach 与收发照常，`cell.state` 为 `deferred`，恢复后自动补齐 cell；
  `skipped`＝owner 不是 OrgFS 作者、不建 cell；`refused`＝cell 被拒（如已 retire），不自动重试。
  ⚠️ 读写身份（未登记会话的外部 harness）：`message batch --from <name>` / `reply --from <name>` /
  `ack --from <name>` **只在显式 `MOBE_SENDER_AUTH_MODE=observe` 下可用**；`enforce` 下一律
  `SENDER_NOT_AUTHENTICATED`，未登记会话的 attach harness 没有受支持的收发路径；操作员也不能代它回信或 ack。
  **0.5.5.4 不支持在 `MOBE_SENDER_AUTH_MODE=enforce` 下使用 attach（默认为 `enforce`）**
  （attach is not supported under `MOBE_SENDER_AUTH_MODE=enforce` in 0.5.5.4; the default is `enforce`；per Allen 2026-11-07）。
  无会话时 `message read --from <name>` 被会话围栏拒绝（`STALE_SESSION`），正文以 batch 为准。
- `mobe agent grant <actor> --capability <cap> --scope <scope> [--grant-id <id>] [--revision <n>] --json`
  记录当前 agent 化身的授权；新 id 默认 UUID、revision 默认 1，更新同一 id 必须递增。
  `agent grant <actor> revoke <id>` 撤活动记录；`agent grants` 看全局台账，单个 actor 的台账与含销毁前的历史用 `agent grant <actor> list --audit`。
  scope 闭集：agent-home=`self`（不可撤）、isolation=`directory|container`、org-context=`accepted`；
  see-actors/send-to 为 principal URI JSON 数组；tool-surface 为名称 JSON 数组（`channel` 能力已退役）；shared-path 为 `{"path":"/absolute/path","mode":"ro|rw"}`。
  本片只记账与格式校验，不限制运行权限，不代替 secret grant，也不证明调用方身份；执行者记为本机 host owner。
- `mobe agent teleport <name> --to <node> [--dry-run | --yes] [--json]`
  — **暂时不可用**：正在改造。任何调用（含 `--dry-run`）都以 `TELEPORT_RUNTIME_UNSUPPORTED` 拒绝，不询问，agent 保持原样。
  升级前没搬完的，在两台设备上各运行 `mobe agent list` 核对：只有一台有，就留那台，在那台 `mobe agent start <name>`；两边都有，
  先在其中一台启动，确认对话和文件齐全后，再在另一台 `mobe agent destroy <name>`；拿不准就两边都不删，也不要同时启动。
  留下的那台上，原本启用的 routine 可能还是暂停状态，用 `mobe routine resume <name>` 恢复。
- **每个 agent 自己的非模型凭据**:`mobe agent secret set/rotate/list/history/remove`
  管理 `<agent home>/secrets.sqlite`;值只从非 TTY stdin 输入,list/history 不回显值。v1
  不自动扫描或迁移未授权的外部旧文件,owner 核对归属后逐条导入;无 validator 的服务缺省拒绝,只有显式
  `--no-validate` 才放行。远端撤销与本地删值是 `revoke_remote + remove` 两件事,只有两条
  事件都在且值不在盘上才完成;同 uid 直接读取是已知边界。操作步骤、威胁模型与验收清单见
  `docs/guides/agent-secrets.md`。
  `agent-private` grant 的 `entry-id/field-name` 必须对应 SQLite 的 `service/field`。
  已有 grant 指向的直接旧文件会在首次解析时迁入 SQLite，核对后删除；不保留文件回退或明文备份。
  冲突时拒绝解析并保留源文件，不覆盖 SQLite。新建 agent 不生成空 `secrets/`；
  `secrets/native/` 的第三方 harness 登录态原样保留，只有空目录才删除。
- **本机模型账号**是用户可见的模型接入路径（旅程见 `docs/design/user-journey/agent-config/journey.md` M1–M7）：
  在 Magpie 中登录服务商账号或保存 Key，本机所有 agent 共用，模型再用 `mobe agent model configure` 选。
  命令见公开 skill `skills/mobe/references/agents.md` 的「Sign in a device model account」。
  下面按 agent 复制原生登录的命令与它同名不同义（GLOSSARY「本机模型账号」），按 GLOSSARY 的退役计划处理。
- **新建 Claude agent 的默认凭据**：操作者先在可信终端运行 `claude setup-token`。
  在 host 操作员终端把 token 从非 TTY stdin 传入
  `agent provider login claude --setup-token --actor <owner> --default`。
  值只存 owner 的 SQLite；默认只保存化身和条目引用，不含值。
  新建本机 Claude agent（含 PAC worker）自动获得 `default-claude` grant；不复制值。
  CLI 创建必须指定 `--preferred-harness claude`。
  `agent provider default --json` 查引用，`agent secret ls <consumer> --json` 查 grant。
  `agent secret revoke <consumer> default-claude` 撤 grant；`agent provider default --clear`
  只清默认。默认变更不改已有 agent，不覆盖已有显式 auth grant，不恢复已撤销 grant。
  已有 agent 可用 `agent secret grant <consumer> --source agent-shared --owner-agent <owner>
  --entry-id claude --field-name CLAUDE_CODE_OAUTH_TOKEN --environment-name CLAUDE_CODE_OAUTH_TOKEN
  --grant-id claude --revision 1` 显式授权。轮换或撤销后，消费者必须重启。
  原生复制仍用 `agent provider login claude --actor <owner> --default`。
  复制可刷新的 OAuth 登录给多个 agent，会使刷新相互干扰；共享默认宜用 `--setup-token`。
  旧版 provider-name 默认不支持 PAC 自动复制，必须重跑 `login claude --default --actor <owner>`。
  缺少显式 auth 环境和自有 native 根时，P1 SDK 启动永久失败：`HARNESS_CREDENTIAL_MISSING`。
  工作流所有或启动时创建的 agent，其 PTY 启动也执行此检查。
  命令覆盖和交互式 CLI 不得绕过检查。不得为每个 agent 运行 `/login`。
  操作员创建的常驻 PTY 不因缺少凭据被拒绝，来源记为 `ambient`。
  daemon 组合的 P1 Claude 环境始终选择 `<agent home>/secrets/native/claude`。
  该根的 `projects` 链接指向 `<agent home>/state/sessions/claude`。
  env grant 使用同一路径，不继承宿主的 `CLAUDE_CONFIG_DIR`。
  新建空根的 `.mobe-launch-provisioned` 非秘密标记跨重试保留。
  带标记的根须有 env grant，或由显式原生安装清除标记，才能通过检查。
  env grant 不清除标记，撤销后仍拒绝缺少来源的启动。不得手动删除标记。
  常驻交互式 CLI 的凭据限制留待 0.5.5.2 secrets 改造。
  已有的自有私密根即使没有凭据文件，也可通过来源检查，支持 Keychain-only 来源。
  文件存在时仍检查权限；系统不读取 Keychain。操作步骤见 `docs/guides/agent-secrets.md`。
- **给 agent 下发 provider 凭据**（以下旧 `user-provider` 路径归 daemon 登录用户；不回显；每条可撤）。设计:
  `docs/design/provider-login-2026-10-14.md`。
  - 已有 `user-provider` 条目可逐个授权给 agent：`mobe agent secret grant <actor> --source user-provider --entry-id <entry>
    --field-name apiKey --environment-name <ENV> --grant-id <id> --revision 1`。
    撤:`mobe agent secret revoke <actor> <grant-id>`(条目保留)。
  - OAuth 种子(显式选择;参数是 harness 名,不是模型厂商):`mobe agent provider login claude|codex|pi --actor <name> [--force]
    [--source <file>]` 把本机该厂商 CLI 的登录文件复制进 agent 的 `secrets/native/<harness>/`(0600)。
    pi 两个文件一次种入、全有或全无,`--source` 对 pi 拒 `PROVIDER_SOURCE_AMBIGUOUS`。
    一次性:过期/坏了 ⇒ 厂商 CLI 重新登录后 `--force` 重跑;不做刷新。只报 "seeded",⛔ 不声称有效。
  - Codex 的 native home 按模型厂商投影凭据策略:`openai` 使用 `cli_auth_credentials_store = "file"`
    并保留/链接 agent 自己的 `auth.json`;DeepSeek 等非 OpenAI 模型厂商使用
    `cli_auth_credentials_store = "ephemeral"`,只接收本次进程的 secret grant,active native home 中不得
    留 `auth.json`。创建、修复、升级迁移和交互启动都执行同一规则。
    旧的非 OpenAI home 若已有 `auth.json`,系统不会删除:它会移到该 agent 的私有 state 路径
    `<MOBE_HOME>/agents/<name>/state/credential-backups/codex/auth.json`(重名加 `.1`、`.2` 等,普通文件且 0600),并发出
    `CODEX_CUSTOM_PROVIDER_AUTH_BACKUP` notice。要把该 agent 切回 OpenAI，先停止或替换非 OpenAI
    启动规格并明确选 `--provider openai`，再执行
    `mobe agent provider login codex --actor <name> --force --source <notice 给出的绝对 backup path>`，
    然后重启 agent。确认新 OpenAI 启动正常后，可把旧 backup 移到同权限的批准归档位置。
    `mobe doctor --json` 的 `model-catalog` 项通过 daemon 读取一次模型目录，逐成员显示逻辑模型可用、缺失、网关不可达或未绑定。
  - 新建默认：Claude 使用前述带 `--actor` 的引用流程；Codex/Pi 可用
    `mobe agent provider login <p> --default` 记录默认名称（回执带 previous）。
    Codex/Pi 的 `agent create` 仍从本机登录复制，结果 `providerSeed.state` 为
    seeded/refused/not-configured，后两者在 stderr 给出修法。
    `mobe agent provider default [--clear]` 查/清默认。
    ⛔ 不回溯已有 agent;`--preferred-harness` 与默认不同 ⇒ skipped;只有本机调用方（含 agent 会话）能改默认;
    不给非本机 owner 的 agent 种入。
- `mobe agent start claude|codex|pi|jev --name ... [--headless] --cwd ... -- <harness args>`
  Jev 使用打包的 headless worker。先 `mobe agent create --name NAME`，再运行
  `mobe agent model status NAME --json` 读取 cell revision 和 binding revision（首次为 0）。
  使用 `mobe agent model configure NAME --harness jev --model typesafe/jev-latest --binding-revision B --cell-revision C --operation-id ID`
  保存选择。绑定时经本机 Magpie 做一次最小推理，网关拒绝时返回脱敏的 `gatewayStatus`。
  `mobe agent start jev --name NAME` 使用已保存模型和普通网关凭据。请求可覆盖同一实例下的模型。
  (headless claude 必带 --dangerously-skip-permissions)
- 测试 daemon 的网络隔离（`MOBE_NETWORK_ISOLATED=1`）规则只写在 `docs/guides/network-isolation.md`。
  操作员确认是否生效看 `mobe doctor --json` 的 `zenoh` 检查项。
  隔离 daemon 不能 `org invite`/`org join`；需要真实 membership 时改用 `tailcat_forwarding=True` 的本机 labrelay 拓扑。
- 自动升级装好新版本后的重启规则见上文 `mobe config set autoUpgrade` 一条；`mobe daemon upgrade apply [--json]`
  可手动切换，没有待重启时它什么都不做。
  `mobe daemon upgrade status --json` 的 `pendingRestart` 是待重启记录（只表示欠一次重启、何时应用）；要不要重启看
  `restartRequired`：它比较磁盘上已装版本与后台服务运行版本，没有记录时也判断。`pendingRestartState`：
  `waiting` = 需要重启；`applied` = 记录之后的新进程已在跑已装版本；`unverified` = 无法确认，建议重启；
  null = 不需要（含后台服务没有在运行）。`restartRequired:true` 时 `restartHint` 是 `mobe daemon restart`。
  不要看 `lastRun.restart.awaitingConfirmation`：别的途径重启之后，那个字段会一直停在“等待”。
  不带 `--json` 时输出给人看的摘要。手动 `mobe daemon upgrade` 安装到新版时会直接重启；没有装新东西（含 `--force`
  重装同一 wheel、拒绝降级）时不会擅自重启，按同一规则返回 `restartRequired`，提示 `mobe daemon restart`；待重启记录
  就是已装版本时提示 `mobe daemon upgrade apply`。连不上不等于确认已停止。
- `mobe agent start --tier fast|strong|super --name ... --headless` —— 由 tier 选定 harness、模型厂商与模型
  (daemon 解析并审计)。⛔ 不要再同时写 harness 名或厂商/模型参数:`agent start pi --tier super` 以前会
  **静默丢掉 --tier**,起一个没有模型的 pi(落到全局默认);现在直接 `INVALID_ARGUMENT`,什么都不创建。
  要指定模型就用显式写法:`mobe agent start pi` 加厂商与模型两个选项(见 `mobe agent start --help`)。
- Pi 的 agent-home P2 启动前置：每次启动都必须在 `--` 后显式传
  `--approve`，且 `--cwd` 必须是 Git working tree 内的目录。未显式 `--cwd` 时，agent 自有的默认
  `workspace/` 会初始化为独立 Git 仓库；绝不自动修改用户指定的 cwd。完整示例：
  `mobe agent start pi --name worker --headless --cwd /absolute/path/to/git-working-tree -- --approve`。
- `mobe agent start claude|pi|codex --headless --resume <session-id> --name ... --cwd ...` —— 恢复一个既有会话。
  不加 `--resume` 时，若同一 harness/name 已有 desired-state 行，会接续其已学 sessionRef（708）；
  Claude headless 例外（#2542）：接续时 Claude 回答没有这个会话，且该 Agent 配置目录的 `projects/` 能读、里面确实
  没有这个会话文件，才用新会话号新开；`agent list` 显示「没有找到之前的会话，已新开」（`restoreStatus: new-session`，
  后台再重启后不再显示）。旧编号记在 `agents/<name>/state/replaced-claude-sessions.jsonl`；把会话文件放回后可先
  `mobe agent stop <name>`，再 `--resume <旧编号>` 续上。
  后台在新编号存下之前就退出时，下次恢复沿这份记录接回最后一个有会话文件的编号，不另开，也不显示上面那句。
  显式 `--resume` 从不新开；用过 `--resume` 的编号在后台重启之前一直只报错不新开。
  要显式新会话请先 stop 掉旧规格再 start。id 取自 start/transfer 返回的 `sessionRef`,或 transcript 文件名
  (claude `~/.claude/projects/<编码cwd>/<id>.jsonl`)。要么续上那个会话,要么拒绝,⛔ 不会悄悄换新会话:
  找不到 transcript ⇒ `RESUME_SESSION_NOT_FOUND`(什么都不起);起了却没续上 ⇒ `STRICT_RESUME_FAILED`(worker 已停)。
  交互与 headless 之间换模式:先 `mobe agent stop <name>`,再以新模式 `mobe agent start ... --resume <sid>`(同一 `--cwd`);没有就地切换,`--replace-interactive` 已删除,CLI 以 `INVALID_ARGUMENT` 拒绝。
  `--cwd` 要与原会话一致(pi 只在当前 cwd 的会话目录里找)。
  (headless codex 带 `-- -a on-request -s workspace-write`;mobe 客户端只批准 worker 自己的 mobe MCP 工具调用,其它 elicitation 与命令/文件审批一律拒;reviewer 在 worker 线程级为 user,任何提供方下一致。批准≠授权,授权仍在 daemon 侧)
- interactive codex(`mobe agent start codex`,不带 `--headless`)的 harness 工具(`harness_reply/ack/read_body/send`)是 MCP 工具,
  需要 `on-request` 审批才能被调用:启动与 `--resume` 都自动带 `-a on-request`,审批弹窗在 TUI 里由人批准;
  `-a never` 与 `--dangerously-bypass-approvals-and-sandbox` 会被 `INVALID_ARGUMENT` 拒绝(`never` 下 codex 拒绝所有 MCP 调用)。
  `-a never` 只用于 headless。
- daemon 重启时只恢复近期活跃的 agent:空闲超过全局阈值(默认 12h)的会被标成 `idle-suppressed`,
  不再自动拉起;有待处理消息/托管、有当前 PAC 请求、设为 `always`、或显式 start 时会被唤醒。
  `mobe agent restore --threshold <如 12h>` 改全局阈值;`mobe agent restore <name> active|always|never`
  按 agent 覆盖(`always` 总是恢复,`never` 从不自动恢复)。
- 模型额度耗尽或凭据失效时,agent 会进入持久的 `blocked` 状态(`mobe agent list` 里带原因):
  进程照常恢复,但**投递被挡住**,直到人处理完原因后执行 `mobe agent unblock <name>`(幂等)。
  主人只收到一次通知;`mobe doctor` 会列出 blocked 与被抑制的数量和补救命令。⛔ 不要靠重启来解除 blocked。
- `mobe agent create` — 注册 agent 记录；未传 `--config` 时在该 agent home 的
  `config/` 建立最小显式 C，使 claude/codex/pi 默认启用 agent-home P2；未传
  `--cwd` 时默认使用同一 home 的 `workspace/`。daemon 在注册成功前准备受管 home 并触发 Cell 登记。
  普通 agent 可在零条 routine 时启动和收发消息。需要调度时用带显式 `launch` 的 YAML
  执行 `mobe routine add <file>`。已有配置可用 `mobe routine set <name> <file>`
  原地修改。用 `mobe routine remove <name>` 可删除最后一条绑定。借用的 agent 继续运行，
  routine 自有的 coordinator 按登记代次回收。
  `mobe agent list --json` 的 `agentsWithoutRoutine` 只读列出零绑定的 agent。
  managed worker 内的 `mobe message send|reply|ack --from <自身 actor>` 会从环境携带
  daemon session fence；`send`/`reply` 还必须带 `--summary`；本机人工发送用
  `--from user:<owner>`，不能以某个 agent 的名义发。
  `mobe message ack <mid> --from <自身 actor>` 只适用于有匹配 session 的 worker。
- `mobe agent config rebind <name> --source <绝对目录> [--dry-run] [--json]` —
  修复既有 P2 agent 的配置根 C。先 `mobe agent stop <name>`；命令会从 durable desired state、
  supervisor 和运行 lease 证明已静止，不以连接器列表为依据。暂存目录及子目录必须为
  当前用户所有且模式 `0700`，普通文件必须为 `0600`；符号链接、root 文件、credential 路径和
  疑似 secret 内容会被拒绝。成功后保存 durable receipt，并且只 CAS 更新 C binding；agent URI、
  incarnation、home、routine 不变。崩溃后用同一条 rebind 命令恢复。回滚用
  `mobe agent config rebind <name> --rollback <receipt-id> [--json]`；它重验 receipt、hash 和
  静止状态，恢复原 binding 后清理该次发布的 revision。遇到 `AGENT_CONFIG_CAS_MISMATCH`、
  `AGENT_INCARNATION_MISMATCH` 或 drift 错误时停止，不要覆盖现场。
- 操作员以用户身份发送、回复、建群与 @、查投递状态和会话记录的用法见公开 skill
  `skills/mobe/references/messages.md`。下面是排障与 agent 侧细节。
- `mobe message inbox <actor> [--json]` 查看收件箱。发件箱看 `mobe message outbox list --actor <actor> [--json]`(它发出、仍在
  排队的消息)。**只读**:不取走、不 ack、不清通知,
  agent 之后照样收到。MCP 的 `harness_read` 和 daemon 的 `message.pending.list` 会记录投递已读，
  运维排查使用上面的只读 inbox 命令。会话内处理投递参见 [mobe-agent](../mobe-agent/SKILL.md)。
- **发消息:summary、回复**(2026-10-15 硬切后;2026-11-21 起发送不再经 link 闸门):
  0. 给本机用户发消息时，运行 `mobe message targets --kind user --json`，使用 `local-inbox` 返回的
     `user:u.<sub>` 完整地址。不要拼接显示名。入队与飞书副本分别核对。
     `route:<adapter>:<route>` 地址已退役,发给它报 `UNSUPPORTED_TARGET`(见
     `docs/guides/migration-route-uri-retired.md`)。
  1. 发送不经 link 闸门:向其它 agent、`user:` 目标的发送都直接投递(对方不在线时照常
     进出站队列重试),不会因为 link 被挂起,结果里没有 `holdReason`,也不需要等 link 建好再重发。
     link CLI 命令与 `link.*` / `threads.*` daemon 请求均已退役;见迁移指南
     `docs/guides/send-link-and-thread-removal.md`。
  2. 命令面:
     - `mobe message send --from <自身> --to <对端> [--to …] --summary "<≤512 字节>" "<正文>"`;
       `--summary` 必填,缺失、全空白、超长都在本地报 `SUMMARY_REQUIRED`(退出 1,`--json` 带
       `data.summaryBytes/maxBytes`),不发出任何消息。
     - `mobe message reply <messageId> --from <自身> --summary "…" "<正文>"`:唯一能闭合请求的方式。
     - `mobe message read <messageId> --from <自身>`:取正文;是消费动作(记 fetched),不闭合,仍要
       reply 或 ack。
     - `mobe message ack <messageId> --from <自身>`:不需回复时结算。
     - `mobe message outbox list [--json]`:出站队列里尚未送达的消息(该命令不接受 `--from`)。
     - 会话记录(用法见 messages.md)只读,不取走、不 ack:`mobe message conversation list [--limit N] [--cursor C]`,
       `mobe message history --conversation <c.…> [--mode tail|older|after] [--cursor C] [--limit N]`。
       worker 会话内默认读自己(带会话 fence);会话外默认是本机 operator `user:<owner>`,
       看某个 agent 的视角加 `--on-behalf-of <agent>`;往前翻用 `--mode older` 和上一页的 cursor。
       `message send --conversation` 仍是旧 `conversationId`,不是 `c.` id。
     - `mobe agent top`:显示进程指标与待投递队列计数 `Q`。
  3. 单条投递只显示摘要时，用 `mobe message read` 或 `harness_read_body` 取正文。批次处理按
     [受管会话指南](../mobe-agent/SKILL.md) 中的 inline 和 spill 说明。
  4. 回复规则:只有带 reply-to 的消息才是回复(`mobe message reply`、`harness_reply`)。对请求方再 `message send`
     一条新消息不是回复:原请求仍未闭合;`message send` 返回 `openRequestsFrom`
     时 CLI 会在 stderr 提示。载体(pi、codex、claude、headless)不会在轮末替你回复(不承诺自动回复)
     ;轮末未回复的请求会收到一条 system notice「N 条请求未回复」。
  5. 拒绝码(`ok: false`,退出 1):`SUMMARY_REQUIRED`;`MESSAGE_BODY_UNAVAILABLE`
     (不可读或不存在);`MESSAGE_REPLY_UNAVAILABLE`(reply 的原请求已闭合或不存在:用 message ack 结算你这侧的行,
     若仍要对话另发新消息);保留名 `dispatch-coordinator`、`_turn-hooks` 不能注册为 agent
     (`INVALID_AGENT_NAME`)。
  6. 通过会话历史补看未获唤醒的群消息时，向前翻页用 `mode=older` 和上一页的 `nextOlderCursor`。
     只有群的当前成员能读群历史，其他人（含已被移出的）报 `CONVERSATION_NOT_MEMBER`。
  7. 群聊（`g.…`）唤醒与 @（mention）规则（2026-11-21 裁定）:
     - 一条群消息**只唤醒 `mentions` 里列出的 agent 成员**，不论作者是人还是 agent；没有 `@` 任何人的消息照常写入群历史但不唤醒任何人。
     - **群内 `reply` 默认 `@` 被回复消息的作者**：经 `mobe message reply` 或 `harness_reply` 在群内回复时，daemon 会默认把被回复消息的作者记入 `mentions`（仅当该作者仍是当前 `agent` 成员且不是自己时；回复人类 owner、回复自己或原发件人已移出群时不加）。可再用 `--mention <成员名或a.id>`（`harness_reply` 为 `mentions`）追加其他成员，或用 `--no-mention`（`harness_reply` 为 `noMention=true`）取消默认的 `@`；两个 agent 互相用 `reply` 回复会持续互相唤醒（无跳数上限），需要停止追问时请传 `--no-mention` / `noMention=true`：
       `mobe message reply <messageId> --from <自身> [--mention <成员名或a.id>] [--no-mention] --summary "<≤512 字节>" "<正文>"`
       `mobe message send --from <自身> --conversation <g.…> --mention <成员名或a.id> [--reply-to <messageId>] --summary "<≤512 字节>" "<正文>"`（`--mention` 可重复；群发送不传 `--to`）。
     - 想不被 `@` 也定时跟进并回复一个群，不要指望默认唤醒——给自己加一个定时查看该群历史（`mobe message history --conversation <g.…>`）的 `routine`，作为运行时数据配置。
  8. 载体审批(裁定 77):interactive codex 以 `on-request` 审批策略启动(有人在场,工具审批交给 TUI
     用户);`-a never` 只用于 headless,该策略下 codex 拒绝全部 MCP 调用。agent 在 interactive
     codex 里调用 `harness_reply`/`harness_read_body` 时出现审批提示是正常流程,由 TUI 前的人批准。
- **向本机用户发送文件或图片**　`mobe message send --from <URI> --to user:u.<sub> --summary "<≤512 字节>" --file <路径> "说明文字"`
  将收件地址换成上面查到的绑定 UID。图片用 `--image`，可重复。附件不能用于 `replyTo`。
  平台副本检查发送方 cell 的 `user` 连接。操作员直接发送时检查选定的本机接收设备和路由。
  按 `pushed`、`pushCode` 和 `resourceDeliveries` 分别核对文字和每份附件的结果。
  结果未知时不要换新操作标识重发。文件 ≤30MB、图片 ≤10MB，不能为空且应有扩展名。
  **路径规则**(daemon 强制,报 `ATTACHMENT_PATH_REFUSED`):agent 只能发自己 workspace
  (`<mobe home>/agents/<名>/workspace`)或自己会话工作目录下的文件。mobe home 里的
  其它文件(secrets、配置、别的 agent 的 home)和 daemon 状态目录一律不能发;指向那里的
  符号链接同样被拒。要发的截图/导出先存进工作目录再发。
  报 `reason: caller-not-authenticated` 说明这次调用没带会话凭证(不是由 `mobe agent start claude`
  或 daemon 启动的会话),与路径无关:任何文件都不能附带。
  ⚠️ MCP 的 harness_send / harness_reply 只能发文字,**不能**据此认为飞书只能收文字;要发文件就用上面的 CLI。
- OrgFS 本地文件导入和导出见 [OrgFS 交接](../mobe-agent/references/orgfs.md)。导出遇到已有文件会返回
  `reason: exists`。
- 每条收到的消息都带 `from` 与 `to`。经 adapter 来的消息的 `from` 是 adapter 地址
  （如 `adapter:lark:<名>`，回复走它），说话的平台账号在 `origin.sender`：
  `platformId`(平台账号 id)、`displayName`(adapter 自己观测到的显示名,可能为空);
  `origin.chatKind` 是 `dm` 或 `group`,另有 `platformMessageId`、`platformCreatedAt`。
  提示行写作 `<显示名或账号 id> (via <adapter 地址>, account <账号 id>)`。
  **经 adapter 来的消息,说话人是拥有该平台账号的人;mobe 不判定他是不是 owner。
  owner 的指令以 `user:<owner>` 的身份到达(GUI、CLI)。**
  查某个账号在 adapter 上记录的显示名用 `mobe adapter identities find <ADAPTER> --id <ID>`。
- `mobe user add|show|list` 是本机只记名字的人员登记(member 带 mobe owner,guest 没有),
  经 daemon 的 `identity.users.add|list`;`add` 必须带 `--confirmed-by <谁>`。
  `user list --json` 输出 `{"rows": [...]}`,每行是一个人(`userKey`、`kind`、`owner`、名字)。
  mobe 不记录谁拥有哪个 IM 账号:没有 `user bind|unbind|whois|bindings`,
  人员登记也不影响入站消息的说话人呈现。
- 受管会话按 harness 能力装配 mobe MCP 和技能。现有 Claude 和 Pi 技能计划默认装配
  `mobe-agent`。额外 MCP server、skill 和扩展仍由 `$MOBE_HOME/plugins/plugins.json` 声明，
  按 harness 能力注入（Claude `--mcp-config` / `--plugin-dir`，Codex `-c mcp_servers.*`，
  Pi `--skill` / `-e`）。

## 深挖入口

- 派单编排:`.agents/skills/mobe-workflow/SKILL.md`(repo 内)
- E2E 验收:`.agents/skills/mobe-e2e/SKILL.md`(repo 内)
- 本 skill 与实现有出入时:以 `--help` 和源码为准,并在同一 PR 更新本文件
  (PR 正文写 `Skill-Impact:`;CI 只提醒,不阻断,见 CONTRIBUTING.md)。
