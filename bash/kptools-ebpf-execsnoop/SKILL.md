---
name: kptools-ebpf-execsnoop
description: >
  使用 bcc execsnoop 实时捕获 exec 事件（父进程/命令行/返回码），识别短命进程风暴——perf/on-CPU 采样采不到的「CPU 被偷走」场景（cron 风暴、失控脚本、反复 fork-exec）。当用户提到 CPU 被偷、短命进程、exec 风暴、perf 看不到热点时触发。syscall 计数画像 → kptools-ebpf-syscount。
license: Apache-2.0
compatibility: Linux 内核 5.x+；openEuler 24.03 + bcc 0.31 实测验证；root（或 CAP_BPF）
metadata:
  skill_type: tool_assisted
  category: profiling
  domain: kernel_dynamic_tracing
  version: "1.0.0"
---

# kptools-ebpf-execsnoop — 短命进程追踪

## 采集（非交互）

```bash
bash scripts/collect.sh -d 10                 # 10 秒事件流
bash scripts/collect.sh --name python -d 10
bash scripts/collect.sh --ppid 1234 -d 10   # 只看该父进程的子进程
bash scripts/collect.sh --fails -d 10           # 含失败 exec 事件（RET 列判读需此开关）
# 输出目录默认 ./ebpf-execsnoop-evidence/<时间戳>/，含 raw.txt 与 manifest.json
```

调用形态：**execsnoop（无界流式：靠 timeout 收束，124 为正常；--ppid 过滤父进程对应 bcc -P，--fails 启用失败事件对应 bcc -x；无 -p 目标 PID 选项）**

退出码：0 成功；2 先决缺失（bcc 未装/权限）；3 参数错误；1 采集失败。

## 判读

- 同一命令高频重复 exec（如 10/s 以上）→ 短命进程风暴：定位其父进程 PPID
- RET 非 0 → 失败 exec（脚本错误循环重试的典型特征）
- 无界流式工具：timeout 到点被杀（退出码 124）为正常结束，事件行已完整落盘
- 典型场景：cron 失控、监控脚本 fork 风暴、构建系统反复起进程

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
