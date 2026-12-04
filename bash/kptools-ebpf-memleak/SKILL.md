---
name: kptools-ebpf-memleak
description: >
  使用 bcc memleak 追踪目标进程的 malloc/free 并输出 outstanding（未释放）分配栈排行，定位 C/C++ 内存泄漏的分配源头。当用户提到内存缓慢增长、泄漏在哪、RSS 涨不落时触发。Java 堆 → 外部工具 arthas；Python → kptools-py-spy（进程级画像）。
license: Apache-2.0
compatibility: Linux 内核 5.x+；openEuler 24.03 + bcc 0.31 实测验证；root（或 CAP_BPF）
metadata:
  skill_type: tool_assisted
  category: profiling
  domain: kernel_dynamic_tracing
  version: "1.0.0"
---

# kptools-ebpf-memleak — 内存分配泄漏归因

## 采集（非交互）

```bash
bash scripts/collect.sh -p 1234 -d 10    # 目标进程 10 秒窗口
# 输出目录默认 ./ebpf-memleak-evidence/<时间戳>/，含 raw.txt 与 manifest.json
```

调用形态：**memleak -p PID 5 1（interval+count 型）**

退出码：0 成功；2 先决缺失（bcc 未装/权限）；3 参数错误；1 采集失败。

## 判读

- outstanding 字节随窗口增长（两次采集对比）→ 真泄漏，看 top 栈定位分配点
- 栈顶 libc malloc + 业务帧 → 直接回溯业务代码位置
- 总量稳定不增长 → 非泄漏（碎片/未归还缓存方向再查）
- uprobe 型开销与分配速率成正比：高分配进程用短窗口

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
