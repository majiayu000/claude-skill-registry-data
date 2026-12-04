---
name: kptools-env-collect
description: |
  采集服务器静态环境信息并输出统一快照目录：CPU 型号/频率/缓存/NUMA/Uncore/CPPC、
  内存硬件/大页/THP/buddyinfo/slab、磁盘/分区/IO 调度器/LVM/NVMe/SMART、
  网卡/ethtool/路由/Bond、OS/内核/sysctl/governor/tuned、GPU-NPU 设备与 CANN、
  BIOS/SMT/PCIe/BMC/IPMI、软件包/Python 依赖/编译器/AI 框架、网卡中断亲和性。
  当用户要求一次性环境快照或完整硬件/软件基线（整机配置清单、调优前留档、
  版本漂移排查、多领域环境体检）时使用；单查某一项时优先专项 skill：
  只查 OS 参数/大页/THP 走 kptools-os-collector，只查 BIOS/SMT/电源模式走
  kptools-bios-collector，只查网卡/RSS/中断亲和走 kptools-network-collector。
  本 skill 面向一次性完整基线。运行期性能数据（CPU/磁盘/网络利用率趋势）走
  kptools-nmon；线程级指标走 kptools-proc-collector；NPU 运行态走
  kptools-ascend-smi；性能 profiling（火焰图/热点/topdown/NPU trace）不属于本 skill。
license: MulanPSL-2.0
compatibility: Linux (aarch64/x86_64)；部分模块需 root 或对应采集工具
metadata:
  skill_type: tool_assisted
  category: profiling
  domain: environment_inventory
  version: "1.0.0"
---

> **采集契约（只读）**：只读取系统信息，唯一写动作是创建输出目录并写入 txt /
> `manifest.json`；不安装软件、不修改内核参数、不 attach 被测进程。

# kptools-env-collect — 环境信息采集

## 适用

- 在调优/复现问题前建立一次完整的硬件、OS、软件栈基线。
- 核对 CPU/内存/NUMA/大页/磁盘调度器/网卡/BIOS 等平台配置是否符合预期。
- 收集 CANN、驱动、Python 依赖、编译器版本，用于版本漂移排查。
- 采集网卡中断亲和性、SMP affinity、NUMA 拓扑等绑核前置证据。

不适用：

- 运行期 CPU/内存/磁盘/网络利用率趋势 → `kptools-nmon`。
- 线程-CPU 分布、上下文切换、cgroup 限制 → `kptools-proc-collector`。
- NPU 实时利用率/温度/HBM → `kptools-ascend-smi`。
- 性能 profiling（火焰图、热点函数、topdown、NPU trace）→ 对应性能采集 skill。
- 单一 OS 配置/大页/THP 检查 → `kptools-os-collector`。
- 单一 BIOS/SMT/电源模式检查 → `kptools-bios-collector`。
- 单一网卡/RSS/中断亲和检查 → `kptools-network-collector`。
- OS 参数/BIOS 参数调优建议 → `kptools-os-collector` / `kptools-bios-collector`。

## 工作流

```bash
# 查看模块
bash scripts/collect.sh --list

# 单模块
bash scripts/collect.sh -m cpu -o /tmp/env-data

# 多模块
bash scripts/collect.sh -m cpu,mem,net -o /tmp/env-data

# 全量（推荐基线用法）
bash scripts/collect.sh -m all -o /tmp/env-data

# 调试
bash scripts/collect.sh -m cpu -d
```

1. 确认输出根目录（默认 `./env-collect-results`），每次执行创建
   `<输出根>/<YYYYmmdd_HHMMSS>/`；manifest 中记录的是绝对路径。
2. 按模块顺序采集；单个模块失败或工具缺失不阻塞后续模块。
3. 结束后读取 `manifest.json`，先看 `modules.*.status` 与 `missing_tools`
   （只汇总本次请求模块的依赖），再读对应模块 txt。

## 模块

| 模块 | 采集内容 | 关键工具 |
|---|---|---|
| `cpu` | 型号/核数/频率/governor/CPPC/Uncore/缓存/NUMA/负载 | lscpu, numactl |
| `mem` | free/meminfo/dmidecode/NUMA/大页/THP/zoneinfo/buddyinfo/slab/vmstat | dmidecode, numactl, numastat |
| `disk` | lsblk/分区/调度器/队列/LVM/多路径/NVMe/SMART | lsblk, smartctl |
| `net` | 网卡/ethtool/驱动/通道/offload/流控/NUMA/中断/路由/Bond/VLAN/lspci | ip, ethtool, lspci |
| `os` | 版本/内核参数/governor/THP/NUMA balancing/tuned/服务/dmesg | sysctl, systemctl |
| `gpu` | 设备自动检测（NPU/NVIDIA/ROCm）、设备/驱动/版本/拓扑、CANN、NUMA（不含利用率轮询） | npu-smi 等 |
| `bios` | BIOS/主板/机箱/电源/PCIe 插槽/SMT/UEFI/BMC/IPMI | dmidecode, ipmitool |
| `pkg` | RPM/DEB/Python 依赖/编译器/AI 框架/CANN/Docker | rpm/dpkg |
| `irq` | /proc/interrupts、MSI-X、smp_affinity、每 CPU 中断负载 | — |

