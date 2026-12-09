---
name: ic-workflow-router
description: >-
  FPGA 前端纯 Verilog-2001 工程的总控路由与闭环编排 Skill（兼顾通用可综合 RTL 规范）。
  当用户提出端到端的 FPGA 硬件设计任务（如新建 IP、依据公开手册重构便携开源 IP、排查仿真失败、修复时序/CDC、优化 PPA、跑 Vivado 综合/实现）时，首先激活本 skill，按 7 步刚性 SOP（每步明确怎么做、通过标准、失败分流与止损上限）依次编排各原子子 skill。
---

# FPGA 前端全流程总控编排（`ic-workflow-router`）

本 Skill 将 FPGA 开源 IP 与加速器前端开发固化为 **7 步严格流水线（Gate 0 → Gate 4）**。每一步均遵循统一三段式操作卡：**怎么做 → 通过门禁 → 失败如何解决**。**前一步门禁未通过，严禁跳步进入下一步。**

---

## 一、7 步标准化执行卡（按序执行，零歧义）

### Step 0（Gate 0）：环境预检与规格冻结
* **怎么做**：
  1. 若涉及 Vivado 综合或参考 IP 对标，先按 `ic-xilinx-vivado`（模式 0）实查本机 `get_parts` 与参考 IP `IS_LOCKED` 状态。
  2. 产出 `docs/<ip>_spec.md`：冻结端口/位宽/时钟域/复位契约、目标延迟与端到端吞吐、**三种验证目标**（规格一致 / 事务等价 / 逐拍等价），以及**必测负向边界**（零长、`-2^(W-1)` 饱和、非对齐地址、非法输入、中途复位）。
  3. 含 ≥ 3 状态控制器时，先写 `docs/<fsm>_spec.json` 并运行 `python skills/ic-fsm-design/scripts/fsm_lint_gen.py check docs/<fsm>_spec.json`。
* **通过门禁**：器件与对照方式已确定；规格表无空白项；FSM 形式图检查退出码 `0`（0 不可达态、0 死锁、0 R1 违例）。
* **失败如何解决**：
  * 参考 IP `IS_LOCKED=1` 或缺目标器件 → 留存预检日志，立即切换公开手册数据 + 可用器件，禁止中途改芯片。
  * FSM 检查报错 → 按 `ic-fsm-design` 补全逃生路径或消除 `valid` 对 `ready` 的组合依赖后重测。

### Step 1：集成前预算与纯 Verilog-2001 RTL 编写
* **怎么做**：
  1. 查阅 `rtl/common/manifest.json`（60 个通用原语），优先复用 `open_skid_buffer`、`open_axis_fifo`、`open_axis_async_fifo`、`open_axis_switch`（宽交叉开关开 `IN_REG=1`）、`open_axil_mux`、`open_axil_reg_slice` 等原语，并用 `manifest_tool.py filelist` 生成 `filelist.f`。
  2. 执行 ≥ 200 MHz 集成前预算：跨模块胶水逻辑（宽 MUX、地址比较、向多通道广播）≤ 3 级 LUT 且广播前打 1 拍；BRAM/ROM 同步读默认开启输出寄存（`USE_OUT_REG=1` / `DOA_REG=1`）；仅控制/有效位接复位，数据通路去复位；`IDLE`/复位期门控关闭 ROM/RAM 读使能。
* **通过门禁**：RTL 100% 纯 Verilog-2001（首尾含 `` `timescale `` 与 `` `default_nettype none/wire ``），无 SystemVerilog 语法，无未预算的大扇出跨模块组合链。
* **失败如何解决**：复杂总线/状态机拆分查阅 `ic-ip-gen` 与 `ic-fsm-design`；编码语法查阅 `ic-verilog-style`。

### Step 2（Gate 1）：静态检查（双工具 Lint + 参数矩阵 + FSM 审计）
* **怎么做**：
  ```bash
  python skills/ic-verilog-style/scripts/lint_v2001.py --top <TOP> --rtl <RTL_FILES...>
  python skills/ic-fsm-design/scripts/fsm_lint_gen.py audit-rtl rtl/<ip>.v
  # 改动 rtl/common/ 原语时必跑参数矩阵：
  python skills/ic-verilog-style/scripts/manifest_tool.py lint-matrix \
    --manifest rtl/common/manifest.json --modules <MOD> --result-json build/<ip>/signoff/lint_matrix.json
  ```
* **通过门禁**：退出码 `0`，Verilator 与 Icarus Verilog 均为 `0 warnings`，FSM 静态审计无缺 `default` / 无 Latch。
* **失败如何解决**：对照 `ic-verilog-style` 告警修复表逐行修位宽/Latch/阻塞赋值，**最多 5 轮**；禁止用 `lint_off` 掩盖真实位宽或逻辑警告。

### Step 3（Gate 2A）：Verilator 二态高速回归与覆盖率
* **怎么做**：按 **协议层（`open_axi_checker`/`open_axis_checker`）→ 事务层（Scoreboard）→ 逐拍层（按需）** 编写 C++ 测试台并执行：
  ```bash
  python skills/ic-sim-debug/scripts/run_verilator_cpp.py \
    --top <TOP> --rtl <RTL_FILES...> --tb sim/tb_<ip>.cpp \
    --build-dir build/<ip>/exp_sim/verilator --coverage --min-line-cov 80 --min-branch-cov 80 \
    --result-json build/<ip>/signoff/verilator_result.json
  ```
