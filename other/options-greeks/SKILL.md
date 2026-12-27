---
name: options-greeks
description: 分页查询沪深 ETF 期权风险指标（options_greeks，GET /options/greeks）。用户问期权隐含波动率 iv、Delta/Gamma/Theta/Vega/Rho，某交易日全部期权风险指标截面，或某合约风险指标时间序列时使用。支持 --trade-date 截面模式、--symbol/--symbols 时间序列模式，以及 --underlying、--exchange、--call-put、--since-date、--until-date、--fields、--page、--page-size 与 --all 自动翻页。
---

# 期权风险指标

接口：`GET /options/greeks`。在线文档：[《期权风险指标》](https://ftai.chat/ftshare-gateway/doc/pages/bp0abn67.md)

## 1. 接口描述

| 项目 | 说明 |
|------|------|
| 接口名称 | 期权风险指标（options_greeks） |
| 外部接口 | `GET /options/greeks` |
| 请求方式 | GET（query 参数） |
| 适用场景 | 查询上交所、深交所 ETF 期权的隐含波动率与希腊值风险指标 |
| 数据范围 | 上交所 2015-02-09 起（含 `iv`）；深交所 2019-12-23 起（`iv` 恒为 `null`）；不覆盖中金所及商品期权 |
| 单次限量 | 分页；默认每页 1000 条，最大 10000 条；批量查询 `symbols` 去重后最多 20 个合约 |

## 2. 请求参数

| 参数名 | 类型 | 是否必填 | 描述 | 取值示例 | 备注 |
|--------|------|----------|------|----------|------|
| trade_date | string | 否 | 交易日 | `20261218` | 截面模式必填；支持 `YYYY-MM-DD`；与 `since_date`、`until_date` 互斥 |
| symbol | string | 否 | 单个合约代码 | `10011425.SH` | 必须带 `.SH` 或 `.SZ` 后缀；与 `symbols` 互斥 |
| symbols | string | 否 | 批量合约代码，逗号分隔 | `10011425.SH,10011426.SH` | 去重后最多 20 个；必须带 `.SH` 或 `.SZ` 后缀 |
| underlying | string | 否 | 标的代码过滤 | `510050.SH` | 仅截面模式可用 |
| exchange | string | 否 | 交易所过滤 | `SSE` | `SSE` 或 `SZSE`；不传时返回两个交易所的数据 |
| call_put | string | 否 | 认购/认沽方向 | `C` | `C` 或 `P` |
| since_date | string | 否 | 时间序列起始交易日（含） | `20261201` | 须搭配 `symbol` 或 `symbols` |
| until_date | string | 否 | 时间序列结束交易日（含） | `20261218` | 缺省为最新交易日，须搭配 `symbol` 或 `symbols` |
| fields | string | 否 | 逗号分隔的字段投影 | `trade_date,security_id,delta,gamma,iv` | 仅支持本接口输出字段；未知、重复或空项返回 400 |
| page | integer | 否 | 页码 | `1` | 从 1 开始，默认 1 |
| page_size | integer | 否 | 每页条数 | `1000` | 默认 1000，范围 1～10000 |

## 3. 响应说明

外层固定为 `code` / `message` / `data`。`data` 为分页对象，包含 `pageNum`、`pageSize`、`total`、`pages`、`records`；无记录时 `pages=0` 且 `records=[]`。

`records` 元素：

| 字段名 | 类型 | 说明 |
|--------|------|------|
| trade_date | string | 交易日，格式 `YYYYMMDD` |
| security_id | string | 8 位交易所合约编码加市场后缀，如 `10011425.SH` |
| symbol | string | 交易所合约代码，不带市场后缀，如 `510050C2612A02800` |
| name | string | 合约简称，如 `50ETF购12月2751A` |
| exchange | string | `SSE` 或 `SZSE` |
| underlying | string | 合约对应的标的代码，如 `510050.SH` |
| call_put | string | 认购/认沽方向：`C` 或 `P` |
| iv | number / null | 隐含波动率，小数形式；深交所暂无数据时返回 `null` |
| delta | number / null | Delta 风险指标 |
| gamma | number / null | Gamma 风险指标 |
| theta | number / null | Theta 风险指标 |
| vega | number / null | Vega 风险指标 |
| rho | number / null | Rho 风险指标 |

## 4. 调用方式

```bash
# 截面模式：某交易日上交所期权前 5 条
python <RUN_PY> options-greeks --trade-date 20261218 --exchange SSE --page 1 --page-size 5

# 截面模式按标的与方向过滤
python <RUN_PY> options-greeks --trade-date 20261218 --underlying 510050.SH --call-put C

# 时间序列模式：单合约日期范围
python <RUN_PY> options-greeks --symbol 10011425.SH --since-date 20261201 --until-date 20261218

# 时间序列模式：批量合约并自动翻页
python <RUN_PY> options-greeks --symbols 10011425.SH,10011426.SH --all
```

> `<RUN_PY>` 为主 `SKILL.md` 同级的 `run.py` 绝对路径。

## 5. 注意事项

- 截面模式与时间序列模式二选一：截面模式必须提供 `trade_date`；时间序列模式必须提供 `symbol` 或 `symbols`。
- `trade_date` 与 `since_date`、`until_date` 互斥；`underlying` 仅在截面模式可用。
- `symbol` 与 `symbols` 互斥；合约代码必须带 `.SH` 或 `.SZ` 后缀。
- 深交所 `iv` 暂无数据固定返回 `null`；上交所 `iv=0` 时保留 `0`。
- 传入不支持的其他已知交易所返回 200 空分页。
- `--all` 忽略 `--page` 指定的起始页，始终从第 1 页请求，按 `data.pages` 翻页，并在原响应信封的 `data.records` 中合并全部记录；首页 `data=null` 时原样返回。