## 输出

```
<输出根>/<YYYYmmdd_HHMMSS>/
├── manifest.json
├── cpu.txt
├── mem.txt
├── disk.txt
├── net.txt
├── os.txt
├── gpu.txt
├── bios.txt
├── pkg.txt
└── irq.txt
```

`manifest.json`：

```json
{
  "schema_version": 1,
  "tool": "kptools-env-collect",
  "collected_at": "2026-11-26T16:00:00+0800",
  "hostname": "node-01",
  "output_dir": "/tmp/env-data/20261126_160000",
  "requested_modules": ["cpu", "mem"],
  "modules": {
    "cpu": {"status": "ok", "file": "cpu.txt"},
    "mem": {"status": "failed", "file": "mem.txt"}
  },
  "missing_tools": ["dmidecode", "numastat"]
}
```

- `status`：`ok` / `failed`；未请求的模块不出现。
- 模块内部的工具缺失属于局部降级：该模块仍可为 `ok`，缺失项写入
  `missing_tools`，txt 内保留 `[WARN]` 信息。`missing_tools` 只统计本次
  `-m` 请求模块会用到、但主机上不存在的可选工具。

## 降级路径

| 情况 | 行为 |
|---|---|
| 采集工具缺失（dmidecode/numactl/numastat/ethtool/smartctl/ipmitool/lspci/rpm/dpkg） | 跳过对应小节，txt 中记录 WARN，manifest `missing_tools` 仅列出本次请求模块的缺失工具 |
| 非 root 且 dmidecode/IPMI 受限 | 跳过受限小节，不终止模块 |
| cpufreq / CPPC / uncore sysfs 不存在 | 跳过该小节，保留其余 CPU 信息 |
| 无 NPU/GPU 设备 | `gpu` 模块记录“未检测到设备”，其余通用 PCI/内核模块信息照采 |
| 模块脚本缺失或函数未定义 | 该模块 `status=failed`，其余模块继续执行，退出码 1 |
| 未知模块名 | 记 `failed`，其余请求模块继续执行，退出码 1 |

## 口径与限制

- 这是**静态/瞬时快照**，不是时间序列；运行期趋势用 `kptools-nmon` 等。
- 部分小节需要 root（dmidecode、BMC/IPMI、SMART）；无权限时结果不完整，
  以 `manifest.json` 和 txt 内 WARN 为准，不推断未采集到的值。
- 命令原文与时间戳写入 txt，便于回溯；不同机器的字段集合可能不同。
- 只读采集，不修改系统配置；输出目录之外不写文件。

## 数据边界

- 产物可能包含机器标识与网络信息：主机名、系统/主板序列号、UUID、BMC 信息、
  IP/路由、设备序列号。采集前确认目标与授权范围。
- 结果默认只保存在本地输出目录，本 skill 不上传、不外发；共享或归档前按组织要求
  脱敏（如序列号/UUID/BMC 地址/IP）。`bios` 与 `net` 模块的敏感小节可按需裁剪。

## 来源与依赖

- 采集脚本改编自 `env-check-tool`（https://gitee.com/cirtus260/env-check-tool）
  的 `main.sh`、`lib/common.sh`、`modules/*.sh`；本 skill 增加了 manifest、
  `--list`、模块状态汇总与失败隔离。上游仓库由本仓贡献者本人开发（未单独声明
  LICENSE），改编代码由作者本人按本仓 Mulan PSL v2 分发，并已在根
  `THIRD PARTY OPEN SOURCE SOFTWARE NOTICE` 登记。
- 运行环境：bash 4+、Linux（aarch64/x86_64）；可选工具为 `lscpu`、`numactl`/
  `numastat`、`dmidecode`、`ethtool`、`lspci`、`smartctl`、`ipmitool`、`rpm`/`dpkg`、
  `npu-smi`/`nvidia-smi`/`rocm-smi`（随平台驱动提供）。不强制版本；缺失时自动降级。
- 模块清单与逐项数据/依赖见 [references/modules.md](references/modules.md)。

## 开发校验

在仓库根目录执行：

```bash
python3 -m unittest tests.test_env_collect -v
```

合成/本机夹具覆盖：帮助与模块列表、单模块/多模块采集、manifest schema、
未知模块失败隔离、工具缺失降级、全部脚本语法检查。
