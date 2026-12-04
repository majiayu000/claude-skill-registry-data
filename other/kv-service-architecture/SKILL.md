---
name: kv-service-architecture
description: >
  KV 服务（XBase = Apache Kvrocks 派生的 proxy + datanode 双角色，客户端走 Redis RESP）的
  进程/线程架构、请求与响应链路、代理层与存储层职责切分、瓶颈分层判据、配置与容量配比
  知识库（只读：不执行构建、采集、压测或优化）。内容来自 AArch64 鲲鹏 920G（192 物理核 /
  384 逻辑 CPU / 4 NUMA 节点，XBase 固定 CPU 32-47）上 workloada 5M 操作的实测记录，含
  119K→197K ops/s 单机单实例调优链及各阶段 CPU/线程证据。用于回答“proxy 与 datanode 各管
  什么”“为什么 4 核 proxy 先饱和而 12 核 datanode 有余量”“event worker 与 brpc worker 如何
  分工”“某配置项影响哪一层”“为何选 UDS 而非 loopback TCP”“改哪里”。
  不适用：引擎内部（LSM/compaction/block cache）→ storage/rocksdb-*；采样与热点归因 →
  kv-service-hotspot-analysis（本系列后续交付）；YCSB 基线、有效性判定与 A/B 噪声判定 →
  kv-service-test-verification（本系列后续交付）；优化实施与采纳/回退 → 
  kv-service-performance-optimization（本系列后续交付）；编译、部署与配置落地 →
  kv-service-build-deployment（本系列后续交付）。
  触发词：KV 服务架构、XBase 架构、kvrocks proxy、datanode、proxy 瓶颈、双角色、
  event worker、brpc worker、bthread、WorkerCompletionQueue、proxy.conf、datanode.conf、
  CPU split、4-12、UDS 后端、kvrocks 线程模型。
license: MulanPSL-2.0
compatibility: >
  XBase（Kvrocks proxy/datanode 模式）源码基线 5be3874a..592df063；brpc 37efd2e2（1.16.0）
  及后续本地提交（edd8f775/0d0863d6/88f83e99/da5844b5）；AArch64 Kunpeng 920G 单机
  1 proxy + 1 datanode，CPU 32-47。x86_64、多实例或多 datanode 拓扑只可借鉴方法与判据。
metadata:
  skill_type: knowledge_base
  category: architecture
  domain: kv_service
  activation_mode: passive
  side_effect_free: "true"
  version: "1.0.0"
---
# KV 服务架构与瓶颈分层（XBase proxy + datanode）

## 定位

被动知识库：回答“系统如何组织、请求如何流动、CPU 花在哪一层、参数影响什么”。本文与
`references/` 的数字是**特定机器 + 配置 + commit** 的实测值，只用于建立假设；换机器/版本/配比必须重新取证，案例数字不是规格。

## 何时使用

- 读源码前要模块地图：某函数属于 proxy 前端、brpc 传输还是 datanode 引擎。
- 追一条命令：YCSB RESP 请求 → proxy → datanode 执行 → 响应回到客户端。
- 判断瓶颈在 proxy 还是 datanode，proxy 内部是 event worker 还是 brpc 线程；解释高 sys% 与
  brpc worker 的高 `%wait`，避免把调度排挤当自身瓶颈。
- 评估线程数、CPU split、传输方式、batch size 各影响哪一层，以及优化属于哪一类改动。
- 触发词命中即可进入：XBase 架构、proxy 瓶颈、event worker、brpc worker、4-12、UDS 后端。

## 不适用（与相邻 skill 的分工）

| 问题 | 去哪里 |
| --- | --- |
| RocksDB 内部：LSM 层级、compaction、block cache、write stall | `storage/rocksdb-*` |
| perf/SPE/C2C/Topdown 采样、火焰图、off-CPU、热点归因 | `kv-service-hotspot-analysis`（本系列后续交付） |
| YCSB 基线、运行有效性判定、A/B 噪声判定 | `kv-service-test-verification`（本系列后续交付） |
| 优化实施、单变量实验、采纳/回退决策 | `kv-service-performance-optimization`（本系列后续交付） |
| 编译选项、依赖、部署拓扑、配置文件生成与落地 | `kv-service-build-deployment`（本系列后续交付） |

