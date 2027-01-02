# Why did an Obsidian task lose its start time in an AI summary?

A volunteer offers to cover the desk from ten to eleven. The summary comes back with “服務台 到 11:00”. When should they arrive?

Check the original line before you answer. In the example below, one format puts both times into structured fields. Another drops the first time from the exported text without supplying those fields. The Markdown on disk stays intact.

## Compare the separators

Save the following lines as `Desk.md` in a new empty folder. Keep the blank space inside each unchecked box and preserve indentation.

```markdown
- [ ] 10:00-11:00 服務台
- [ ] 服務台 10:00-11:00
- [ ] 服務台 10:00 到 11:00
- [ ] 10:00 到 11:00 服務台
- [ ] 服務台 10:00–11:00
- [ ] 服務台 上午十點到十一點
- [ ] 核对录像 02:15 片段
- [ ] 剪辑 01:02:15 画面
- [ ] Read chapter 12:34
- [ ] Room 10:00
- [ ] 10:00 - 11:00 Check in
- [ ] 10:00-11:00 服務台 #event
```

With LifeOS CLI installed, run these commands from that folder.

```sh
lifeos tasks todo vault=. --json
lifeos tasks done vault=. --json
lifeos tasks all vault=. --json
```

Open the JSON output and locate the rows by `line`. The first two lines both give `text` equal to 服務台, `startTime` equal to 10:00 and `endTime` equal to 11:00. A summary built solely from the text loses the entire shift.

| Lines | Exported result | What to check |
| --- | --- | --- |
| 3 and 4 | Only 11:00 remains in the text. Both time fields are absent. | Read the original for the missing start. |
| 5 | The range stays in the text. Both time fields are absent. | The separator is an en dash. |
| 6 | The time written in words stays intact. | No numeric schedule was inferred. |
| 7 and 8 | The short recording cue disappears. The longer one survives. | A recording position is not a meeting time. |
| 9 and 10 | Only “Read chapter” and “Room” remain. | A colon alone tells us little about meaning. |
| 11 and 12 | Both fields contain the interval. | Keep the event tag on line 12. |

For a new shift in this format, try `10:00-11:00` with a plain hyphen. For existing records, check the raw Markdown instead of rewriting every colon in the vault.

## Ask an agent to audit the shift

> Read Desk.md without editing it. Quote lines 3 and 7 exactly. Identify the start and end of the shift, then explain what 02:15 refers to. Do not schedule anything.

A good answer cites 10:00 and 11:00 on line 3 and calls 02:15 a cue in a recording. The unit convention for that cue is unspecified.

## 中文核对

繁中排班练习里，第 3 行的原文有两个时间。只看导出的 text 会漏掉起点，另外两个时间字段也没有提供答案。先按文件名和行号回读，再写进排班表。视频片段的位置也要保留原文，不能自动排成凌晨的日程。

[试做志工轮班练习](https://github.com/quanru/obsidian-example-lifeos/blob/main/examples/zh-tw/README.md)

---

Reproduced with LifeOS CLI 0.1.22 and 0.1.30 on Linux, using only the synthetic note above. The agent prompt is for you to try. Results may vary with other versions and vault settings.

[LifeOS Skill](../../README.md) · [Obsidian LifeOS starter vaults](https://github.com/quanru/obsidian-example-lifeos/releases/tag/1.21.0)
