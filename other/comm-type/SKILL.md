---
name: comm-type
description: Compatibility entry for explicitly requesting a communication classification without drafting the message.
disable-model-invocation: true
---

# 沟通分类兼容入口

按接收方读完后需要采取的首要动作选择类型。只输出分类回执。

| 类型 | 接收方读完要做什么 |
| --- | --- |
| `ask` | 回答问题或补充发出方缺少的事实 |
| `decide` | 在仍可选的方案中裁决，并承担后果 |
| `tell` | 知道某件事发生，无需行动 |
| `report` | 知道一段工作的进度或结果，无需行动 |
| `hand_over` | 接手工作并负责推进 |
| `refuse` | 知道某条路已关闭或承诺已撤回 |
| `incident` | 立即采取或停止一个动作 |

两类都适用时，先判断接收方最需要做什么。如果仍无法区分，用 `ambiguous`。没有匹配项时用 `no_match`。在第三行说明还缺什么信息。

```text
type: <ask|decide|tell|report|hand_over|refuse|incident|no_match|ambiguous>
recipient_action: <接收方读完要做什么>
why_not_others: <最接近的另一类为什么不适用，或还缺什么>
```
