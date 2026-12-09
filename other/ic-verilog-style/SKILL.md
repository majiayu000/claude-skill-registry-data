---
name: ic-verilog-style
description: >-
  纯 Verilog-2001 (.v) 权威代码规范编写、代码审查、Verilator + Icarus Verilog 双工具 Lint 门禁、manifest 参数矩阵与发布卫生检查 Skill。
  当需要新建纯 Verilog-2001 RTL 文件、修改已有 .v 代码、修复综合/仿真语法与位宽告警、或进行 RTL 代码质量与时序友好性审查时使用本 skill。
---

# 纯 Verilog-2001 代码规范与 Lint 门禁（`ic-verilog-style`）

## 一、定位与权威基准
* **核心目标**：让任意能力的 Agent 在 **1–2 轮内** 一次写出 **0 Lint 警告、ModelSim 4 态 0 `X`、Vivado 高主频友好** 的纯 IEEE 1364-2001 RTL。
* **权威标准全文**：详见 [docs/CODING_STANDARD.md](../../../docs/CODING_STANDARD.md)（综合 IEEE 1364-2001、Clifford Cummings SNUG 论文、Xilinx UG901/UG949、Sutherland *Verilog Gotchas*、RMM 与 AMBA AXI4 规范）；完整避坑示例见 [verilog-2001-coding-guide.md](./references/verilog-2001-coding-guide.md)，新建模板见 [module_template.v](./resources/module_template.v)。
* **优先复用**：通用底层模块一律查阅 `rtl/common/manifest.json`（60 个原语），禁止重复手写。

---

## 二、编写 `.v` 的 12 条刚性红线（写代码时逐条遵守）

1. **头尾保护（S01）**：首两行固定 `` `timescale 1ns / 1ps `` + `` `default_nettype none ``，末行固定 `` `default_nettype wire ``。
2. **纯 Verilog-2001（S02）**：ANSI 端口显式写 `input wire` / `output wire` / `output reg`；**禁用全部 SystemVerilog 语法**（`logic`、`always_ff`、`always_comb`、`enum`、`struct`、`++`、`+=`、`.*`、`for (int i=...)`）。
3. **声明先于引用（S03）**：所有 `localparam` / `wire` / `reg` 必须在使用行之前声明（ModelSim `-vlog01compat` 严检）。
4. **时序/组合分离（S04）**：`always @(posedge clk)` 只用 `<=`；`always @(*)` 只用 `=`；禁止多驱动与 `#delay`。
5. **零 Latch（S05）**：每个 `always @(*)` 块首必须给全部被赋值 `reg` 设默认值；所有 `case` 必带 `default:`；禁用 `full_case`/`parallel_case`。
6. **显式位宽（W01）**：禁止 `cnt + 1`、`a == 0` 等无位宽 32-bit 整数运算；统一使用显式位宽或参数化常量 `{{(W-1){1'b0}}, 1'b1}`。
7. **有符号与极值安全（W02–W03）**：有符号运算全部操作数显式 `$signed(...)`、右移用 `>>>`；`-2^(W-1)` 取反与加法饱和用 1-bit 符号扩展位防回绕。
8. **仅复位控制 + 空闲读门控（W04/T04）**：仅 FSM/`valid`/指针/计数器接复位，宽数据通路与 RAM **禁止复位**；`IDLE`/复位期必须门控关闭 ROM/RAM 读使能 `en`（防 ModelSim 读出 `X`）。
9. **首轮高主频与 IC 严格时序微架构（T01–T03 / A01–A08）**：200–300 MHz 设计寄存器间逻辑 ≤ 4–5 级 LUT；≥200 MHz 的 BRAM/ROM 默认开启输出寄存（`DOA_REG=1`）且不直驱 `FDRE/R`；DSP 乘加三级无异步复位流水；**晚到信号置末级 MUX、多操作数平衡加括号、用 `==` 替代 `>=`、严禁手写门控时钟与跨模块组合穿通**（详见 `docs/CODING_STANDARD.md` 第七章）。
10. **无死锁握手与命名规范（H01–H02）**：`valid` 严禁组合依赖 `ready`；反压期间载荷稳态不变；命名遵循 `_i/_o`、`_r`（寄存）、`_c`（组合）、`_w`（线网）、`_next`（次态）。
11. **例化与扁平向量（S06）**：例化一律命名端口；`generate` 块必命名；禁止在 `always @(*)` 中读取未打包二维数组，一律用一维扁平向量 `[g*W +: W]`。
12. **仿真纯净度（W05）**：调试打印包在 `` `ifndef SYNTHESIS ... `endif `` 中；协议保留的未用输入显式 `wire unused_ok = &{1'b0, sig};`。

---

## 三、标准执行卡（怎么做 → 通过门禁 → 失败如何解决）

* **怎么做**：
  ```bash
  # 1. 双工具 Lint（Verilator 1364-2001 -Wall + iverilog -g2001 -Wall）
  python skills/ic-verilog-style/scripts/lint_v2001.py --top <TOP> --rtl rtl/<ip>.v ... [--params DATA_W=64] [--yosys]
  # 2. 若改动 rtl/common/ 原语，跑清单校验与参数矩阵
  python skills/ic-verilog-style/scripts/manifest_tool.py validate --manifest rtl/common/manifest.json
  python skills/ic-verilog-style/scripts/manifest_tool.py lint-matrix --manifest rtl/common/manifest.json --modules <MOD>
  # 3. 打包前卫生与来源检查
  python skills/ic-verilog-style/scripts/check_release_hygiene.py --root .
  ```
* **通过门禁**：所有脚本退出码为 `0` 且双工具均 `0 warnings`。
* **失败如何解决（Max Iterations = 5）**：按行号查下表精准修复后重跑，禁止用 `lint_off` 掩盖告警：

| 告警 / 报错类型 | 根因 | 唯一标准修复动作 |
| :--- | :--- | :--- |
| `WIDTH` / `WIDTHEXPAND` / `WIDTHTRUNC` | 位宽不匹配或写了裸整数 `1`/`0` | 显式补零 `{1'b0, a}`、切片 `sum[W-1:0]` 或参数化常量 |
| `LATCH` | `always @(*)` 分支遗漏赋值 | 在 `always @(*)` 块首为全部被赋值 `reg` 赋默认值，补 `default:` |
| `BLKSEQ` / `COMBDLY` | 时序块用 `=` 或组合块用 `<=` | 严格改为时序 `<=`、组合 `=` |
| `UNUSED` / `UNDRIVEN` | 多余线网或未连端口 | 删除冗余线网；协议保留口用 `wire unused_ok = &{1'b0, sig};` |
| `UNOPTFLAT` | 隐式组合环或同向量位间依赖 | 拆分中间信号或插入寄存器打断环路 |
| ModelSim 未声明/前向引用错 | `wire` 引用早于声明 | 将所有 `wire`/`reg`/`localparam` 声明移到引用之前 |
| `MULTIDRIVEN`（仅真双口 RAM） | `open_tdp_ram.v` 双时钟写同数组 | 仅对该存储数组单行包裹 `/* verilator lint_off MULTIDRIVEN */` |
