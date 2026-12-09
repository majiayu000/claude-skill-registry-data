---
name: deal-hunting
description: Hunt real sales, Black Friday and Cyber Monday deals, live deal drops, local weekly store flyers, promo codes, and Deal Watch alerts. Use when the shopper asks for deals, discounts, sales, flyers, coupons, promo codes, or to watch an item for a price drop. Do not trigger on business sales pipelines or B2B software deals.
---

# Hunt real deals without falling for fake sales

Separate genuine markdowns from inflated holiday "was" prices. Use Tote's deals intel alongside your own web search, verify real prices on store pages, and set Deal Watches when waiting beats buying today.

## Where Tote deals intel works

Live deal drops (`data.deals.drops`), promo codes (`codes_to_try` / `data.deals.codes_to_try`), and regional deals coverage run across **US, GB (UK), DE (Germany), CA (Canada), and AU (Australia)**. Local weekly store flyers (`data.deals.local_flyers`) appear automatically when Tote has a ZIP or postal code (especially US and Canada). Pass `market` when shopping outside home. For other markets (such as India), search local retailers directly and feed candidates into `tote_check`.

## Steps

1. **Load memory first.** Call `tote_context` first (with `about`: the sale, category, or item) to load saved sizes and preferences, then continue with the request in the same turn. If the shopper states a new durable fact (like a postal code), save it with `tote_remember` `preferences`.
2. **Pull live deals, flyers, and codes.** Call `tote_search` with `mode: "deals"` (or `mode: "find"` for a specific item) alongside your own web search. Inspect:
   - `data.deals.drops`: live markdowns from public deal listings. Treat as leads until you open the store page.
   - `data.deals.local_flyers`: nearby weekly circular specials. Note `valid_until` dates and local store availability.
   - `data.deals.codes_to_try` and `tote_check` `codes_to_try`: public store promo codes with exclusions or minimums.
3. **Verify before calling anything a deal.** Open the store page for your pick (flash deals and doorbusters sell out fast) and send your read into `tote_check` as `seen`. Check the 90-day usual price and 90-day low. Reject fake "was" prices and cut-down holiday doorbuster models.
4. **Name stores, never aggregators.** Say "Best Buy", "Target", "REI", "Amazon", or "Woot". Never cite a deal or coupon aggregator site as the store.
5. **Label promo codes honestly.** Every code from `codes_to_try` has `tested_at_checkout: false`. Never subtract it from the headline price. Say: "Try `SAVE15` at checkout (untested, may exclude clearance)."
6. **Set or manage Deal Watch when waiting wins.** When an item sits at its normal price or the shopper wants a lower price, offer a target price and save it with `tote_remember`:
   - Start watching: `tote_remember({ save: { item, watch: true, target_price } })`.
   - Check watches: `tote_watch({ action: "status" })`.
   - Scheduled check: `tote_watch({ action: "run" })`. **Stay silent and send nothing when `notify` is false.**
   - Stop a watch: `tote_watch({ action: "stop", watch: "<id or name>" })`.

## Examples

Tool calls for Black Friday headphones deals under $250:

```json
tote_context({ "about": "Black Friday noise-cancelling headphones" })
tote_search({ "query": "noise cancelling headphones", "mode": "deals", "max_price": 250, "market": "US" })
// If they want to wait for a drop:
tote_remember({ "save": { "item": "prod-sony-xm5", "watch": true, "target_price": 249, "list": "Black Friday" } })
```

Good reply when `ui_rendered` is true:
> Checked live Black Friday drops in the US under $250. The **Bose QuietComfort at $199 (Best Buy)** is the real deal here: $150 under its usual $349 and in stock now. The Sony XM5 is still $299 (normal sale price), so hold off there. Want the Best Buy link for the Bose, or should I set a Deal Watch on the XM5 under $249?

## Don't

- Never quote a `data.deals.drops` listing price as confirmed today without opening the store page; say "listed at $X".
- Never promise an untested promo code will work or bake it into the headline price.
- Never send a message on a scheduled `tote_watch` run when `notify` is false.
- Never cite an old deal post or article without its date ("a March deal post had it at $254").
- Never promise price matching or price adjustments without checking the store's current policy page (most exclude Black Friday and marketplace sellers).

## Reference

- [sale-seasons.md](references/sale-seasons.md): global sale calendars (US, CA, UK/EU, AU, India), doorbuster traps, and price-match rules.
