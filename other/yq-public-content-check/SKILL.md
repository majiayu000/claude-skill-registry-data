---
name: yq-public-content-check
description: 凡是即将对外公开、提交或发布任何内容时必须先加载并执行本技能的强约束门禁：包括 git commit、git push、创建或更新 PR / Issue / 评论 / Release、发布 npm / PyPI 包、创建或更新 Gist、把私有仓库转为公开、上传或提交截图 / 录屏 / 测试夹具 / 文档 / 静态站点，以及任何把本地信息发往外部平台或公开频道的操作；`git push` 被 yq-privacy 钩子拦截、需要处理命中项或安装/检查该钩子时也必须使用。先运行本地确定性扫描器，覆盖真实姓名与拼音变体、关联账号、同事姓名、雇主与内部项目、可交叉定位的真实票据 / 住宿结账明细（folio） / 行程、本地用户路径、非 noreply 邮箱、凭据与元数据；只要有任何命中（或私有词表缺失导致 fail-closed），立即中止所有对外操作，输出脱敏命中表并等待用户逐项明确确认（P0 须指定编号确认），禁止擅自继续。
---

# 公开内容隐私强约束门禁（yq-public-content-check）

公开仓库、提交历史、PR 评论、Fork 网络、包管理器 tarball 与 CDN 缓存一旦发布，往往**无法通过普通删除提交彻底撤回**。本技能是强约束门禁：只要动作会让内容离开本机进入公开或外部可见范围，必须先完成本技能检查。

## 铁律（不可绕过）

1. **先扫描，后动作**：在创建/编辑 PR/Issue/评论/Release、`npm publish`、`twine upload`、创建 Gist、公开仓库或外发文件之前，先运行 `scripts/scan_public_content.py` 对应模式。`git push` 由全局 pre-push hook 自动扫描（见下文），但 hook 未安装时仍须手动运行 `--range`。
2. **命中即停**：扫描器返回退出码 `1`（发现命中或需人工复核的媒体/文档）时，**立即中止所有对外写入操作**。
3. **缺失即阻断（fail-closed）**：扫描器返回退出码 `2`（本机私有词表缺失、不可读、为空或运行错误）时，视为**阻断**，禁止“先跳过扫描继续提交”。先指导用户配置 `YQ_PRIVACY_DENYLIST` 或 `%USERPROFILE%\.yq-privacy\denylist.txt`（见 `references/private-denylist.md`）。
4. **逐项确认，不接受笼统放行**：命中项必须逐条请用户明确指示 `允许`、`替换` 或 `删除`。
   - **P0 命中**：用户必须明确说出**对应编号 + 允许**（例如“第 1 项允许”）才可放行；泛泛的“继续 / ok / 发吧”不构成对 P0 的授权。
   - **只记住已确认的 P2 / MANUAL，且绑定精确字节**：用户逐项确认某个 P2/MANUAL 项“允许”后，用 `--approve <Approve Key>` 记入 `~/.yq-privacy/approved.tsv`，同一份内容以后不再重复询问。内容改动 1 个字节就会重新拦下。P0、P1、SECRET 永远不能记忆（脚本会拒绝），每次命中都要用户重新确认。理由：截图和合成样例会反复出现，重复询问只会让人习惯性放行；真名和密钥则永远不该出现在公开内容里。
   - **未经用户确认不得执行 `--approve`**：口头上一轮对话的“允许”不覆盖新内容；只有写入 approved.tsv 的精确内容才会被跳过。
   - **无人值守 / 自动化 / 子代理**：只要命中任何项（退出码 `1` 或 `2`），**一律阻断并上报**，不得自行放行，也不得自行 `--approve`，更不得用 `git push --no-verify` 绕过 hook。
5. **严禁回显原值**：无论在终端摘要、命中表、提交说明还是 PR 描述中，都**不得复述**命中的私有词表原文（如真实姓名、同事姓名、真实票据号或订单号），一律使用脱敏占位符（如 `[DENYLIST:P0]`、`2512****5678`）。

## 两个核心问题（源自上游检查原则）

对每段新增或修改的公开内容同时追问两件事：

