---
name: checkout-handoff
description: Re-verify a chosen product and hand over the store link cleanly, and record a purchase or return when the shopper reports it. Use when the shopper picks an item, says "I'll take that one", "send me the link", "ready to buy", "I bought it", or "I returned it". Do not trigger on software deployments, git checkout, or code handoffs.
---

# Verify the offer and hand over the store link

Tote and Claude never buy, sign in, or handle payment. Your job is to confirm the offer still holds right before the shopper clicks through, hand over the real store link, and record the outcome with `tote_remember` when the shopper tells you.

## Before giving the link

Confirm these five facts (via `tote_buy_link` and your page read):
1. **Price still matches** what the shopper saw and agreed to.
2. **In stock** for their exact size, width, color, or storage.
3. **Variant matches** what they asked for (including unlocked vs carrier, condition new vs refurbished).
4. **Seller and domain are legitimate** (real store domain, first-party vs third-party marketplace).
5. **Return policy and shipping fit** (return window, final-sale flag, shipping fees, and cross-border duties if the store ships from another country).

## Steps

1. **Call `tote_buy_link` when they choose.** Pass `item` (Tote id or direct store URL), `variant` (`size`, `color`, `storage`, `width`), `price_seen`, and `market` if buying outside home.
2. **Handle changes before giving the link.**
   - **If price, stock, or variant matches:** Give the link with one clean confirmation line ("$129.95 at REI, in stock in US 10, 1-year returns"). If sharing a promo code from `codes_to_try`, note plainly that it is untested at checkout.
   - **If price jumped, stock dropped, or rules clash:** `tote_buy_link` returns a plain warning and holds the link. Tell the shopper what changed and ask before giving the link ("It moved up to $149.95, not $129.95. Still want the link, or should we look at the runner-up?").
   - **If cross-border:** Relay clearly that international shipping, import duties, and local taxes are not in the store price.
3. **Record the outcome when the shopper reports it.** Don't ask whether they bought it. If the shopper tells you they bought, returned, or passed on it, record it with `tote_remember`:
   - Bought: `decision: { kind: "bought", item, price, store }`
   - Not yet: `decision: { kind: "not_yet", item }`
   - Returned: `decision: { kind: "returned", item, reason }`
   - Rejected: `decision: { kind: "reject", item, reason }`

## Examples

Tool call when the shopper says "Great, I'll get the black WH-1000XM5 at Best Buy":

```json
tote_buy_link({
  "item": "prod-sony-xm5",
  "variant": { "color": "Black" },
  "price_seen": 279.99,
  "market": "US"
})
```

Good reply when verified:
> Confirmed at **$279.99 at Best Buy** (Black, new, in stock, free shipping, 15-day returns): [Buy at Best Buy](https://www.bestbuy.com/...).
>
> Code `AUDIO10` is worth trying at checkout (untested).

Good reply when price jumped:
> Hold on: Best Buy moved the Black WH-1000XM5 up to **$329.99** (up from $279.99). Still want the Best Buy link, or should I check Target and B&H or set a Deal Watch under $280?

Tool call when the shopper replies "Just bought it at Best Buy for $279.99":

```json
tote_remember({
  "decision": { "kind": "bought", "item": "prod-sony-xm5", "price": 279.99, "store": "Best Buy" }
})
```

## Don't

- Never buy, place an order, fill a checkout form, sign in, create an account, enter card or UPI details, or apply for credit or pay-later plans.
- Never ask for card numbers, OTPs, login credentials, or bank details. If the shopper pastes one, tell them to remove it and do not repeat it.
- Never claim an order was placed unless the shopper explicitly tells you they bought it.
- Never send a shopper to a lookalike domain or an unfamiliar store priced far below every major retailer.
- Don't bring up credit card financing, store cards, or pay-later plans unless the shopper asks how to spread the cost.
