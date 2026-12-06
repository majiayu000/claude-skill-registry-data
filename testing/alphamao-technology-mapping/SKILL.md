---
name: technology-mapping
description: "Build auditable deep-tech lineage and commercialization maps (Graphviz Atlas + 16:9 slide swimlanes) verified via OpenAlex and Wikidata. 制作技术路线与商业化图谱，核对论文、团队、母体装置和公司间的来源关系，并支持全景海报与 16:9 汇报泳道双模态输出。"
---

# Technology Mapping

用可审计的节点、关系和来源构建技术源流与人物谱系图。**数据研究与视图渲染严格分离**：先形成唯一一份 canonical JSON，再按阅读媒介输出全景研究图（Graphviz Atlas）或 **16:9 演示汇报泳道图（Slide Swimlane Matrix）**；绝不为 VC、师承、中国视图或 PPT 页面维护多套重复事实。

## 交付物

1. `[topic].techmap.json`：唯一 canonical graph data（含 `sources`、`eras`、`groups`、`nodes`、`edges`、`views`）；
2. **全景研究图（Atlas 模式）**：`[topic].[view].svg` + `[topic].[view].qa.png`（由 `scripts/render_techmap.py` 驱动 Graphviz `dot` 生成，适合独立深度报告与放大查阅）；
3. **16:9 汇报泳道图（Slide 模式，PPT 适配首选）**：`[topic].[view].slide.svg` + `[topic].[view].slide.qa.png`（由 `scripts/render_techmap_slide.py` 驱动 `matplotlib` 按麦肯锡风格 A 渲染，横轴技术路线/派系、纵轴代际层级、跨列传承转内联标注以消除交叉乱线，并支持 `--groups` 拆页渐进展开）；
4. `[topic].report.md`：节点与边来源表、双轴置信度、物理/技术机制联系、商业化阶段与未决问题。

禁止 HTML/PyVis、Obsidian Canvas 或每个 view 单独复制一份节点/边数据。PNG 用于视觉冷读 QA（或在 `python-pptx` 中按 300 DPI 无损嵌入），不替代 SVG 正式存档。

## 两条独立轴

每条 edge 必须同时有：

- `relation_strength`: `tier1 | tier2 | tier3`，回答“这种关系在技术传承上有多直接”；
- `evidence_confidence`: `{level, score, source_refs}`，回答“这条关系的证据有多充分”。

二者不能互相代替。Tier 1 关系也可能证据不足；高可信的普通引用仍是 Tier 3，不渲染。禁止使用含义不明的顶层 `confidence` 字段。节点同样必须有独立 `evidence_confidence`；无 `source_refs` 的节点或边不得进入 canonical graph。

## 三类知识传承载体（突破单一博导局限）

硬科技（核聚变、航空航天、半导体、机器人等）不能只查博士论文导师，逆向溯源必须同时覆盖三类真实传承载体：

1. **学术师承（`mentorship`）**：博导/硕导、博后 PI、核心合著奠基论文；
2. **大科学工程与母体实验室（`lab` / `employed` / `spun_off`）**：国家级科研院所、大科学装置总师/分系统负责人成建制溢出（硬科技工程能力最核心的来源）；
3. **产学研特区与连续创业（`founded` / `derived`）**：高校联合实验室孵化、产业龙头分拆或跨领域技术迁移。

## 标准流程

### 1. 领域适应与物理/底层机制锚定

先明确底层第一性原理如何分化出各条技术路线（例如核聚变中劳森三乘积 $n \cdot T \cdot \tau$ 如何分化出拼高 $n$ 的惯性/Z箍缩与拼长 $\tau$ 的磁约束），将物理机制写入 `groups[].mechanism`，使图谱不仅展示“谁认识谁”，更解释“为什么分成这些派系”。项目差异放入 `profiles/*.json`（data-only profile）。

### 2. 多源逆向溯源（Wikidata + OpenAlex + 一手机构核验）

- **结构化学术与师承查询**：联合使用 `scripts/academic_lookup.py`（OpenAlex 作者机构、代表方向、被引统计 + Wikidata P184 博导查询）与 `scripts/wikidata_client.py`：
  ```powershell
  python -X utf8 scripts\academic_lookup.py "Dennis Whyte" --inst MIT --topic fusion
  ```
- 状态契约：`found | not_found | network_error | http_error | invalid_response` 严格区分；`not_found` 仅代表该库无记录，绝不写成“无导师/孤儿”，须继续核查高校院所官网、官方传记、招股书/公告与深度访谈，将孤儿率压到最低。

### 3. Canonical Data 构建与剪枝

读取 `references/data_schema.md`，复制 `assets/techmap_data_template.json`。
- 内置视图：`overview`、`vc`、`genealogy`、`china`（也可在 `views` 中扩展自定义汇报切片视图，仅通过 `include_profiles` 过滤，不复制事实）。
- `groups` 按技术路线或学派源流组织；建议配置顶层 `eras`（如奠基期 → 母体大装置期 → 商业化衍生期）并为节点标注 `era`，使 Atlas 与 Slide 渲染器自动实现纵向代际对齐。
- Tier 1/2 可渲染，Tier 3 留档备查自动排除；引用、同校不同组、共同投资方等弱关联严禁冒充技术传承。

### 4. 双模态渲染与视觉冷读 QA

1. **全景研究图（Atlas SVG/PNG）**：
   ```powershell
   python -X utf8 scripts\render_techmap.py <topic.techmap.json> `
     --view overview `
     --output-svg <topic.overview.svg> `
     --qa-png <topic.overview.qa.png>
   ```
2. **16:9 汇报泳道图（Slide SVG/PNG，适配 PPT）**：
   ```powershell
   python -X utf8 scripts\render_techmap_slide.py <topic.techmap.json> `
     --view china `
     --groups swip,asipp,tsinghua_ustc,caep,independent `
     --output-svg <topic.china.slide.svg> `
     --qa-png <topic.china.slide.qa.png>
   ```
   *(单页超过 5–6 列或单格超过 3 张卡片时，用 `--groups` 拆分为 2 张同底泳道页渐进展开，严禁把 40 个节点硬塞进一页 16:9 幻灯片。)*

冷读 QA PNG：核查上下游代际顺序、字号可读性（PPT 上屏不得缩成蚁字）、卡片是否溢出或遮挡、跨派系汇入标注是否准确。

## 验证

```powershell
python -X utf8 -m pytest scripts\test_technology_mapping_contract.py -q
```

## 参考

- `references/data_schema.md`：canonical schema、可选 `eras`/`sources` 与 views；
- `references/connection_strength.md`：三级关系强度判定；
- `references/visual_spec.md`：Atlas（Graphviz）与 Slide（16:9 泳道）双模态视觉规范；
- `references/vc_framework.md`：VC 技术深度、源流独立性与风险信号框架；
- `profiles/magnetic-confinement-fusion.json` & `profiles/fusion-energy-full.json`：领域配置示例。
