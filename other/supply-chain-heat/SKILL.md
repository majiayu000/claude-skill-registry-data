---
name: supply-chain-heat
description: 查询产业链或环节的放量倍数、热度分数、日变化及单日热度排行榜（fzt_supply_chain_heat，GET /fzt/data/supply-chain/heat）。支持 --level、--ranking true/false、--sort-by、--order 与 --all。
---

# 产业链热度、环节异动与排行榜

接口：`GET /fzt/data/supply-chain/heat`。在线文档：[《产业链热度、环节异动与排行榜》](https://ftai.chat/ftshare-gateway/doc/pages/qx6tmuu7.md)

## 1. 接口描述

| 项目 | 说明 |
|------|------|
| 接口名称 | 产业链热度、环节异动与排行榜（fzt_supply_chain_heat） |
| 外部接口 | `GET /fzt/data/supply-chain/heat` |
| 请求方式 | GET（query 参数） |
| 适用场景 | 查询全链或单个环节的放量倍数、热度分数和日变化，也可按交易日获取产业链排行榜。 |
| 套餐归属 | 进阶版 |
| 单次限量 | 分页；默认每页 50 条，最大 500 条 |

## 2. 请求参数

| 参数名 | 类型 | 是否必填 | 说明 |
|--------|------|----------|------|
| level | string | 否 | 统计维度：chain（默认）或 segment |
| ranking | boolean | 否 | 是否返回热榜：true 或 false（仅限全链单日查询） |
| chain_name | string | 否 | 产业链全名（区间必填，热榜禁传） |
| segment | string | 否 | 环节过滤（仅 level=segment） |
| trade_date | integer | 否 | 单个交易日（YYYYMMDD），与区间互斥 |
| start_date | integer | 否 | 区间首日（YYYYMMDD） |
| end_date | integer | 否 | 区间末日（YYYYMMDD） |
| category_name | string | 否 | 分类名过滤（仅热榜） |
| sort_by | string | 否 | 热榜排序指标：heat_score / heat_change / volume_ratio / up_pct |
| order | string | 否 | 热榜排序方向：desc（默认）或 asc |
| snapshot_date | integer | 否 | 图谱快照日（YYYYMMDD） |
| page | integer | 否 | 页码，从 1 开始，默认 1 |
| page_size | integer | 否 | 每页条数，取值 1～500，默认 50 |

## 3. 响应说明

外层固定为 `code` / `message` / `data`。`data` 为分页对象，包含 `pageNum`、`pageSize`、`total`、`pages`、`records`（部分接口另含 `snapshot_date` / `as_of_date`）。完整字段与数据样例请参考上方在线文档。

## 4. 调用方式

```bash
python <RUN_PY> supply-chain-heat --trade-date 20261214 --page-size 4

# 自动翻页合并全部 records
python <RUN_PY> supply-chain-heat --trade-date 20261214 --page-size 4 --all
```

> `<RUN_PY>` 为主 `SKILL.md` 同级的 `run.py` 绝对路径。

## 5. 注意事项

- `--ranking true` 仅支持全链单日查询，不接受 `--chain-name`、`--segment` 或日期区间。
- `--category-name`、`--sort-by`、`--order` 仅在热榜模式可用。
