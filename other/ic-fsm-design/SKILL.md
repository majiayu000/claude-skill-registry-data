---
name: ic-fsm-design
description: >-
  纯 Verilog-2001 有限状态机（FSM）与 AXI-Stream/AXI4 Valid-Ready 握手防死锁设计 Skill。
  内置程序化形式图检查与代码生成工具 `scripts/fsm_lint_gen.py`（BFS 可达性、反死锁回退可达、R1 红线静态扫描、纯 Verilog-2001 三段式 Safe FSM 生成与 RTL 静态审计）。
  当需要设计控制器、总线状态机、协议解析器、DMA 调度器、或修复握手死锁/毛刺/非法状态卡死问题时使用本 skill。
---

# 程序辅助规范化状态机与握手协议设计（`ic-fsm-design`）

## 一、定位与边界
* **只负责**：将控制逻辑通过**结构化规格 → 程序形式化图检验 → 自动骨架生成/静态审计**转化为**无死锁、无不可达态、无毛刺、全状态可恢复**的纯 Verilog-2001 状态机与 Valid-Ready 握手电路。
* **不负责**：通用语法 Lint 修复（完成后交 `ic-verilog-style`）、动态仿真排错（交 `ic-sim-debug`）。
* **公共基础模块优先复用（禁止重复手写高危控制逻辑）**：
  * 切分 `valid`/`ready` 反向时序路径 → **直接例化 `rtl/common/open_skid_buffer.v`**；
  * 1-to-N 广播/残差旁路防重复拍防死锁 → **直接例化 `rtl/common/open_axis_fork.v`**；
  * N-to-1 包原子轮询合路 → **直接例化 `rtl/common/open_axis_mux.v`**（或底层 `open_rr_arbiter.v`）；
  * AXI4 4KB 边界安全突发拆分 → **直接例化 `rtl/common/open_axi_burst_gen.v`**；
  * Outstanding 事务/Warp 信用计数与 Barrier 排空 → **直接例化 `rtl/common/open_credit_ctrl.v`**；
  * FSM 状态驻留定时 / 总线防挂死看门狗 → **直接例化 `rtl/common/open_timeout_guard.v`**；
  * 计算与 DMA 双缓冲乒乓切换 → **直接例化 `rtl/common/open_pingpong_ctrl.v`**；
  * 流水线多拍控制/侧带信号对齐 → **直接例化 `rtl/common/open_pipe_delay.v`**；
  * 复杂总线/DMA/外设状态机范式参考公开开源标杆：**`alexforencich/verilog-axi`**（`*_reg`/`*_next` 零 Latch 风格）、**`ZipCPU/wb2axip`**（防死锁 AXI4 拆包）、**`ultraembedded`**（扁平简洁控制 FSM）。

---

## 二、程序辅助 5 步标准化 FSM 闭环流程（强制执行，杜绝拍脑袋手写）

```text
[STEP 1] 编写结构化 JSON 状态机规格（docs/<fsm>_spec.json，参考 resources/fsm_spec_example.json）
         声明：states / reset_state / encoding(binary|onehot|gray) / watchdog_states / inputs / outputs / transitions
   │
[STEP 2] 执行程序化形式图门禁检查（零依赖 Python 静态验证）：
         python skills/ic-fsm-design/scripts/fsm_lint_gen.py check docs/<fsm>_spec.json
         自动检验：
           1. BFS 可达性（0 不可达/孤儿状态）
           2. 反向 BFS 活性/反死锁（所有非终止态均有回到 reset_state 的逃生路径）
           3. 转移优先级冲突与无条件分支遮蔽检查
           4. R1 红线检查（valid 输出绝不组合依赖 ready 信号）
         ├── FAIL ──▶ 修正 JSON 规格，回到 [STEP 2]
         └── PASS ──▶ 进入 [STEP 3]
   │
[STEP 3] 一键生成纯 Verilog-2001 三段式 Safe FSM 骨架 + Mermaid 状态图：
         python skills/ic-fsm-design/scripts/fsm_lint_gen.py gen docs/<fsm>_spec.json \
           --out rtl/<fsm>.v --mermaid docs/<fsm>.mmd
         （自动生成显式位宽编码、One-Hot Safe 属性、块首防 Latch 默认赋值、default 恢复与可选 open_timeout_guard 看门狗）
   │
[STEP 4] 填充业务数据通路，并执行「RTL 静态 FSM 审计 + 双工具 Verilog-2001 Lint」双重门禁：
         python skills/ic-fsm-design/scripts/fsm_lint_gen.py audit-rtl rtl/<fsm>.v
         python skills/ic-verilog-style/scripts/lint_v2001.py --top <fsm> --rtl rtl/<fsm>.v ...
   │
[STEP 5] 动态仿真覆盖率签核（--coverage）：验证全状态均至少进入并退出 1 次 + 随机反压不丢包不重复 + 看门狗触发可恢复
```