以上 kv-service-* 姊妹 skill 属本系列后续交付（各自独立 PR）；未合入前本 skill 只说明归属，不代做
采集、压测、部署或优化动作，相关结论标“待对应 skill 交付”。

反例：不决定引擎参数、不找采集命令序列、不当部署手册、不把 4-12 配比当目标环境推荐值。

## 输入

1. 角色（`kvrocks-proxy`/`kvrocks-datanode`/`kvrocks-all`，后者只验证功能）、拓扑与绑核、CPU
   集合与 NUMA 归属；传输两端（`storage-backend-addrs` / `bind`，TCP 或 `unix:`）是否成对。
2. 配置元组 `SPLIT JVMs THREADS PROXY_W PROXY_BRPC CORE DN_BRPC`、工作负载 workloada/c/g 与
   JVM×threads、`recordcount`/`operationcount`、待判定的问题层级（结构/瓶颈/参数归属）。

## 架构总览

```
YCSB (Redis RESP, 独立 CPU 96-191) ──TCP──▶ kvrocks-proxy (4 核, CPU 32-35)
                                            ├─ event worker × 4（libevent/pthread，前端）
                                            ├─ brpc_wkr × 4（bthread，后端传输）
                                            └─ 每 worker 一个 WorkerCompletionQueue
                                                   │ TCP 或 UDS (storage-backend-addrs)
                                                   ▼
                                      kvrocks-datanode (12 核, CPU 36-47)
                                            ├─ brpc server × 4 + core-threads × 8（命令执行）
                                            └─ RocksDB（存储引擎）
```

| 角色 | 职责 | 状态 | 扩展方式 |
| --- | --- | --- | --- |
| proxy | RESP 解析、命令分发、到 datanode 的 RPC、回复编码；不持有数据 | 无状态 | 多实例 + 前端负载均衡 |
| datanode | 执行 Redis 命令、读写 RocksDB、负责复制与持久化 | 有状态 | 按 key 分片 |

proxy 做**协议透传与编码转换**，不重写命令语义；datanode 才接触存储。一次 GET 在 proxy
侧发生 4 次转换：解码客户端 RESP、编码 brpc RedisRequest、解码 brpc 响应、编码 RESP 回复
（共 2 次 RESP + 2 次 brpc）；datanode 侧对应 1 次 brpc 解码 + 1 次 brpc 编码。这是“透传”的
代价，也是响应路径优化的主战场。

## 请求与响应两条路径

发请求（Worker 线程内联，不跨线程）：
```
OnRead → parse(Tokenize) → DispatchProxyCommandAsync → RequestAsync
  → Channel::CallMethod → IssueRPC → Socket::StartWrite → writev → datanode
```

收响应（brpc_wkr → eventfd → 原 Worker）：
```
brpc_wkr: epoll 收响应 → IOBuf 解析 → WorkerCompletionQueue::Post(eventfd)
Worker:   eventfd 唤醒 → OnProxyCommandCompletion → Reply → writev → YCSB
```

源码 `文件:行号` 表见 `references/roles-and-request-path.md`。设计约束：BRPC 回调线程不得直接
读写 `bufferevent`/`Connection`/请求队列；每连接最多一个在途 RPC；同连接命令保持请求顺序。

## 线程模型与 CPU 分解

- **event worker**（pthread + libevent）承担前端重活。某轮 perf 中 Worker 在整机采样中占 68.07%；
  其自身样本再分解为 recv+parse 34.31%、dispatch+send 23.25%（其中 brpc 写路径 15.70%）、reply 16.61%，
  其余约 26% 为 libevent 框架/锁/completion queue（四项是 worker 自身样本占比，合计约 100%）。
- **brpc_wkr**（bthread M:N 调度）只做 proxy↔datanode 传输，`%CPU` 低于 worker。4 核上有 8 个
  活跃线程（4 worker + 4 brpc_wkr），worker 占约 230% 单核容量，brpc_wkr 被排挤到 `%wait`
  58.72–68.08%——这是**被调度饿死**，不是 brpc 自身瓶颈。

## 瓶颈分层判据（门禁清单）

按序执行：G0 不通过则整轮数据作废并停止；G0 通过后继续执行 G1–G5，并在归因前核对 proxy 与 datanode 两侧是否饱和。每项可在目标机上机械检查：

