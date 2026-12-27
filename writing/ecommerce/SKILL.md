---
name: ecommerce
description: "Find, judge and build an online business from money that already flows - arbitrage of leaks, reviews, returns, competitor gaps, post-purchase revenue and local markets; dropshipping, print on demand, digital products, Amazon FBA, affiliate; existing businesses with a named problem to rebuild better; proven demand only; scored on risk, work, cost, limits, revenue, brand and exit. Use for ecommerce, sklep internetowy, biznes online, arbitraz, revenue leakage, review mining, return rate, dropshipping, POD, FBA, affiliate, digital product, Shopify, Stripe, Acquire, czym handlowac, brand na lata, brand na sprzedaz, pasywny biznes."
metadata:
  priority: "2"
  tags: "#ecommerce #business #arbitrage #shopify #stripe #amazon #affiliate #pod #dropshipping #research #decisions #scoring #domain-business"
  requires: "skill:rules skill:paying-demand skill:founder ?skill:economist ?skill:scrape-everything ?skill:which-license ?cmd:curl ?cmd:jq|python3"
  upstream: "his request 2026-12-06; facts dated in references/sources.md"
---

# ecommerce

His wish (2026-12-06): one solid folder for e-commerce business finding - arbitrage in many forms, studied on Stripe,
Trustpilot, Shopify, G2, Acquire and Reddit; existing businesses with problems that can be rebuilt better, aimed at
specific problems in ratings and sales; only proven demand; a score on risk, work, cost, limits and revenue; a brand
that lasts for years or can be sold; scalable and as passive as it gets. `paying-demand` is the same method for
mobile apps; this one is for things that are sold.

## Always

- **Proven demand or stop.** Demand is proven only by money that already changed hands: verified revenue, sales of a
  named product, a listed business with a profit and loss. Search volume, a trend, a "hot niche" video and a revenue
  screenshot are not proof. Without proof the score is 0 and the work ends there (`ecommerce (scoring)`).
- **Start from a business that earns and has a named, counted problem** (reviews, refunds, returns, a missing market,
  a leak), then build the version that fixes exactly that. A copy that fixes nothing is not an answer.
- Every figure carries its source, its date and one label: verified, estimate, or claim by a seller of the thing.
  Vendor blogs sell something; their numbers are claims. A number not found is written "not found", never filled in.
- **A source has terms.** Before pulling data from a site, read what its terms allow (`ecommerce (sources)`): use the
  official API or ask, and keep the raw data out of anything published.
- **Gates before points**: proven demand, allowed by the platforms and payment processor it needs, positive unit
  economics after fees at a realistic return and chargeback rate, doable by one person. A failed gate ends the idea.
- "Passive" is a number: hours a week at steady state and the tasks that stay (support, returns, ads, tax, supplier).
  No model here is zero work; the score says how close it gets.
- End with one table, best first, and the one cheap experiment for this week (`ecommerce (report)`). He decides.

<!-- digest -->

## The method

1. **Pick the lever** that fits the question (table below), or run several over the same business.
2. **Money first.** List businesses or products with proof of revenue (`ecommerce (sources)`: TrustMRR for Stripe-
   verified SaaS and digital, Acquire listings with a profit and loss, marketplace sales rank and review velocity,
   public company results). Label each figure.
3. **Find the named problem** in its own words: 1-2 star reviews, refund and return reasons, Reddit threads, support
   forums, G2 and Shopify App Store reviews (`ecommerce (review-mining)`). Count; keep few short quotes.
4. **Check that the problem is fixable and the fix is not what they already do.** A complaint everyone has and no one
   can fix (price of steel, shipping time from China) is a market fact, not a gap.
5. **Design the better version**: what it fixes, what it costs to run, what it needs from suppliers and platforms.
6. **Score it** (`ecommerce (scoring)`): gates, then seven axes, then the cash at risk and the kill criterion.
7. **Decide brand or exit** (`ecommerce (brand-or-exit)`): how it is built changes whether it can be sold.
8. **Cheapest experiment**: a landing page with a real checkout, a pre-order, a listing, a sample batch - something
   that costs a few dozen units of money and ends in a yes or a no on a number set beforehand.

## The levers

