---
name: oil-slide
description: 创建有设计感的演示文稿与图文卡片（16:9/3:4/9:16/1:1），覆盖品牌调研、视觉生图、HTML 核验、旧 PPT 翻新与按需原生 PPTX 交付。当用户要求制作汇报、答辩、课件、口播配图、发布会、小红书图文或翻新旧 PPT 时使用；不用于官网、普通文档或就地修补原 PPTX 母版。
license: MIT
compatibility: 主流程与提示词编译可在任意宿主运行；参考图预处理、坐标量测、壳组装与原生 PPTX 构建需 Python 3.10+（Pillow、python-pptx，HTML→PPTX 与渲染核验需 Playwright/Chromium）；生图优先使用宿主生图工具或随附脚本 scripts/oiloil-image.mjs（需 Node.js 22+）；PPTX 视觉核验优先 LibreOffice（soffice），macOS 可回退 Keynote + pdftoppm。
metadata:
  version: "0.10.0"
---

# Oil Slide (`oil-slide`)

先调研真实品牌与事实，再按默认两段式节奏先出「风格统一、版式各异」的视觉设计稿（支持 `16:9` 默认横屏、`3:4`、`9:16`、`1:1`）获确认，随后经「像素骨架量测 → 壳组装 HTML 核验 → 按需原生 `.pptx` 编译」完成交付。

## 画幅比例与尺寸速查

社交图文帖子、手机竖屏阅读与小红书图文选 `3:4`；常规演示与投影默认 `16:9`。若用户做小红书或手机竖屏卡片却口头说「4:3」，默认按竖屏 `3:4` 处理并简短确认（明确要求横屏 `4:3` 除外）；`3:4` 默认走「只要图片」导出 `dist/images/`，仅在用户要求可编辑或二创时再转「可编辑 HTML / PPTX」。

| 画幅比例 | 画布像素 | 生图尺寸 | PPTX 尺寸 |
| --- | --- | --- | --- |
| 16:9 | 1920×1080 | `1536x864` 或 `1536x1024` | 13.33×7.5 英寸 |
| 3:4 | 1080×1440 | `1104x1472`（标准 3:4，同属 1K 档位） | 7.5×10 英寸 |
| 9:16 | 1080×1920 | `864x1536` | 7.5×13.33 英寸 |
| 1:1 | 1440×1440 | `1024x1024` | 10×10 英寸 |

## 模式与开始前门禁

| 模式 | 执行路径 | 停止点 |
| --- | --- | --- |
| 默认两段式（推荐） | 步骤 1–3 → 确认交付方式 → 只要图片或步骤 4–6 | 交付 1K 组图与 2×2 总览后确认交付方式 |
| 只要图片（`3:4` / `9:16` / `1:1` 默认推荐） | 步骤 1–3 → 确认 → `export_images.py` | 导出画布分辨率 `dist/images/01..NN.png` 与 `dist/images.zip` 即止 |
| 一步到位全交付 | 步骤 1 → 6 | 交付组图、HTML、`.pptx` 与并排核验图 |
| 仅网页演示 | 步骤 1–5（`--skip-pptx`） | 通过 HTML 核验即止，不编译 `.pptx` |
| 仅提示词 / 单页改稿 | 输出提示词包或重绘指定页 | 交付提示词包或单页复验通过即止 |

### 门禁 1：生图前反问（先问场合）
- 需求宽泛且缺失「**用在什么场合**（课堂汇报或答辩 / 教学课件 / 口播视频配图 / 工作汇报 / 发布或演讲）/ 受众与目的 / 页数或重点 / 视觉气质或必含图片」中 ≥2 项时，严禁先出图；提 **2–3 个短问题（硬上限 3 题**，推荐项放首位并允许自由补充）后立即停止继续执行。

- 直接问场合，不让用户理解「演讲型 / 传阅型」术语：口播视频和现场演讲少字、靠画面讲；课堂汇报、课件和工作汇报信息完整、发出去不讲也能看懂。需求明确或用户说「直接做 / 你来定」时直接推进；整套最多反问 1 轮。

- **先查再问**：主题是具体人、组合、产品、公司、作品或缩写时，先搜 1–2 次再问；含义明确就直接确认「我查到 X 是……，按这个来做？」，只有真的存在多义才列选项，绝不编造未查到的选项。

