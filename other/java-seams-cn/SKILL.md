---
name: java-seams-cn
description: 在 Java / Spring Boot 模块化单体的设计、实现或重构前使用。对齐模块依赖图、类型驱动建模、无状态解耦、有界 I/O、低阅读负荷与 ArchUnit/CI 门禁。
disable-model-invocation: true
metadata:
  language: zh-CN
  translation_of: java-seams
  version: "0.1.1"
---

# Java Seams：Spring Boot 模块化单体架构原则与工程基线

## 1. 先倒推，再动手

- **编码前先暴露风险**：采用 Invert First，从失败模式、不变量、并发冲突与外部契约倒推结构。
- **把技术复杂度剥离出业务域**：先将通用技术与外部协议能力拆成独立的 `kit/*`（或 `primitives/*`）子模块（真实复用 ≥ 2），业务适配层保持 Thin Glue；充分复用 Spring Boot / Java 成熟生态，不魔改框架。

## 2. 边界、抽象与建模

- **用 Spring Modulith 与 ArchUnit 锁死模块边界**：依赖严格向内（如 `services/*` 内部 `adapter → application → domain`，外层与适配按需依赖 `kit/*` 或 `primitives/*`），默认 package-private、仅对外 API 包暴露 `public`；`domain` 纯 Java，零 Spring / JPA / MyBatis 注解与 I/O。
- **保持装配克制与事务显式**：仅在 I/O 边界按能力定义小粒度 Port，统一构造器注入（`final` 字段，禁 `@Autowired` 字段注入），外部适配优先 `@Configuration` + `@Bean` 显式装配；`@Transactional` 只放在应用服务边界并区分 `readOnly = true`，严防同类自调用失效与事务内嵌外部 RPC，复杂原子边界用 `TransactionTemplate`。复杂写路径用 DDD，辅助域用 Transaction Script，只读直查 Read Model；清晰局部的直白代码（boring code）直接保留，拒绝无意义的 `XxxService` / `XxxServiceImpl` 透传层。
- **用 Java 21 类型消灭非法状态、用概念固化认知与复用**：入口用 `@Valid` + `record` 紧凑构造器一次完成 Parse, Don't Validate；内部用 `record`、`sealed interface` + 穷尽 `switch` 表达值对象与状态机，保持 SSOT、小聚合、不可变优先与 Single Writer。拒绝零散 `private` 辅助方法与贫血 DTO，将隐性规则升格为显式领域概念与类型（Ubiquitous Language），作为认知与安全复用的棘轮。

## 3. 运行期解耦与韧性

- **按分布式标准写单体**：模块零实现依赖、Schema 独占，跨模块写入靠显式版本化的 Domain Event（如 Spring Modulith Events / Transactional Outbox），跨模块查询靠本地 Read Model；保持 Stateless First（禁进程内可变缓存当业务真相），端到端幂等 + 同事务落库去重。
- **守住有界 I/O 与 Spring 原生切面**：`RestClient` / `WebClient`、连接池与线程池显式配置 Timeout、限流、背压与 `server.shutdown=graceful`，仅重试幂等安全操作；Virtual Threads 下避免 `synchronized` 长时间 Pinning。用 Filter / Interceptor + `@RestControllerAdvice` 统一映射为 Spring 原生 `ProblemDetail`（RFC 9457）；配置用 `@ConfigurationProperties` + `@Validated` 启动 Fail-Fast（禁散落 `@Value` / `System.getenv`），敏感字段禁止落入 `toString()` 与日志。

## 4. 阅读负荷与 CI 收口

- **压低阅读负荷**：减少从问题到答案的追踪层数，消除需靠人脑记忆的隐藏或可变状态；按业务特性就近组织代码，单方法一屏可读（≤ 50 行）且保持低圈复杂度。
- **用机器守住零破窗**：CI 强制执行格式化、静态分析、ArchUnit / `ApplicationModules.verify()` 依赖图门禁与依赖漏洞检查；纯领域跑极速无容器 JUnit 5 单测，Web / DB 适配层基于切片测试与 Testcontainers 跑真实依赖 Contract Testing（少写脆弱 Mockito）。
