---
name: atdo-add-use-case-cn
description: "在 atdo (Agentic Tabular Data Onboarding) 框架上接入一个新的业务场景: 写场景文档, Field Def Enum 和配置, 生成 mock 数据和 Golden Case, 写单元测试, 用真实模型评测. 用户要加一种新的业务数据, 新的 use case, 或者要照着 distributor_sales 再做一个场景时使用."
---

按 runbook 接入一个新的业务场景, 直到它的 Golden Case 在真实模型上没有静默错误.

先读 `../atdo-base-cn/SKILL.md`, 然后读:

- `../atdo-base-cn/references/03-use-cases/00-new-use-case-runbook.md`: 全部步骤和完成标准. 按它做.
- `../atdo-base-cn/references/03-use-cases/distributor_sales/01-scenario.md`, `02-target-schema.md`, `03-mock-files.md`: 范例. 新场景的三份文档照这个结构写.
- `../atdo-base-cn/references/02-implementation-design/03-field-spec.md`: 写 Field Def Enum 时查每个属性的含义.
- `../atdo-base-cn/references/04-code-plan.md`: 目录, 接口约定, 测试策略.

代码范例在 `agentic_tabular_data_onboarding_demo/use_cases/distributor_sales/`, 测试范例在 `tests/use_cases/distributor_sales/` 和 `tests_int/use_cases/distributor_sales/`. 模块和测试文件的结构约定按 `pywf-oss-add-module` 和 `pywf-oss-write-test`.

## 怎么和用户配合

- **先问清业务, 再写代码.** 动手前和用户确认 runbook 第 1, 2 步: 场景是否适用, 谁上传, 映射错的后果, 有哪些字段, 主键是哪个, 日期怎么解读, 哪些值算有效. 用户没说的业务规则不要自己编; 列出你的假设请用户确认.
- **schema 写完先给用户看.** 字段表 (类型, 必填, 可空, 唯一, 主键, 失败策略, 阈值覆盖) 和名字线索确认后, 再生成 mock 数据.
- **mock 数据按覆盖矩阵**, 先列出每个文件考什么, 用户同意后再生成. 生成大文件的脚本放在 scratchpad, 不入库.
- **真实模型评测要用户点头.** `tests_int` 会调用 AWS Bedrock 产生费用; 第一次运行前说明要跑几个文件, 几次.
- **agent 出错时**, 按 runbook 第 11 步的顺序修. 需要改 `core/` 时停下来, 说明原因, 等用户决定.
- 不提交代码, 除非用户要求.