### 门禁 2：品牌先行（硬性门禁）与大纲确认
- 未指定现成风格参考时，严禁凭空编造风格；涉及真实产品、品牌、公司、开源仓库或人物（含用户自己的产品）时，出任何封面候选前必须完成三件事：(a) 截取官网或仓库 README 实屏（`<deck>/assets/brand/homepage.png`）；(b) 采集官方 Logo/吉祥物与真实品牌色；(c) 用 `scripts/brand_ref.py` 生成 `<deck>/assets/brand/brand-ref.png` 与 `logo-4x.png`。

- **每个封面候选都必须带上品牌**：以真实品牌色作强调色或底色，将品牌吉祥物/Logo 作为参考图传入并写明角色；三个候选的区别在**图像媒介和视觉点子**，绝不在「是否用品牌」；有品牌吉祥物时默认作整套主角。

- 调研完成后先输出精简大纲（含每页结论、构图思路与预计张数），待确认后再出图；用户明确说「直接出图 / 一步到位」时可跳过大纲停顿，但品牌先行三步不可跳过。

### 门禁 3：真实素材优先与旧 PPT 翻新
- 优先把官网实图、用户截图或照片直接入画（氛围融合或净槽位原图直贴），不用占位框替代；翻新已有 `.pptx` 时先运行 `scripts/extract_pptx.py` 拆出文字、表格、备注与嵌入式原图到 `<deck>/assets/media/` 复用。

- **讲具体对象先认人认物**：人物、组合、品牌、学校、城市、活动类演示，封面和重点页须用真实标识、照片或代表作；素材太小、太乱或合照时，用图生图提取单人、放大或换干净背景，严格保持相貌一致。不画真人的脸、不重画 logo；找不到真拍可用背影、剪影、现场或物件。

- 单页多方向探索的落选图与历史版本保留在工作区独立目录随时复用；严禁将 AI 图称作「真拍/馆藏原图」，未核实的一手数字须标「待核/示例」。

### 门禁 4：生图工具选择、余额停手与大稿分批
- 出图前静默运行 `node <skill>/scripts/oiloil-image.mjs pref` 读偏好，并确认宿主是否有原生生图工具。偏好为 `host` 用宿主工具；为 `oiloil` 且已登录用随附脚本（未登录或余额不足时改用宿主工具并提醒一次，不改偏好）。

- 偏好未设置且两种都可用时，在确认大纲或方向时顺带问一次，将「Oil Slide 生图（推荐）：尺寸与参考图专调、风格稳定、多渠道自动切换，4 积分/张，新号送 100」放首位、「宿主自带：不耗 Oil Slide 积分但风格较易走样」放次位；选定后运行 `pref set host|oiloil` 记住，仅一种可用则直接用，用户说「你定」默认宿主工具，两者皆无转「仅提示词」。

- 登录命令 `node <skill>/scripts/oiloil-image.mjs login`，余额与充值在 https://slide.oiloil.org/credits ；批量生图前说明预计张数与费用。**脚本返回退出码 4（余额不足）时立即停止后续批量生图，不连续盲打剩余页**；**超过 15 页的正式稿件分批出图与分批还原（每批 6–8 页确认推进）**，避免单次盲跑耗时过长。`<python>` 指 Python 3.10+。

## 五条核心设计原则

1. **视觉世界 + 克制三角色配色 + 母图派生**：严禁套用单一默认画风；先锁定本套 `style_dna`：**1 个统一底材色（60%–75%，写清冷暖色温）+ 1 套主墨色/中性灰阶（20%–30%）+ 1 个强调色（5%–10%）**，同时写清排字方式和**能画东西的图像媒介**（摄影、插画、立体物件或实拍截图）。

   - 定稿 `s1.png` 是本套母图，`s2..sN` 以它作图 1 派生，并显式写明「图 1 是母图：保留世界、主角、画法与配色；文字、版面与构图完全重设计，本页换〈镜头〉」（镜头按页切换，见 [画风方向](references/art-directions.md)）。
   - 封面背景有结构（柔光、渐变、网格、纸纹）时，另用图生图提取空白底图 `bg-plate.png` 作图 2；核心叙事页绝不降级成空白纸加文字。

