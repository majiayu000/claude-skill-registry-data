---
name: mintrim-cn
description: 用原话重述最后一条消息：删掉口头禅、重复和废话，按逻辑排好保留要点，不做润色、不添内容，只返回清理后的正文。
disable-model-invocation: true
license: Apache-2.0
metadata:
  language: zh-CN
  translation_of: mintrim
  version: "0.1.0"
---

只用原话重述用户的最后一条消息：删掉口头禅、重复和废话，把保留要点按逻辑顺序排好，不做润色、不添内容，只返回清理后的文本。

## 核对

- 保留原有主张、名称、数字与约束；靠删词缩短，不换更顺的说法。
- 更早的消息不动；若最后一条已足够干净，原样返回。
- 只回复清理后的正文，不加点评、不改语气、不添多余格式。
