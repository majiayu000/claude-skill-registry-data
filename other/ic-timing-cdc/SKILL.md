---
name: ic-timing-cdc
description: >-
  FPGA 时序收敛（WNS/TNS 修复）、关键路径流水线切分、CDC 跨时钟域同步与 BRAM/DSP48E1/SRL 推断优化 Skill。
  当 Vivado 报时序违例（WNS < 0）、主频不达标、跨时钟域告警（TIMING-6/7/9/10）、高扇出拥塞或 BRAM/DSP 未正确推断时使用本 skill。
---

# 时序收敛与跨时钟域设计（`ic-timing-cdc`）

## 一、定位与边界
* **只负责**：定位并修复建立/保持时间违例（Setup/Hold Violation）、切分关键路径（Pipelining）、设计安全 CDC 跨时钟域电路、以及确保 BRAM/DSP48E1 正确综合推断。
* **铁律**：**每一次时序/流水线修改后，必须立即执行 `ic-verilog-style`（Lint）+ `ic-sim-debug`（功能回归）**，绝不允许为了修时序破坏原有功能或打乱接口延迟而不更新规格书！
* **标准 CDC 原语强制复用**：工程中出现跨时钟域需求时，**严禁临场手写同步器**，直接例化 `rtl/common/` 下已验证纯 `.v` 模块：
  * 单比特电平同步 → `rtl/common/open_cdc_sync.v`
  * 异步复位同步释放 → `rtl/common/open_rst_sync.v`
  * 跨时钟脉冲同步 → `rtl/common/open_cdc_pulse.v`
  * 多比特数据流跨时钟 → `rtl/common/open_async_fifo.v`（参考 `dpretet/async_fifo` & Cummings 范式）
  * 长反压路径切分 → `rtl/common/open_skid_buffer.v`

---

## 二、集成前预算与确定性时序修复闭环（Max Local Rounds = 3 / 架构重构升级）

### 0. 高频模块集成前必过预算（@ ≥ 200 MHz，Day-1 防爆仓）
在将多个已签核子模块拼装成大顶层（如宽位宽多通道加速器、多端口交叉开关、并行计算引擎）之前，必须核对 4 条硬规则：
1. **跨模块胶水逻辑打拍铁律**：子模块之间若存在元数据解码、宽位宽 MUX、地址偏置+比较（`CARRY4` 级联）或向多路并行通道（`LANES >= 4`）广播，**组合逻辑深度必须 ≤ 3 级 LUT**，并在扇出到各并行通道前强制打 1 拍寄存，防止顶层集成后突发上万端点建立时间违例。
2. **宽交叉开关（Crossbar Switch）时序模板**：多进多出交叉开关开启输入寄存切片（如 `open_axis_switch` 的 `IN_REG=1` + `OUT_REG=1`），让 `TDEST` 译码与数据留在输入缓冲之后，包头决定授权、包尾握手释放授权，彻底切开 `s_axis → 译码 → 仲裁 → s_axis_tready` 往返长路径。
3. **BRAM / ROM 输出寄存默认开启（Day-1 规则）**：200 MHz 以上设计中，`RAMB18E1`/`RAMB36E1` 无输出寄存时的 `CLK→Q` 高达 `1.8~2.5 ns`。所有片上 BRAM/ROM 同步读出默认接 1 级无复位输出寄存器（吸收进 `DOA_REG`/`DOB_REG`），**严禁把 BRAM 读口经宽比较器直连 `FDRE/R` 复位脚**。
4. **目标器件容量与并行度预算**：集成前先核算预估 LUT/BRAM/DSP 占用，大子系统通过 `LANES`/`PARALLEL` 参数支持按目标芯片容量裁剪。