- [ ] G0 确认 YCSB 不占 XBase CPU，CPU 32-47 上无占用 >10% 的外部程序（判据见 references/bottleneck-layering.md §2），否则数据作废。
- [ ] G1 proxy 先饱和：4 个 proxy 核 mpstat 逐核 idle 约 5%（标定 4.65–5.14%，即利用率约 95%），且 `%sys` ≥ `%usr`（45.11–47.57% vs 40.42–43.10%）；进程 `%CPU` 350.11/400=87.5% 是进程口径，不能与 idle 换算。
- [ ] G2 proxy 内部：worker 线程 `%sys` 约为 `%usr` 的 1.5 倍以上（标定约 1.6 倍），`%wait` 约 28%（27.09–28.36%）。
- [ ] G3 datanode 仍有量：12 核 idle ≥ 20%（标定 20.19–23.95%，util 77–80%）。
- [ ] G4 brpc_wkr：`%wait` 高（58.72–68.08%）而 `%CPU` 低（23.77–33.77%）→ 被 worker 挤占；仅其 `%CPU` 接近 worker 时另案处理。
- [ ] G5 单机总口径（需 Topdown/SPE/C2C）：全态 IPC 1.263、Back-End Bound 71.228%、内核态 Memory Bound 78.749% > 用户态 65.824%；Back-End Bound 与 Memory Bound 是不同口径，不可相减/合并（见 references/bottleneck-layering.md §6 分母说明）。

sys% 构成决定下一步：标定 syscall 采样为 `writev` 53%、`epoll_ctl` 19%、`readv` 17%、
`epoll_pwait` 7%、`futex` 2%。`writev`/`readv` 是透传的必然成本，`epoll_ctl` 才是用户态
可改项。判据阈值与误判清单见 `references/bottleneck-layering.md`。

## 组件与源码定位

| 组件 | 承担什么 | 改哪里 |
| --- | --- | --- |
| XBase proxy 前端 | 连接、RESP 解析、命令分发、回复编码 | `server.cc`、`redis_connection.cc`、`worker.cc`、`redis_request.h` |
| XBase dispatcher/RPC | 构造 brpc Redis 请求（同步/异步共用解析）；异步调用上下文与 bthread 线程配置 | `request_dispatcher.cc`、`brpc_client.cpp`、`main.cc` |
| brpc | 传输协议、IOBuf、socket 写路径、bthread 调度 | `channel.cpp`、`socket.cpp`、`socket_inl.h`、`redis.cpp` |
| RocksDB | datanode 的存储引擎 | 归 `storage/rocksdb-*` |
| YCSB | 同步压测客户端，每连接 1 个在途命令 | 客户端改造才能做跨连接批处理 |

## 配置地图

| 配置项 | 归属 | 作用 |
| --- | --- | --- |
| `workers` | proxy | event worker 数 = 前端并行度 |
| `proxy-brpc-num-threads` | proxy | brpc bthread worker 数 = 后端传输并行度 |
| `storage-backend-addrs` | proxy | 指向 datanode 的 endpoint，决定 TCP 或 `unix:` |
| `bind` | datanode | 监听 endpoint，必须与 proxy 侧成对 |
| `core-threads` | datanode | 命令执行线程数 |
| `datanode-brpc-num-threads` | datanode | datanode 侧 brpc 线程数 |
| `storage-rpc-batch-size` | proxy | worker 内 storage RPC 合并条数（标定保留 8） |

`default.env` 在本轮素材中没有记录（键值与作用**待验证**），落地前以目标仓库 XBase 源码为准
（`kv-service-build-deployment` 属本系列后续交付）；参数语义与配比见 `references/config-and-capacity.md`。

## 容量与配比（标定案例，条件绑定）

下表 CPU 数一律按**逻辑 CPU（SMT 线程）**计：机器是 192 物理核 / 384 逻辑 CPU（SMT2），XBase 固定
CPU 32-47 共 16 个逻辑 CPU = 8 个物理核。因此 6-10 与 4-12 合计都是 16 个逻辑 CPU；换算物理核需除以 2。

