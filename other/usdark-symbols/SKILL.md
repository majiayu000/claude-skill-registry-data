---
name: usdark-symbols
description: 分页查询暗盘支持的标的目录（usdark_symbols，GET /api/v1/market/data/usdark/symbols）。用户问暗盘有哪些标的、按市场筛选暗盘标的、按代码前缀搜索，或查询标的上线日期与首末分钟行情时间时使用。支持 --page、--page-size、--market、--q 与 --all 自动翻页。
---

# 暗盘标的列表

接口：`GET /api/v1/market/data/usdark/symbols`。在线文档：[《暗盘标的列表》](https://ftai.chat/ftshare-gateway/doc/pages/rdjcadn9.md)

## 1. 接口描述

| 项目 | 说明 |
|------|------|
| 接口名称 | 暗盘标的列表（usdark_symbols） |
| 外部接口 | `GET /api/v1/market/data/usdark/symbols` |
| 请求方式 | GET（query 参数） |
| 适用场景 | 查询暗盘标的代码、中文简称、市场分类、上线日期及当前首末分钟行情时间 |
| 数据范围 | 最新标的目录快照；首末分钟时间按北京时间返回 |
| 单次限量 | 分页，`page_size` 默认 50、最大 200 |

## 2. 请求参数

| 参数名 | 类型 | 是否必填 | 描述 | 取值示例 | 备注 |
|--------|------|----------|------|----------|------|
| page | integer | 否 | 页码 | 1 | 从 1 开始，默认 1；超过总页数返回空 `items` |
| page_size | integer | 否 | 每页条数 | 50 | 默认 50，范围 1～200 |
| market | string | 否 | 市场分类 | EQUITY | `EQUITY` / `HK_EQUITY` / `KR_EQUITY` / `TW_EQUITY` / `CN_EQUITY` / `COMMODITY` / `FX` / `PREMARKET` |
| q | string | 否 | 代码前缀搜索 | AA | 按对外 `symbol` 前缀匹配，大小写不敏感 |

## 3. 响应说明

外层固定为 `code` / `message` / `data`。`data` 为分页对象，包含 `page`、`page_size`、`total_pages`、`total_items`、`items`；失败或无数据时可为 `null`。

`items` 元素：

| 字段名 | 类型 | 说明 |
|--------|------|------|
| symbol | string | 标的代码 |
| name_cn | string | 中文简称；缺失时为空字符串 |
| market | string | 市场分类 |
| onboard_date | string | 上线日期，北京时间自然日，格式 `YYYYMMDD` |
| has_data | boolean | 当前是否已有分钟行情 |
| first_bar | string / null | 首根分钟 K 开始时间，北京时间 `YYYYMMDD HH:MM` |
| last_bar | string / null | 末根分钟 K 开始时间，北京时间 `YYYYMMDD HH:MM` |

## 4. 调用方式

```bash
# 默认第一页，每页 50 条
python <RUN_PY> usdark-symbols

# 按市场和代码前缀过滤
python <RUN_PY> usdark-symbols --market EQUITY --q AA --page 1 --page-size 50

# 自动从第 1 页开始翻页并合并 items
python <RUN_PY> usdark-symbols --all
```

> `<RUN_PY>` 为主 `SKILL.md` 同级的 `run.py` 绝对路径。

## 5. 注意事项

- `--all` 忽略 `--page` 指定的起始页，始终从第 1 页请求，按 `total_pages` 翻页，并在原响应信封的 `data.items` 中合并全部记录。
- `--all` 遇到首页 `data=null` 时原样返回完整响应，不改写为空分页对象。
- `symbol` 为标的代码，例如 `AAPL`、`TENCENT`、`XAU`。
- `has_data=false` 时，`first_bar` 与 `last_bar` 均为 `null`。
