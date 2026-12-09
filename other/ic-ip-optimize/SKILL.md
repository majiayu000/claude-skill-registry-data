---
name: ic-ip-optimize
description: >-
  纯 Verilog-2001 IP 核 PPA（Performance 性能/主频/吞吐、Power 功耗、Area 面积/LUT/BRAM/DSP）量化优化闭环 Skill。
  当用户要求优化已有 IP 的最高主频 Fmax、降低 LUT/FF/BRAM/DSP 资源占用、提升 AXI 访存带宽利用率或降低功耗，且必须保证优化前后功能严格等价时使用本 skill。
---

# IP 核 PPA 量化优化闭环（`ic-ip-optimize`）

## 一、定位与铁律
* **只负责**：在**不破坏功能等价性**的前提下，围绕明确量化目标（Fmax / 吞吐 / LUT / BRAM / DSP / 功耗）进行**单步原子优化、可回滚验证与数据化对比**。
* **3 条不可违背的铁律**：
  1. **无基线不优化**：动手改代码前，必须先跑一遍基线（Baseline）的仿真吞吐 + Vivado PPA 报告并落盘记录。
  2. **一次只动 1 个变量**：每轮循环**只施加 1 项原子优化动作**，方便量化该项优化的真实收益，严禁一次乱改 5 处导致无法归因！
  3. **回归失败立刻回滚**：每改完 1 步，必须跑 `ic-verilog-style` + `ic-sim-debug` 功能等价回归；**一旦功能报错且 2 次微调未修复，立即回滚该步改动！**

---

## 二、确定性优化闭环流程（Max Rounds = 5）

```text
[STEP 1] 采集基线（Round 0）：
         调用 `ic-sim-debug` 记录基线吞吐/延迟 + 调用 `ic-xilinx-vivado` 记录基线 LUT/FF/BRAM/DSP/WNS
         明确用户目标（例如：Fmax >= 200MHz / LUT 降 20% / 带宽利用率 >= 80%）
   │
[STEP 2] 瓶颈分类（只选当前最卡脖子的 1 类）：
         [T] 时序瓶颈 (WNS < 0)  |  [A] 面积瓶颈 (LUT/BRAM/DSP 过高)
         [B] 吞吐/带宽瓶颈       |  [P] 功耗瓶颈 (翻转率/复位网络大)
   │
[STEP 3] 从下方「原子优化武器库」选择 1 项尚未尝试的最优动作，仅修改对应局部 RTL
   │
[STEP 4] 强制双门禁验证：
         ├── 4.1 跑 `ic-verilog-style` Lint（必须 Exit Code == 0）
         ├── 4.2 跑 `ic-sim-debug` 与基线 Golden Model 等价回归（必须 Errors == 0；若失败超过 2 次直接回滚！）
         └── 4.3 跑 `ic-xilinx-vivado` 综合抓取新一轮 PPA 指标
   │
[STEP 5] 收益审计（对比 Round k vs Round k-1）：
         ├── 目标已达成 ──▶ 输出「优化前后全轮次 PPA 对比表」──▶ [PASS 结束]
         ├── 有正向收益且未达上限（Round < 5）──▶ 保留改动，回到 [STEP 2]
         └── 收益为负或连续 2 轮改善 < 2% ──▶ 回滚无效改动并停止，输出对比表与物理瓶颈说明
```

---

### [STEP 4] 强制一键四连击验证（直接调用配套跨平台脚本）
1. `python skills/ic-verilog-style/scripts/lint_v2001.py --top <TOP> --rtl ...`（必须 0 告警）
2. `python skills/ic-sim-debug/scripts/run_verilator_cpp.py --top <TOP> --rtl ... --tb ... --build-dir build/<ip>/exp_rK/verilator`（必须 `Errors=0` 且记录端到端有效吞吐）
3. `python skills/ic-sim-debug/scripts/run_modelsim.py --top tb_<ip>_4state --rtl ... --tb ... --work-dir build/<ip>/exp_rK/modelsim`（必须 `X_Violations=0`、`Mismatches=0`）
4. `python skills/ic-xilinx-vivado/scripts/run_ooc_synth.py --top <TOP> --part <TARGET_PART> --rtl ... --out-dir build/<ip>/exp_rK/ooc --name <ip>_rK --clk aclk --period 5.0 --impl`（查看 PPA 与 Top-3 关键路径；同一违例连续 3 轮无明显改善时立即转入架构重构，严禁盲刷工具策略）

