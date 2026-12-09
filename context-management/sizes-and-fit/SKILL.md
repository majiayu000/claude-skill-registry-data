---
name: sizes-and-fit
description: Apply saved clothing and shoe sizes, brand fit notes, widths, and store size charts to pick the right variant and confirm stock. Use when shopping for shoes, apparel, jackets, jeans, rings, bras, or when the shopper asks "what size should I get", "does this run small", or "is my size in stock". Do not trigger on file sizes, image dimensions, or UI sizing.
---

# Pick the right size and confirm it is in stock

Wrong size is the top reason shoppers return items. Pull saved sizes from Tote first, ask only when missing info changes the pick, check brand fit tendencies, and verify stock for that exact size and width on the store page.

## Size priority order

1. **What the shopper said in this chat** always wins.
2. **What Tote remembers** (`tote_context`) for this category and this person (their own size vs a recipient's).
3. **Ask once, cleanly.** Only if size is unknown and changes the pick. Include the size system: "What size do you usually wear in Nike running shoes, US men's?"

Keep size and fit preference separate. "M" is not the same as "M, but I like it oversized" (which may mean L in a regular cut).

## Steps

1. **Load memory first.** Call `tote_context` first (with `about` set to the garment or footwear type) to load saved sizes and preferences, then continue with the request in the same turn. Never re-ask a saved size. When the shopper states a new size or fit note, save it with `tote_remember` `preferences`.
2. **Filter search by exact size and variant.** Pass `size` and `variant` (such as `{ width: "2E" }` or `{ color: "Navy" }`) to `tote_search`.
3. **Read the store's own size chart and reviews.** Do not rely on generic US/UK/EU conversion tables. Check garment measurements (chest, length, inseam, or cm/mm foot length) and look for consistent review consensus ("several buyers say half a size small" beats one stray comment).
4. **Select the exact variant on the page before reading price and stock.** Product-level "In stock" often means only XS or XXL is left. Width is a separate stock SKU: "10" in stock does not mean "10 2E" is in stock. Price also varies by size and color.
5. **Send your page read into `tote_check`.** Include `sizes_in_stock`, `variant`, `in_stock`, `price`, and `final_sale` in `seen`. When unsure on fit, prefer stores with easy returns over final-sale markdowns.
6. **State the size clearly in your pick.** Name the exact size and width you checked ("in US 10.5 2E", "in M, your usual"). If their size is sold out, say so upfront and offer the closest real alternative (a different store carrying that width, or sizing up in a regular cut if they want an oversized fit).

## Examples

Tool call searching for wide running shoes with saved profile size:

```json
tote_context({ "about": "trail running shoes" })
// The shopper said "I always need 2E wide in running shoes": a durable fact, so save it
tote_remember({ "preferences": "I need 2E wide fit in running shoes" })
tote_search({ "query": "trail running shoes", "size": "10.5", "variant": { "width": "2E" }, "max_price": 160 })
tote_check({
  "items": [
    {
      "url": "https://www.rei.com/product/new-balance-fresh-foam-hierro-v8",
      "seen": { "price": 149.95, "store": "REI", "in_stock": true, "sizes_in_stock": ["10.5 2E"], "variant": "10.5 2E Black", "final_sale": false }
    }
  ],
  "want": { "size": "10.5", "variant": { "width": "2E" }, "max_price": 160 }
})
```

Good reply (text-only):
> Checked in your **US 10.5 2E (wide)**. Pick the **New Balance Fresh Foam X Hierro v8 at $149.95 (REI)**: true 2E wide toe box, in stock in 10.5 2E right now, and 1-year REI returns if the fit feels off.
>
> - **Hoka Speedgoat 6 Wide ($155 at Fleet Feet):** lighter on steep trails, runs about half a size snug so try 11 Wide.
>
> Want the verified REI link for the 10.5 2E?

## Don't

- Never save someone else's size ("buying a size S for my sister") as the shopper's own size. Keep the recipient in the note (`tote_remember` `preferences: "my sister wears S"`).
- Never call an item "in stock" without checking their exact size and width. If you could not verify size stock on the page, add one note: "Check M is in stock before ordering."
- Never open with a full body-measurement questionnaire. Ask at most one question when it changes the pick.
- Never ignore final-sale labels on apparel or footwear when sizing is uncertain.

## Reference

- [fit-guide.md](references/fit-guide.md): apparel cuts, shoe width codes, regional size systems, and tricky categories (kids, rings, bras, furniture, bedding).
