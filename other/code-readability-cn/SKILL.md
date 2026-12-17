---
name: code-readability-cn
description: 审查或改善代码可读性，定位阅读障碍，选择保持行为不变的改法。
metadata:
  language: zh-CN
  translation_of: code-readability
  version: 0.1.0
---

## 定位阅读障碍

从读者要回答的问题出发，指出具体代码位置和理解难点。只列有证据的障碍。

| 成本 | 读者卡在哪里 | 寻找的证据 | 优先尝试 |
|---|---|---|---|
| 猜测 | 这个词到底指什么？ | 同名异义、裸布尔参数、单位或边界不清 | 对齐领域用词，补单位，显式命名不同操作 |
| 记忆 | 走到这里还得记住什么？ | 多次赋值、远处设定的标志、层层嵌套的前提 | 缩小作用域，按阶段分块，用卫语句处理特殊情况 |
| 推理 | 怎样从这些运算还原规则？ | 混合否定、散落的条件、业务步骤夹杂底层细节 | 命名中间结论，分解条件，必要时提取有明确意图的函数 |
| 跳转 | 为回答同一问题，必须打开哪些定义？ | 逐层透传、相关代码分散、隐式回调链 | 按阅读顺序排列，合并无意义转发，集中表达协作规则 |
| 背景知识 | 哪条外部事实决定这里为何这样写？ | 隐含协议、时区约定、兼容性约束、特殊例外 | 查证来源，在接口、测试或注释中保留契约、原因与边界 |

## 用专家观点选择改法

选择能消除障碍的最小改动，说明读者少做了什么、是否增加了其他负担。没有明显收益就保持原样。

| 代表观点 | 用它追问 | 如何取舍 |
|---|---|---|
| Boswell 与 Foucher 的命名建议与 Evans 的统一语言 | 读者会误解成什么？业务人员用哪个词？ | 优先查证现有术语。补上能排除误读的信息，避免把实现细节塞进名字。 |
| Kent Beck 的阅读顺序和语句分块 | 能否让读者按需遇到信息？ | 逻辑本来就连续时，先尝试局部分段。调整声明顺序时保留初始化语义。 |
| Robert C. Martin 的单一抽象层次与 Fowler 的意图和实现 | 提取后，读者能放心跳过实现吗？ | 名字能概括稳定规则时提取。读者仍要立刻点进去时，考虑保留局部表达式。 |
| Meyer 的命令与查询分离与 Fowler 的标志参数 | 从调用处能预测操作及副作用吗？ | 明示操作意图。涉及公开接口、原子性或调用协议的调整单列为设计建议。 |
| Parnas 的信息隐藏与 Ousterhout 的深模块 | 哪个设计决定本可由模块独自掌握？ | 把调用者不必了解的细节收回模块，保留调用者必须知道的契约。 |
| Ousterhout 的注释原则 | 哪些事实即使读完实现也难以知道？ | 局部意图优先靠命名，外部约束写明依据。找不到依据时明确未知。 |
| North 与 Matts 的行为示例以及 Jackson 与 Meng 的概念和同步 | 用户做了一件事，系统会连带发生什么？ | 先用前提、动作、结果表达实例。跨模块规则难追踪时，指出规则应在哪个入口可见。 |

审查时只给建议。用户要求修改时，保持原有行为，改后从同一入口复读并运行相关测试，说明验证结果。

## 参考资料

- [命名建议](https://www.oreilly.com/library/view/the-art-of/9781449318482/index.html) · [统一语言](https://martinfowler.com/bliki/UbiquitousLanguage.html)
- [阅读顺序](https://www.oreilly.com/library/view/tidy-first/9781098151232/ch05.html) · [语句分块](https://www.oreilly.com/library/view/tidy-first/9781098151232/ch11.html)
- [单一抽象层次](https://www.informit.com/content/images/9780132350884/samplepages/9780132350884.pdf) · [意图和实现](https://martinfowler.com/bliki/FunctionLength.html)
- [命令与查询分离](https://martinfowler.com/bliki/CommandQuerySeparation.html) · [标志参数](https://martinfowler.com/bliki/FlagArgument.html)
- [信息隐藏](https://www.cs.lafayette.edu/~gexia/cs301/resources/parnas.html) · [深模块](https://web.stanford.edu/~ouster/cgi-bin/cs190-winter18/lecture.php?topic=modularDesign)
- [注释原则](https://web.stanford.edu/~ouster/cgi-bin/cs190-winter18/lecture.php?topic=comments)
- [行为示例](https://martinfowler.com/bliki/GivenWhenThen.html) · [概念和同步](https://essenceofsoftware.com/posts/wysiwid/)