### 流水线算术 / 除法 / DSP 类 IP 常用原子优化菜单
* **候选 A（压缩面积 FF/LUT）**：**压缩流水级间冗余位宽（Triangular Width Trimming）** —— 仅传递各级实际有效位宽（例如除法器中商与剩余被除数共享移位寄存器），避免全宽冗余寄存。
* **候选 B（以少量逻辑换大幅降 FF/延迟）**：**多步合并（Stage Folding）** —— 若 `run_ooc_synth.py` 显示 WNS 富余很大且逻辑级数很浅，可将相邻 2 级轻量组合迭代合并为 1 级（需在 PPA 表注明 Latency 变化并保持功能输出 100% 一致）。
* **候选 C（提主频 Fmax + 降 LUT，零功能风险优先项）**：根据 `run_ooc_synth.py` 打印的 Top-1 路径精准处理：
  * 若终点落在 `FDRE/R` → 加 `(* extract_reset = "no" *)`；
  * 若深度流水线的移位寄存器被综合为慢速 `SRL16E` 既占 LUT 又拖慢主频 → 加 `(* srl_style = "register" *)`；
  * 若扇出过高 → 对高扇出使能/选择信号加 `(* max_fanout = 32 *)` 或手动复制寄存器；
  * 若需驱动综合/实现压榨主频 → 在 `run_ooc_synth.py` 追加 `--synth-period` / `--impl --impl-period` 参数。

---

## 三、PPA 原子优化武器库（按瓶颈对号入座）

### [T] 提升主频 Fmax（WNS 优化）
1. **控制标志与进位溢出预判（Look-Ahead Flag / Overflow）**：
   * 对驱动 BRAM `ENARDEN` 或状态机跳转的宽位宽比较器，用下一拍组合值预先打拍寄存（实测 FWFT FIFO 主频 430→552 MHz）；
   * 对浮点舍入溢出（`rnd_ovf`），改用并行 `(&frac) & rnd_up`（1 级 LUT2）替代等待 24-bit 进位链（实测 FP32 FMA 逻辑级数从 11 级降至 5 级！）。
2. **DSP48E1 内部 PREG=1 铁律（防 2.8ns 组合退出延迟）**：**严禁在 DSP48E1 级联后加法器出口同拍串接组合比较器/加减法！** 必须让 DSP 后加法器直接吸收进内部 `PREG` 输出，并将与乘法无关的指数差等计算提前到乘法并行周期预计算。
3. **关键路径插流水线与级间重平衡**（交由 `ic-timing-cdc`）：将过长阶段（如 16 级 LUT）切分，同时合并 6-LUT 器件上过松的阶段（如 64:1 桶形移位器可单拍完成），保持总 Latency 严格不变！
4. **BRAM 开启输出寄存器**：同步读后再加 1 级无复位寄存器，吸收进 `RAMB36E1`/`RAMB18E1` 内部 `DOA_REG`/`DOB_REG`。
5. **打断反压链**：在模块间 `ready` 路径插入 `rtl/common/open_skid_buffer.v`。
6. **降低高扇出**：删除数据通路复位；高扇出选择信号加 `(* max_fanout = 24 *)`，并在 `synth_design` **之前**加载目标频率 XDC 驱动综合器做时序优化。
7. **禁止关键路径 `sel ? data : 0` 被误抽成 FDRE `/R` 引脚**：若时序报告显示关键路径终点落在 `FDRE/R`（`Setup_fdre_C_R` 惩罚约 `0.30ns`），在对应寄存器声明前加 `(* extract_reset = "no" *)` 强制走 `/D` 口（实测 FP32 FMA 从 343.1 → 347.2 MHz，彻底消除 26 bit `/R` 瓶颈）。

