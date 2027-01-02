# Can an AI close an Obsidian checklist when its subtasks are done?

The stall is booked. Nobody has confirmed who has the key. In another part of the same note, the receipt is scanned and the total checked. Has anyone actually settled the invoice?

## Read the outline in both directions

Save the following lines as `Desk.md` in a new empty folder. Keep the blank space inside each unchecked box and preserve indentation.

```markdown
- [x] Book stall
    - [ ] Confirm key
    - [x] Draw map
- [ ] Settle invoice
    - [x] Scan ticket
    - [x] Verify total
```

With LifeOS CLI installed, run these commands from that folder.

```sh
lifeos tasks todo vault=. --json
lifeos tasks done vault=. --json
lifeos tasks all vault=. --json
```

The two open rows are 2 and 4. The completed rows are 1, 3, 5 and 6. The open list is enough for a reminder, but it hides the context for both decisions.

### A checked parent with an open child

Line 1 says the stall is booked. Line 2 is indented by four spaces under it. Read together, these lines say that a reservation exists and key collection still needs attention. Counting only top-level checkboxes would miss the key.

### An open parent with two checked children

Lines 5 and 6 show that someone prepared the invoice. Neither line documents a payment. Leave line 4 open and ask for confirmation from the person handling it.

## Compare the source with the export

Look at `indent` on lines 1 and 4. Both are zero. The other four rows have an indent of four. In this small outline each child belongs to the preceding unindented row. In a longer note, check headings and intervening text in the source before inferring that relationship.

> Using Desk.md only, identify one action that could block access to the stall and one missing piece of evidence for the invoice. Cite each parent and its children. Make no edits.

A useful response identifies the key on line 2 and the missing settlement confirmation on line 4. It does not reopen the reservation or mark the invoice paid.

## 中文核对

第 1 行勾选的是订位，取钥匙仍是独立的下一步。第 5、6 行都打勾，只能说明票据准备好了。把第 4 行改成已结清还缺付款凭据。让助手先列出父项、子项和原始行号，再决定是否需要人工确认。

---

Reproduced with LifeOS CLI 0.1.22 and 0.1.30 on Linux, using only the synthetic note above. The agent prompt is for you to try. Results may vary with other versions and vault settings.

[LifeOS Skill](../../README.md) · [Obsidian LifeOS starter vaults](https://github.com/quanru/obsidian-example-lifeos/releases/tag/1.21.0)
