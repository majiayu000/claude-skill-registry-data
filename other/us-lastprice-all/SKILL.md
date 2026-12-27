---
name: us-lastprice-all
description: 查询全部美股标的最新价，返回通过公开渠道获取的数据（us_lastprice_all，GET /api/v1/market/data/us-lastprice/all）。用户问美股全市场最新价、全部美股最新价快照、美股标的最新价时使用。无入参、无分页，原样输出按标的代码升序排列的行情数组。
---

# 美股最新价全市场行情

接口：`GET /api/v1/market/data/us-lastprice/all`。在线文档：[《美股最新价全市场行情》](https://ftai.chat/ftshare-gateway/doc/pages/s346juox.md)

## 1. 接口描述

| 项目 | 说明 |
|------|------|
| 接口名称 | 美股最新价全市场行情（us_lastprice_all） |
| 外部接口 | `GET /api/v1/market/data/us-lastprice/all` |
| 请求方式 | GET（无 query 参数） |
| 适用场景 | 查询全部美股标的最新价，数据通过公开渠道获取 |
| 数据范围 | 最新交易日快照，无历史时间维度；非交易日请求返回最近交易日的数据 |
| 单次限量 | 无入参，无分页，一次返回最新交易日全部标的；每个标的最多一条 |

## 2. 请求参数

无。

## 3. 响应说明

外层固定为 `code` / `message` / `data`，`data` 为按标的代码升序排列的行情数组，无数据时为空数组。

`data` 数组：

| 字段名 | 类型 | 说明 |
|--------|------|------|
| symbol | string | 美股代码；无法解析为美股代码时返回原始数字标识的十进制字符串 |
| ts_millis | integer | 行情快照时间，Unix 毫秒时间戳 |
| last_price | string | 最新成交价，字符串形式，固定保留四位小数 |

## 4. 调用方式

```bash
python <RUN_PY> us-lastprice-all
```

> `<RUN_PY>` 为主 `SKILL.md` 同级的 `run.py` 绝对路径。

## 5. 注意事项

- 无入参、无分页，直接请求即可。
- 每个标的返回一条最新行情记录中的最新成交价；`last_price` 在 JSON 中以字符串返回。
- `symbol` 无法解析为美股代码时，按返回值原样匹配即可。
- 服务端异常时返回对应 HTTP 状态码，响应 `code` 与 HTTP 状态码一致且 `data` 为 `null`。
