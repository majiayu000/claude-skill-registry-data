---
name: muse-xkit
description: Read X (Twitter) without an API key or account cookies — read posts, read comments, scrape account timelines, search X in five languages, track X trends and keyword velocity, and pull Chinese-platform hot lists via free public channels (FxEmbed, Nitter instances, optional SearXNG/RSSHub). Use when the user shares an x.com link, asks what people on X are saying about a topic, wants a post's replies, an account's recent posts, or what is trending. Muse 实测可用。
---

# muse-xkit — X 工具箱（Muse 技能包）

免费免登录读 X：不用 X API 密钥、不用账号 cookie。统一入口 `scripts/xkit.py`，十二条命令各有主通道+回退链写死；另有零依赖 MCP 形态 `mcp/server.py`（12 工具，Claude Code/Codex/Cursor 配置见 README）；每条命令末尾打印 `[xkit] channel=... elapsed=...`，汇报结果时带上实际通道。

## 安装

要求 Python 3.8+、curl，无第三方依赖。

```bash
git clone https://github.com/Jonnyhlkw/muse-xkit.git ~/workspace/custom-skills/muse-xkit
python3 ~/workspace/custom-skills/muse-xkit/scripts/xkit.py status   # 先看通道健康矩阵
```

可选通道环境变量：`XKIT_SEARXNG_URL`（本地 SearXNG，需 JSON 输出；不设则自动探测 127.0.0.1:8888，`XKIT_SEARXNG_START_CMD` 指向启动脚本可自启、`XKIT_SEARXNG_AUTOSTART=0` 关闭）、`XKIT_EXA`（Exa 语义索引腿默认开，`=0` 关闭；`XKIT_EXA_API_KEY` 填免费 Key 抬匿名限流、`XKIT_EXA_MCP_URL` 换端点）、`XKIT_DDG`（DuckDuckGo html 直连腿默认开、经 Tor，`=0` 关闭；`XKIT_DDG_TOR` 改 Tor SOCKS 地址，默认 127.0.0.1:9050）、`XKIT_STARTPAGE`（Startpage 直连腿默认开、经 Tor，`=0` 关闭；`XKIT_STARTPAGE_TOR` 改 Tor 地址）、`XKIT_TAVILY`（Tavily 免 Key 腿，`=0` 关闭；`XKIT_TAVILY_API_KEY` 可选）、`XKIT_YOU`（You.com 免 Key 腿，`=0` 关闭）、`XKIT_RSSHUB_URL`（RSSHub）、`XKIT_TOR_PROXY`（SOCKS5 重试；不设时直连失败自动探测本机 Tor 127.0.0.1:9050 重试并标注，`XKIT_TOR_AUTOPROBE=0` 关闭）、`XKIT_STATUS_PROBE_CAP`（status 单探针封顶秒数，默认 20）、`XKIT_NITTER_HOSTS`（自定义 Nitter 实例表，钉死后池子不自动刷新）、`XKIT_NITTER_REFRESH`（`=0` 关 Nitter 池自动刷新）、`XKIT_STATE`（trends/watch 状态文件，默认 ~/.xkit_state.json）、`XKIT_WEIR_CMD` / `XKIT_SYNDICATION_CMD`（自备付费/助手通道）。不设就跳过，免费通道照常。

## 十二条命令与回退链

```bash
python3 scripts/xkit.py status    # 通道健康矩阵
python3 scripts/xkit.py read <url>
python3 scripts/xkit.py comments <url> [--count 20] [--pages 5]
python3 scripts/xkit.py scrape <handle> [--count 20] [--json] [--include-replies]
python3 scripts/xkit.py search "<query>" [--count 10]
python3 scripts/xkit.py trends [--region japan] [--count 20]   # X 趋势榜+排名涨跌
python3 scripts/xkit.py hot [weibo|zhihu|bilibili-hot-search|douyin|toutiao|baidu]  # 中文平台热榜
python3 scripts/xkit.py watch <关键词...> [--count 20]          # 关键词涨速跟踪
python3 scripts/xkit.py user <handle>                           # 账号资料
python3 scripts/xkit.py followers <handle> [--count 20]         # 粉丝列表
python3 scripts/xkit.py following <handle> [--count 20]         # 关注列表
python3 scripts/xkit.py batch <文件|-> [--delay 0.5]            # 批量读帖
```

