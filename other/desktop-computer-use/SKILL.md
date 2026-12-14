---
name: desktop-computer-use
description: 操作 macOS/Windows 桌面上的应用与系统：点按、输入、菜单、快捷键、文件拖放、窗口管理。当需要驱动 GUI（而非命令行）完成本地操作时使用。
description_i18n: {"en": "Operate desktop apps and the OS via the GUI: clicks, typing, menus, shortcuts, drag-drop, window management."}
---

# 桌面 GUI 操作

一句话：**先看屏，再动手；每步之后重新看屏确认。**

macOS 上具体的手是 `builtin:computer_use`（`status` / `list_apps` / `get_app` / `read` /
`write` / `screenshot` / `shadow` / `cdp` / `resume`）。Windows 上是 `pet-hands` 插件的 `look` / `act`。
下面的规矩两套都适用。

**有一件事会打断你：人接管。** 你在动手时，用户一碰鼠标键盘，驱动就自己停下——屏幕上方
会浮一条「你正在操作，Laji 已暂停」，菜单栏图标变成「Laji 已暂停」。这时候 `write` 会返回：

```
user_took_over：你正在操作这台电脑，laji-cu 已暂停，这一次没有点。
```

看到它**不要立刻重试**，也不要直接加 `force`。先看 `status`：`paused=true` 就在回复里说一句
「你正在操作，我先停着」；如果是你刚做完一个动作、用户只是挪了下鼠标，用 `op=resume` 清掉
再继续；只有确知用户在等你做完（比如他刚说「你别管我，继续点」）才 `force=true`。

**一个例外，很值钱：按编号 / 按名字点不碰光标。** 它在后台就能按下去，跟窗口在不在最前无关，
所以这种人接管的状态下**仍然允许**——前提是目标应用不是用户当前在用的那个前台应用。也就是说
用户在这边打字，你可以同时在另一个应用里按按钮，互不干扰。注意：坐标点（`click_at`）做不到
这一点，它要那个位置最上面就是目标应用，人一接手就得停。

## 1. 开手第一步：观察

不要凭想象点。先取当前状态：

- 不知道应用叫什么：`list_apps`。
- 知道应用：`get_app app=<bundle id | 名字 | pid>`，看它有几个窗口、哪个是主窗口。
- 要动手了：`read app=...`，拿回带编号的控件行（`[4] Button "重新加载"`）。
- 控件树是空壳（Canvas、游戏、自绘界面）才 `screenshot`，它只回路径，用 read_file 看。

## 2. 动作选择优先级

1. 命令行 / 快捷键（最快最稳：`open -a`、`osascript`、`write action=key key=cmd+s`）。
2. 按名字点：`write action=click name="保存"`（驱动自己定位，省一次 read）。
3. 按编号点：`write action=click index=4`（编号来自**最近一次** read 的同一应用快照）。
4. 坐标点：`write action=click_at x=.. y=..`（只有自绘界面、无障碍树是空壳时才用；
   `via=ax` 表示只走无光标那条路，失败就报错而不是偷偷挪光标）。

## 2.5 不想碰用户屏幕：影子桌面

用户在场、又不想让他看着你抢鼠标，就用 `shadow` 把这个应用**搬进一块他看不见的虚拟屏**：

```
shadow action=on  app=<app>    # 窗口搬走，用户屏幕上那块地方变回桌面
read   app=<app>               # 照样读得到树
write  app=<app> action=click index=7
write  app=<app> action=type text="..."
shadow action=off app=<app>    # 干完搬回去，位置尺寸还原
```

搬进去之后：

