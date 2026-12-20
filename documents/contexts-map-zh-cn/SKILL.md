---
name: contexts-map-zh-cn
description: "基于第 2 步细分的限界上下文规格（terminology-manual/bounded-contexts.md）与第 3 步按上下文独立锁定的统一语言（terminology-manual/ubiquitous_language.md），无遗漏连接全部上下游依赖方向（U/D）并严密配置 9 大 DDD 上下文映射隔离与契约模式（OHS/PL、ACL 等），生成或更新 terminology-manual/contexts-map.md。[工作流第 4 步：事件风暴 → bounded-contexts-zh-cn → ubiquitous-language-zh-cn → contexts-map-zh-cn] 适用于简体中文请求。"
license: MIT
metadata:
  author: "Jinhan Han (pathcraft - Path Creator)"
  version: "1.2.0"
  language: "zh-CN"
---

# 上下文映射与集成契约生成器（`terminology-manual/contexts-map.md`）

## 目标与工作流定位
负责完整 DDD 流水线（**1. 事件风暴 → 2. 限界上下文识别 → 3. 统一语言精炼 → 4. 上下文映射（本 Skill）**）的 **最终第 4 步**。

以第 2 步（`bounded-contexts-zh-cn`）激进拆分的细粒度限界上下文节点和第 3 步（`ubiquitous-language-zh-cn`）100% 独立隔离的领域术语表为输入，**在所有跨上下文连线（Edge）上无遗漏配置上下游依赖方向（Upstream/Downstream）、适配部署拓扑的异步事件发布（`Published Language`）、防腐层（`ACL`）、开放主机服务（`OHS`）及防越界红线**，生成并维护活架构文档 **`terminology-manual/contexts-map.md`**。

### 为什么要在最后第 4 步全面落地上下文映射？（研发落地的 3 大直接收益）
- 第 2 步激进拆分边界后，节点数量与跨节点连线（Edge）必然大幅增加。
- 只有在全部节点及其内部独立语言（聚合、命令、领域事件、状态枚举）锁定之后绘制映射图，才能精准判定**哪道边界必须加装模型翻译（`ACL`）、哪段链路必须用异步事件（`OHS + PL`）解耦**，做到零遗漏。
- **项目研发直接获得的 3 大工程收益**：
  1. **防腐层（`ACL`）与通信接口骨架即刻落地**：每条连线所需的 `Adapter`、`Translator/Mapper`、`Event Publisher/Consumer` 代码骨架直接导出。
  2. **彻底阻断变更爆炸半径（Blast Radius）**：外部第三方或上游（`Upstream`）模型变更时，只需修改 `ACL` 内部转换代码，下游核心领域逻辑毫发无损。
  3. **契约先行并行开发与独立单测**：提前冻结 API 与事件载荷 Schema（`Published Language`），无需等待上游开发完毕，下游即可基于 `Mock` 与契约测试（`Contract Test`）并行推进。

### 活文档（Living Documentation）运行原则
- **默认输出路径**：若未另行指定，默认保存至项目根目录 `terminology-manual/contexts-map.md`。（无文件写入工具时，直接输出可一键复制保存的完整 Markdown。）
- **新建与增量更新模式**：文件不存在时新建；已存在时保留已确认连线与契约，叠加模式演进、新增连线或废弃下线，并记入 **第 7 节（演进变更记录）**。
- **与上游文档 100% 强一致对齐**：
  - 读取 `terminology-manual/bounded-contexts.md` 中的**全部已定界上下文节点、子域等级、外部系统与 Inbound/Outbound 契约**作为第一输入。
  - 读取 `terminology-manual/ubiquitous_language.md` 中的**第 5 节（跨上下文多义词）与第 7-2 节（领域事件名）**，确保本文档事件命名与 `ACL` 翻译规则 **100% 一致**。
  - 若设计连线时发现过度双向耦合或缺失事件，在 **第 6 节** 反向输出对上游两份文档的同步修订建议。
- **禁止臆测与强行凑数**：无依据的团队协作关系或运行策略标注 `（假设）` 并移入 **第 4 节（待确认集成议题）**；确实不适用的章节写 `已核查，无`。
- **严禁示例污染**：绝不将本 Skill 参考示例（`Sales`、`Shipping`、`Billing`、`PCI`、`HIPAA` 等）混入产出。

