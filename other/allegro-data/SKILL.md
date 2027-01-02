---
name: allegro-data
description: "Answer questions with live Allegro data from Scavio. Use when the user asks about Allegro: search offers in Poland, Czechia, Slovakia and Hungary, read one offer, and compare every seller of the same product."
---

# Allegro data with Scavio

Use Scavio's Allegro tools to answer with current public Allegro data. The user's explicit instructions always take priority over this workflow: if they name a tool, a number of results or an output format, follow that.

## Tools

| Tool | What it returns |
| --- | --- |
| `search_allegro` | Search offers on Allegro, a marketplace in Poland, Czechia, Slovakia and Hungary, by keywords, condition and price range, sorted by relevance, price, popularity or newest. |
| `get_allegro_offer` | Get one Allegro offer (one seller's listing) by offer number or link: title, condition, price, original price, price with delivery, stock, units sold recently, auction state or fixed price, parameters such as EAN and brand, description, images, delivery methods with price and estimated date, returns, warranty, product rating, product_id for get_allegro_product_offers, and the seller's rating. |
| `get_allegro_product_offers` | Compare every seller's offer for one Allegro product. |

## Work in this order

1. Run the narrowest tool that answers the question. Do not call tools the question does not need.
2. Search first when the user gives a name or keyword, then pass the id the search returns to the detail tool. Do not guess ids.
3. Use the product_id of a search result to compare every seller of the same product. Prices are in the site's currency, PLN by default.
4. Page through more results only when the user asks for more than the first page returns.

## Write the answer

- Answer from the returned data only. Do not invent products, prices, ratings, stock or store details.
- Link the source page for each item you mention when the data includes it.
- Prices, counts and availability change; say they are current as of the request.
- When nothing matches, say so and suggest a different query.
- If a tool returns an error, tell the user what failed in plain language. If the account has no credits left, say that the request could not run.
