---
name: kptools-perf-report
description: |
  读取运行期性能采集目录，生成统一画像报告（HTML + Markdown + JSON）：
  采集项状态与降级、topdown 瓶颈判定树、热点函数 Top N、线程分布与异常、
  线程迁移、CPU wait/idle/sys、NPU 利用率、磁盘/网络三阶段对比，并可选合并
  静态环境快照。每个结论标注来源文件/行号。
  当用户要求“根据采集数据出性能报告、生成画像报告、解读 topdown/热点/线程结果、
  把 perf-collect 输出整理成报告”时使用。
  本 skill 只消费已有采集产物，不负责采集；采集走 kptools-perf-collect，
  静态环境信息采集走 kptools-env-collect（两者为同批 PR 交付的配套 skill）。
  注：kptools-perf-collect / kptools-env-collect 合入前，运行期采集暂用
  kptools-devkit / kptools-proc-collector 承接，静态环境信息暂用
  kptools-os-collector / kptools-bios-collector 承接。
license: GPL-3.0
compatibility: Python 3.8+；不依赖其他 skill 的代码或运行时
metadata:
  skill_type: tool_assisted
  category: profiling
  domain: performance_report
  version: "1.0.0"
---

> **独立性**：本 skill 不 import 其他 skill 的脚本、不要求其他 skill 已安装。
> 唯一耦合是 `kptools-perf-collect` 的 `manifest.json` 数据格式；也可以直接读取
> 手工整理的、符合该结构的目录。

# kptools-perf-report — 性能画像报告

## 适用

- 把 `kptools-perf-collect` 的原始产物整理成可读报告。
- 给出 topdown 瓶颈判定、热点函数 Top N、线程分布、迁移与系统资源异常。
- 为优化前后对比提供统一画像（同一脚本对两份 run dir 各跑一次即可）。
- 可选合并 `kptools-env-collect` 的环境快照（CPU/内存/BIOS/NPU 版本）。

不适用：

- 采集数据（perf/py-spy/topdown/NPU profiling）→ `kptools-perf-collect`
  （同批 PR 交付；合入前暂用 `kptools-devkit` / `kptools-proc-collector`）。
- 静态环境信息采集 → `kptools-env-collect`
  （同批 PR 交付；合入前暂用 `kptools-os-collector` / `kptools-bios-collector`）。
- 两份 profiling 的逐项数值对比 → `kptools-ascend-profiling-compare-*`。
- 优化动作与调参 → `kpbot-app-tuner`。

## 输入

必需：采集运行目录，至少包含 `manifest.json` 或按 item 命名的子目录。

```text
<run-dir>/
├── manifest.json                 # kptools-perf-collect 输出
├── topdown/...                   # DevKit top-down 文本
├── perf_hotspot/hotspot_nostack.txt
├── perf_hotspot/hotspot_report.txt
├── ps_threads/threads.txt
├── thread_affinity/trace/samples.jsonl
├── cpu_util/nmon.json
├── npu_util/npu_smi.txt
├── disk_io/compare_table.txt
├── net_dev/compare_table.txt
└── pyspy/pyspy.svg
```

可选：`--env-dir <kptools-env-collect 输出目录>`，用于补充环境快照。

manifest 契约见 `references/manifest-schema.md`；item 主名：`hotspot`、`threads`、`npu_smi`、`nmon`；同时兼容旧 CLI
item 名 `perf_hotspot`、`ps_threads`、`npu_util`、`cpu_util`。manifest 的 `files`
是相对 `<run-dir>` 的路径。

安全边界：只读取 `<run-dir>` / `--env-dir` 内的文件；manifest 中的绝对路径和
包含 `..` 的路径会被拒绝，避免报告读取目录外文件。

## 工作流

```bash
# 基础报告（HTML + Markdown + JSON 都写到 run-dir）
python3 scripts/perf_report.py ./perf-run

# 指定输出路径与 Top N
python3 scripts/perf_report.py ./perf-run \
  --out-html ./report.html \
  --out-md ./report.md \
  --json ./report.json \
  --top 20

# 合并环境快照
python3 scripts/perf_report.py ./perf-run --env-dir ./env-collect-results/<ts>
```

1. 读取 `manifest.json`，按 item 状态决定各章节是否可用。
2. topdown 解析文本树 → 按 `references/topdown-interpretation.md` 阈值判定。
3. 热点/线程/迁移/系统/NPU/磁盘网络逐项解析，所有结论带 `文件:行号`。
4. 输出 HTML、Markdown、JSON；缺失项写“未采集/无法解析”，不阻塞其他章节。

## 报告章节