---

## 第 0 步：读取上游产出并全量盘点连线（Edge）
在挑选映射模式前，先把所有节点与连线无遗漏列清。

- **A. 存在上游文档（标准路径）**：
  1. 从 `terminology-manual/bounded-contexts.md` 提取所有限界上下文节点、子域分类（`Core`/`Supporting`/`Generic`）、Inbound/Outbound 契约及外部系统。
  2. 对照 `terminology-manual/ubiquitous_language.md` 的多义词（第 5 节）与正式过去式领域事件名（第 7-2 节）。
  3. 无需追问，直接全量盘点连线生成初稿，并将上游未决的 `（假设）`、`未知`、`?` 及集成冲突迁入 **第 4 节**。
- **B. 仅提供自由描述或代码库（无上游文档）**：
  - 优先建议先执行 `bounded-contexts-zh-cn` → `ubiquitous-language-zh-cn`；若用户要求直接出图，仅一次性打包追问以下缺失信息：
    1. 上下文列表及子域等级（`Core`/`Supporting`/`Generic`）
    2. 研发团队拓扑（多团队 vs 独立开发者/单小团队）及是否存在遗留大泥球（`Big Ball of Mud`）
    3. 各上下文数据写入权（Upstream）与消费订阅方向（Downstream）——含导出与全量恢复等逆向覆盖链路
    4. 部署形态（分布式微服务 vs 单进程模块化单体/本地单库）与当前集成痛点

---

## 第 1 步：分辨 9 大上下文映射模式（4 步推导 + 校验矩阵）

分辨 9 大上下文映射模式的核心标尺不是技术栈，而是 **① 团队间权力不对称（议价能力） ② 沟通协调成本 ③ 核心域（Core Domain）污染风险**。  
*（注：独立开发者或单小团队项目中，以**下游消费上下文数量与变更耦合度**替代团队数量判定上游供给策略，并在外部系统/遗留系统边界严格应用权力不对称标准。）*

**细粒度架构 4 大隔离与契约铁律（所有连线强制执行）**：
1. **按部署拓扑适配通信与一致性策略（严防过度设计）**：仅在必须立即返回强一致结果的场景允许**同步调用（`REST` / `gRPC` / 进程内只读端口）**，其余状态传播一律采用异步领域事件（最终一致性）切断时间与故障耦合：
   - **分布式微服务（MSA）**：`外部消息中间件（Message Broker）+ 本地事务消息表（Transactional Outbox）`
   - **单进程 / 模块化单体（含本地单文件 DB 如 SQLite）**：`进程内异步事件总线（In-Process Event Bus）+ 本地 Outbox 表`（切勿盲目堆砌 Kafka/RabbitMQ）
2. **数据契约与弱 ID 引用（`Weak ID Reference`）**：明确 DTO/事件载荷核心 Schema；引用跨上下文对象时**严禁使用跨库表物理外键（`FK`）或直接持有对方实体引用，必须使用弱 ID 值对象（如 `OrderId`）或本地只读快照字段**。
3. **按部署拓扑适配容错与补偿策略（`Resilience & Compensation`）**：
   - **分布式 MSA**：`指数退避重试（Retry）+ 死信队列（DLQ）+ 分布式补偿事务（Saga）`
   - **模块化单体 / 本地 DB**：`本地重试 + 本地失败事件（DLQ）表 + 数据库 Savepoint 原子回滚（或补偿事件）`
4. **防腐层（`ACL`）语言保卫与防越界红线**：凡独立语言存在差异的边界（尤其是 `Core` 入口及外部/遗留系统边界）全面部署 `ACL`，并钉死红线：**“严禁跨上下文数据库表直接 SQL JOIN”**、**“严禁直接 `import` 其他上下文的内部领域实体”**。

按 **Step 1 → Step 4** 顺序判定每条连线，完整记录所选模式的 **2 项必填要素** 与 **防越界红线**。

### Step 1. 集成必要性与遗留系统诊断
- **`Separate Ways`（各行其道）**——*标记：图中无实线连接（或虚线断联）+ 第 5 节记为 `A ✕ B（断联）`*
  - **适用条件**：协调集成成本高于各自独立实现成本，且均非核心链路依赖（或当前阶段刻意暂缓运行时打通）。
  - **2 项必填要素**：1) **放弃集成的成本收益依据**；2) **完全隔离铁律**（禁止任何 API 调用、事件订阅、共享库表或公共领域包依赖）。