```text
[STEP 1] 从 `ic-xilinx-vivado` 输出的 `timing_summary.rpt` 提取 Top-3 最差路径（Worst Path）：
         记录：WNS (ns) | TNS / 失败端点数 | 源/目的时钟 | 逻辑级数 | 最大扇出 | 路径类型
   │
[STEP 2] 判断 WNS：
         ├── WNS >= 0.000 ns 且 WHS >= 0.000 ns 且无高危 CDC/Bus-Skew 告警 ──▶ [PASS 退出]
         └── 否则 ──▶ 若 WNS < -1.0 ns 且失败端点 > 1000，直接做架构级流水切分（严禁靠刷 Vivado 策略硬磨！）
                      否则查下方「时序故障确定性决策树」，每次针对 Top-1 路径施加 1 项修复
   │
[STEP 3] 修改 RTL（或合法 CDC/Bus-Skew 约束）
         ──▶ 跑 `ic-verilog-style` Lint
         ──▶ 跑 `ic-sim-debug` 双引擎回归（Verilator + ModelSim 四态）
         ──▶ 跑 `ic-xilinx-vivado` 布线签核出新报告
         ──▶ 轮次 +1（局部微调最多 3 轮；3 轮未收敛或连续 2 轮改善 < 5% 立即升级架构重构）
         ──▶ 回到 [STEP 1]
```

---

## 三、时序故障确定性决策树（严禁盲目乱加约束掩耳盗铃！）

| 报告特征（从 `timing_summary.rpt` 读取） | 根因诊断 | 唯一确定修复动作 |
| :--- | :--- | :--- |
| **源时钟 != 目的时钟**（异步时钟域） | 未处理跨时钟域 CDC | **严禁直接 `set_false_path` 了事！** 按第 4 节改为合法 CDC 同步电路（单比特两级打拍 / 多比特异步 FIFO / 握手），再针对同步器首级加 `set_max_delay -datapath_only` |
| **同周期内 Logic Levels > 6**（200MHz 下约 >5 级 LUT） | 组合逻辑链过长（大位宽乘法/加法树/多级 MUX/长比较器） | 在组合路径中点**插入流水线寄存器**（例如加法树每 2 级打 1 拍、大位宽比较器拆高/低半段打拍） |
| **路径起终点在 `ready` 握手线上** | 多级模块串联组合反压链 | 在模块边界插入 `ic-fsm-design` 中的 **2-Entry Skid Buffer**，彻底打断 `ready` 组合链 |
| **路径经过 BRAM (`RAMB36E1`) 读口且违例** | BRAM 输出未开启内置输出寄存器（DOA_REG/DOB_REG） | 在 BRAM 同步读输出后再打 1 级无复位寄存器（让 Vivado 吸收进 BRAM 内部寄存器，Tco 从 ~2.5ns 降至 ~0.8ns！） |
| **路径经过乘法器却消耗了大量 LUT 而非 DSP48E1** | 乘法器写了异步复位或位宽不匹配，导致未推断 DSP48E1 | 去掉乘法流水线的异步复位，改为**输入打 1 拍 + 乘积打 1 拍 + 累加打 1 拍（同步/无复位）** |
| **Net Fanout > 100（且多为复位或使能线）** | 复位网络或广播控制线扇出过大导致布线延迟爆炸 | ① 去掉所有宽数据通路寄存器的复位；② 对高扇出控制信号手动复制寄存器，并在 `.v` 中加 `(* max_fanout = 32 *)` |
| **关键路径终点落在 `FDRE/R` 引脚（`Setup_fdre_C_R` ≈ `-0.30ns`）** | 关键路径上的 `sel ? data : 0` 常量清零分支被 Vivado 自动抽成了同步复位 `/R` 引脚（多出 `LUT2` 且 `/R` 建立时间惩罚比 `/D` 大 0.28ns） | 对对应无复位数据通路寄存器加纯 Verilog-2001 属性 `(* extract_reset = "no" *) reg ...;`，强制归零逻辑走 `/D` 口而非 `/R` 口（实测 FP32 FMA 关键路径立省 0.4ns+） |
| **深度流水线关键路径经过 `SRL16E` / `SRLC32E` 移位寄存器** | Vivado 自动将多级无复位流水线吸收成 LUT-based `SRL16E`，其 `CLK->Q` 延迟远大于普通 `FDRE` 且消耗 Slice LUT | 在关键路径或移位流水寄存器前加 `(* srl_style = "register" *)`，强制映射为高速 `FDRE`（实测 16-bit 流水线除法器主频从 514→592 MHz 且 LUT 从 459→412） |
| **WHS < 0（Hold 违例，常见于门控时钟）** | 组合逻辑生成衍生时钟（Gated/Divided Clock） | **严禁在 RTL 中用逻辑产生时钟！** 改为单一主时钟 + 时钟使能 `clk_en`（或使用 MMCM/BUFGCE） |

