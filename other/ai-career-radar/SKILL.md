---
name: ai-career-radar
description: 查询 AI职场雷达最新完整日报、招聘板岗位变化、城市及赛道明薪和职场创作者选题，附期号、样本口径和公开原链。
---

读取 https://oubacareer.com/radar/api/v1/ 下与问题对应的静态 JSON。日报和选题用 daily.json，招聘与条件变更用 jobs-diff.json，明薪分组用 salary.json。连接受限时可使用 https://radar.redboook.cn 的相同路径。已有雷达 MCP 工具时直接调用对应工具。

引用响应里的实际期号、原始来源与归档。岗位列表里的首次见到和缺席是两次采样之间的变化，不能据此认定发布日期、裁员或招满。薪资使用分组的 monthly_samples、median_monthly_cny 与分位区间，说明单位和样本范围；仅有分城或分赛道统计时，不能推断城市与某一岗位交叉后的中位数。将创作者选题标为分析切口，附证据链接。

用户提供简历时，在本机匹配；读取雷达公共文件不需要附带用户材料。