- **`Big Ball of Mud`（大泥球）**——*标记：`[Big Ball of Mud]` 隔离标签*
  - **适用条件**：对接边界混乱、模型纠缠的存量遗留系统。
  - **2 项必填要素**：1) **物理/逻辑隔离边界与禁止直连老库 JOIN**；2) **消费侧入口强制配套 `ACL`**。

### Step 2. 协作关系与数据写入权判定（对等协同 vs 上下游定方向）
#### 1）对等双向关系（沟通成本极低，无 U/D 之分）
- **`Partnership`（合作关系）**——*标记：`Context A <--[Partnership]--> Context B`*
  - **2 项必填要素**：1) **无上下游的对等双向标记**；2) **联合发版/端到端测试机制及边界稳定后转向 `OHS/PL` 或 `C/S` 的退出条件**。
- **`Shared Kernel`（`SK`，共享内核）**——*标记：`Context A <--[SK]--> Context B`*
  - **适用条件**：仅共享双方语义与不变量 100% 一致的不变值对象（VO）或基础类型；严禁共享可变实体或聚合。
  - **2 项必填要素**：1) **最小显式共享范围**（精确到文件/包/VO，确认不含 Entity/Aggregate）；2) **联合审批流程**（`CODEOWNERS` 双签 + 双方集成测试全绿）。

#### 2）非对称上下游关系（绝大多数场景）——*标记：`Upstream(U) --> Downstream(D)`*
- 独占数据**写入（Write）权**并发布事件/接口的一方为 **`Upstream（U，上游）`**，订阅或查询消费的一方为 **`Downstream（D，下游）`**。
- 若同一对上下文在不同业务流中**写入主导权反转**（例如：**快照导出采集** vs **全量快照覆盖恢复**），**严禁压缩为单向箭头**，必须在架构图与第 5 节契约表中拆成独立反向行。
- **两个 `Core` 核心上下文间禁止双向同步循环耦合规则**：若激进拆分导致两个 `Core` 上下文相互依赖，**绝对禁止双向同步阻塞调用**；必须改为单向异步事件链——由一方异步发布判定结果事件，更新另一方的本地只读快照字段。

### Step 3. 上游（Upstream）供给策略分辨
- **`Customer-Supplier`（`C/S`，客户-供应商）**（下游仅 1~2 个内部上下文且可排期协商）：
  - **2 项必填要素**：1) **明确固定 `U → D` 方向**；2) **自动化契约校验机制**（如消费者驱动契约测试 `Contract Test` + 需求排期约定）。
- **`Open Host Service`（`OHS`，开放主机服务）**（下游 ≥ 3 个上下文或面向外部多消费者）：
  - **2 项必填要素**：1) **标准协议与版本向下兼容/废弃策略（Deprecation Policy）**；2) **建议与 `Published Language` 成对绑定**。
- **`Published Language`（`PL`，发布语言）**（多上下文交换事件或标准载荷，常与 `OHS` 成对出现）：
  - **2 项必填要素**：1) **语言无关且可机器校验的 Schema 格式与版本号**（Protobuf、Avro、OpenAPI、JSON Schema 等）；2) **严禁直接暴露上游内部数据库表结构**。

### Step 4. 下游（Downstream）防御策略分辨
- **`Anti-Corruption Layer`（`ACL`，防腐层）**（下游为 `Core` 核心域、第 3 步独立术语存在差异，或上游为外部/遗留污染源）：
  - **2 项必填要素**：1) **翻译与字段丢弃规则**（对照 `ubiquitous_language.md` 明确上游术语/枚举如何映射为下游内部模型，以及在边界直接丢弃哪些多余字段）；2) **强制置于下游基础设施/适配器层内部**（`Adapter + Translator + Facade`）。
- **`Conformist`（`CF`，遵奉者）**（对上游无议价权且无必要承担翻译维护成本）：
  - **2 项必填要素**：1) **明确放弃翻译并承担上游变更连带改造风险**；2) **确认下游属于 `Supporting` 或 `Generic` 非核心域（绝非 `Core`）**。

