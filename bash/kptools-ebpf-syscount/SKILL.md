---
name: kptools-ebpf-syscount
description: >
  使用 bcc syscount 统计观测窗口内的系统调用频次排行（可按进程过滤、含单次延迟），识别 syscall 热点作为批量化/减少系统调用的证据。当用户提到哪个 syscall 最频繁、系统调用热点、频繁 read/write 时触发。函数级延迟 → kptools-ebpf-funclatency；减少系统调用的代码优化 → code-optimizer。
license: Apache-2.0
compatibility: Linux 内核 5.x+；openEuler 24.03 + bcc 0.31 实测验证；root（或 CAP_BPF）
metadata:
  skill_type: tool_assisted
  category: profiling
  domain: kernel_dynamic_tracing
  version: "1.0.0"
---

# kptools-ebpf-syscount — syscall 计数画像

## 采集（非交互）

```bash
bash scripts/collect.sh -d 5            # 全系统 5 秒
bash scripts/collect.sh -p 1234 -d 5
# 输出目录默认 ./ebpf-syscount-evidence/<时间戳>/，含 raw.txt 与 manifest.json
```

调用形态：**syscount -d 5（duration 型）**

退出码：0 成功；2 先决缺失（bcc 未装/权限）；3 参数错误；1 采集失败。

## 判读

- futex/epoll_pwait 高频 → 正常等待型服务（多线程 idle 模式）
- read/write/getdents 高频 → IO 密集：确认批量化空间（writev/io_uring）
- getdents/lseek 高频 → 目录扫描型负载（find/日志轮转嫌疑）
- 无名高频调用 → 用 kptools-ebpf-opensnoop / kptools-ebpf-execsnoop 定位调用者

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
