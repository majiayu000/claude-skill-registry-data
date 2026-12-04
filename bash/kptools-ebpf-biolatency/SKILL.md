---
name: kptools-ebpf-biolatency
description: >
  使用 bcc biolatency 采集块层每次 IO 的完成延迟直方图（--queue 可把 OS 排队时间计入总延迟），并附磁盘类型基线判定（rotational/NVMe 前缀），给出 IO 延迟分布与磁盘能力对照。当用户提到 IO 延迟分布、磁盘撑不撑得住、iowait 高、块设备慢时触发。聚合速率趋势 → kptools-nmon；网络建连 → kptools-ebpf-tcplatecy。
license: Apache-2.0
compatibility: Linux 内核 5.x+；openEuler 24.03 + bcc 0.31 实测验证；root（或 CAP_BPF）
metadata:
  skill_type: tool_assisted
  category: profiling
  domain: kernel_dynamic_tracing
  version: "1.0.0"
---

# kptools-ebpf-biolatency — 块层 IO 延迟直方图

## 采集（非交互）

```bash
bash scripts/collect.sh -d 5                 # 全设备 5 秒
bash scripts/collect.sh --queue -d 10   # 含排队时间的总延迟
bash scripts/collect.sh --disk sda -d 10   # 限定单设备
# 输出目录默认 ./ebpf-biolatency-evidence/<时间戳>/，含 raw.txt 与 manifest.json
```

调用形态：**biolatency 5 1（interval+count 型；--queue 对应 bcc -Q = 把 OS 排队时间计入总延迟，非独立分解；无 PID 过滤——按设备用 --disk）**

退出码：0 成功；2 先决缺失（bcc 未装/权限）；3 参数错误；1 采集失败。

## 判读

- NVMe：主导桶应 < 1ms；SATA SSD < 2-4ms；HDD（rotational=1）10ms 级正常
- 实测主导桶远超磁盘类型基线 → 设备层问题（饱和/坏盘/队列满）
- --queue 分解：Q→G 高 → 队列积压；G→C 高 → 设备本体慢
- 长尾大计数 → 偶发大 IO（后台写/回收），结合 iostat await 佐证
- 直方图空 = 观测窗无 IO（非失败）

## 先决与约束

先决（详见下方约束）：`/usr/share/bcc/tools/` 存在（openEuler: yum install bcc-tools）；
root（或 CAP_BPF/CAP_PERFMON）；内核 tracingfs 可达。BTF（/sys/kernel/btf/vmlinux）
缺失时 CO-RE 受限但 kprobe/tracepoint 场景通常仍可用。

工程纪律（实测固化，collect.sh 已内置）：
- **timeout 兜底**：一切 bcc 调用包 `timeout`；流式工具被杀（退出码 124）= 正常收束（数据已实时打印）
- **PYTHONUNBUFFERED=1**：bcc 是 python 脚本，重定向到文件默认块缓冲，timeout 杀进程会丢输出尾（实测复现）
- 只读观测：写操作类 eBPF（sockmap/XDP 路由变更）不在范围，启用需走独立授权 A/B
- 容器场景：BPF 由内核全局共享，宿主机执行即可观测容器内目标（与 kptools-jvmjit 的"必须在容器内"相反）

## 参考

eBPF 家族同场景其余入口：`kptools-ebpf-runqlat / offcpu / biolatency / syscount /
execsnoop / memleak / tcplatecy / funclatency / opensnoop`（同级独立 skill，
按判读表中的路由线索互相衔接）。
