---
name: create-rule
description: >-
  Write persistent guidance rules for Laji. Use when the user wants to create a rule,
  add coding standards, pin project conventions, or asks where rules live
  (.laji/rules/, not .cursor/rules/ or AGENTS.md).
---

# 写一条 Laji 规则

规则 = `<workspace>/.laji/rules/` 下的一个 markdown 文件。它每次进 system prompt 的
`# Laji rules` 段，是**长期约束**，不是任务说明。

## 先确认这几件事

1. **要约束什么**：一条规则只说一件事。两份意图混在一个文件里，之后想撤其中一条就得改文件。
2. **是规则还是技能**：约束「怎么写」→ 规则；教「怎么做某件事」→ 用 `create-skill`。
3. **作用范围**：Laji 的规则没有 glob 条件，写了就全量生效。只对某类文件成立的要求，
   在正文里写清适用对象（例如「`crates/**` 里的公开函数必须……」），别指望文件名过滤。

## 规则放在哪

| 位置 | 路径 | L0 是否读取 |
|---|---|---|
| 工作区规则 | `<workspace>/.laji/rules/*.md` \| `*.mdc` | **是**（唯一来源） |
| 全局插件规则 | `%LOCALAPPDATA%\laji\rules`（`<config_dir>/rules`） | 否，见下 |

- L0 只读工作区 `.laji/rules/`。**不读** `.cursor/rules/`、`AGENTS.md`、`CLAUDE.md`
  （`crates/laji-context/src/lib.rs:295`）。把规则写进 `.cursor/rules/` 等于没写。
- `<config_dir>/rules` 是**插件 `[[contributions.rules]]` 的安装落点**，宿主负责拷贝与回滚；
  注入侧还不读它。插件想影响模型，现阶段应该走 `skills` / `prompt_sections` / `context_layers`。
- 规则文件没有注册表，写进目录即生效，删掉即失效。

## 文件格式

`.md` 与 `.mdc` 都接受，按**文件名排序**后依次拼进 prompt：

```
<workspace>/.laji/rules/
  00-language.md        # 先讲沟通与语言
  10-rust.md            # 再讲语言级约定
  desktop-ui.mdc        # 排在上面两个之后
```

正文模板：

```markdown
# 短标题

- 一条祈使句，可验收。
- 需要例外时把例外写在同一行里，而不是留给模型推断。
```

front matter **可选，且会被剥离**：`alwaysApply` / `globs` / `description` 只对人有用，
模型看不到，也不会改变生效条件。没有条件生效这回事——要么进 prompt，要么不进。

## 怎么写才真的有用

- **可验收**：写「错误路径用 `AgentError::Other`」，不写「注意错误处理」。
- **只写基座里没有的**：通用最佳实践已经在基座 prompt 里，重复会让真正的项目约束被稀释。
- **给出唯一答案**：仓库里同时存在多种写法时，规则必须点名选哪一种，并说明去哪看范例。
- **短**：`[context] rules_tokens`（默认 2000 token ≈ 8000 字符，`full` 档可到 6000）是
  **全部规则合计**的预算，超了按文件名顺序截断（`crates/laji-context/src/budget.rs`，
  `rules.rs::merge_rule_chunks`）。排在后面的规则会静默消失——重要规则用 `00-` 前缀。
- **别放会过期的事实**：版本号、路径会变，规则里改成「去哪里查」。
- **别放任务步骤**：那是技能或 plan 的事。

## 边界

- 规则是协作面约束。闲聊/伙伴面与 `chat_policy.omit_project_rules` 生效的会话里，
  规则整段不注入——不要用规则承载运行期行为保证。
- 规则不能替代测试。能在 CI 里卡住的事，写测试而不是写规则。

## 验收

- [ ] 文件在 `<workspace>/.laji/rules/`，扩展名 `.md` 或 `.mdc`
- [ ] 一条规则一个文件，文件名前缀体现优先级
- [ ] 没有依赖 `globs` / `alwaysApply` 的假设
- [ ] 合计字符数没有挤掉已有规则（`rules_tokens` 预算内）
- [ ] 换个不了解上下文的同事读一遍，能直接判断「照做了没有」
