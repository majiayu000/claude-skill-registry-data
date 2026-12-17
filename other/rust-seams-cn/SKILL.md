---
name: rust-seams-cn
description: 在 Rust / Axum 模块化单体的设计、实现或重构前使用。对齐 Workspace 依赖图、类型驱动建模、无状态解耦、有界 I/O、低阅读负荷与编译期/CI 门禁。
disable-model-invocation: true
metadata:
  language: zh-CN
  translation_of: rust-seams
  version: "0.1.2"
---

# Rust Seams：Axum 模块化单体架构原则与工程基线

## 1. 先倒推，再动手

- **编码前先暴露风险**：采用 Invert First，从失败模式、不变量、并发冲突与外部契约倒推结构。
- **把技术复杂度剥离出业务域**：先将通用技术能力拆成独立的 `primitives/*`（或 `kit/*`）子 crate（真实复用 ≥ 2），业务适配层保持 Thin Glue；复用成熟生态，不魔改框架。

## 2. 边界、抽象与建模

- **用编译器锁死模块边界**：Workspace 依赖严格向内（如 `server/worker → protocols/adapters → modules → domain`，外层与模块适配按需依赖 `primitives/*` 或 `kit/*`），默认 `pub(crate)`、最小 `pub` 公开面，`domain` 纯函数零 I/O。
- **保持抽象克制与事务显式**：仅在 I/O 边界按能力定义小粒度 Port（静态分发优先），事务边界显式入参；复杂写路径用 DDD，辅助域用 Transaction Script，只读直查 Read Model。清晰局部的直白代码（boring code）直接保留，警惕不消除分支或非法状态的间接层。
- **用类型消灭非法状态、用概念固化认知与复用**：边界 Parse, Don't Validate，内部用 Newtype / ADT / Typestate、SSOT、小聚合、所有权优先与 Single Writer。拒绝零散 `private` 辅助方法，将隐性规则升格为显式领域概念与类型（Ubiquitous Language），作为认知与安全复用的棘轮。

## 3. 运行期解耦与韧性

- **按分布式标准写单体**：模块零实现耦合、Schema 独占，跨模块写入靠 `#[non_exhaustive]` 版本化 Event，跨模块查询靠本地 Read Model；保持 Stateless First，端到端幂等 + Transactional Outbox。
- **守住有界 I/O 与静态切面**：外部 I/O 必配 Timeout、限流、背压、优雅停机，且仅重试安全操作；不持锁跨 `.await`，阻塞/CPU 负载走 `spawn_blocking`。用 `tower::Layer` / `Extractor` / `tracing` 静态编排切面，`thiserror` → RFC 9457，配置启动入口 Fail-Fast 注入且敏感值用 `Secret` 包装。

## 4. 阅读负荷与 CI 收口

- **压低阅读负荷**：减少从问题到答案的追踪层数，消除需靠人脑记忆的隐藏或可变状态；遵循 Rust `Locality of Behavior` 内聚，单函数一屏可读（≤ 50 行）且保持低圈复杂度。
- **用机器守住零破窗**：生产目标 `#![forbid(unsafe_code)]` + `clippy` 禁 panic/unwrap；CI 跑 `fmt / clippy / test / cargo-deny` + 依赖图门禁；纯逻辑跑单测，适配层用真实依赖跑 Contract Testing。
