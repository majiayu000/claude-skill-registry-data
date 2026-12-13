---
name: futures-limit
description: "查询期货合约每日涨停价、跌停价。接口：GET /api/v1/market/data/futures/ft-limit。"
---

# 期货合约涨跌停价

接口：`GET /api/v1/market/data/futures/ft-limit`。在线文档：[《期货合约涨跌停价》](https://ftai.chat/ftshare-gateway/doc/pages/5nbz5zdb.md)

外部接口：`GET /api/v1/market/data/futures/ft-limit`。

支持源接口文档列出的查询参数，handler 将参数作为 query 发送，并以 JSON 原样输出响应。所有请求必须设置环境变量 `FTSHARE_API_KEY`；缺失凭据时不会发起请求。`exchange` 在未传 `futures_code` 时条件必填；`trade_date` 与 `start_date`+`end_date` 至少提供一组。

## 参数

| 参数 | 必填 | 说明 |
|---|---|---|
| `--futures-code` | 否 | 不带交易所后缀的合约代码，例如 `A2609`、`CU2608`；请求不区分大小写。CZCE 真实合约必须使用四位年份代码（如 `AP2612`），三位代码按非法代码处理。传入时可省略 `--exchange`。 |
| `--trade-date` | 否 | 单个交易日，格式 `YYYYMMDD`；不能与日期区间同时使用。 |
| `--start-date` | 否 | 开始交易日，格式 `YYYYMMDD`；须与 `end_date` 同时提供。 |
| `--end-date` | 否 | 结束交易日，格式 `YYYYMMDD`；须与 `start_date` 同时提供。 |
| `--cont` | 否 | 品种代码，例如 `CU`、`A`。 |
| `--exchange` | 条件必填 | 交易所代码：`SHFE`、`INE`、`CZCE`、`CFFEX`、`DCE`、`GFEX`。未传 `--futures-code` 时必填；传入时用于范围限制和交易所一致性校验。 |
| `--page` | 否 | 页码，从 `1` 开始，默认 `1`。 |
| `--page-size` | 否 | 每页条数，默认 `50`，最大 `200`。 |

## 返回

- 记录容器：`data.records`
- 分页字段：`pageNum`、`pageSize`、`total`、`pages`
- 记录字段：`trade_date`、`futures_code`、`futures_name`、`up_limit`、`down_limit`、`cont`、`exchange`
- `futures_code` 为不带交易所后缀的官网合约代码，大小写沿用对应交易所官网格式；CZCE 真实合约返回四位年份代码，交易所由 `exchange` 字段返回。`futures_name` 为合约名称。

## 调用示例

```bash
python <RUN_PY> futures-limit --futures-code A2609 --trade-date 20260721 --page 1 --page-size 5
```
