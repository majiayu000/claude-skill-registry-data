---
name: kptools-perf-collect
description: |
  运行期性能特征一键采集工作流：按目标进程/服务采集 ps 线程快照、线程 CPU 亲和性、
  perf 热点与火焰图、py-spy Python 火焰图、austin 调用栈、磁盘/网络/NUMA 三阶段基线、
  NPU 利用率、UB 带宽，并委托 NPU profiling（kptools-ascend-profiling）、
  CPU topdown（kptools-devkit）、系统资源趋势（kptools-nmon）。
  当用户要求一次性完成多项运行期性能采集（完整画像、优化前后基线，
  或火焰图+热点+线程+NPU 利用率等多采集项组合）时使用。
  只采单项时优先对应专项 skill：Python 火焰图走 kptools-py-spy，topdown/C++ 热点走
  kptools-devkit，NPU profiling 走 kptools-ascend-profiling，系统指标趋势走
  kptools-nmon，线程亲和走 kptools-proc-collector / kptools-thread-affinity-collector。
  已有 profiling 数据的分析/对比走 kptools-ascend-profiling-analysis / kptools-ascend-profiling-compare-hub。
license: MulanPSL-2.0
compatibility: Linux (aarch64/x86_64)；采集项依赖对应工具，缺失自动跳过并记录
metadata:
  skill_type: tool_assisted
  category: profiling
  domain: runtime_performance
  version: "1.0.0"
---

> **采集契约（基本只读）**：采集器不修改被测进程、不调整系统参数；唯一文件写动作是
> 输出目录。`npu_profiling` 例外：它会向用户指定的 vLLM 服务发送
> `/start_profile`、`/stop_profile` 请求，改变服务端 profiler 开关状态，执行前须由用户
> 明确授权并确认服务地址。需要安装/部署采集工具时，按对应 skill 的 deploy 流程执行并
> 先征得用户确认。

# kptools-perf-collect — 运行期性能采集工作流

## 适用

- 对一个正在运行的服务/进程做一次完整的运行期性能画像（多采集项一次性取证）。
- 采 Python 火焰图、C/C++ 热点、线程资源、线程亲和性、NUMA 内存分布。
- 采磁盘/网络/UB 带宽与 CPU/NPU 利用率，作为整体画像的一部分形成优化前后基线。
- 按流程完成 NPU profiling（需服务以 profiler 配置启动）与 CPU topdown。

不适用（相邻 skill 优先）：

- 只看单项系统指标（CPU/内存/磁盘/网络利用率趋势）→ `kptools-nmon`。
- 只看 NPU 实时利用率/温度/HBM → `kptools-ascend-smi`。
- 只看线程绑核/上下文切换/进程亲和掩码 → `kptools-proc-collector` 或
  `kptools-thread-affinity-collector`。
- 只要 Python 火焰图 → `kptools-py-spy`；只要 CPU topdown 或 C/C++ 热点 →
  `kptools-devkit`；只要 NPU profiling 控制/解析 → `kptools-ascend-profiling`。
- 已有 trace/profiling 的分析与前后对比 → `kptools-ascend-profiling-analysis` / `kptools-ascend-profiling-compare-hub`。
- 代码/配置优化动作 → `kpbot-app-tuner` 及其子 skill。
- 采集结果解读与报告（本 skill 只采原始数据与 manifest）。

## 工作流

```bash
# 0) 看有哪些采集项
bash scripts/collect.sh --list-items

# 1) 先采基线（三阶段项：磁盘/网络/NUMA）
bash scripts/collect.sh -p <PID> -d 30 \
  --run-dir ./perf-run --phase before \
  --items disk_io,net_dev,mem_affinity

# 2) 启动/恢复业务负载后，采全量运行期数据（同一 --run-dir）
bash scripts/collect.sh -p <PID> -d 30 \
  --run-dir ./perf-run --phase during \
  --items all

# 3) 生成三阶段对比表
bash scripts/collect.sh --run-dir ./perf-run --phase compare \
  --items disk_io,net_dev,mem_affinity

# 4) 读 manifest，按 item 状态与产物继续分析
cat ./perf-run/manifest.json
```