---

## 四、CDC（跨时钟域）4 种标准纯 Verilog-2001 合法模板

> **绝对禁令**：禁止组合逻辑输出直接跨时钟域；禁止多比特数据直接打两拍；禁止用 `set_false_path` 强行掩盖未同步的异步路径。

### 场景 1：单比特电平信号跨时钟域（两级同步器）
```verilog
// 源时钟域：先纯寄存器寄存，消除毛刺
always @(posedge src_clk) begin
    if (src_rst) src_sig_r <= 1'b0;
    else         src_sig_r <= src_sig_in;
end

// 目的时钟域：强制 ASYNC_REG 属性保证放置在同一 Slice，降低亚稳态 MTBF 风险
(* ASYNC_REG = "TRUE" *) reg dst_sync1_r;
(* ASYNC_REG = "TRUE" *) reg dst_sync2_r;

always @(posedge dst_clk) begin
    if (dst_rst) begin
        dst_sync1_r <= 1'b0;
        dst_sync2_r <= 1'b0;
    end else begin
        dst_sync1_r <= src_sig_r;
        dst_sync2_r <= dst_sync1_r;
    end
end
```

### 场景 2：单比特脉冲信号（快时钟 → 慢时钟，Toggle 翻转同步）
* 源域检测到脉冲时翻转 `src_tog_r <= ~src_tog_r`；
* 目的域用 3 级 `(* ASYNC_REG = "TRUE" *)` 同步 `dst_tog1_r / dst_tog2_r / dst_tog3_r`；
* 目的域还原单拍脉冲：`assign dst_pulse = dst_tog2_r ^ dst_tog3_r;`（要求相邻两脉冲间隔 ≥ 2 个目的时钟周期）。

### 场景 3：多比特连续数据流（格雷码异步 FIFO + 强制 XDC 约束模板）
* 二进制指针转格雷码：`assign gray = bin ^ (bin >> 1);`
* 仅将格雷码指针寄存后跨时钟域打两拍；
* 写满判定（最高两位反、其余位同）：`wr_full = (wr_gray_next == {~rd_gray_sync2[AW:AW-1], rd_gray_sync2[AW-2:0]});`
* 读空判定（全部位相等）：`rd_empty = (rd_gray_next == wr_gray_sync2);`
* **必配 Vivado XDC 约束（格雷码指针必须同时配 `set_max_delay -datapath_only` 与 `set_bus_skew`，并跑 `report_bus_skew` 签核）**：
  ```tcl
  set min_clk_period [expr {min($src_period, $dst_period)}]
  set_max_delay -datapath_only -from [get_cells -hier -filter {NAME =~ *wr_gray_r_reg*}] \
                               -to   [get_cells -hier -filter {NAME =~ *wr_gray_sync1_r_reg*}] $src_period
  set_bus_skew                 -from [get_cells -hier -filter {NAME =~ *wr_gray_r_reg*}] \
                               -to   [get_cells -hier -filter {NAME =~ *wr_gray_sync1_r_reg*}] $min_clk_period
  set_max_delay -datapath_only -from [get_cells -hier -filter {NAME =~ *rd_gray_r_reg*}] \
                               -to   [get_cells -hier -filter {NAME =~ *rd_gray_sync1_r_reg*}] $dst_period
  set_bus_skew                 -from [get_cells -hier -filter {NAME =~ *rd_gray_r_reg*}] \
                               -to   [get_cells -hier -filter {NAME =~ *rd_gray_sync1_r_reg*}] $min_clk_period
  ```

