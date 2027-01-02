# Does a cancelled Obsidian task count as a completed delivery?

A volunteer asks how many things the team delivered. The completed-task query returns three rows. One of them says “Hire projector”. Reporting that the team hired a projector would be wrong.

## Read the status behind the checkbox

Save the following lines as `Desk.md` in a new empty folder. Keep the blank space inside each unchecked box and preserve indentation.

```markdown
- [ ] Return key
- [x] Deliver chairs
- [X] Send map
- [-] Hire projector
- [/] Print signs
- [?] Check room
- [>] Move boxes
- [!] Order lunch
```

With LifeOS CLI installed, run these commands from that folder.

```sh
lifeos tasks todo vault=. --json
lifeos tasks done vault=. --json
lifeos tasks all vault=. --json
```

For this exercise, the team uses a dash to mark a cancellation. Compare the raw symbols with the `statusType` field before writing the report.

| Lines | Symbol | Status in the export | In the done query? |
| --- | --- | --- | --- |
| 1 | space | TODO | no |
| 2–3 | x and X | DONE | yes |
| 4 | - | CANCELLED | yes |
| 5 | / | IN_PROGRESS | no |
| 6–8 | ?, > and ! | TODO | no |

The done query returns lines 2, 3 and 4. All three have `checked` set to true. Only two have `statusType` set to DONE. For a delivery count, keep the two completed actions and report the cancellation separately. A team using custom symbols should check its own conventions before treating an unfamiliar mark as an instruction.

## Write the update

> Read Desk.md and give the organizer a two-sentence handoff. Separate completed work, cancelled work and work underway. Quote the line numbers. Leave dates unspecified.

A defensible answer reads “Chairs were delivered and the map was sent (2–3). Projector hire was cancelled (4), and sign printing is underway (5).” Nothing in these notes tells us which week that happened. The question mark on line 6 also gives no evidence that someone actually checked the room.

## 中文核对

如果把 done 返回的三行统统计入交付，会多算一次投影仪租用。第 4 行已关闭，状态却是取消。需要列本周交付时，还要另找完成日期。这里八行都没写日期，不能推断本周完成了两项。

---

Reproduced with LifeOS CLI 0.1.22 and 0.1.30 on Linux, using only the synthetic note above. The agent prompt is for you to try. Results may vary with other versions and vault settings.

[LifeOS Skill](../../README.md) · [Obsidian LifeOS starter vaults](https://github.com/quanru/obsidian-example-lifeos/releases/tag/1.21.0)