- `-p` 与 `-n` 二选一即可；`-n` 解析会自动排除采集器自身及其父/子 shell，避免
  把 PID 解析成 `collect.sh`。
- `--items` 只接受 `--list-items` 列出的名称；未知名称记为 `failed`，不会据此创建目录。
- `--phase before/during` 负责采样；`compare` 默认只跑 `disk_io,net_dev,mem_affinity` 三项对比、不重新采样，指定其它采集项会被拒绝；compare 只读取同一 `--run-dir` 下的
  before/during 数据生成对比表；三阶段必须复用 `--run-dir`。
- 未指定 `--run-dir` 时自动创建 `<输出根>/<YYYYmmdd_HHMMSS>/`。
- `--dry-run` 只生成计划/manifest，适合先确认命令与缺失依赖。
- `--fake-perf <路径>` 仅用于测试：让 `perf_hotspot` 使用指定的 perf 可执行文件（mock），
  默认使用系统 `perf`。测试权限降级时可用 `PERF_COLLECT_PARANOID_FILE` 指向一个固定
  paranoid 值的文件。
- 计时类 item 串行执行，`--items all -d 30` 的总耗时会明显大于 30s；只想快速预览时用
  `--items` 选择或先 `--dry-run`。
- 收到 SIGINT/SIGTERM 时会写入 partial manifest：若 `npu_profiling` 已 pt-start，会先对同一地址 pt-stop 并把停止结果写入 note；未开始项为 `skipped`，正在执行项为
  `failed`，便于中断后定位到哪一步。

## 采集项

| item | 目标 | 采集内容 | 依赖 / 委托 |
|---|---|---|---|
| `ps_threads` | PID | 线程级 CPU%/内存%/状态快照 | ps |
| `thread_affinity` | PID | 线程 CPU 亲和时间线 + 拓扑 | 优先 `kptools-thread-affinity-collector`，回退 `affinity.sh` |
| `perf_hotspot` | PID | perf 热点、DSO 报告、可选火焰图 | perf；火焰图需 `FLAMEGRAPH_DIR` |
| `pyspy` | PID | Python 火焰图 SVG | py-spy；优先 `kptools-py-spy`，回退 `pyspy_record.sh` |
| `austin` | PID | Python 调用栈 + speedscope JSON | austin >=3.6.0、austin2speedscope（可选） |
| `disk_io` | 无 | 磁盘吞吐 before/during/compare | iostat |
| `net_dev` | 无 | 网络吞吐 before/during/compare | sar |
| `mem_affinity` | 进程名 | 进程 NUMA 内存分布 before/during/compare | numastat |
| `npu_util` | 无 | NPU 利用率轮询 | npu-smi |
| `ub_bandwidth` | 无 | UB 带宽循环采样 | ubctl |
| `npu_profiling` | 服务 | Ascend PyTorch Profiler start/stop/analyse | `kptools-ascend-profiling`；需 `--url` |
| `topdown` | 无 | CPU topdown 采集 | `kptools-devkit` + devkit 安装 |
| `cpu_util` | 无 | 系统 CPU/内存/磁盘/网络时间序列 | `kptools-nmon` + nmon |

### NPU profiling 前置条件

```bash
# 服务需以 profiler 配置启动（示意，具体参数以 kptools-ascend-profiling 为准）
python3 -m vllm.entrypoints.openai.api_server \
  --profiler-config '{"profiler":"torch","torch_profiler_dir":"./vllm_profile"}'

# 启动采集；服务端产物目录用 --profile-data-dir 指定后自动 analyse
# 该 item 会向 --url 发送 start/stop_profile 请求，执行前需用户授权
bash scripts/collect.sh -p <PID> -d 30 --items npu_profiling \
  --url http://127.0.0.1:8000 --profile-data-dir ./vllm_profile
```

