---
name: price-check
description: Verify whether a product price or sale is actually a good deal. Use when the shopper asks "is this a good price", "is this deal real", "can I get this cheaper", "should I buy now or wait", or pastes a product URL to check. Do not trigger on stock market prices, SaaS pricing, or API pricing.
---

# Check whether a price or deal is real

A real deal sits clearly below what this exact item usually sells for, at a trustworthy store, today. A crossed-out "was" price is never proof.

## Checklist (run in order)

1. **Load memory first.** Call `tote_context` first (with `about` set to the product) to load saved sizes and preferences, then continue with the request in the same turn. If the shopper states a new durable fact, save it with `tote_remember` `preferences`.
2. **Pin exact model and variant.** Confirm model number, generation, size, width, color, storage, carrier, and pack size. "AirPods Pro 2" is not "AirPods Pro 3"; a 128 GB price is not a 256 GB price.
3. **Open the store page first.** Read the buy-box price for the selected variant, never "List", "Was", "MSRP", or "Compare at". Note conditions beside the plain price (member-only, clip coupon, cart-only, bank card offer).
4. **Check landed cost and logistics.** Read shipping, free-shipping thresholds, handling or platform fees, oversized fees, delivery date if there is a deadline, and cross-border import duties if shipping from another country.
5. **Check seller, condition, and returns.** Read "Sold by" and "Ships from" (first-party vs third-party marketplace). Confirm condition (new vs refurbished, renewed, open-box, or used). Check return window, return shipping cost, and final-sale status.
6. **Judge against history and other stores.** Call `tote_check` with the link and your page read in `seen`, plus any other store offers you found via web search. Compare today's price against the 90-day usual price, 90-day low, major retailers, and the brand store.
7. **Call out fake "was" prices plainly.** Flag inflated reference prices, permanent "60% off" markdowns, countdown timers, huge discounts off MRP, or store-exclusive holiday model numbers.
8. **Make the buy-or-wait call.** Use `decision_signal` and `next_affordances`:
   - **Buy now:** at or near 90-day low, needed soon, or stock in their size is low.
   - **Wait / Deal Watch:** sitting at normal price or above usual, or a major sale is days away. Propose a Deal Watch with a concrete target price (`tote_remember` `save` with `watch: true, target_price`).

## Honesty labels (say once, plainly)

- Page you opened: "$189 at Best Buy".
- Unopened listing or deal drop: "listed at $189 at Best Buy" (never call it in stock).
- Article or older deal post: "a March post had it at $179".
- Promo codes (`codes_to_try`): always note **untested at checkout**; never subtract them from the headline price.
- Usual price: "usually $269". If there is no price history, make no deal claim and show current prices across major stores instead.

## Example

Tool call after opening a Best Buy link the shopper pasted:

```json
tote_check({
  "items": [
    {
      "url": "https://www.bestbuy.com/site/sony-wh1000xm5/6505727.p",
      "seen": {
        "price": 279.99,
        "was": 399.99,
        "currency": "USD",
        "store": "Best Buy",
        "in_stock": true,
        "variant": "Black",
        "seller": "Best Buy",
        "final_sale": false
      }
    }
  ],
  "question": "is this a good price?"
})
```

Good reply (text-only):
> **$279.99 at Best Buy is a real deal** on the Sony WH-1000XM5 (Black, new, sold by Best Buy, free shipping, 15-day returns). It usually sells around $329, and $279.99 matches its lowest price in 90 days. The "$399.99 was" price is MSRP, not what stores charge lately.
>
> **Next move:** Good time to buy now if you want them. Want the verified store link, or should I set a Deal Watch if they dip under $250?

Good reply when the deal is fake:
> **$189 is its normal price**, not a real sale. The "$299 was" price is inflated; major stores have sold this exact model around $185 to $195 for months. Shipping is free and it is new from an authorized seller, so it is fine if you need it this week, otherwise skip the rush. Want me to watch it for under $165?

## Don't

- Never quote "X% off" from a store's "was" price unless the usual price backs it up.
- Never compare a refurbished, renewed, or open-box listing against a new price.
- Never make an unusually low listing from an unfamiliar seller the pick without opening and verifying it.
- Never bypass CAPTCHAs, bot walls, or sign-in walls. If a page will not load after one retry, say so and share what you do know.

## Reference

- [store-notes.md](references/store-notes.md): store-by-store reading quirks (Amazon, Walmart, Target, Best Buy, Costco, B&H, eBay, Flipkart, Myntra, and more).