### 场景 4：多比特低频配置/单次握手（Req-Ack 4 相握手）
* 源域先锁存稳定数据 `data_hold_r`，再拉高 `req_r`；
* 目的域同步 `req_r` 后锁存 `data_hold_r`（此时数据早已稳定多拍），并拉高 `ack_r` 回传源域完成清零。

---

## 五、进阶时序与跨平台签核规则（RDC / MCP / I/O / ASIC 双轨）

### 1. RDC（Reset-Domain Crossing，复位域交叉）防护
* **隐患**：同频同源时钟域中，若上游模块由**局部软复位**驱动而下游由**全局硬复位**驱动，当上游在时钟沿附近异步/局部置位或撤除复位时，下游触发器同样会产生亚稳态。
* **规范**：
  1. 局部软复位一律采用**同步复位**（在相同 `clk` 上升沿置位与释放），彻底消除 RDC 亚稳态；
  2. 若跨异步复位域，必须在域边界用上游复位控制下游使能隔离，或通过 `open_rst_sync.v` 同步复位释放顺序（下游先复位、上游先释放）。

### 2. 多周期路径（MCP）与源同步 I/O 约束
* **多周期路径（Multi-Cycle Path）**：对明确每 `N` 拍才采样一次的慢速计算路径，**必须成对约束 Setup 与 Hold**（只写 `-setup N` 会导致 Hold 违例！）：
  ```tcl
  set_multicycle_path -setup $N           -from [get_cells src_reg*] -to [get_cells dst_reg*]
  set_multicycle_path -hold  [expr $N-1]  -from [get_cells src_reg*] -to [get_cells dst_reg*]
  ```
* **源同步 I/O 接口**：顶层板级接口必须提供 `set_input_delay` / `set_output_delay`，高速双沿接口（如 RGMII）使用器件专用 `IDDR`/`ODDR` 原语，严禁在普通 LUT 逻辑中手拼双沿触发。

### 3. ASIC vs FPGA 可移植性双轨规范
* **时钟门控（Clock Gating）**：FPGA 统一采用单主时钟 + 寄存器使能 `if (en)`；**ASIC 严禁在 RTL 中用 `assign gclk = clk & en;` 手写门控时钟**，应保持标准 `if (en)` 供综合工具自动插入工艺库 **ICG（Integrated Clock Gating Cell）**，并在顶层预留 `dft_scan_en` 旁路接口。
* **片上存储宏隔离**：统一通过 `rtl/common/open_sdp_ram.v` / `open_tdp_ram.v` 封装，FPGA 自动推断 BRAM，ASIC 通过 `` `ifdef ASIC_SRAM `` 替换为工艺厂 Memory Compiler 生成的 SRAM 宏（预留 MBIST 接口）。

---

## 六、强制退出自检清单
- [ ] `WNS >= 0.000 ns` 且 `WHS >= 0.000 ns`（针对目标器件完成 Post-Route 实现级时序收敛）
- [ ] `report_cdc` 无 Critical/Unsafe 路径，`report_methodology` 无意外 Latch（`TIMING-20 = 0`）
- [ ] 双时钟异步 FIFO 均已通过 `report_bus_skew` 签核（无负余量）
- [ ] 所有跨时钟域信号均有合法同步电路 + `(* ASYNC_REG = "TRUE" *)` 属性，无未隔离的异步 RDC
- [ ] 所有大容量存储推断为 BRAM 且已开启输出寄存，核心乘加推断为 DSP48E1
- [ ] 修改后已重新通过 `ic-verilog-style` 与 `ic-sim-debug`（Verilator + ModelSim 四态）回归验证