1. **准确性（Accuracy）**：合理读者会得出什么推论？该推论是否真实、有证据支持？行为与描述不一致时，修正行为或描述，不要用含糊措辞掩盖。
2. **披露边界（Disclosure）**：内容是否泄露了个人身份信息、关联账号、雇主/内部信息、可交叉追溯的真实单据、凭据或他人未公开信息？若是，使用公开或完全合成的等价内容替换。

> **重要平衡**：披露检查不得用于隐藏或模糊用户理解真实产品行为所需的信息（如数据发送目的地、默认开关、保留与删除方式）。

## 审查范围

必须覆盖一切可能公开或被外部拉取的内容：
- 已跟踪文件、测试夹具（fixtures）、示例文档、截图、录屏、Office/PDF 元数据；
- `git` 提交历史、author/committer 邮箱、commit message、分支名与标签名；
- PR/Issue 标题与正文、评论、Release 说明、Gist、外部站点文案；
- 发布包内容（`npm pack` / wheel，含源码、注释、source maps 与默认关闭的实验代码）；
- **事后复查**：PR 创建或更新后，必须检查自动审查 Bot / AI Review 评论是否原文引用了敏感片段（见 `references/incident-lessons.md`）。

## 自动 push 门禁（全局 git config hook）

日常 commit 不加任何检查；push 时自动扫描本次真正要推出去的全部提交（含中间提交、新分支、强推、标签），干净时无输出。这样即使用户自己手敲 `git push`、或 Agent 忘记加载本技能，泄露也推不出去。

- 安装：`python "<skill-dir>/scripts/scan_public_content.py" --install-hook`（写入 `git config --global hook.yq-privacy.*`，需 Git ≥ 2.54）。它和仓库自己的 hook（含 husky 的 `core.hooksPath`）同时运行，不覆盖任何一方。
- 检查：`git hook list --show-scope pre-push` 应显示 `global yq-privacy`。卸载：`--uninstall-hook`。
- push 被拦时，终端会打印脱敏命中表；按下文确认协议处理后重新 push。
- 已知边界：`--no-verify`、网页上直接上传不经过 hook；开启 Git LFS 的仓库中，仓库自己的 pre-push 仍可能在被拦前上传 LFS 对象。

## 分渠道扫描命令

将 `<skill-dir>` 替换为本技能目录实际路径（如 `~/.agents/skills/yq-public-content-check`）。

| 渠道 / 动作 | 执行命令 |
|---|---|
| Agent 执行 `git commit` 前（建议） | `python "<skill-dir>/scripts/scan_public_content.py" --staged`（同时检查 `git config user.email`，避免泄露先写进本地历史） |
| `git push` | 全局 hook 自动执行 `--pre-push`；hook 未安装时手动运行 `--range @{upstream}..HEAD` |
| 仓库从私有转公开前 | `python "<skill-dir>/scripts/scan_public_content.py" --all-history`（同时检查 author 邮箱、分支名、历史夹具与二进制） |
| PR / Issue / 评论 / Release / Gist 正文 | 将草稿通过 stdin 或临时文件传入：`python "<skill-dir>/scripts/scan_public_content.py" --text -` |
| `npm publish` 前 | `python "<skill-dir>/scripts/scan_public_content.py" --npm-pack <pkg-dir>`（按 `npm pack --dry-run --json` 实际打包清单扫描） |
| 上传截图 / 录屏 / 文档 / 静态站目录 | `python "<skill-dir>/scripts/scan_public_content.py" --paths <file-or-dir>`（图片/视频触发人工目视确认，≤64px 小图标和不含文字的 SVG 除外） |

扫描器会解开 Office / OFD / zip / tar / eml，对任何二进制文件（不论扩展名）读取内容扫描；几乎抽不出文字的 PDF（扫描件/图片票据）和超出上限、无法完整解析的文件会标为 MANUAL，绝不当作干净。单据关键词在代码或说明文字里单独出现不拦，在文档容器内、或多个字段/日期同时出现时才拦——真实票据总是成组出现。

组合场景可同时传入多个参数（例如发布前同时运行 `--range` 与 `--npm-pack`）。需要机器可读结果时加 `--json`。

## 替换与整改标准