| 章节 | 数据源 | 说明 |
|---|---|---|
| 数据质量 | manifest | item 状态、降级说明、置信度 |
| 主要发现 | 各章节汇总 | 按严重度排序，含规则与建议 |
| Topdown 判定 | `topdown/` | 指标表 + 阈值判定 + 建议 |
| 热点函数 Top N | `hotspot_nostack.txt` / `hotspot_report.txt` | self 占比、DSO、证据 |
| 线程分布 | `ps_threads/threads.txt` | 线程数、%CPU 合计、Top 线程、D 状态/高 CPU 异常 |
| 线程亲和与迁移 | `thread_affinity/trace/samples.jsonl` | 每线程迁移次数、落点 CPU 数、掩码变化 |
| 系统资源 | `cpu_util/nmon.json` | CPU user/sys/wait/idle 均值与异常 |
| NPU | `npu_util/npu_smi.txt` | 利用率相关行与证据 |
| 磁盘/网络 | `disk_io` / `net_dev` compare_table | 三阶段对比表原文（超过 40 行时截断并在降级项注明） |
| 环境快照 | `--env-dir` | CPU/内存/BIOS/NPU 版本（可选） |

## 输出

- `report.html`：自包含 HTML（样式来自 `assets/report.css`）。
- `report.md`：同内容 Markdown。
- `report.json`：机器可读汇总，含 `summary`、`findings`、`data_quality`、`sections`。

`findings` 每项包含：`severity`、`category`、`metric`、`rule`、`recommendation`、`evidence`。

退出码：`0` 成功（含章节降级）；`2` run dir 不存在。`--top` 必须 >= 1。
默认三个输出写到 `<run-dir>/report.{html,md,json}`，可用 `--out-html/--out-md/--json`
指定其他路径。

## 降级路径

| 情况 | 行为 |
|---|---|
| `manifest.json` 缺失/损坏/非对象 | 按目录扫描推断 item，置信度 `low`，报告仍生成 |
| 输出路径指向输入文件（含硬链接）/输出同名/符号链接 | 退出码 2，拒绝覆盖，不写任何报告 |
| `hotspot_nostack.txt` 缺失仅剩 `hotspot_report.txt` | 不冒充 self 口径，热点章节标 `unparsed` 并记录原因 |
| 单个输入文件 > 8MB | 最多读取 8MB+1 字节判定超限，该章节标 `unparsed`，degradation 写明文件过大 |
| manifest 文件路径越出 run-dir/env-dir | 该文件被忽略，章节降级，不读取目录外内容 |
| topdown 未采集 | 章节标 `missing`，不影响热点/线程章节 |
| topdown 文件存在但无法解析 | 章节标 `unparsed`，保留文件列表 |
| 热点文件缺失 | 标 `missing`；有 pyspy SVG 时仅记录产物，不伪造函数排名 |
| 线程快照缺失 | 标 `missing`；迁移章节仍可独立输出 |
| nmon/NPU/磁盘/网络缺失 | 对应章节标 `missing` |
| `--env-dir` 未提供 | 环境章节标 `not_provided` |
| 单个解析器异常/输入形状异常 | 该章节降级，其他章节继续；不静默失败 |
| 线程行字段数与表头不一致 | 该行跳过并计入 `degraded`，不静默丢弃 |
| 磁盘/网络对比表超 40 行 | 保留前 40 行，`truncated=true` 并计入 `degraded` |

## 口径与限制

- 只做**解读与报告**，不做采集、不改配置、不执行优化。
- topdown 阈值是经验起点（见 references），结论必须附原始指标与来源。
- 热点 Top N 只来自 `hotspot_nostack.txt` 的 self 占比；缺少该文件时不做 self 排名（`hotspot_report.txt` 是带调用栈视图，仅作 total 参考）。
- 线程迁移是采样时间序列的下界（采样间隔内可能多次迁移但只计一次变化）。
- NPU 文本格式随 `npu-smi` 版本变化：没有可识别的利用率行时章节标 `unparsed`，Markdown/HTML 保留原始行，不编造数值。
- 复用 run dir 时只信任 manifest 中本轮 `ok` 的 item：`skipped/failed` 且无 `files` 的项不再扫描目录，避免上轮产物混入。
- 输出确定性：同一输入重复运行内容一致（不写生成时间戳）。
- 报告会包含 cmdline、线程名、热点符号、NPU 原始行等运行期信息；共享或归档前
  按组织要求脱敏，不要将未脱敏报告发布到公开渠道。

## 开发校验

```bash
python3 -m unittest tests.test_perf_report -v
```

合成夹具覆盖：canonical manifest 契约、旧 CLI 名兼容、完整采集（topdown/热点/线程/
迁移/nmon/NPU/IO）、残缺采集与畸形输入的章节降级、manifest 缺失的目录扫描、
路径越界拒绝、topdown 判定树与主结论优先级、热点 Top N、线程/迁移异常、
Markdown/HTML 转义、JSON/HTML/Markdown 产物与证据字段。
