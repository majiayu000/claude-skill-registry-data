---
name: tech-writing
description: 编写或修订技术文档、错误消息时使用。
metadata:
  version: "1.0.1"
---

# 技术写作

按读者的任务选择参考页。写指南时，先明确读者要完成什么操作。写错误消息时，先明确出了什么问题、读者能怎样解决。

## 技术文档

### 规划文档

- [读者](./one/audience.md)：判断谁会使用文档、读者已经知道什么、还需要学什么。
- [文档](./one/documents.md)：划定文档范围、明确目标读者、写开篇摘要，或按读者需要安排章节顺序。
- [组织长文档](./two/large-docs.md)：决定是否把长篇指南拆成多页，或改进长文档和网站的导航。

### 修订正文

- [自审](./two/editing.md)：安排修改草稿的步骤，按风格指南检查文稿，或请同行提出具体意见。
- [段落](./one/paragraphs.md)：段落主旨不清、混入其他话题，或读者看完仍想知道某个概念是什么、为何重要、如何应用时阅读。
- [列表和表格](./one/lists-and-tables.md)：在段落、列表和表格之间选择，修改列表项，为列表或表格写引导句，或检查表格是否易读。
- [用词](./one/words.md)：定义陌生术语、引入缩写、统一名称，或明确代词指代的对象。
- [主动语态](./one/active-voice.md)：辨认被动语态、改写句子以点明行动者，或判断研究报告中何时适合用被动语态。
- [写清楚句子](./one/clear-sentences.md)：动词含糊、以 there is 等虚词开头，或多余的修饰语掩盖句意时阅读。
- [短句](./one/short-sentences.md)：拆开包含多层意思的句子、删去冗词，或在 that 和 which 之间作选择。
- [标点](./one/punctuation.md)：判断英语句子中逗号、分号、冒号和括号的用法。

### 举例说明

- [插图](./two/illustrations.md)：制作或修订示意图和截图、编写图注，或决定突出和删去哪些细节。
- [示例代码](./two/sample-code.md)：编写或审查供读者运行、理解和改用的代码。

## 错误消息

### 说明问题

- [指出原因](./error-messages/identify-the-cause.md)：说明具体出了什么问题。
- [指出无效输入](./error-messages/invalid-inputs.md)：让用户知道哪个输入值导致了错误。
- [说明要求](./error-messages/specify-requirements.md)：解释触发错误的限制，如大小上限、权限要求或格式要求。

### 说明解决办法

- [给出修复步骤](./error-messages/show-fix.md)：已知原因，需要告诉用户下一步怎么做时阅读。
- [举例](./error-messages/provide-examples.md)：用示例值或完整示例帮助用户照做。

### 修订消息

- [精简文字](./error-messages/be-concise.md)：删去淹没关键信息的冗词。
- [避免双重否定](./error-messages/avoid-double-negatives.md)：消除两处否定叠加造成的歧义，写清用户必须做什么、系统允许做什么。
- [面向目标读者](./error-messages/target-audience.md)：决定消息中需要多少技术细节、适合用哪些术语。
- [统一术语](./error-messages/use-terminology-consistently.md)：修正同一对象在不同消息里的名称差异，统一相似问题的说法。
- [排版](./error-messages/format-for-readability.md)：选择消息的显示位置、突出重点，或决定如何提供更多细节。
- [调整语气](./error-messages/set-tone.md)：改写听起来像是责备用户、过度道歉或过于轻浮的消息。

### 设计报错机制

- [错误处理通则](./error-messages/error-handling.md)：决定程序如何抛出、报告或记录错误，以及如何保留根本原因。
- [后端开发指南](./error-messages/back-end.md)：判断何时附上错误码，或选择便于检索日志的稳定标识符。
