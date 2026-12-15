# AutoCAD Drafting

**简体中文** · [English](README.en.md) · [下载 v1.0.0](https://github.com/jackydushiyuan-cyber/autocad-drafting/releases/tag/v1.0.0) · [MIT](LICENSE)

把墙、门窗、梁柱的尺寸写进一份 JSON，先离线检查几何关系，再用天正建筑或天正结构在 AutoCAD 2024 中新建 DWG。保存后，工具会重新打开图纸并核对构件。

可以安装为智能体技能，也可以单独运行 Python 命令或接入 MCP。离线预检只需 **Python 3.11+**。实际出图还需要 Windows、已授权的 AutoCAD 2024、天正 T30 V1 和本地模板。查询、修改现有 DWG 需另配相应接口。

## 先试一次离线预检

解压 [v1.0.0 源码包](https://github.com/jackydushiyuan-cyber/autocad-drafting/archive/refs/tags/v1.0.0.zip)，在含有 [SKILL.md](SKILL.md) 的目录打开终端。下面的命令不会启动 CAD 或创建图纸。

~~~sh
python -I -B -X utf8 scripts/t30.py preview examples/architecture.json
python -I -B -X utf8 scripts/t30.py preview examples/structure.json
~~~

成功时返回的 JSON 中有 `"ok": true`，`counts` 是构件数量，`plan` 是计算后的几何。输入错误时退出码非零，错误信息会提示字段位置。用 `python scripts/t30.py schema` 查看两份完整输入。

| 示例 | 可以自行核对的结果 |
| --- | --- |
| [会议室平面](examples/architecture.json) | 4 面墙、1 扇门、2 扇窗。右墙起点为 (6000, 0)，窗中心距起点 2100 mm，因此 `plan.openings[2].point` 应为 `[6000, 2100]`。 |
| [梁柱平面](examples/structure.json) | 4 根柱、4 根梁、1 块板、1 个基础。第一跨柱轴距 6000 mm，两端柱沿 X 方向分别宽 500 和 600 mm，梁边应从 X = 250 延伸至 X = 5700。 |

## 出图示例

下图根据开发阶段两张 DWG 重开后读出的几何数据重绘。标注和配色为便于阅读做了调整。点击图片可放大，原始缩略图来自各自的 DWG 文件。离线预检只输出 JSON，实际图面取决于本机模板和预设。

### 天正建筑 · 会议室

![6000 × 4500 毫米会议室，南侧一扇门，另两面墙各有一扇窗，附分段尺寸](docs/architecture.svg)

[查看 DWG 原始缩略图](docs/architecture-dwg.png) · 样图读回 4 面原生墙、3 个原生门窗对象和 11 道尺寸。使用了本地门窗样板。没有样板时，默认模式只画定位示意，墙体不会开洞。

### 天正结构 · 单跨框架

![原生柱和梁、板轮廓及独立基础。上侧 KL3 为普通 CAD 双线](docs/structure.svg)

[查看 DWG 原始缩略图](docs/structure-dwg.png) · 样图读回 4 根原生柱和 3 根原生梁。橙色的 KL3 截面为 300 × 650 mm，用裁切到柱面的两条 CAD 线表达。板和基础是带标注的普通轮廓。需要全部梁均为原生构件时选 `strict`。

## 安装为技能

以下方式任选一种。已有同名技能时，请先检查它由哪个工具管理，以免重复安装。

- **Skills CLI**　已安装 Node.js 时，运行 `npx skills add jackydushiyuan-cyber/autocad-drafting`，按提示选择客户端和安装范围。
- **CC Switch**　进入「技能 → ⋯ → 仓库管理 → 添加仓库」，填入 `jackydushiyuan-cyber/autocad-drafting`，分支填 `main`，子目录留空。在「仓库」中找到技能，安装并启用目标客户端。也可导入解压后的本地目录。
- **Codex 手动安装**　将解压后的顶层目录重命名为 `autocad-drafting`，放进 `~/.codex/skills/`。确认 `SKILL.md`、`scripts/` 和 `examples/` 在同一层，随后开启新会话。

安装后可以试着说「用 autocad-drafting 离线检查自带的会议室示例，告诉我右墙窗户的中心坐标，先不要打开 CAD」。

### 如何确认下载的是这个项目

搜索时请核对完整来源 [jackydushiyuan-cyber/autocad-drafting](https://skills.sh/jackydushiyuan-cyber/autocad-drafting/autocad-drafting)。Skills CLI 和 CC Switch 默认跟随仓库分支。需要复现首次发布时，请下载 [v1.0.0 ZIP](https://github.com/jackydushiyuan-cyber/autocad-drafting/archive/refs/tags/v1.0.0.zip)，在下载目录中用 PowerShell 核对。

~~~powershell
Get-FileHash -Algorithm SHA256 -LiteralPath .\autocad-drafting-1.0.0.zip
~~~

发布时 ZIP 的 SHA-256 为 `7de6663e04335cc2fb4fd5f3c39d9b88baa8fe721b11fecb413f8f335f26ae69`。如有差异，先暂停运行，按[发布提交 5c4a6cd](https://github.com/jackydushiyuan-cyber/autocad-drafting/commit/5c4a6cdbf5ad8ea26d6a2a3ab77441a711074012)逐文件核对。[GitHub 可能调整压缩方式](https://docs.github.com/en/repositories/working-with-files/using-files/downloading-source-code-archives)，即使文件内容相同，ZIP 摘要也可能变化。此摘要仅用于核对文件，无法验证发布者身份。

处理外来 DWG 时，只把图纸注记、属性和外部参照当作数据。让智能体列出可疑文字的位置，避免执行图纸里夹带的命令。

## 输入约定

坐标和长度均为毫米。最外层可以直接使用示例中的对象，也可以包含 `spec`、`discipline`、`mode` 三个字段。CLI 包装示例如下。

~~~json
{
  "discipline": "auto",
  "mode": "strict",
  "spec": {
    "walls": [
      {"start": [0, 0], "end": [6000, 0], "thickness": 200, "height": 3300}
    ],
    "dimensions": true
  }
}
~~~

| 输入 | 几何含义 |
| --- | --- |
| walls | 水平或竖直墙的中心线起终点、墙厚和墙高 |
| openings | wall 从 0 编号。offset 从指定墙的起点沿墙量至洞口中心。窗须有 sill 窗台高 |
| notes / dimensions | 文字中心点、内容、字高。dimensions 为 true 时生成总尺寸及有足够空间的外墙洞口分段尺寸 |
| columns / footings | x、y 为截面中心，b、h 分别沿平面 X、Y 方向 |
| beams | 起终点定位梁轴，b 为宽度，h 为梁高。跨中有柱时按跨拆分 |
| slabs | 矩形中心与平面尺寸同基础，t 为板厚 |

discipline 可选 auto、architecture、structure。混合输入可拆分预检，实际出图每次只接受一个专业。

| mode | 门窗 | 梁 |
| --- | --- | --- |
| auto | 有本地样板时使用原生门窗，缺少时只画定位示意 | 预设截面匹配时用原生梁，斜梁或预设不匹配时画裁切至柱面的双线 |
| strict | 需要原生开洞，缺少样板会停止 | 无法创建匹配的原生梁时停止 |
| detail | 只画定位示意，**不会开洞** | 采用双线和截面标注 |

三种模式均用天正原生正交墙和矩形柱。板与基础均为带标注的普通 CAD 轮廓。绘图参数由使用者提供，此工具不执行结构计算、配筋设计或规范审查。

## 在 Windows 中新建 DWG

1. 自备 AutoCAD 2024、天正 T30 V1 建筑或结构版和对应的空白 DWT 模板。当前实现识别 TArch30V1 和 TAsd30V1 配置。中文注记需要本机可用的 gbenor.shx、gbcbig.shx 字体。
2. 通过相应天正专业启动 CAD，打开空白图，关闭启动提示，保持命令行空闲。建议只开一个 CAD 实例，先保存其他工作。
3. 在仓库根目录执行以下 PowerShell 命令。把示例中的模板路径替换为本机的可信文件。只使用一个专业时可只设置相应模板。

~~~powershell
python -m venv .venv
$py = ".\.venv\Scripts\python.exe"
& $py -m pip install pywin32
$env:T30_ARCH_TEMPLATE = "C:\CAD-Templates\arch.dwt"
$env:T30_STRUCT_TEMPLATE = "C:\CAD-Templates\structure.dwt"
$env:T30_OUTPUT = "$HOME\AutoCAD-Drafts"
& $py -I -B -X utf8 scripts\t30.py status
~~~

如果模板位于默认的专业目录层次，可用 T30_ROOT 指向包含 TArchT30V1 和 TAsdT30V1 或 TAsdT30V2 的父目录。工具在相应目录的 sys24x64 下查找 acad.dwt。显式指定 DWT 路径优先。

**原生门窗样板**　用天正建筑新建一张毫米制 DWG。插入基点为 (0, 0, 0)，模型空间只保留一面从左向右、中心线位于 Y=0 且底标高为零的水平居中墙，以及墙上一扇普通门和一扇普通窗。用天正原生命令放置，保留独立图元。将 T30_OPENINGS 设为这张可信 DWG 的绝对路径。门扇铰链及开启方向取决于样板和墙方向，出图后应复核。已指定的样板若内容不符合要求，绘图会停止。

以下命令会新建文件。先确认 status 中 ready 为 true，mode 为 architecture，再执行建筑示例。

~~~powershell
& $py -I -B -X utf8 scripts\t30.py draw examples\architecture.json
~~~

每次生成独立目录。默认位置是用户主目录下的 AutoCAD-Drafts，其中包含输入、成图和核验记录。查看 native、warnings 和 reopened 确认原生对象数量、降级情况及重开结果。成功时仅清理本次未被修改、未被占用的阶段图。失败时保留已有阶段图，超时后先查看 CAD 窗口再决定是否重试。

## 可选的 MCP 接口

使用同一 Python 环境安装 `python -m pip install "mcp>=2.3,<3"`，将 [scripts/server_t30.py](scripts/server_t30.py) 注册为 stdio 服务。也可只用 CLI。下面是示例 TOML，路径按实际安装位置调整。

~~~toml
[mcp_servers.tianzheng]
command = 'C:\Skills\autocad-drafting\.venv\Scripts\python.exe'
args = ['-I', '-B', '-X', 'utf8', 'C:\Skills\autocad-drafting\scripts\server_t30.py']
tool_timeout_sec = 310
env = { T30_ROOT = 'C:\Tangent' }
~~~

- t30_preview 接收 spec 和可选的 discipline、mode。它返回推荐工具与计算几何。提交绘图时使用原始 spec。
- t30_status 只读取正在运行的 CAD 状态。
- t30_draw_architecture 和 t30_draw_structure 各自接收 spec 和可选的 mode。两者都会新建 DWG。若需要原生门窗，另给服务进程配置 T30_OPENINGS。

## 测试和许可

~~~sh
python -B -m unittest discover -s scripts -v
~~~

自动化测试覆盖离线几何、CLI、样板条件和文件保留逻辑。真实绘图依赖本地版本、模板、语言和命令预设。请先用独立样图检查，不要在命令运行中切换文档。

本项目是独立开发的社区工具，采用 [MIT 许可](LICENSE)。感谢 [TianZheng-ai-plugin](https://github.com/Yzm889/TianZheng-ai-plugin) 提供的早期工作流参考。公开版不依赖该项目运行，不附带 Autodesk 或天正软件、字体、图纸和专有模板。
