---
name: workbench-design
description: 在 sanmu-skills 中新增、重构或审查工作台、插件侧栏、检索表单、论文结果和主题时使用。覆盖文档查证、组件复用、实际渲染和回归验收。
---

# 三木工作台前端设计

1. 先读仓库根 [DESIGN.md](../../../DESIGN.md) 和 [项目记忆](../../../docs/development/PROJECT_MEMORY.md) 中本次涉及的宿主约束。写清目标用户、动作、宿主可用宽度、现有控件与对应变量。
2. 只读与决策相关的参考。宿主、字体、材质或安全区看[平台](references/platform.md)，密度和对齐看[间距](references/spacing.md)，断点、列表或详情看[响应式布局](references/responsive.md)。先阅正文，再把采纳的文档名、章节、实际 URL、摘要和组件或变量写在 DESIGN.md 对应规则旁。正文不可用时列为未核实，沿用项目值并标记假设。
3. 检查根 package.json、组件目录和内联控件。相同能力只用现有实现。检索页沿用原生按钮与输入、现有通知栏、论文卡、详情、图谱和状态更新。缺能力时按[平台](references/platform.md)选成熟组件。技术栈不适合时，在写代码前用一句话说明，再做最小实现。
4. 修改前运行下面的基线命令。实现仅改共享源，检查键盘、深浅色、减少动效和透明度。保留元素 ID、宿主 RPC 和凭证遮蔽。改动 DOM 后让行为测试从用户能操作的控件进入。
5. 在同一数据下对比 390、768、1440 宽截图。涉及动效时记录操作前后连续帧，测快速反向、触摸、键盘和减少动态效果。检查每个首页控件能否移到被需要时再显示，删除重复帮助文字和装饰性边框。
6. 复测、目检、修复，再用同一浏览器和视口重跑。交付截图路径、关键度量、变更文件、已测宿主、未解决项。合成数据截图不能证明真实桌面程序可用。

## 本地检查

仓库根运行，Python 使用装有 Playwright 的开发环境。缺依赖时在仓库内的临时虚拟环境安装，浏览器缓存也可用 `PLAYWRIGHT_BROWSERS_PATH` 指向 `dist/`。无需启动网络服务或配置真实密钥。

```sh
python tests/workbench/check_layout.py --measure-only --out dist/layout-before
python tests/workbench/check_reader.py --out dist/layout-before/reader
# 修改 src/panel 后运行 python distribution/build.py sync-bundles
python tests/workbench/check_design.py
python tests/workbench/check_layout.py --out dist/layout-after
python tests/workbench/check_reader.py --out dist/layout-after/reader
node --test tests/workbench/test_panel.mjs
python distribution/build.py check
git -c core.whitespace=cr-at-eol diff --check
```

初次准备可参考 [CI 的 layout 作业](../../../.github/workflows/tests.yml)。检查 `metrics.json` 和同宽 PNG，验收阈值见响应式布局。触及 DSH 客户端再运行 `node --test tests/harnesses/test_dsh*.mjs`。将生成的单文件产物随源一起提交，排除本地缓存、合成环境和有用户数据的截图。页面验证至少覆盖 320、390、685、768、1023、1024、1440 CSS px，若页面为读者模式，额外覆盖 1024 起左栏与正文并排。
