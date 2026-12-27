---
name: lof-candlesticks
description: 查询单只 LOF 历史日/周/月/年 K 线（lof_candlesticks，GET /api/v1/market/data/lof-candlesticks）。用户问某只 LOF 的日/周/月/年 K 线、开高低收、前/后复权时使用。必填 --symbol、--interval-unit、--since-ts-millis、--until-ts-millis；可选 --adjust-kind、--limit。
---

# LOFK线

接口：`GET /api/v1/market/data/lof-candlesticks`。在线文档：[《LOFK线》](https://ftai.chat/ftshare-gateway/doc/pages/shq99pr9.md)

## 1. 接口描述

| 项目 | 说明 |
|------|------|
| 接口名称 | LOFK线（lof_candlesticks） |
| 外部接口 | `GET /api/v1/market/data/lof-candlesticks` |
| 请求方式 | GET（query 参数） |
| 适用场景 | 获取单只 LOF 的历史日、周、月、年 K 线（开高低收、成交量、成交额），支持前复权/后复权/不复权 |
| 数据范围 | 历史 K 线覆盖最早可用交易日至最新交易日 |
| 单次限量 | 无分页；由 `limit` 控制返回条数；`since_ts_millis`/`until_ts_millis` 时间跨度不超过 12 个自然月 |

## 2. 请求参数

| 参数名 | 类型 | 是否必填 | 描述 | 取值示例 | 备注 |
|--------|------|----------|------|----------|------|
| symbol | string | 是 | LOF 代码 | `161725.SZ` | 仅接受 LOF：沪市 `501`、`502` 开头及 `506000`–`506099`，深市 `160000`–`169999`；支持 `.SH`/`.SZ`、`.XSHG`/`.XSHE` 后缀及可推断交易所的六码裸代码 |
| interval_unit | string | 是 | 周期单位 | `day` | `day` / `week` / `month` / `year`，大小写不敏感；传入 `minute` 返回参数错误 |
| adjust_kind | string | 否 | 复权类型 | `forward` | `none`（默认，不复权）/ `forward`（前复权）/ `backward`（后复权），小写 |
| since_ts_millis | int | 是 | 开始时间戳（毫秒） | `1782748800000` | 不得晚于 `until_ts_millis`，跨度不超过 12 个自然月 |
| until_ts_millis | int | 是 | 结束时间戳（毫秒） | `1785427200000` | 与开始时间跨度不超过 12 个自然月 |
| limit | int | 否 | 返回条数上限 | `5` | 返回范围内最新的 N 根；不传时返回范围内全部数据 |

## 3. 响应说明

外层固定为 `code`（成功 200）/ `message`（成功 `success`）/ `data`（失败时为 `null`）。`data` 为按时间升序排列的 K 线数组，无数据时为空数组。

| 字段名 | 类型 | 说明 |
|--------|------|------|
| open | string | 开盘价，单位元 |
| high | string | 最高价，单位元 |
| low | string | 最低价，单位元 |
| close | string | 收盘价，单位元 |
| ts_millis | integer | 收盘时间戳，单位毫秒 |
| ts_millis_open | integer | 开盘时间戳，单位毫秒 |
| turnover | string | 成交额，单位元 |
| volume | integer | 成交量 |

## 4. 调用方式

```bash
python <RUN_PY> lof-candlesticks --symbol 161725.SZ --interval-unit day --since-ts-millis 1782748800000 --until-ts-millis 1785427200000 --limit 5
python <RUN_PY> lof-candlesticks --symbol 501018.SH --interval-unit week --adjust-kind forward --since-ts-millis 1782748800000 --until-ts-millis 1785427200000
```

> `<RUN_PY>` 为主 `SKILL.md` 同级的 `run.py` 绝对路径。

## 5. 注意事项

- `symbol`、`interval_unit`、`since_ts_millis`、`until_ts_millis` 必填。
- 仅接受 LOF 标的；传入股票、ETF、可转债、指数等其他类别时返回参数错误。
- `interval_unit` 仅支持 `day`、`week`、`month`、`year`，不支持分钟 K 线。
- 返回结果按时间升序排列；传入 `limit` 时返回范围内最新 N 根。
- `since_ts_millis` 不得晚于 `until_ts_millis`；跨度超过 12 个自然月时需分段调用。
- 价格与成交额在 JSON 中为字符串，`volume`、时间戳为整数。
