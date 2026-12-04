---
name: kptools-ebpf-opensnoop
description: >
  使用 bcc opensnoop 实时捕获 open 调用流（进程/FD/错误码/路径），识别文件打开风暴（反复读配置/日志轮转风暴/缓存缺失证据）。当用户提到谁在疯狂开文件、open 风暴、反复读配置时触发。syscall 计数画像 → kptools-ebpf-syscount；块层延迟 → kptools-ebpf-biolatency。
license: Apache-2.0
compatibility: Linux 内核 5.x+；openEuler 24.03 + bcc 0.31 实测验证；root（或 CAP_BPF）
metadata:
  skill_type: tool_assisted
  category: profiling
  domain: kernel_dynamic_tracing
  version: "1.0.0"
---

# kptools-ebpf-opensnoop — 文件打开追踪

## 采集（非交互）

```bash
bash scripts/collect.sh -d 10                 # 10 秒事件流
bash scripts/collect.sh -p 1234 -d 10
# 输出目录默认 ./ebpf-opensnoop-evidence/<时间戳>/，含 raw.txt 与 manifest.json
```

调用形态：**opensnoop -d 5（实测仍需 timeout 兜底，124 为正常）**

退出码：0 成功；2 先决缺失（bcc 未装/权限）；3 参数错误；1 采集失败。

## 判读

- 同一路径高频反复 open → 缓存缺失/每次请求重读配置的证据
- ERR 列非 0 → 失败 open（扫描型负载特征：ENOENT 大量出现）
- 流式工具：timeout 被杀（124）为正常结束，PYTHONUNBUFFERED 已保证落盘
- 结合 kptools-ebpf-syscount 的 open 计数互证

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