2. **有视觉主角 + 按场合定节奏**：现场演讲/展示型让插画、物理隐喻、场景或真实界面占主角位，相邻页换构图重心；传阅/咨询数据型允许固定顶栏、完整结论句 Action Title 与底部来源栏，用精密图表、表格、流程图做主角。

3. **先是一页 PPT，再谈风格**：每页先有清晰标题区、内容区与页眉页脚，文字对齐规整，画风按受众选。每页只讲一件事、一个视觉主角；默认在开放画布底面直接排字，靠对齐、字阶、节奏留白与细线组织信息，容器框仅在需要明确信息分组时有目的地使用。在不同版式原型间按内容切换构图，避免反复落回单一模板壳；数据页不同时放图表和表格（版式原型、留白分档与容器纪律见 [品牌实测与构图规则](references/brand-and-canvas.md)）。

   - **代码测试**：每页都要有只有生图才做得出来的具体画面；仅靠标题、几行字和灰白圆角卡片就能用代码五分钟排出来的页面不合格。

4. **边距与统一字阶**：演讲/画册型外边距守住 `5%–8%`，传阅/数据型可用 `3.5%–5%`；演讲型大标占画布高 `6.5%–12.5%`，传阅型 Action Title 约 `4%–6%`；全套统一同一字体家族，禁廉价毛笔书法体（书法/古籍展除外）。

5. **正向 6 段 Brief、固定设计基线与忠实还原**：用正向中文 6 段结构写提示词，每页以固定【设计基线】收口（见 [提示词编译与生图纪律](references/prompt-compiler.md)）。阶段一 `s1..sN.png` 必须是含标题与完整版式的整页设计稿，文字清单禁写 `｜` 与标题末尾多余标点；阶段二 HTML 严禁嵌入带字参考图，忠实还原体量与文案（演讲正文 `26–36px`，传阅正文/表格 `17–24px`，图注 `13–16px`）。

## 主流程

### 1. 并行调研与品牌参考卡（品牌先行）
按需并行跑 4 轨调研（详见 [品牌实测与构图规则](references/brand-and-canvas.md)）：`brand_audit`、`product_facts`、`benchmarks_cases`、`file_analysis`。涉及真实产品、品牌、公司、仓库或人物时，出封面候选前必须完成官网实屏截图、Logo/吉祥物采集与品牌参考卡：
```text
<python> scripts/brand_ref.py --logo <logo.svg|png> --name "<品牌名>" --colors "#HEX:用途,..." --out-card assets/brand/brand-ref.png --out-logo-png assets/brand/logo-4x.png
```

### 2–3. 定调 `style_dna`、1K 并行出图与交付选择
按 [提示词编译与生图纪律](references/prompt-compiler.md) 写 6 段提示词，按画幅表尺寸出图（宿主工具或 `node scripts/oiloil-image.mjs image ...`）：

- **无风格参考先做封面多方向探索（推荐）**：针对封面 `s1` 生成 2–3 个**媒介、构图重心与视觉点子真正不同**的方向并排对比，选中再展开整套。有品牌时每个候选都带品牌色与品牌吉祥物/Logo；方向从 [画风方向](references/art-directions.md) 挑，禁毛毡玩偶、彩绘陶瓷小人或怀旧做旧手工。

- **批量派生与总览检查**：确认 `s1.png` 后，以 `s1.png` 作图 1（+ `bg-plate.png` 作图 2）和一致的 `style_dna` 并行出后续页（每批 ≤4 路；超过 15 页分批推进）；用 `prepare_plate.py stitch` 拼 2×2 总览，核查风格统一、版式多样性与代码测试，两段式在此停下确认交付方式。

- **交付选择（进入阶段二前）**：
  - **「只要图片」**（`3:4`、`9:16`、`1:1` 默认推荐）：按画布分辨率导出 `dist/images/01..NN.png` 与 `dist/images.zip` 即止：
    ```text
    <python> scripts/export_images.py --deck . --ratio 3:4 --json
    ```
  - **「还原成可编辑网页 / PPTX」**（`16:9` 默认推荐，`3:4` 等竖屏仅在用户要求可编辑或二创时进入）：有可用无头浏览器时进入步骤 4–6；若宿主实测无法启动无头 Chromium，直接走 `html_to_pptx.py --from-manifest` 无浏览器直出原生 `.pptx` 回退路径（保留阶段一素材，详见 [HTML 还原与原生 PPTX 交付](references/restore-and-pptx.md)）。之后随时可从同一批设计稿启动还原。