| 项 | 6-10（16 个逻辑 CPU 基线） | 4-12（CPU split 目标配比） |
| --- | --- | --- |
| proxy CPU / 核数 | 32-37 / 6 | 32-35 / 4 |
| datanode CPU / 核数 | 38-47 / 10 | 36-47 / 12 |
| Proxy `workers` / `proxy-brpc-num-threads` | 32 / 16 | 4 / 4 |
| Datanode `core-threads` / `datanode-brpc-num-threads` | 8 / 4 | 8 / 4 |
| YCSB JVM × threads | 2 × 64 | 2 × 64 |
| 标定吞吐 | 119,271 ops/s（CPU 93.85%） | 123,466 ops/s（Proxy 逐核利用率 97–98%，另一路/另一轮采集，不与 bottleneck-layering 标定轮的 idle 5% 并列） |

单机 1 proxy + 1 datanode；5M records、每轮 5M operations（workloada 50% READ / 50% UPDATE），
proxy↔datanode 默认 TCP，可切 UDS。通用配比方法（不是规格）：先定 CPU split（proxy 少核、
datanode 多核）再让线程数匹配**逻辑 CPU 数**（4 个逻辑 CPU 配 4/4）；线程数不是越大越好（32 worker + 16 brpc 共 48 个配置线程挤在 6 个逻辑 CPU（3 个物理核）上，平均每逻辑 CPU 8 个）；UDS 只在同机成立，单 Datanode 是标定前提。

## 输出契约

回答架构问题时给四段，不要只给结论：

1. **链路**：客户端 → proxy 线程 → brpc → datanode → 引擎/磁盘（标出线程与协议边界）。
2. **证据**：`文件:行号` 或“标定案例 + 条件”；区分实测、预期、未验证。
3. **影响面**：触及哪些线程、队列、锁、传输或配置层。
4. **验证入口**：指向 kv-service-hotspot-analysis（取证）、kv-service-test-verification（有效性/A-B 判定）
   或 kv-service-performance-optimization（实施与回退），均为本系列后续交付；本 skill 不在此执行。

## 证据边界与限制

- 吞吐/CPU 数字来自不同 commit 与轮次，**不可跨轮拼接**；同一 profile 目录在两处文档中记录为
  123,466 与 125,116 ops/s，`PROXY_PIPELINE` 的线程占比图也未标注同一 run（两处数字口径不同，按各自来源条件标注，不跨 run 混用）。
- HGETALL RESP 回复缓存只验证单 datanode 的 HGETALL/HMSET，无分布式一致性保证；多
  datanode、迁移、故障切换、副本读与其他写路径未覆盖。
- “共享内存 D7：3-5× 吞吐”是**预期值**，未做实验，不得当结论。
- UDS 收益（+9.6%/+9.63%）只成立于单机 loopback；双 listener 的历史行为在两份素材中时序
  不一致（见 `references/tradeoffs-and-pitfalls.md`），落地前以目标版本源码与实测确认。

## 完整性校验

离线结构检查（frontmatter、`references/` 相对链接、`evals.json` 结构、敏感信息），不依赖运行环境：

```bash
bash cases/skill-integrity/run.sh
```

产物 `cases/skill-integrity/results/result.json`；退出码 0 = 通过。姊妹 skill 尚未合入时记入 `pending`，不算失败。

## 参考

| 文件 | 何时读 |
| --- | --- |
| [roles-and-request-path.md](references/roles-and-request-path.md) | 双角色职责、线程分工、请求/响应路径与源码 `文件:行号` |
| [bottleneck-layering.md](references/bottleneck-layering.md) | 瓶颈归属判定、判据阈值、sys% 构成与误判清单 |
| [config-and-capacity.md](references/config-and-capacity.md) | 配置元组、参数归属、容量配比与 119K→197K 数字链 |
| [tradeoffs-and-pitfalls.md](references/tradeoffs-and-pitfalls.md) | 架构级取舍、UDS/批处理/缓存等坑与反例 |

相邻 skill（kv-service-* 均属本系列后续交付）：`kv-service-build-deployment`（部署与配置落地）、
`kv-service-hotspot-analysis`（采样与热点归因）、`kv-service-test-verification`（有效性/A-B 判定）、
`kv-service-performance-optimization`（优化实施与采纳/回退）、`storage/rocksdb-*`（引擎内部）。