---

## 三、握手与状态机 8 条工程红线（程序 + 人工双核验）

| 编号 | 高危陷阱 | 强制规避铁律 |
| :--- | :--- | :--- |
| **R1** | `valid` 组合依赖 `ready` | **Master 的 `valid` 严禁依赖 Slave 的 `ready`！** 只允许 `fire = valid & ready` 决定下一拍状态跳转与数据更新（`fsm_lint_gen.py` 自动拦截）。 |
| **R2** | 未握手就篡改输出数据 | 一旦 `m_valid == 1'b1` 且 `m_ready == 1'b0`，下一拍 `m_valid` 与 `m_data`/`m_last` **必须绝对保持不变**。 |
| **R3** | 非法状态永久卡死 | `case (state_r)` 必须含 `default: state_next = ST_IDLE;`；状态编码使用显式 `localparam [W-1:0]`（`fsm_lint_gen.py audit-rtl` 自动检查）。 |
| **R4** | 组合输出产生毛刺 | 送往模块外部端口或跨时钟域的控制信号，**必须使用三段式 FSM 基于 `state_next` 寄存输出**，零毛刺且不增加额外周期延迟。 |
| **R5** | AXI4 多通道死锁 | 写操作中 **AW 与 W 通道必须支持任意先后顺序到达**（复用 `open_axil_csr.v`）；单次突发严禁跨 4KB 边界（复用 `open_axi_burst_gen.v`）。 |
| **R6** | AXI4 非对齐地址 / 多 ID 乱序 | 非对齐起始地址须按低位掩码正确生成首拍 `WSTRB`；同 `ID` 严格保序，不同 `ID` 才允许乱序返回。 |
| **R7** | AXI4-Stream Video (UG934) 帧界混淆 | 视频流中 **`TUSER[0] = SOF`**、**`TLAST = EOL`**，复用 `open_line_buffer.v`，严禁将 `TLAST` 误作整帧结束。 |
| **R8** | 长时间等待/总线挂死与 Safe One-Hot 恢复 | 等待外部总线响应的状态配置 `watchdog_states` 接入 `open_timeout_guard.v` 超时逃生；高可靠 One-Hot FSM 自动附加 `(* fsm_safe_state = "default_state" *)`。 |

---

## 四、标准纯 Verilog-2001 三段式状态机结构规范

若需手写极简状态机（仍须通过 `fsm_lint_gen.py audit-rtl` 审计），必须严格遵循三段式结构：
1. **第 1 段（同步状态寄存器）**：`always @(posedge clk)` 复位到 `ST_IDLE`，否则 `state_r <= state_next`。
2. **第 2 段（纯组合次态计算）**：`always @(*)` 块首必须写 `state_next = state_r;`（防 Latch），`case (state_r)` 结尾必须写 `default: state_next = ST_IDLE;`。
3. **第 3 段（基于 `state_next` 的同步寄存输出）**：`always @(posedge clk)` 根据 `state_next` 寄存输出，单拍脉冲在块首默认清零。

---

## 五、强制退出自检清单
- [ ] 已通过 `fsm_lint_gen.py check`（可达性 100%、死锁态 0、R1 违例 0）
- [ ] 已通过 `fsm_lint_gen.py audit-rtl` 与 `lint_v2001.py`（0 Errors / 0 Warnings / 0 Latch）
- [ ] 所有外部等待态均具备正常退出路径及超时/复位恢复机制
- [ ] 已通过随机反压仿真且 `--coverage` 验证全状态均被覆盖
