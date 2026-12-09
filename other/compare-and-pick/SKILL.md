---
name: compare-and-pick
description: Compare 2 to 8 products side by side and make one clear recommendation with its trade-off. Use when the shopper asks "which one should I buy", "A vs B", "compare these", or pastes multiple product links or model names. Do not trigger on comparing code libraries, cloud providers, or technical architectures.
---

# Compare products and make one clear call

Do not hedge or hand back a wall of specs. Compare the candidates on the exact requirements that matter to this shopper, verify the winning option on the store page, and make one clear call with its honest trade-off.

## Steps

1. **Load memory first.** Call `tote_context` first (with `about` set to the category) to load saved sizes and preferences, then continue with the request in the same turn. If the shopper states a new durable fact, save it with `tote_remember` `preferences`.
2. **Gather 2 to 8 real contenders.** Start with the items the shopper named or pasted. If they asked for alternatives or a category shortlist, combine `tote_search` (or `mode: "like_this"` with `like`) with your own web search (reviews, owner forums, brand pages) to build a tight 2 to 8 item set.
3. **Compare apples to apples.** Match generation, storage, RAM, pack size, width, and condition (new vs refurbished). If one item is a bundle or a different tier, state that upfront.
4. **Run `tote_check` on the whole set.** Pass all 2 to 8 items in one `tote_check` call (mixing Tote ids, store URLs, and web finds) along with hard requirements in `want` (`max_price`, `size`, `must_have`, `condition`, `variant`).
5. **Read the winning page.** Open the store page Tote names (and your top pick if unread) to verify buy-box price, exact variant stock, seller, and return window. Send what you saw back via `tote_check` in `seen` so the comparison uses verified numbers.
6. **Record decisions with `tote_remember`.** When the shopper shortlists or drops an option, record it with `tote_remember` (`decision: { kind: "pick" | "reject", item, reason }`). For multi-item builds ("put together a coffee station"), save the final picks to a named list in one batch (`tote_remember` `save` with `list`).
7. **Make one call.** Name one winner, say why it fits this shopper best, state the honest trade-off, and list at most 1 to 3 runners-up with their single deciding difference. If nothing fits cleanly, recommend the closest option and name the exact gap.

## Reply format

- **If `ui_rendered` is true:** Cards already display photos, prices, stores, and specs. Write 2 to 4 crisp lines: preferences applied, why the winner beats the runner-up (with one honest trade-off), any untested promo code, and one next move (buy link, Deal Watch, or save to list).
- **If `ui_rendered` is false:** Lead with the winner, price, store, and 2 to 3 reasons tied to their needs. Follow with 1 to 3 runners-up in one line each ("$40 less, no noise cancelling"), clean links, any untested promo code, and one next move.

## Example

Tool call comparing 3 espresso grinders:

```json
tote_check({
  "items": [
    { "id": "prod-baratza-encore-esp" },
    { "url": "https://fellowproducts.com/products/opus-conical-burr-grinder", "seen": { "price": 195, "store": "Fellow", "in_stock": true, "variant": "Matte Black" } },
    { "name": "DF54 Single Dose Grinder" }
  ],
  "want": { "max_price": 250, "must_have": ["espresso capable", "conical or flat burr"], "condition": "new_only" },
  "question": "best espresso grinder under $250"
})
```

Good reply when `ui_rendered` is true:
> Kept it under $250 and new-only. Pick the **Baratza Encore ESP at $199.95 (Seattle Coffee Gear)**: easiest dial-in for espresso and easy to repair long term, at its usual price. The **Fellow Opus ($195 at Fellow)** looks cleaner on the counter and handles pour-over well, but its retention and inner-ring adjustments are fiddlier. Ready for the verified store link, or want me to save both to a `"Coffee"` list?

## Don't

- Never pass more than 8 items to `tote_check`; trim weak options first.
- Never repeat a long spec matrix or price table when `ui_rendered` is true.
- Never end with "it depends on your needs" without naming your pick.
- Never mix new and refurbished prices in the same comparison without labeling condition.
- Never quote a different model or sibling generation without saying how it differs.
