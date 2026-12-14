---
name: create-skill
description: >-
  Author a Laji skill (SKILL.md) that the agent loads on demand. Use when creating a
  new skill, asking where skills live (.laji/skills/), or asking how SKILL.md
  front matter and progressive loading work.
---

# 写一个 Laji 技能

技能 = 一个目录 + 一份 `SKILL.md`。模型每轮只看得到 `name` + `description` + 文件路径，
正文在它判断"这事用得上"之后才 `read_file` 打开。所以**description 是唯一的触发面**，
正文是打开之后的事。

## 先问清三件事

1. **触发场景**：什么话、什么任务该用这个技能？这是 description 要回答的。
2. **领域知识**：模型本来不知道、而这一步必须知道的是什么（内部接口、命令、坑）。
3. **放哪**：跟着仓库走（`.laji/skills/`）还是只给自己用（全局 `skills/`）。

## 放在哪

| 类型 | 路径 | 范围 |
|---|---|---|
| 工作区技能 | `<workspace>/.laji/skills/<name>/SKILL.md` | 随仓库共享，团队可见 |
| 全局技能 | `%LOCALAPPDATA%\laji\skills\<name>\SKILL.md`（`<config_dir>/skills`） | 本机所有工作区 |

- **不读** `.cursor/skills/`（`crates/laji-context/src/skills.rs` 只扫上面两处）。
- 扫描是**一层**：`<dir>/<技能目录>/SKILL.md`。再嵌一层子目录不会被发现。
- 同名时工作区优先（catalog 里标 `workspace` / `global`）。
- 缺 `description` 的技能会被**静默跳过**——不是报错，就是不存在。
- 停用：`<config_dir>/skills-registry.json` 里
  `{"overrides": {"workspace:<name>": {"enabled": false}}}`；默认全启用。
- 没有别的注册步骤：目录建好、文件写好，下一轮 catalog 就带上它。

目录布局：

```
.laji/skills/my-skill/
├── SKILL.md            # 必需：front matter + 正文
├── references/         # 可选：深材料，模型按需只读其中一份
│   └── api.md
└── scripts/            # 可选：可执行脚本
    └── check.sh
```

## SKILL.md 结构

```markdown
---
name: my-skill
description: >-
  One or two lines: what it does and when to reach for it. This is the only text the
  model sees before deciding to open the file.
---

# 标题

一句话说清这个技能解决什么。

## 步骤

1. 第一步，能直接执行。
2. 第二步，给出命令或文件路径。
3. 验收：怎么算做完。

## 边界

- 什么时候**不要**用这个技能。
```

front matter 硬性要求（`apps/laji-agent/src/shared/skill-format.ts::validateSkill`）：

| 字段 | 要求 |
|---|---|
| `---` 包裹 | 必须有；否则判为"missing YAML front matter" |
| `name` | 必须匹配 `^[a-z][a-z0-9-]*$`（小写字母开头，只有小写字母/数字/连字符） |
| `description` | 非空。超过 80 字符或含换行时用 `>-` 折叠块 |
| 正文 | 不能为空 |
| `description_i18n` | 可选，**单行 JSON**：`description_i18n: {"en": "...", "zh-CN": "..."}` |

其他 front matter 字段（`globs`、`alwaysApply`、`disable-model-invocation` 之类）Laji 解析器
不认，会原样留在文件里但不起作用——别用它们表达"什么时候加载"。

## 正文怎么写

- **开头三行讲清价值**：模型是先读开头再决定继续读的，把"这技能能省什么事"放最前面。
- **步骤可执行**：给命令、给路径、给要读哪个文件的哪一段。写「检查配置」没用。
- **渐进披露**：长材料（接口全表、样例 JSON）放 `references/`，SKILL.md 里只写
  「需要字段全表时读 `references/api.md`」。这是 catalog 一直在教的用法，别把全文塞进正文。
- **写坑**：仓库里踩过一次的错误比通用最佳实践值钱（例：某个目录是只读镜像，改了不生效）。
- **可验收**：最后一节写怎么确认做对了（跑哪个测试、看哪个文件、什么输出算通过）。
- **别复述系统提示**：基座已有的约束不必抄进来。
- **说清边界**：同类的相邻技能存在时，点名"这个场景用那个"。

## 常见错误

| 现象 | 原因 |
|---|---|
| 技能列表里看不到 | 目录多嵌套了一层，或缺 `description` |
| 模型从不打开它 | description 只写了"做什么"，没写"什么时候用" |
| 写进了 `.cursor/skills` | 那个目录不读 |
| `name` 校验失败 | 有大写、下划线，或以数字开头 |
| 改了没生效 | 改的是全局副本 / msi 打包副本，不是工作区那份 |

## 验收

- [ ] `<workspace>/.laji/skills/<name>/SKILL.md` 存在，一层目录
- [ ] `name` 匹配 `^[a-z][a-z0-9-]*$`，与目录名一致
- [ ] `description` 一句话说清"做什么 + 何时用"，单行或 `>-` 折叠块
- [ ] 正文有步骤，有验收条件，长材料已外移到 `references/`
- [ ] 换个没参与讨论的人，只看 description 就知道该不该用