命中需要“替换”时，按以下规则处理，避免半成品脱敏：
- **单据 / 住宿结账明细（folio） / 行程 / 发票**：**整份合成**（虚构酒店/商户名、虚构日期、虚构金额、虚构抬头、虚构 `G#:` 与 `20` 位票号），不得只把真实数字改成 `0000`——商户 + 日期 + 金额 + 抬头仍可交叉定位到本人。
- **雇主与内部项目**：业务代码不得硬编码真实雇主名称、抬头或内部项目代号，改为运行时配置或环境变量；文档/示例统一使用“示例公司 / Example Corp”。
- **本地路径**：统一替换为 `%USERPROFILE%`、`~`、`/home/user` 或 `C:\Users\<user>`。
- **提交与示例邮箱**：git 提交统一使用 GitHub `noreply` 邮箱；示例文档使用 `user@example.com` 与 RFC 2606 / RFC 5737 保留域名与 IP（`example.com`、`.test`、`192.0.2.0/24`）。
- **已进历史的敏感内容**：普通删除提交无法抹除历史；推送前必须 rewrite（如 rebase/amend），已推送或已发布则按下方“已泄露升级路径”处理。
- **截图 / 录屏**：必须在无个人数据的隔离环境中录制，并人工逐区域核对窗口标题、侧边栏、地址栏、文件路径、账号头像与历史对话残留。

## 确认协议与命中表模板

退出码非 `0` 时，必须停止动作并向用户呈现如下表格（**禁止出现原值**）：

| 编号 | 分级 | 类别 | 位置 | 行号 | 脱敏样本 | Approve Key | 建议动作 |
|---|---|---|---|---|---|---|---|
| 1 | P0 | denylist | `staged:tests/fixture.json` | 12 | `[DENYLIST:P0]` | - | 删除或整份合成 |
| 2 | P1 | generic | `issue-draft.md` | 4 | `C:\Users\e***q` | - | 改为 `%USERPROFILE%` |
| 3 | P2 | generic | `staged:sample.txt` | 8 | `2512****5678` | `3f9c…:invoice_20digit` | 整份合成，或确认是合成数据后允许 |
| 4 | MANUAL | visual | `docs/demo.png` | 0 | 图片：需人工目视检查 | `a71e…:manual_visual_review` | 核对画面后确认 |

表格下方固定附问：
> 请逐项回复处理方式：`编号 + 允许 / 替换 / 删除`（**P0 项必须明确写出编号与“允许”**；笼统回复“继续”不会放行 P0 命中）。允许的 P2/MANUAL 项会按内容记住，同一份内容以后不再询问。

用户允许某些 P2/MANUAL 项后，运行扫描器输出末尾给出的 `--approve <key...>`（只包含用户允许的那些 key），再重新扫描或重新 push。P0/P1/SECRET 被用户允许时不会被记住，只对本次动作有效；若是 push 被 hook 拦下，应先整改内容，而不是绕过 hook。

仅在**所有命中项**都被处理完毕（重新扫描退出码 `0`），或用户已按规则逐项明确确认“允许”后，才允许执行原定的对外动作。

## 已泄露升级路径

若扫描或事后复查发现敏感信息**已经**进入公开历史、外部 Fork、PR Bot 评论、npm/PyPI 注册表或 CDN 缓存：
1. 立即停止继续扩散（不要再推旧本地分支、不要把包含历史泄露的分支标为公开）。
2. 阅读 `references/incident-lessons.md`，按渠道评估不可逆边界（Fork 脱钩、npm 周下载量限制、缓存、`refs/pull/*`、Bot 评论等）。
3. 将真实影响面与可逆/不可逆项如实告知用户，由用户决定是否转私库、联系平台清理或重写远端历史。

## 归其他负责人决定的事项

遇到以下事项时，**仅识别并暂停上报**，不要自行裁决：
- **许可证与署名（Licenses & attribution）**：复制进仓库的第三方代码、素材与 `NOTICE`。
- **品牌资产与商标（Brand assets & marks）**：第三方名称、Logo 或商标的使用边界。
- **安全漏洞披露（Security defects）**：修复版本发布前，提交说明/Issue/测试中可披露多少漏洞细节。
- **法律声明（Legal statements）**：隐私政策、服务条款与合规声明措辞。