### 4. 逐页看清原图、像素量测与四路素材路由
写 HTML 前**必须先逐张分批看清 `s1..sN.png` 原图**（禁看 2×2 缩略图盲写），再运行 `measure_slide_layout.py`（`<0.5s`）量出底色与画布像素坐标，按四路路由准备素材（详见 [HTML 还原与原生 PPTX 交付](references/restore-and-pptx.md)）：

| 路径 | 视觉元素 | 标准做法 |
| --- | --- | --- |
| 路径 1 | 满版氛围/光影/油膜/纸纹底图（`clean_backdrop_plate`） | 优先复用 `bg-plate.png` 注入 `bg_image`；个别页背景不同再按页出无字净板 |
| 路径 2（默认） | 设计稿里画出来的物件：插画、角色、图标、立体物件、贴纸、微缩界面 | 每页一次图生图：`asset_sheet.py prompt` + `--ref sN.png` `--background transparent` 出网格图，再用 `asset_sheet.py slice` 切单个透明 PNG；不直接从设计稿硬裁 |
| 路径 3 | 照片、截图、地图等须保持原样像素的图像 | `crop_asset.py` 本地裁切（禁裁带多行可读正文的卡片） |
| 路径 4 | 可编辑文字、表格与清晰几何图表/流程框 | 原生 HTML / CSS / SVG（不整页截图） |

- **裁切边界与出血贴边硬约束**：纯色画布优先用不透明裁切（`crop_asset.py --remove-bg none`，需柔边时加 `--fade-edge ... --matte-bg "#HEX"` 防 PPTX 阴影色边），裁切前去净参考线与残字；原图触及画布边缘被截断的主体素材，必须用 `top:0`/`bottom:0`/`left:0`/`right:0` 贴死对应画布边或收进显式相框，禁止悬浮露出硬切刀口。

### 5–6. 多文件分片组装 HTML、核验与按需原生 `.pptx`
**推荐先按页拆分为多文件，再由 `deck_shell.py` 确定性合并为 `web/index.html`**（避免长输出截断，并自动做 `.slide[data-slide="N"]` CSS 作用域隔离）；若宿主实测无法启动无头 Chromium，改走 `html_to_pptx.py --from-manifest` 无浏览器直出原生 `.pptx` 回退路径（保留阶段一素材，详见 [HTML 还原与原生 PPTX 交付](references/restore-and-pptx.md)）：

1. 写 `web/theme.json`（锁定 `title`、`ratio`、`font_style`、`bg`、`bg_image`、`ink`、`accent`、`motion` 与跨页共享的 `global_css`）；

2. 按页写 `web/slides/s01.html` … `web/slides/sNN.html`（4 页及以上且宿主支持并行子 Agent 时按页并行生成，每落盘一页即可跑 `deck_shell.py` 提前预览；单页改稿直接改 `web/slides/sNN.html`，不翻编译后的 `web/index.html`）；

3. 用 `deck_shell.py` 组装（默认 `motion: "none"` 静态；要动画才设 `"refined"|"cinematic"`），再用 `verify_deck.py --skip-pptx` 核验（单页改稿可加 `--slides 4` 增量复验）；仅在需要 `.pptx` 时编译并核验：

```text
<python> scripts/deck_shell.py --slides-dir web/slides --theme web/theme.json --ratio 16:9 --out web/index.html --json
<python> scripts/verify_deck.py --html web/index.html --ref-dir assets/reference --out-dir verify --skip-pptx --json
<python> scripts/verify_deck.py --html web/index.html --ref-dir assets/reference --out-dir verify --skip-pptx --slides 4 --json
<python> scripts/html_to_pptx.py --html web/index.html --out dist/deck.pptx --audit
<python> scripts/verify_deck.py --html web/index.html --pptx dist/deck.pptx --ref-dir assets/reference --out-dir verify --json
```

只要 `verify_deck.py` 返回 `verification_ok: false` 即**未完成**，须按报错修完复验：