* **通过门禁**：退出码 `0`、`Errors=0`、协议检查器 0 违例、行/分支覆盖率 ≥ 80%、已记录**端到端有效吞吐**（不得仅报子模块 `II=1`）。
* **失败如何解决**：按 `ic-sim-debug` 锁定**首个出错周期 `T_err`**，打印 `[T_err-5, T_err+2]` 局部窗口查排查表，单点修改并重跑 Gate 1 → Gate 2A（**上限 5 轮**，超限停止并输出窗口信号表求助）。

### Step 4（Gate 2B）：ModelSim 四态 `X/Z` 验毒与中途复位
* **怎么做**：在 Gate 2A 通过后、Vivado 综合前，执行四态主动注 `X` 仿真（测试台模板见 `skills/ic-sim-debug/resources/tb_modelsim_4state_template.v`）：
  ```bash
  python skills/ic-sim-debug/scripts/run_modelsim.py \
    --top tb_<ip>_4state --rtl <RTL_FILES...> --tb sim/tb_<ip>_4state.v \
    --work-dir build/<ip>/exp_sim/modelsim --result-json build/<ip>/signoff/modelsim_result.json
  ```
  *(未安装 ModelSim 的环境回退用 `iverilog -g2001 -Wall` 跑同一份四态测试台并标注)*
* **通过门禁**：`vlog -vlog01compat -lint` 0 Error/0 Warning；空闲/配置气泡拍主动注 `X` 后 `X_Violations=0`、`Mismatches=0`；ROM/RAM 空闲读无 `X`；活动态中途硬复位恢复正常。
* **失败如何解决**：
  * 编译报错（Verilator 过而 ModelSim 挂）→ 把被前向引用的 `wire` 声明移至引用前，确认使用 `-vlog01compat`。
  * `X_Violations > 0` → 用生成的 `open_wave.do` 溯源首个红线 `X`：补控制寄存器复位、门控空闲期 RAM/ROM `en`、隔离 `valid=0` 侧带，改完重跑 Gate 1 → 2A → 2B。

### Step 5（Gate 3）：Vivado OOC 布线、CDC 与 Bus-Skew 签核
* **怎么做**：
  ```bash
  python skills/ic-xilinx-vivado/scripts/run_ooc_synth.py \
    --top <TOP> --part <PART> --rtl <RTL_FILES...> \
    --out-dir build/<ip>/signoff/ooc --name <ip> --clk aclk --period <T_NS> --impl
  ```
* **通过门禁**：退出码 `0`（`WNS >= 0`、`WHS >= 0`、`Latch = 0`、`CDC Critical/Unsafe = 0`、`Methodology Critical = 0`；双时钟设计 `report_bus_skew >= 0`）；按器件/工具/约束/RTL SHA-256 记录扫频**最高通过点与下一失败点**。
* **失败如何解决**：
  * 退出码 `4`（Latch）→ 回 `ic-verilog-style` 补 `always @(*)` 块首默认值。
  * 退出码 `5`（CDC / Bus-Skew）→ 按 `ic-timing-cdc` 替换为 `open_cdc_*`/`open_axis_async_fifo` 并套用标准 `set_max_delay -datapath_only` + `set_bus_skew` XDC。
  * 退出码 `3`（`WNS < 0`）→ 读 `timing_route.rpt` Top-1 路径按 `ic-timing-cdc` 决策树修 1 处（BRAM 开输出寄存、`/R` 脚加 `extract_reset="no"`、宽交叉开关开 `IN_REG=1`）。**若 `WNS < -1.0 ns` 或局部微调 3 轮仍未收敛，禁止继续刷 Vivado 策略，必须做架构级流水切分或降并行度！**

### Step 6（Gate 4）：PPA 原子优化与规范交付归档
* **怎么做**：
  1. 如需进一步压面积或提主频，按 `ic-ip-optimize` 每次仅做 1 项原子优化，每轮完整复跑 **Gate 1 → 2A → 2B → 3**；负收益立即回滚。
  2. 探索实验统一放在 `build/<ip>/exp_<tag>/`；最终仅固化通过全门禁的 `build/<ip>/signoff/`（含 `result.json` 与 `SHA-256`）及 `filelist.f`。
  3. 打包或对外发布前运行隐私与规范检查：`python skills/ic-verilog-style/scripts/check_release_hygiene.py --root .`。
* **通过门禁**：全部门禁 `result.json` 为 `PASS`、无临时脏目录混入交付、卫生扫描 0 问题。

---

## 二、子 Skill 速查路由表

| 遇到的问题 / 任务 | 立刻调用 |
| :--- | :--- |
| 语法、位宽、Latch 告警 / `manifest.json` / 发布卫生检查 | `skills/ic-verilog-style/SKILL.md` |
| 状态机死锁、守卫不可满足、AXI-Stream 握手违例 | `skills/ic-fsm-design/SKILL.md` |
| Verilator 错拍、覆盖率不足、DRE 边界矩阵、ModelSim `X` 泄露 | `skills/ic-sim-debug/SKILL.md` |
| 规格冻结、三种等价目标、`.xci` 净室替代 | `skills/ic-ip-gen/SKILL.md` |
| `WNS < 0`、BRAM/DSP 推断、宽开关时序、CDC/Bus-Skew | `skills/ic-timing-cdc/SKILL.md` |
| Vivado 器件/许可证预检、Batch Tcl、扫频报告解析 | `skills/ic-xilinx-vivado/SKILL.md` |
| 面积/主频/端到端吞吐量化优化 | `skills/ic-ip-optimize/SKILL.md` |
