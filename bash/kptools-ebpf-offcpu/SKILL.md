---
name: kptools-ebpf-offcpu
description: >
  使用 bcc offcputime 采集线程下 CPU 后的睡眠栈与时长分布（内核+用户栈），回答「线程为什么在睡觉」：锁等待、IO 等待、空闲 epoll、缺页等归因。当用户提到 off-CPU、线程睡眠原因、CPU 高但进程没在跑、线程在等什么时触发。on-CPU 热点 → kptools-devkit；调度排队 → kptools-ebpf-runqlat。
license: Apache-2.0
compatibility: Linux 内核 5.x+；openEuler 24.03 + bcc 0.31 实测验证；root（或 CAP_BPF）
metadata:
  skill_type: tool_assisted
  category: profiling
  domain: kernel_dynamic_tracing
  version: "1.0.0"
---

# kptools-ebpf-offcpu — off-CPU 栈分析

## 采集（非交互）

```bash
bash scripts/collect.sh -d 5            # 全线程 5 秒
bash scripts/collect.sh -p 1234 -d 10   # 指定进程
# 输出目录默认 ./ebpf-offcpu-evidence/<时间戳>/，含 raw.txt 与 manifest.json
```

调用形态：**offcputime 5（duration 型：5 秒后自然退出）**

退出码：0 成功；2 先决缺失（bcc 未装/权限）；3 参数错误；1 采集失败。

## 判读

- 栈顶为 mutex_lock/futex_wait → 锁竞争：按持锁路径继续归因
- io_schedule/wait_on_page_bit → IO/页面等待 → kptools-ebpf-biolatency 看延迟分布
- epoll/poll 占主导 → 空闲等待（正常待命，非瓶颈）
- off-CPU 总时长 ≈ 线程寿命 × (1-CPU%)，先看总盘再看栈
- 百万级事件/秒时栈回溯开销可见：生产 5s 起步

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