### 9 大模式快速分辨校验矩阵
| 分辨问题 | 判断结果 | 适用模式 |
|---|---|---|
| 各自独立实现是否比打通集成更划算？ | 是 | `Separate Ways` |
| 是否为内部结构腐化、必须隔离的遗留老系统？ | 是 | `Big Ball of Mud`（+ 消费侧 `ACL`） |
| 两个团队是否必须对等联合规划、同步发版？ | 是 | `Partnership` |
| 两个紧密团队是否必须共享极小不变核心值对象？ | 是 | `Shared Kernel (SK)` |
| 上游是否需要同时服务 ≥ 3 个下游上下文/团队？ | 是 | `OHS` + `Published Language (PL)` |
| 上游能否将下游诉求排入自身迭代并做契约保护？ | 是 | `Customer-Supplier (C/S)` |
| 无法左右上游 + 必须保护我方 `Core` 核心域或独立语言？ | 是 | `Anti-Corruption Layer (ACL)` |
| 无法左右上游 + 非核心域（`Supporting`/`Generic`）希望省去翻译成本？ | 是 | `Conformist (CF)` |

---

## 第 2 步：生成 `terminology-manual/contexts-map.md`（标准输出模板）
严格遵循下方模板；确实不适用的模块写 `已核查，无`。

````markdown
# <项目名称> 上下文映射（Context Map）与集成契约说明书

> 最后更新：<YYYY-MM-DD> | 文档定位：细粒度限界上下文间依赖方向、防腐模式与防越界红线的单一事实源  
> 工作流位置：1. 事件风暴 → 2. Bounded Contexts → 3. Ubiquitous Language → **4. Context Map（本文档）**  
> 输入依据：`terminology-manual/bounded-contexts.md`、`terminology-manual/ubiquitous_language.md`

---

## Part A. 全局依赖拓扑与上下文映射图（PM · 领域专家 · 研发共用）

### 1. 全量连线（Edge）盘点与通信·一致性总表
| # | Upstream（供给/写入方） | Downstream（消费/订阅方） | 通信与一致性策略（同步只读接口·REST·gRPC / 异步总线·消息中间件·Outbox） | 交换数据契约（与术语表 7-2 严格一致的事件·DTO 与核心载荷） | 适用模式（As-Is → To-Be） |
|---|---|---|---|---|---|
| 1 | `<上下文 A>` | `<上下文 B>` | `<异步事件（Outbox · 最终一致性）/ 同步只读端口>` | `<PastTenseEvent { id, ... }>` | `<U: OHS/PL → D: ACL>` |

### 2. As-Is 上下文映射图（现状诚实诊断）
> 如实呈现当前组织协作、遗留大泥球（`Big Ball of Mud`）、刻意断联（`Separate Ways`）及务实的 `Conformist`，不粉饰现状。  
> **Mermaid 兼容性硬性规范**：**严禁使用 `A & B --> C` 等 `&` 多节点合并缩写语法**，必须逐条编写单向连线以确保所有 Mermaid 渲染器零报错。当连线超过 12 条或存在横切全领域的备份/审计节点时，使用 `subgraph` 划分业务域集群，或将横切备份/审计流拆分为独立辅助 `mermaid` 代码块以保证可读性。

```mermaid
flowchart LR
  A["<上下文 A (Core)>"] -->|"U: OHS/PL → D: ACL"| B["<上下文 B (Supporting)>"]
```

### 3. To-Be 上下文映射图（目标架构演进路线图）
> 展示随业务演进将紧耦合或暂缓链路切换为松耦合异步契约（`OHS+PL`、`ACL`）的目标架构。（若与现状完全一致，写 `已核查，无`）  
> As-Is 中存在的所有上下文与外部系统节点除非明确废弃，否则必须在 To-Be 中完整保留；被移除或合并的节点须在图下用 1 行说明理由。

```mermaid
flowchart LR
  A["<上下文 A>"] -->|"U: OHS/PL → D: ACL"| B["<上下文 B>"]
```

### 4. 待确认集成与契约议题（Open Questions）
| 优先级 | 关联上下文 | 模糊或冲突点 | 决策人 | 确认问题 |
|---|---|---|---|---|
| `<[高]/[中]/[低]>` | `<上下文 A ↔ B>` | `<（假设）项或锁/一致性冲突>` | `<PM / 架构师 / 技术负责人>` | `<可直接用是/否或选项回答的问题>` |

