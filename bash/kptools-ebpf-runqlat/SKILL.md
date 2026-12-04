---
name: kptools-ebpf-runqlat
description: >
  使用 bcc runqlat 采集线程从唤醒到上 CPU 的等待时长直方图，量化调度器饱和度（CPU 饱和/超购证据）。当用户提到 run queue 延迟、CPU 饱和、load 高但 CPU% 不高、线程排队等 CPU 时触发。线程下 CPU 后在等什么 → kptools-ebpf-offcpu；绑核调优 → cpu-affinity-optimization。
license: Apache-2.0
compatibility: Linux 内核 5.x+；openEuler 24.03 + bcc 0.31 实测验证；root（或 CAP_BPF）
metadata:
  skill_type: tool_assisted
  category: profiling
  domain: kernel_dynamic_tracing
  version: "1.0.0"
---

# kptools-ebpf-runqlat — 调度延迟直方图

## 采集（非交互）

```bash
bash scripts/collect.sh -d 5            # 5 秒窗口
bash scripts/collect.sh -p 1234 -d 5    # 过滤目标进程
bash scripts/collect.sh --per-tid -d 5   # 按线程分别统计（bcc -L）
# 输出目录默认 ./ebpf-runqlat-evidence/<时间戳>/，含 raw.txt 与 manifest.json
```

调用形态：**runqlat -p <PID> 5 1（interval+count 型：每 5s 一份直方图、共 1 份，自然退出；-p 过滤目标进程，--per-tid 映射 -L 按线程分组）**

退出码：0 成功；2 先决缺失（bcc 未装/权限）；3 参数错误；1 采集失败。

## 判读

- 主导桶 < 100µs（0→127 区间）→ 调度健康，CPU 未饱和
- 计数集中在 1ms 以上 → CPU 饱和：超购/CPU 争抢 → 绑核与容量调整
- 长尾（数十 ms）少量计数 → 偶发抢占（RT 任务/中断风暴可再查）
- load 高但直方图健康 → 质疑 load 口径（D 状态计入 load，改查 IO）

## 先决与约束

先决（详见下方约束）：`/usr/share/bcc/tools/` 存在（openEuler: yum install bcc-tools）；
root（或 CAP_BPF/CAP_PERFMON）；内核 tracingfs 可达。BTF（/sys/kernel/btf/vmlinux）
缺失时 CO-RE 受限但 kprobe/tracepoint 场景通常仍可用。

工程纪律（实测固化，collect.sh 已内置）：
- **timeout 兜底**：一切 bcc 调用包 `timeout`；流式工具被杀（退出码 124）= 正常收束（数据已实时打印）
- **PYTHONUNBUFFERED=1**：bcc 是 python 脚本，重定向到文件默认块缓冲，timeout 杀进程会丢输出尾（实测复现）
- 备选 bpftrace 边界（实测）：手写 wakeup→sched_switch 关联直方图受 tid 复用影响，会出现秒级伪延迟桶（实测 2-4s 假象桶）——本 skill 固定以 bcc runqlat 为准，不提供 bpftrace 等价单行
- 只读观测：写操作类 eBPF（sockmap/XDP 路由变更）不在范围，启用需走独立授权 A/B
- 容器场景：BPF 由内核全局共享，宿主机执行即可观测容器内目标（与 kptools-jvmjit 的"必须在容器内"相反）

## 参考

eBPF 家族同场景其余入口：`kptools-ebpf-runqlat / offcpu / biolatency / syscount /
execsnoop / memleak / tcplatecy / funclatency / opensnoop`（同级独立 skill，
按判读表中的路由线索互相衔接）。
