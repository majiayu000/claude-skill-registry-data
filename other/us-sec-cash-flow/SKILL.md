---
name: us-sec-cash-flow
description: 查询美股 SEC 申报横向现金流量表（fzt_us_financials_cash_flow，GET /fzt/data/us-financials/cash-flow），覆盖 14 个可选财务指标。支持 --stock-code、--fiscal-year、--report-type、--basis、--fields、--page、--page-size 与 --all。
---

# 美股SEC现金流量表

接口：`GET /fzt/data/us-financials/cash-flow`。在线文档：[《美股SEC现金流量表》](https://ftai.chat/ftshare-gateway/doc/pages/2a8ibt1q.md)

## 1. 接口描述

| 项目 | 说明 |
|------|------|
| 接口名称 | 美股SEC现金流量表（fzt_us_financials_cash_flow） |
| 外部接口 | `GET /fzt/data/us-financials/cash-flow` |
| 请求方式 | GET（query 参数） |
| 适用场景 | 查询美股公司的经营、投资和筹资现金流，按报表横向返回 14 个可选财务指标。 |
| 套餐归属 | 免费版 |
| 单次限量 | 分页；默认每页 50 条，最大 500 条 |

## 2. 请求参数

| 参数名 | 类型 | 是否必填 | 说明 |
|--------|------|----------|------|
| stock_code | string | 否 | 单个美股代码，如 AAPL.US |
| fiscal_year | integer | 否 | 发行人财年（四位整数 1000～9999） |
| report_type | string | 否 | 报告类型：Q1 / Q2 / Q3 / FY |
| period_end | integer | 否 | 精确匹配实际期末（YYYYMMDD），与期末区间互斥 |
| basis | string | 否 | 口径：year / ytd（FY 仅 year，Q1～Q3 仅 ytd） |
| period_end_from | integer | 否 | 期末起日（YYYYMMDD），须与 --period-end-to 同传 |
| period_end_to | integer | 否 | 期末止日（YYYYMMDD），须与 --period-end-from 同传 |
| filed_through | integer | 否 | SEC 提交日截止（YYYYMMDD） |
| report_currency | string | 否 | 列报币种三位大写代码，如 USD |
| revision | string | 否 | 申报版本：latest（默认）或 all |
| fields | string | 否 | 逗号分隔的财务指标列名；省略返回全部指标 |
| page | integer | 否 | 页码，从 1 开始，默认 1 |
| page_size | integer | 否 | 每页条数，取值 1～500，默认 50 |

## 3. 响应说明

外层固定为 `code` / `message` / `data`。`data` 为分页对象，包含 `pageNum`、`pageSize`、`total`、`pages`、`records`（部分接口另含 `snapshot_date` / `as_of_date`）。完整字段与数据样例请参考上方在线文档。

## 4. 调用方式

```bash
python <RUN_PY> us-sec-cash-flow --stock-code AAPL.US --fiscal-year 2024 --basis ytd --fields operating_cash_flow,investing_cash_flow,financing_cash_flow,capital_expenditures --page-size 4

# 自动翻页合并全部 records
python <RUN_PY> us-sec-cash-flow --stock-code AAPL.US --fiscal-year 2024 --basis ytd --fields operating_cash_flow,investing_cash_flow,financing_cash_flow,capital_expenditures --page-size 4 --all
```

> `<RUN_PY>` 为主 `SKILL.md` 同级的 `run.py` 绝对路径。

## 5. 注意事项

- `--stock-code` 与 `--fiscal-year` 至少传一项。
- 不支持 `report_type=Q4`；Q1～Q3 使用财年累计 `ytd`。
- `--fields` 由服务端选列并始终保留公共字段。