| lever | where the money hides | proof of demand | main risk | passive | part |
|---|---|---|---|---|---|
| revenue leakage hunting | failed payments, churn, abandoned carts, unbilled usage, coupons stacking, refunds not recovered, fees | a business's own numbers (yours, or a client's with consent); Stripe Recovery analytics | the saving is small unless the base is big | medium | `revenue-leakage` |
| review mining | the 1-2 star reviews of a seller that earns | its sales and its review count | reviews are biased and sometimes fake; terms of the site | high once built | `review-mining` |
| return-rate arbitrage | categories with high returns where a better description, size guide, fit or packaging cuts them | public return rates by category; a seller's own return reasons | returns can be fraud, not product | medium | `return-rate` |
| competition-gap arbitrage | demand on one platform, country or price band that no good seller serves | sales and reviews of the weak seller | the gap closes when someone big looks | medium | `competition-gap` |
| post-purchase revenue | after the order: reorder, refill, upsell, warranty, accessories, returns portal, referral | repeat rate of the category | a Shopify app market full of clones | high | `post-purchase` |
| localization arbitrage | a product that sells well in one language or country and is missing in another | sales in the source market; the gap in the target | VAT, customs, language, law, returns | medium | `localization` |
| dropshipping | margin between a supplier and a shop | the product's ad and sales evidence | Stripe restricts it, tariffs, supplier, chargebacks | low | `dropshipping` |
| print on demand | designs on blanks made to order | what a niche already buys | margins 20-35% at best, platform dependence | medium | `print-on-demand` |
| digital products | templates, tools, courses, files: no stock, no shipping | a competitor's verified revenue | refunds, piracy, a crowded shelf | high | `digital-products` |
| Amazon FBA | private label or wholesale on the largest marketplace | the sales rank of the product | fees, ads cost, account suspension, inventory cash | medium | `amazon-fba` |
| affiliate marketing | commission for sending buyers | what the merchant pays out, a site's traffic | commission changes, traffic from one search engine | high once ranked | `affiliate` |

## Where he can win (as one person)

Software and digital goods have no stock, no returns by post and tax that is simpler; they pass most gates. Physical
goods need cash in stock and a supplier he can inspect (he repairs hardware, so quality of a physical product is a
strength to use: test the unit, read the failure modes in the reviews, fix them at the source). Choose what one person
can keep running from a laptop; every employee, warehouse or custom order costs passivity points.

## Parts

Read the part when the task matches.

- [scoring](references/scoring.md) - gates, seven axes, weights, the cash at risk, the kill criterion; use for every idea.
- [sources](references/sources.md) - Stripe, TrustMRR, Trustpilot, Shopify, G2, Acquire, Reddit, Amazon, and what each allows.
- [review-mining](references/review-mining.md) - pulling and clustering complaints into a counted list of problems.
- [revenue-leakage](references/revenue-leakage.md) - finding money lost inside a business that already sells.
- [return-rate](references/return-rate.md) - returns by category and what cuts them.
- [competition-gap](references/competition-gap.md) - a seller that earns but serves badly, a market with no seller.
- [post-purchase](references/post-purchase.md) - revenue after the first order.
- [localization](references/localization.md) - taking a proven product to another country, with the duties and VAT.
- [dropshipping](references/dropshipping.md), [print-on-demand](references/print-on-demand.md),
  [digital-products](references/digital-products.md), [amazon-fba](references/amazon-fba.md),
  [affiliate](references/affiliate.md) - the five models, each with its numbers and kill criteria.
- [brand-or-exit](references/brand-or-exit.md) - building for years or for sale; what a buyer pays for.
- [report](references/report.md) - the table and the experiment, and where the finished report is saved.

## Rules

- No claim of earnings, safety or legality without a source; "likely" and "not checked" are allowed, a guess dressed as a fact is not.
- Never scrape a site whose terms forbid it; never buy, write or incentivize reviews; never copy a seller's images,
  text or trademark. Rebuild the *solution*, not the listing.
- Check the payment processor's prohibited and restricted list and the marketplace's rules before the first line of work.
- Tax, VAT, customs, product safety and consumer law differ by country: name the one it is sold into and read the
  authority's page; this skill is not legal or tax advice.
- A finished report is saved (`ecommerce (report)`), not left in chat; ideas that lose go to a kill list with the
  reason, so the question is not asked again.
