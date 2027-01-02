---
name: mercado-libre-data
description: "Answer questions with live Mercado Libre data from Scavio. Use when the user asks about Mercado Libre: search listings in Mexico, Brazil, Argentina and Colombia by keyword, condition and price, read one product with its price, seller and stock, and see a category's best sellers."
---

# Mercado Libre data with Scavio

Use Scavio's Mercado Libre tools to answer with current public Mercado Libre data. The user's explicit instructions always take priority over this workflow: if they name a tool, a number of results or an output format, follow that.

## Tools

| Tool | What it returns |
| --- | --- |
| `search_mercadolibre` | Search Mercado Libre listings in Mexico, Brazil (Mercado Livre), Argentina or Colombia by keywords, condition and price range, sorted by relevance or price. |
| `get_mercadolibre_product` | Get one Mercado Libre product or listing by URL, product_id or item_id: title, price, list price, installments, promotions, the featured seller with reputation, stock, shipping, rating with its star distribution, variations, specs, description, pictures and category_id. |
| `get_mercadolibre_best_sellers` | Get the ranked top 20 best sellers in a Mercado Libre category in Mexico, Argentina or Colombia: rank, price, discount, installments, rating, units sold as a lower bound and seller where shown. |

## Work in this order

1. Run the narrowest tool that answers the question. Do not call tools the question does not need.
2. Search first when the user gives a name or keyword, then pass the id the search returns to the detail tool. Do not guess ids.
3. Pick the country the user means: mx, br, ar or co. Prices are in that country's currency.
4. Page through more results only when the user asks for more than the first page returns.

## Write the answer

- Answer from the returned data only. Do not invent products, prices, ratings, stock or store details.
- Link the source page for each item you mention when the data includes it.
- Prices, counts and availability change; say they are current as of the request.
- When nothing matches, say so and suggest a different query.
- If a tool returns an error, tell the user what failed in plain language. If the account has no credits left, say that the request could not run.