---

## Part B. 逐条连线详细集成契约与防越界红线（研发 · 架构师专用）

### 5. Context Mapping 连线详细契约 · 容错补偿 · 防越界红线
| 连线（`U --> D`） | 适用模式与选型理由（议价力·沟通·污染风险） | 模式必填 2 要素 | 数据契约与引用规范（禁用 `FK` · `Weak ID` / 快照） | 容错与补偿策略（MSA：`Retry·DLQ·Saga` / 本地·单体：`进程内总线·本地DLQ·Savepoint`） | 防越界红线（Guardrail） |
|---|---|---|---|---|---|
| `<A --> B>` | `<模式名>` —— `<1 行依据>` | 1) `<必填要素 1>`<br>2) `<必填要素 2>` | `<DTO/Event Schema + 禁物理 FK · 弱 ID 或只读快照规范>` | `<匹配部署形态的重试、失败隔离与回滚/补偿机制>` | `<例：严禁跨上下文表直接 SQL JOIN，严禁直接 import 内部实体>` |

### 6. 上游文档反向同步建议（如适用）
> 汇总连线设计中发现的漏配事件、双向耦合解耦事件或多义词翻译补充项。（若已 100% 对齐，写 `已核查，无`）
- `terminology-manual/bounded-contexts.md`：`<建议修订项或 已核查，无>`
- `terminology-manual/ubiquitous_language.md`：`<建议修订项或 已核查，无>`

### 7. 集成契约演进与变更记录（Living Changelog）
| 日期 | 变更类型 | 变更前 | 变更后 | 变更原因（触发信号） | 受影响契约与模块 |
|---|---|---|---|---|---|
| `<YYYY-MM-DD>` | `<初稿生成 / 新增连线 / 模式演进>` | `<原模式>` | `<新模式>` | `<触发原因>` | `<受影响范围>` |
````

---

## 第 3 步：映射演进规则（增量更新模式）
更新 `terminology-manual/contexts-map.md` 时，捕捉到以下信号立即调整并记入 **第 7 节**：
- **模式切换（Pattern Shift）**：下游消费者增至 3 个及以上时将 `C/S` 升级为 `OHS + PL`；`Partnership` 达到退出条件后转为 `OHS + PL` 或 `C/S`。
- **防御升级（Defense Upgrade）**：`Generic`/`Supporting` 升级为 `Core` 时，将 `Conformist` 替换为 `ACL`。
- **同步转异步隔离**：跨上下文同步调用出现级联超时风险时，改为 `OHS + PL` 异步事件订阅。
- **反向同步上游**：新增跨边界事件或调整职责时，在 **第 6 节** 同步给出 `bounded-contexts.md` 与 `ubiquitous_language.md` 更新项。

---

## 第 4 步：输出前自检清单
保存或输出 `terminology-manual/contexts-map.md` 前逐项确认：

- [ ] **路径正确且与上游 100% 对齐**：已保存至 `terminology-manual/contexts-map.md`，覆盖 `bounded-contexts.md` 全部上下文与外部系统节点，且事件名与 `ubiquitous_language.md` 第 7-2 节 100% 一致。
- [ ] **连线全量无遗漏**：包括导出采集与全量覆盖恢复等上下游角色反转链路，均在第 1、2~3、5 节独立拆分记录。
- [ ] **拓扑适配、核心域解耦与 Mermaid 零报错**：彻底消除了两个 `Core` 间的双向同步阻塞调用；按部署拓扑（分布式 MSA vs 模块化单体/本地库）给出了匹配的异步与容错方案；Mermaid 图绝未使用 `&` 缩写语法（超 12 条连线时已用 `subgraph` 或辅助图拆分）。
- [ ] **第 5 节契约四要素齐备**：每条连线均包含 ① 模式必填 2 要素 ② 载荷契约与 `Weak ID`/快照规范（禁物理 `FK`）③ 容错补偿策略 ④ 禁跨库表 `JOIN` 与禁直接 `import` 内部实体红线。
- [ ] **节点连续性与无示例污染**：As-Is 节点在 To-Be 中无故不丢失，未确认项已标注 `（假设）` 列入第 4 节，且无 `Sales`、`Shipping`、`Billing`、`PCI`、`HIPAA` 示例残留。