| 能力 | 通道链（失败落下一条） |
|---|---|
| read 读帖 | FxEmbed v2 status → FxEmbed v1 → 可选 syndication 助手 → 活浏览器兜底 |
| comments 读评论 | FxEmbed /2/conversation（cursor 分页，可全量翻）→ 活浏览器兜底 |
| scrape 扒时间线 | FxEmbed statuses?with_replies=1（分页，默认过滤回他人的回复）→ 可选 RSSHub /twitter/user → 报错说清 |
| search 搜索 | 七腿并行合并（v2.4 中文专项：SearXNG 中文变体查询+DDG kl=cn-zh 变体+FxEmbed v1 互动回填+中文热度排序）：Nitter 公开实例（真 X 搜索，池子自刷新+健康探针+查询分解+分页）∥ 本地 SearXNG site:x.com（语言自动检测）∥ DuckDuckGo html 直连 site:x.com（经 Tor，status+article 双收）∥ Startpage 直连 site:x.com（经 Tor，Anubis PoW 本地解，独有索引）∥ Tavily 免 Key 搜索 API（keyless 头，中文召回最强）∥ You.com 免 Key MCP 搜索（/mcp/free，新鲜度最好）∥ Exa 托管 MCP 语义索引腿（经 Nitter 镜像 status 页召回，匿名限流）；按优先级桶 [Nitter 全词] > [SearXNG] > [DDG] > [Startpage] > [Tavily] > [You] > [Exa] > [Nitter 部分] 合并去重，上限 3*count+10 → FxEmbed /2/search → 可选 Grok x_search → 可选 Weir → 网页搜索 site:x.com 兜底 |
| trends 趋势榜 | FxEmbed /2/trends 全球榜 → trends24.in 地区页（带发帖量）→ getdaytrends.com 备腿（失败/条数不足时落，量为 K 级约数）；每次运行快照入状态文件，输出 ▲/▼/NEW 与掉榜名单 |
| hot 热榜 | newsnow 公开接口（微博/知乎/B站热搜/抖音/头条/百度） |
| watch 涨速 | 复用免费搜索链测帖子量+互动量，与滚动基线（历史中位数）算倍数判 new/RISING/steady/falling；挂定时任务即持续跟踪 |

跑任何 X 任务前可先 `status` 看通道矩阵。

## 路由规则（按输入判断，不许猜）

1. 用户贴 x.com 链接 → `read`；要评论区 → `comments`；要作者近况 → `scrape`。
2. 用户问「X 上大家怎么说」→ `search`（免费优先链；输出标明实际通道与所耗池）；脚本全弱时如实报，并用网页搜索 site:x.com 补，结果标注来源。
3. 找帖再深挖：`search` 出帖子链接后用 `read`/`comments` 读全文与评论区。
4. 用户问「现在什么火 / X 趋势 / 热点」→ `trends`；中文平台热榜 → `hot`；「盯这个词热不热 / 在升温吗」→ `watch`（连续跑才有涨速，状态在 ~/.xkit_state.json）。
5. 问账号资料/粉丝/关注 → `user`/`followers`/`following`（上游无数据时如实报，不编）；一批链接要读 → `batch`。

## 通道事实（2026-12-11 实测）

