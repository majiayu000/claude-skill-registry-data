---
name: gift-planning
description: Plan and pick gifts for friends, family, partners, or coworkers using Tote's saved recipients, budgets, dates, and lists. Use when the shopper says "gift for", "birthday present", "anniversary idea", "Secret Santa", "holiday shopping for", or asks what to get someone. Do not trigger on coding, event logistics, or non-shopping requests.
---

# Plan gifts that fit the person and arrive on time

A great gift matches the recipient, avoids repeats, arrives before the date, and can be exchanged if it misses.

## Steps

1. **Load saved recipients first.** Call `tote_context` with `about` set to the gift and recipient ("birthday gift for my sister Maya"). Check Tote's saved Friends & Family details (sizes, likes, dislikes, avoided brands, past gifts, dates, and ship-to country) so you never re-ask what is already known. Continue in the same turn.
2. **Fill only missing essentials.** If critical details are missing, ask at most one short message covering only what changes the pick:
   - Who they are and what they actually use or enjoy (and any no-gos like allergies or "no more mugs").
   - Budget (keep a range as a range, like "$50 to $70"; today's budget beats a remembered one).
   - Arrival deadline and ship-to country or city (if shipping abroad, shop local stores in that country and pass `market`).
3. **Save recipient details with `tote_remember`.** Save new durable facts with `tote_remember` `preferences`, one plain line per person: `"my girlfriend Maya wears size S top and 7 shoe, loves Aesop, hates florals, birthday March 3, budget $150"`. Never save a recipient's size as the shopper's own size.
4. **Search wide and avoid repeats.** Run your own web search (hobby forums, niche gift guides) alongside `tote_search` with `mode: "gifts"` and `for: "<recipient>"`. Skip items Tote shows were already bought or rejected for this person. Prefer upgrades to something they use daily over random new hobbies, and avoid sizing guesswork unless you know their size or choose forgiving fits (scarves, throws, mugs, accessories).
5. **Verify arrival, price, and gift returns.** Send 2 to 8 specific picks into `tote_check`. Open the winning store page to confirm delivery estimate to the recipient's area before the deadline, return or exchange window (note extended holiday returns when shown), and gift options (gift receipt or price hiding) when helpful.
6. **Save to a named gift list.** When building a shortlist or shopping for multiple people, save picks to a named list with `tote_remember` (`save` with `list`, such as `"Maya Birthday"` or `"Holiday Gifts"`). Saving renders the list card.

## Examples

Tool calls for "Need a birthday gift for my dad under $100, arrives by Friday":

```json
tote_context({ "about": "birthday gift for my dad" })
tote_search({ "query": "golf accessories or coffee gear gift", "for": "my dad", "max_price": 100, "mode": "gifts" })
tote_check({
  "items": [
    { "id": "prod-fellow-carter-move-mug" },
    { "url": "https://www.rei.com/product/yeti-rambler-travel-mug", "seen": { "price": 42, "store": "REI", "in_stock": true } },
    { "name": "Blue Tees Series 2 Pro Golf Rangefinder" }
  ],
  "want": { "max_price": 100 }
})
// Save approved shortlist to a gift list:
tote_remember({ "save": [{ "item": "prod-fellow-carter-move-mug", "list": "Dad Birthday" }] })
```

Good reply (text-only):
> Using what you told me about your dad (loves golf, hates clutter, under $100, needed by Friday). My top pick is the **YETI Rambler 20 oz Travel Mug at $42 (REI)**: fits golf cart cupholders, arrives Thursday with standard shipping, and easy 1-year REI returns.
>
> - **Fellow Carter Move Mug ($35 at Fellow):** slimmer lid for coffee aroma, slower shipping this week.
> - **Titleist Pro V1 Dozen ($55 at Dick's):** safe backup if you want pure golf gear, free same-day pickup.
>
> Worth checking: confirm Thursday delivery for his ZIP before ordering. Want the verified REI link, or should I save these to a `"Dad Birthday"` list?

## Don't

- Never save a recipient's size, likes, or budget as the shopper's own profile preferences.
- Never pick clothing in an unknown size when a no-size gift or forgiving fit works better.
- Never ignore shipping cutoffs or ship cross-border (such as US to India) when a local store in the recipient's country avoids customs delays.
- Never recommend strong-taste consumables (perfume, specialty coffee roast, allergens) unless the shopper confirmed their taste.