未提供服务地址时该 item 标 `skipped`，不影响其他采集项。`--url` 只应指向已获授权的
vLLM 服务；默认示例使用 loopback 地址。

## 输出

```
<run-dir>/
├── manifest.json
├── ps_threads/threads.txt
├── thread_affinity/trace/{samples.jsonl,topology_raw.txt,trace.log}
├── perf_hotspot/{perf.data,hotspot_report.txt,flamegraph.svg?}
├── pyspy/pyspy.svg
├── austin/<pid>.{austin,json,log}
├── disk_io/{before,during,compare_table}.txt
├── net_dev/{before,during,compare_table}.txt
├── mem_affinity/{before_pid_*.txt,during_pid_*.txt,compare_table.txt}
├── npu_util/npu_smi.txt
├── ub_bandwidth/ub_bandwidth.txt
├── npu_profiling/{start.log,stop.log,analyse.log,control/}
├── topdown/...
└── cpu_util/nmon.json
```

`manifest.json` 字段（A.2 契约，详见 [references/items.md](references/items.md#manifest-a2-契约)）：`schema_version/tool/run_dir/dry_run/phase/target/environment/requested_items/items/degradations/phases`；复用同一 `--run-dir` 时顶层 `items` 合并、各阶段目标/状态保留在 `phases`：

```json
{
  "schema_version": 1,
  "tool": "kptools-perf-collect",
  "run_dir": "/abs/perf-run",
  "dry_run": false,
  "phase": "during",
  "target": {
    "pid": 1234,
    "name": "vllm",
    "cmdline": "python3 -m vllm.entrypoints.openai.api_server ...",
    "start_time": "2026-11-27T11:00:00+0800",
    "duration_s": 30
  },
  "environment": {
    "kernel": "5.10.0",
    "arch": "aarch64",
    "perf_event_paranoid": 2,
    "devkit": true,
    "perf": true,
    "pyspy": true,
    "npu_smi": true
  },
  "requested_items": ["ps_threads", "perf_hotspot", "npu_util"],
  "items": {
    "hotspot": {"status": "ok", "cmd": "...", "files": ["perf_hotspot/perf.data", "perf_hotspot/hotspot_report.txt"], "note": ""},
    "threads": {"status": "ok", "cmd": "...", "files": ["ps_threads/threads.txt"], "note": ""},
    "npu_smi": {"status": "skipped", "cmd": "", "files": [], "note": "npu-smi 未安装"}
  },
  "degradations": ["npu_smi: npu-smi 未安装"]
}
```

- `items` 使用 A.2 名称；CLI item 与 manifest key 的映射：
  `perf_hotspot→hotspot`、`ps_threads→threads`、`npu_util→npu_smi`、
  `cpu_util→nmon`；其余 item 同名（如 `topdown`、`npu_profiling`）。
- `status`：`ok` / `failed` / `skipped`。`--dry-run` 不引入额外状态，未执行项记
  `skipped`，`note` 为 `dry-run（未执行）`。
- `target.start_time` 优先取目标进程启动时间，取不到时回退到采集开始时间。
- `files` 是相对 `<run-dir>` 的路径（如 `ps_threads/threads.txt`），与 item 的
  manifest key 无关，便于报告端按 run-dir 解析。

## 降级路径

| 情况 | 行为 |
|---|---|
| 目标 PID/进程名缺失 | 依赖目标的 item 标 `skipped`，无目标 item 照常执行 |
| 工具缺失（perf/py-spy/austin/iostat/sar/numastat/npu-smi/ubctl/nmon） | 对应 item `skipped`，原因写入 `degradations` |
| 非 root 且 `perf_event_paranoid>1` | `perf_hotspot` 标 `skipped`，不强行采集 |
| 非 root 且 `perf_event_paranoid<=1` | 允许采集当前用户可访问的目标进程；权限不足时由 perf 报错并保留日志 |
| 委托 skill 未安装 | `npu_profiling`/`topdown`/`cpu_util` 标 `skipped` 并说明缺少哪个 skill |
| devkit 未部署 | `topdown` 标 `skipped`，提示运行 kptools-devkit 的 `deploy_devkit.sh` |
| NPU profiling 未提供 `--url` | `npu_profiling` 标 `skipped` |
| 单项执行失败 | 该 item `failed`，其余 item 继续，manifest 保留日志路径 |
| unknown item | 该 item `failed`，其余继续，进程退出码 1 |

## 口径与限制

- 采集项是**原始数据**：不在本 skill 内做瓶颈判定、归因或优化建议。
- `thread_affinity` 优先使用 `kptools-thread-affinity-collector` 的时间序列输出；
  它要求输出目录为空。本 skill 先写入临时目录，成功后替换
  `<run-dir>/thread_affinity/trace`，失败时保留为 `trace.failed.<ts>`。
- `perf_hotspot` 的火焰图需要 `FLAMEGRAPH_DIR` 指向 FlameGraph 目录（含
  `flamegraph.pl`、`stackcollapse-perf.pl`）；未设置时仍产出 perf/DSO 报告。
- `pyspy` 只适用于 Python 进程；非 Python 目标会失败并保留错误日志。
- `npu_profiling` 的产物目录由服务端 `torch_profiler_dir` 决定；本 skill 只记录控制日志，
  需要 `--profile-data-dir` 才会执行离线 analyse。
- `cpu_util` 的 `nmon.json` 为 nmon collect 的 JSON envelope；数据文件保留在同一目录。
- 三阶段项必须在同一 `--run-dir` 下依次执行 before → during → compare。
- 确定性：同一输入与参数重复执行，manifest 结构一致；时间戳和采样值除外。

## 数据边界

- 产物可能包含敏感信息：进程命令行/环境、Python 调用栈、`perf.data`、服务地址、
  主机名与线程名。采集前确认目标与授权范围。
- 采集结果默认只保存在本地 `--run-dir`，本 skill 不上传、不外发；共享或归档前按组织
  要求脱敏（如截断路径、去掉服务地址与主机标识）。
- `npu_profiling` 的控制请求只访问用户显式提供的 `--url`；不要指向未授权服务。

## 来源与依赖

- profiling 脚本改编自 `env-check-tool` 的 `profiling/*.sh`
  （https://gitee.com/cirtus260/env-check-tool）；上游仓库由本仓贡献者本人开发（未单独
  声明 LICENSE），改编代码由作者本人按本仓 Mulan PSL v2 分发，并已在根
  THIRD PARTY OPEN SOURCE SOFTWARE NOTICE 登记。本 skill
  增加了绝对输出路径、统一编排、manifest 与失败隔离，并修复了 `disk_io.sh` 在
  `pipefail + grep -q` 下的误判。
- 已验证/参考版本：`perf` 随发行版（Linux 5.x+）、`py-spy` 0.3+、`nmon` 16.x、
  `austin` 3.6.0、`iostat`/`sar` 来自 sysstat、`numastat` 来自 numactl、
  `npu-smi` 随 CANN 驱动、`ubctl` 随 UB 工具链、DevKit 由 `kptools-devkit` 部署。
  工具缺失时按降级表跳过并写入 `degradations`。
- 委托能力：`kptools-ascend-profiling`（NPU profiling 控制）、`kptools-devkit`
  （CPU topdown）、`kptools-nmon`（系统资源趋势）、`kptools-py-spy`、
  `kptools-thread-affinity-collector`。
- 逐项参数、产物与降级规则见 [references/items.md](references/items.md)。

## 开发校验

在仓库根目录执行：

```bash
python3 -m unittest tests.test_perf_collect -v
```

覆盖：帮助/列表、dry-run 计划、真实 ps_threads、未知采集项与路径逃逸、NPU profiling
跳过、`-n` 自匹配排除、缺失参数、非 root + 高 paranoid 降级、`--fake-perf` mock
热点采集、三阶段磁盘采集与 compare、A.2 manifest schema、输出隔离、脚本语法与
eval 格式。
