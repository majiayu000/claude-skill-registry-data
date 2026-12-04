---
name: kptools-ebpf-tcplatecy
description: >
  使用 bcc tcpconnlat（建连延迟行）与 tcpretrans（重传事件）采集内核侧 TCP 层证据，区分「建连慢」与「传输丢包重传」两类网络毛刺来源。当用户提到建连慢、连接超时、TCP 重传、网络毛刺、P99 尖刺时触发。网卡/IRQ 配置层调优 → network-optimization。
license: Apache-2.0
compatibility: Linux 内核 5.x+；openEuler 24.03 + bcc 0.31 实测验证；root（或 CAP_BPF）
metadata:
  skill_type: tool_assisted
  category: profiling
  domain: kernel_dynamic_tracing
  version: "1.0.0"
---

# kptools-ebpf-tcplatecy — TCP 建连延迟与重传

## 采集（非交互）

```bash
bash scripts/collect.sh -d 10                     # 建连 + 重传同窗口并行 10s
bash scripts/collect.sh -d 10 --min-latency-ms 100  # 只记录 ≥100ms 的建连
# 输出目录默认 ./ebpf-tcplatecy-evidence/<时间戳>/，含 raw.txt 与 manifest.json
```

调用形态：**建连与重传同窗口并行流式采集（timeout 收束，124 为正常）。注意 bcc 0.31 陷阱：tcpconnlat 位置参数是「最小建连延迟阈值（ms）」而非运行时长——经 --min-latency-ms 显式传递（默认 0 不过滤）；tcpretrans 无 PID 过滤，本 skill 不提供 -p（避免全机重传被误标 PID）**

退出码：0 成功；2 先决缺失（bcc 未装/权限）；3 参数错误；1 采集失败。

## 判读

- 建连行集中在 ms 级以下 → 建连健康；秒级行 → 握手路径问题（SYN 重试/对端 backlog 满）
- tcpretrans 有事件 → 传输质量：按 dst IP 分组看重传对端
- 建连慢 + 无重传 → 对端/中间层问题；重传集中 → 本端网卡/队列（network-optimization）
- 无流量时无输出属正常（压测时采集才有意义）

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
