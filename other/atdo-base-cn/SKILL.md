---
name: atdo-base-cn
description: "atdo (Agentic Tabular Data Onboarding) 系列 skill 的共享知识库: 需求, 术语, 设计原则, Target Schema, 输出契约, 各处理阶段的 Pydantic 数据模型和行为设计, 范例业务场景, 新业务场景 runbook, 以及设计到代码的对照. 在本 repo 里设计, 实现, 测试或讨论 agentic data onboarding 方案时先加载它, 或者不确定该用哪个 atdo-*-cn skill 时加载它."
---

atdo 是 Agentic Tabular Data Onboarding 的缩写. 本 repo (`agentic_tabular_data_onboarding_demo`) 实现一个 demo: 把 "基本靠谱但有小毛病" 的表格文件转换成符合预定义 schema 的干净 Polars DataFrame, 并给出 Mapping Plan, quarantine 和 findings; 拿不准时给出让人修正数据的报告. 核心原则: **LLM 负责判断, 确定性代码负责执行.**

本 skill 只存放整个 atdo 系列共享的知识, 不绑定任何单一动作.

## References

四层, 越靠前越稳定, 越是后面的依赖. 只回答某一个问题时, 只读覆盖它的那个文件.

| 层 | 写什么 | 不写什么 |
| --- | --- | --- |
| `01-requirements/` | 要解决的问题和必须满足的要求, 与具体方案无关 | 类名, 属性名, 实现方式 |
| `02-implementation-design/` | 宏观设计: 阶段, Pydantic 数据模型, 用文字描述的行为, 决策 | 模块, 函数名, 代码放在哪 |
| `03-use-cases/` | 怎么用一个业务场景测试这套方案: 通用 runbook 和范例场景 | 代码里已有的具体值 (以代码为准) |
| `04-code-plan.md` | 把 02 和 03 落到本 repo: 目录, 模块, 依赖, 测试 | 设计理由 (在 02) |

### `references/01-requirements/`: 确定的, 不太会变的要求

- `01-problem-and-scope.md`: 要解决什么问题, 输入输出, 对源数据的假设, 不在范围内的事.
- `02-glossary.md`: 需求层面的全部术语及命名理由. 遇到不认识的名词先查这里, 设计层面的术语在 `02-implementation-design/01-overview.md`.
- `03-principles.md`: 十条设计原则. 任何改动都不能违反.
- `04-target-schema.md`: 一个字段的声明必须能表达什么, 以及失败策略的语义.
- `05-data-lifecycle.md`: 数据的四种形态 Raw, Mapped, Normalized, Typed Table, 各自的含义和相互关系.
- `06-output-contract.md`: status 的含义, Plan, 结果表, quarantine, Finding, 报告必须满足的条件.
- `07-risks-and-evaluation.md`: 主要风险, Golden Case 和评测指标, 如何合成评测数据.
- `08-related-work.md`: 业内相关工作和链接.

### `references/02-implementation-design/`: 各阶段的数据模型和行为

- `01-overview.md`: 流程图, 每个阶段的输入输出, 设计中的术语, 文档顺序. 先读它.
- `02-value-parser.md`: `ParseResult`, 各类可配置的值解析器, 每种类型的规范字符串格式.
- `03-field-spec.md`: `Policy`, `FieldSpec` 每个属性的含义和使用方, Field Def Enum, 自检规则, 列名归一化.
- `04-raw-table-and-workspace.md`: 全字符串读表, 只读 SQLite 工作区.
- `05-candidate-ranking.md`: 证据, 名字等级, 过滤排序, Column Profile, `MappingContext`, 列比较.
- `06-mapping-agent.md`: Mapping Step, 依赖注入和 agent 工厂, 探索工具, 提示词模板及其变量, agent 输出与 `MappingPlan`, 运行统计.
- `07-plan-validation.md`: 对 Mapping Step 输出的确定性校验, 以及附在 issue 上的证据.
- `08-executor-and-result.md`: 执行顺序, status 判定, `Finding`, `OnboardingResult`.
- `09-decisions.md`: 决策记录, 实测记录, 第一版不做的事. 改设计前先读.
- `10-report.md`: Markdown 报告: 按 status 的结构, 字段 × 源列证据矩阵, 表格抽样, 输出路径参数化.

### `references/03-use-cases/`: 用业务场景测试这套方案

- `00-new-use-case-runbook.md`: 接入一个新业务场景的全部步骤: 适用性检查, schema 和配置, mock 数据, Golden Case, 单元测试, 真实模型评测, 审阅报告, agent 出错时怎么修, 完成标准.
- `distributor_sales/`: 范例场景, 经销商月度销售回报.
    - `01-scenario.md`: 外部用户为什么上传, 影响 schema 的业务规则.
    - `02-target-schema.md`: 5 个字段各测什么, 设计意图. 完整声明在 `schema.py` 和 `config.py`.
    - `03-mock-files.md`: 8 个 mock TSV 的生成约定, 注入的问题, 考点. 标答在 `golden.py`.

### `references/04-code-plan.md`: 设计落到本 repo

目录结构, `core/m01..m13` 每个模块对应哪份设计文档, 从哪个名字读起, 依赖关系, 接口约定, 依赖包, 测试策略, tests_int 和 tests_manual 的用法. 写任何代码之前读.

## 本 repo 的实现约定

- 核心代码放在 `agentic_tabular_data_onboarding_demo/core/`, 文件按 `m01_xxx.py`, `m02_xxx.py` ... 编号, 编号体现依赖顺序: 后面的模块只能依赖前面的模块. `core/` 不依赖本包 `core/` 以外的模块. 业务场景放在 `use_cases/<name>/`, 只从 `core/api.py` 导入.
- 数据模型统一用 Pydantic. Strands Agents 的 model 由调用方注入.
- 字段文档: 会被 LLM 读到的 Pydantic model (agent 的输入 JSON, 工具返回值, 结构化输出) 用 `Field(description=...)` 和 class docstring, 它们会被生成进提示词; 其他 model 用行尾 `#:` 注释. 规则见 `pywf-oss-base` 的 `09-code-style.md` 第 7 节.
- 测试用的业务场景和 mock 文件全部由 AI 生成, 字段尽可能少, 每个文件模拟一类情况.
- 除 `.claude/skills/atdo-*-cn/` 下的 skill 文件用中文外, 代码, 注释, docstring, 文档, `pyproject.toml` 一律用英文.
- 通用的代码风格, 测试, 文档约定来自 `pywf-oss-base` skill, 本系列不重复.

## Invokers

| Invoker | 做什么 | 读哪些 base 文件 |
| --- | --- | --- |
| `atdo-add-use-case-cn` | 接入一个新业务场景: 场景文档, schema, 配置, mock 数据, Golden Case, 测试, 真实模型评测 | `03-use-cases/00-new-use-case-runbook.md`, `03-use-cases/distributor_sales/*`, `02-implementation-design/03-field-spec.md`, `04-code-plan.md` |

其他工作 (改框架, 讨论设计) 直接加载本 skill, 按上面的索引读对应文件.