- 键盘走进程内注入，**不抢焦点、不移动光标**，用户那边继续打字也不受影响。
- 点击仍然按 `index` / `name`（AXPress），原生应用（TextEdit、备忘录、访达）完全够用。
- `click_at` 坐标点在影子态下默认被拒（会把光标搬到看不见的屏上），确需如此才 `force=true`。
- Electron 空壳窗口搬进去后，**用 `cdp` 点，不要用坐标**（见下节）。
- 搬进去之后，**人接管暂停对它就失效了**：他动鼠标、打字，你照常在影子屏里点、照常打字。
  这就是"两边互不影响"落地的地方——只要人不是在你正在动的那个应用里（那本来也不同窗口）。
- 一次可以搬多个应用；`off_all` 全搬回来。**收尾一定要 off**：窗口留在负坐标上，用户是看不见的。

判断要不要用：用户明确说「别动我的屏幕 / 你去旁边干 / 我看着你操作我难受」→ 用；
只是查个信息、读一读 → 用不着，`read` 本来就不碰光标。

## 2.6 Electron 空壳：走 CDP

无障碍树是空壳（`read` 只有一层 `Group`、按钮没名字）说明这个 Electron 关着无障碍。
别退到坐标点——用它的 DevTools 协议：

```
cdp action=status app=<app>     # enabled:false 就是没开调试端口
cdp action=enable app=<app>     # 重启它并带端口（会关掉当前窗口，先说一声）
cdp action=read   app=<app>     # 带回编号的 DOM 行：[15] textfield "创作描述"
cdp action=click  app=<app> index=15
cdp action=type   app=<app> index=15 text="..."
cdp action=eval   app=<app> text="document.title"   # 兜底，慎用
```

- 和 AX 一样按编号/名字，但**不碰光标、不抢焦点、不需要窗口在最前**，可以配影子桌面一起用。
- 编号只对这一次 `read` 有效，页面一变就重新读。
- 用户正在用的应用（前台）在暂停状态下照样会拒；只读动作不受限。
- 不是 Electron 的应用没有这条路（`enable` 会直接报错），回去用 AX。

## 3. 纪律

- 一次只做一个有意义的动作，动作后验证界面变化（`read` 一次，或看返回的 `value_after`）。
- 连续动作之间留一点间隔：用户的鼠标和你的合成事件会抢光标，接管保护能救大部分，
  但 `force=true` 时救不了。
- 编号只对那一次快照有效：界面变了（用户操作了、你点了别的、页面刷新了）就重新 `read`。
  旧编号会明确报「超出范围」，不会点错行——但别指望它每次都能救回来。
- 点击失败不要原地重试三次；先重新观察（窗口可能还没加载完）。
- 破坏性操作（删除、覆盖、发送、支付）前口述后果并回读确认。
- 不在前台抢用户鼠标/焦点：AXPress 不抢焦点，`type` / `key` / `click_at` 会抢，动手前说一句。
- 用户在场时，把「我要开始点你的屏幕了」写在动作之前，别让他以为是病毒。
- 输入中文前确认输入法状态；输入后用 `read` 回读字段值。

## 4. 常见坑

- 对话框在别的显示器或后台窗口（`get_app` 能看到窗口坐标）。
- 列表需要先滚动到目标项再点：`write action=scroll dy=-400`。
- 保存对话框：文件名与路径分开填，扩展名不被吞。
- 应用首次启动有引导页/更新弹窗，先关。
- 权限弹窗（辅助功能、录屏）需要用户在系统设置里授权，**无法代点**：
  `status` 返回 `ax_trusted=false` 时，直接告诉用户去勾，不要反复重试。
- Electron 应用没开无障碍时，树只有一层 `Group`：退到截图 + 坐标，或者请用户在应用里开一次。

## 5. 自检

- [ ] 目标状态能在界面上看到（文件存在、消息已发、导出完成）
- [ ] 没有留下半途状态（弹窗未关、草稿未保存）
- [ ] 没往用户桌面/下载目录乱放文件（临时文件收尾清掉）

## 边界

- 不代用户同意授权、不点击付费与协议确认。
- 不跨应用伪造记录（如修改财务/日志数据）。
- 能脚本化的操作优先脚本化，GUI 只用于真的只能点的地方。