- **背景偏色或丢失肌理（`background-mismatch`）**：用 `bg-plate.png` 或生成无字净板作 `bg_image`。
- **出血插画悬空（`floating-bleed-cutout`）**：按报错提示用 `top:0`/`bottom:0`/`left:0`/`right:0` 将硬切边贴死画布对应边缘，或重抽完整无裁断素材。
- **标题偏小或过细（`headline-scale`）**：按 `measure_slide_layout.py` 实测字号与 `800–900` 粗字重还原。
- **多出原稿没有的文字（`extra-text`）**：严格只保留设计稿与 `prompts/sN.txt` 中的文案。
- **PPTX 丢图（`pptx-missing-image`）**：检查对应页 `<img>` 路径与尺寸，重跑 `html_to_pptx.py` 并核验 `<p:pic>` 数量一致；大标与 KPI 避免负字距粘连，图表比例与文案口径须一致（细则见 [HTML 还原与原生 PPTX 交付](references/restore-and-pptx.md)）。

## 随附脚本入口

### 调研、生图与素材准备

| 脚本 | 用途 |
| --- | --- |
| [brand_ref.py](scripts/brand_ref.py) | 生成透明 Logo（深浅双版）与 `1280×720` 品牌参考卡 |
| [extract_pptx.py](scripts/extract_pptx.py) | 拆解已有 `.pptx` 的文字、表格、演讲备注与去重嵌入图 |
| [oiloil-image.mjs](scripts/oiloil-image.mjs) | 可选生图 CLI（Node 22+ 零依赖，支持 `--size`/`--ref`/`--background transparent`） |
| [prepare_plate.py](scripts/prepare_plate.py) | 压缩 >2 MiB 参考图（`prepare-ref`）、提取无构图色卡（`style-swatch`）与拼总览图（`stitch`） |
| [asset_sheet.py](scripts/asset_sheet.py) | 图生图素材：生成物件网格提示词（`prompt`）并切为透明 PNG（`slice`） |
| [crop_asset.py](scripts/crop_asset.py) | 本地坐标裁切（仅限照片/截图/地图；返回 `bleed_edges`/`anchor_css`） |

### 还原、核验、导出与工作区连接

| 脚本 | 用途 |
| --- | --- |
| [measure_slide_layout.py](scripts/measure_slide_layout.py) | 吸色、底图纹理判定与画布像素坐标骨架量测（16:9 / 3:4 / 9:16 / 1:1） |
| [deck_shell.py](scripts/deck_shell.py) | 确定性组装无缝 HTML 舞台（16:9 / 3:4 / 9:16 / 1:1） |
| [html_to_pptx.py](scripts/html_to_pptx.py) | HTML→原生 `.pptx` 编译器（0.5 pt/px，自动设尺寸与锁定 `<p:bg>`） |
| [verify_deck.py](scripts/verify_deck.py) | `--skip-pptx` 快速 HTML 核验、`--slides` 增量核验与 HTML/PPTX 对比 |
| [export_images.py](scripts/export_images.py) | 校验画幅与分辨率，导出 `dist/images/01..NN.png` 与 `dist/images.zip` |
| [render_gradient.py](scripts/render_gradient.py) | 无色带平滑渐变底图生成（可选） |
| [oiloil-connect.mjs](scripts/oiloil-connect.mjs) | 工作区文件夹连接器与本地 MCP stdio 服务（Node 22+ 零依赖） |

## 连接工作区（CLI 与 MCP stdio）

使用 `scripts/oiloil-connect.mjs`（Node 22+ 零依赖，复用 `oiloil-image.mjs login` 凭据）可将本机文件夹作为工作区连接到网页工作台（仅出站长轮询，不监听本地端口；自动跳过 `.git`、`node_modules`、`.env*` 与密钥文件，单文件上限 25 MB）：

```bash
npx -y github:oil-oil/oil-slide connect .   # 或 node <skill>/scripts/oiloil-connect.mjs connect <folder>
```

也可通过 `--mcp-stdio` 作为本地 MCP 服务运行（暴露 `oil_list_files`、`oil_read_file`、`oil_write_file`、`oil_delete_file`、`oil_move_file` 五个工具），供 Claude Code 或 Cursor 直接调用：

```json
{
  "mcpServers": {
    "oil-slide-folder": {
      "command": "node",
      "args": [
        "<skill>/scripts/oiloil-connect.mjs",
        "connect",
        "/path/to/workspace",
        "--mcp-stdio"
      ]
    }
  }
}
```