### [A] 压缩面积（LUT / FF / BRAM / DSP）
1. **消除冗余计数器与重复状态（实测有效）**：检查是否存在多个含义线性相关的计数器（如 FIFO 同时维护 `core_cnt` 与 `total_cnt`），仅保留 1 个核心计数器，其余计数由小位宽有效位加法实时推导（实测 LUT 降 14%、FF 降 23%）。
2. **LUT 减负（乘法转 DSP）**：将纯组合/异步复位乘法器改写为标准 3 级同步/无复位流水线并加 `(* use_dsp = "yes" *)`，强制映射到 `DSP48E1`（实测 18×18 乘法器从 351 LUT + 290 FF 降至 0 LUT + 0 FF + 1 DSP）。
3. **DSP 减负（非对称拆位 / 单 DSP 双路 INT8 打包 / 时分复用）**：
   * 24×24 FP32 尾数乘法用 `24×17 + 24×7` 拆分匹配 DSP48E1 的 `25×18` 端口，仅需 **2 个 DSP48E1**（比 Xilinx 官方 `floating_point` 的 4 个 DSP 减半！）；
   * Xilinx 7 系列 1 个 25×18 `DSP48E1` 可打包并行计算 2 路 INT8 乘加；
   * 非满载场景下将并行计算单元折叠为 2×/4× 时分复用（面积换吞吐）。
4. **BRAM 减负**：小容量缓存（深度 ≤ 64）显式标注 `(* ram_style = "distributed" *)` 走 LUTRAM，避免浪费整块 36Kb BRAM；对齐存储位宽匹配 BRAM 原生比例（如 36-bit×1024 或 72-bit×512）。
5. **LUT 减负（共享资源与位宽紧缩）**：定点运算中间位宽按最大可能动态范围精确裁剪，避免全链路盲目保留 32/64-bit；互斥分支共享同一个加法器/乘法器。

### [B] 提升吞吐与访存带宽（针对 AXI-HP / DDR 访存等场景）
1. **Ping-Pong 乒乓双缓冲**：计算当前块的同时，DMA 预取下一块，隐藏片外 DDR3 延迟。
2. **AXI4 Burst + Outstanding 深度优化**：将单拍读写改为长突发（INCR 16/64/256 且不跨 4KB 边界），支持 4~8 深度 Outstanding 掩盖 DDR 行激活延迟。
3. **数据位宽拼包（Bit-Packing）**：把 4-bit / 8-bit 窄数据拼成 64-bit 对齐 AXI-HP 总线宽度，消除带宽浪费。
4. **消除流水线气泡与端到端吞吐核验（防止“子模块 II=1 幻觉”）**：
   * 单个运算子模块达到 `II = 1` 不代表系统级吞吐达标（仲裁、访存冲突、队列排空等控制开销可能使端到端吞吐大幅低于核心算术单元）；
   * 吞吐优化必须同时实测**端到端有效吞吐（`effective_throughput`）**、**整事务总周期数**与**单位资源吞吐效率（如 `throughput_per_klut`）**，以此作为真实收益判据。

### [P] 降低动态功耗
1. **操作数隔离（Operand Isolation）**：当计算单元空闲（`en == 1'b0`）时，用使能门控保持输入寄存器不翻转，防止乘法器/加法树无效翻转。
2. **BRAM 使能精细门控**：仅在真正读写拍拉高 `ena`/`enb`，禁止常拉 `1'b1`。
3. **数据通路去复位 + 稀疏跳零（Zero-Skipping）**：检测到零权重/零激活时跳过下游计算级切换。

---

## 四、强制产出物：固定条件 PPA 量化对比表

优化结束时，必须固定比较条件（**器件型号、Vivado 版本、约束周期、实现策略与 RTL `SHA-256`**），并记录**布线通过点 + 下一失败点 + 关键路径逻辑/布线延迟占比与起终点**（所有数字必须来自真实 `.rpt`）：

| 优化轮次 | 单一原子优化项 & 关键路径（逻辑%/布线%） | LUT / FF / BRAM / DSP | WNS / WHS / TNS (ns) | 扫频通过点 / 下一失败点 | 端到端吞吐 / 延迟 / 吞吐/kLUT | 双引擎回归 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| Round 0 | Baseline (`sha256: <8hex>`) | - | - | - | - | PASS |
| Round 1 | `<原子优化项 1>` | - | - | - | - | PASS |
| **总改善** | **相对基线变化（%）** | **-X%** | **+X ns** | **+X MHz** | **+X%** | **100% 等价** |
