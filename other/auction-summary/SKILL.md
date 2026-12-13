---
name: auction-summary
description: 查询指定交易日的竞价汇总（auction_summary，GET /api/v2/market/data/auction-summary）。用户问某日集合竞价成交额、前一交易日集合竞价成交额、全市场收盘涨跌家数或前一交易日沪深 A 股成交额时使用。支持 --trade-date（兼容 --trade_date）；单日一条记录，无分页。
---

# 竞价汇总

接口：`GET /api/v2/market/data/auction-summary`。

## 1. 接口描述

| 项目 | 说明 |
|------|------|
| 接口名称 | 竞价汇总（auction_summary） |
| 外部接口 | `GET /api/v2/market/data/auction-summary` |
| 请求方式 | GET |
| 适用场景 | 查询单个交易日的集合竞价成交额、收盘涨跌家数及前一交易日对照数据 |
| 数据范围 | 2020-01-02 起，按交易日查询 |
| 单次限量 | 单个交易日返回一行宽表，无分页 |

## 2. 请求参数

| 参数名 | 类型 | 是否必填 | 描述 | 取值示例 | 备注 |
|--------|------|----------|------|----------|------|
| trade_date | string | 是 | 交易日期 | 20261203 | `YYYYMMDD` 或 `YYYY-MM-DD`；最早 `20200102`；缺失或格式非法返回参数错误 |

## 3. 响应说明

外层固定为 `code` / `message` / `data`；`data` 为单个交易日汇总对象，无数据时为 `null`。

`data` 对象：

| 字段名 | 类型 | 说明 |
|--------|------|------|
| trade_date | string | 交易日 `YYYYMMDD` |
| auction_turnover | string / null | 当日集合竞价成交额，单位千元 |
| prev_auction_turnover | string / null | 前一交易日集合竞价成交额，单位千元 |
| up_count | integer / null | 当日收盘上涨家数 |
| down_count | integer / null | 当日收盘下跌家数 |
| prev_up_count | integer / null | 前一交易日收盘上涨家数 |
| prev_down_count | integer / null | 前一交易日收盘下跌家数 |
| prev_turnover | string / null | 前一交易日沪深 A 股成交额，单位千元 |

## 4. 调用方式

```bash
python <RUN_PY> auction-summary --trade-date 20261203

# 下划线参数名同样可用
python <RUN_PY> auction-summary --trade_date 2026-12-03
```

> `<RUN_PY>` 为主 `SKILL.md` 同级的 `run.py` 绝对路径。

## 5. 注意事项

- 非交易日、未来日期、早于 2020-01-02 或当日数据尚未生成时，返回 `200` 且 `data` 为 `null`；命令行工具原样输出完整信封。
- 金额字段单位为千元，例如 `16916334.6336` 表示约 169.16 亿元。
- 涨跌家数统计全市场收盘涨跌家数，含北交所；沪深成交额只统计沪深 A 股。
- 当日基础行情未就绪仅使当日 `up_count`、`down_count` 为 `null`；前一交易日字段不必然为 `null`。竞价成交额在集合竞价结束后可查。