- FxEmbed statuses 必须带 `with_replies=1`，plain 调用上游 404；偶有瞬时 404 抖动，已加一次重试+回退。
- FxEmbed search 上游曾 503「API limitations」，时好时坏，排在免费链第三位。
- Nitter 公开实例免登录真 X 搜索；上游 zedeus/nitter 2026-10-09 已归档（X 法务函），社区实例月月翻牌、视为临时通道。X 访客索引对多词/算子查询大量返回空（单词与中韩直通）：xkit 做查询分解（拆词查、按词覆盖打分、全词命中才算 full-match）+ 健康探针缓存（30 分钟）+ cursor 分页。实例池自动刷新（v2.2）：候选 = 内置表 ∪ status.d420.de（points/recent_pings 预筛）∪ nitter wiki Public 表，两段式真探（GET / 过 bot 标记 + 真搜出 timeline 才算可用），每 30 分钟至多一轮、连败两轮冷却 24h，拉取失败回退内置表；`status` 的 nitter-pool 行如实报候选/可用数。实例表可用 `XKIT_NITTER_HOSTS` 钉死覆盖。
- DuckDuckGo html 直连腿（v2.2）：html.duckduckgo.com 的 site:x.com 搜索经 Tor（socks5h）直连，bot 挑战（HTTP 202）时换随机 SOCKS 隔离凭据新电路重试（≤4 次）。DDG 索引同时收 status 与 article 页，中文召回强于 Exa 镜像索引；索引口径非实时。2026-12-11 实测独有增量：免费额度 +4（含 2 篇 article）、GTA VI Game of the Year +5、無料配布 +2。需要本机 Tor（127.0.0.1:9050），没有 Tor 时该腿自动跳过、`XKIT_DDG=0` 可关。
- Startpage 直连腿（v2.3）：www.startpage.com 的 site:x.com 搜索经 Tor（socks5h）直连。Startpage 用 Anubis proof-of-work 挑战挡门（HTTP 200 挑战页）：本地解 sha256(randomData+nonce) 前导零（difficulty=4 实测 7–124ms），同 cookie jar/同电路/同 UA 过 pass-challenge；每查询独立解 PoW（cookie 复用会被再挑战）。部分 Tor 出口拿到 307→localhost 陷阱页时换电路重试 ≤3 次。结果为 x.com 直链（status+article 双收），条数不足时回放 Next 表单翻第 2 页。2026-12-11 实测独有增量（对其他六腿去重）：免费额度 +10、GTA VI Game of the Year +9、無料配布 +9（count=10，近乎全独有——该索引其余腿够不着，SearXNG 的 startpage 引擎已被反爬打死）。挑战解析失败或难度异常直接跳腿不烧 CPU。需要本机 Tor，没有 Tor 时该腿自动跳过、`XKIT_STARTPAGE=0` 可关（`XKIT_STARTPAGE_TOR` 改 Tor 地址）。
- Tavily 免 Key 腿（v2.3）：POST api.tavily.com/search 带 `X-Tavily-Access-Mode: keyless` 头免 Key 直调，include_domains=x.com 出 status+article。经 Tor 随机电路，UA 用客户端标识（浏览器 UA 经 Tor 被 WAF 判 403），403 换电路重试 ≤3 次。2026-12-11 实测独有增量：免费额度 +18 status+2 article（摘要全含查询词）、GTA VI +5、リメイク +10。`XKIT_TAVILY=0` 关，`XKIT_TAVILY_API_KEY` 可选。
- You.com 免 Key 腿（v2.3）：api.you.com/mcp/free 的 you-search 带 site:x.com 内联过滤出 status+article。经 Tor 随机电路，免费档按 IP 限流、换电路重试 ≤3 次。2026-12-11 实测独有增量：免费额度 +25、GTA VI +10、リメイク +18（当日新帖）。`XKIT_YOU=0` 关。
- getdaytrends 趋势备腿（v2.2）：trends24 失败或条数不足时落 getdaytrends.com（全球 + 约 63 个国家页，region slug 与 trends24 通用），发帖量为 K 级约数、输出带 ~ 标注；与 trends24 同刻榜单一致（2026-12-11 实测日本/全球两榜）。
- SearXNG site:x.com：引擎组 duckduckgo,mojeek,bing,yahoo 出 x.com 真帖（startpage 引擎已被其反爬打死、贡献 0，该索引由 Startpage 直连腿覆盖），索引口径非实时；查询语言自动检测（假名→ja、谚文→ko、汉字→zh、西语词表→es）是多地区开关，韩/西不带语言参数为 0。本地实例自动发现（探 127.0.0.1:8888/healthz），可自启。2026-12-11 五语实测中/英/日/韩/西全通（7–9 秒/条），旧串行链仅中文通。
- 中文专项（v2.4）：① SearXNG 中文变体——中文查询并行加发引号短语（单段纯中文词）与二元分词空格版（CJK 段≥4 字切二元组），实测独有增量 +3–9 条/查询（baidu/sogou 等中文引擎在多数出口不可用，变体查询是免 Key 的增量来源）。② DDG kl=cn-zh 区域变体与主查询并行，独有 +5–7。③ FxEmbed v1 互动回填（channel 行 `fxstats=N`）：合并后对无互动数据的帖子并行抓 api.fxtwitter.com v1 状态（Tor 优先、7 秒预算、≤30 条），回填点赞/转发/回复/浏览+日期+全文；失败留空不删帖，`XKIT_FXSTATS=0` 关。④ 中文热度排序：中文结果按「72 小时内优先、层内点赞降序」稳定排序。配对实测（同刻交错）：中文带互动数据比例 13%→83%、前五帖中位点赞多条 0→三四位数、合并条数持平、耗时 +6%。
- X guest-token 搜索已死（adaptive/GraphQL 搜索端点全 404），不作通道。
- 需 X 账号 cookie 的工具（twscrape、twikit、RSSHub keyword 路由）与免登录规矩冲突，不用。

## 边界

- 永不登录任何 X 账号、不发帖、不导出 cookie；只用公开通道，只读。
- Grok / Weir 是可选付费池通道，启用时输出标明实际通道与所耗池，不静默顶替。
- 批量扒取守速率：顺序请求、分页间隔、单通道失败一次就落下一路，不重试循环。
- 通道全灭时明确报错并给兜底建议，不编造帖子内容。

## 回滚

xkit 是单文件脚本：删掉仓库目录即完全移除，不改系统任何配置。可选通道只读环境变量；只有 trends/watch 会写状态文件（默认 ~/.xkit_state.json，只存趋势名与计数，删掉即清零），其余命令不写文件。安全细节见 README「安全说明」（含一处已明示的残余风险：Grok 通道工具黑名单覆盖不到 MCP 工具，介意不要启用 Grok 通道）。
