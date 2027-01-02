---
name: vinted-data
description: "Answer questions with live Vinted data from Scavio. Use when the user asks about Vinted: search second-hand listings on 27 country sites by keyword, condition and price, and read one listing with its price, condition, photos and sold state."
---

# Vinted data with Scavio

Use Scavio's Vinted tools to answer with current public Vinted data. The user's explicit instructions always take priority over this workflow: if they name a tool, a number of results or an output format, follow that.

## Tools

| Tool | What it returns |
| --- | --- |
| `search_vinted` | Search second-hand listings on one of 27 Vinted country sites (fr by default; uk, us, de, pl, es, it, nl, au and more) by keywords, condition and price range, sorted by relevance, newest or price. |
| `get_vinted_product` | Get one Vinted listing by item id or URL: title, description, price and currency, brand, size, condition, color, material, upload time as Vinted words it, category, photos, favourite count, whether it is reserved, sold or can be bought now, and the seller's rating and feedback count. |

## Work in this order

1. Run the narrowest tool that answers the question. Do not call tools the question does not need.
2. Search first when the user gives a name or keyword, then pass the id the search returns to the detail tool. Do not guess ids.
3. Pick the country site the user means; it defaults to France. Put the brand, size or color in the query.
4. Page through more results only when the user asks for more than the first page returns.

## Write the answer

- Answer from the returned data only. Do not invent products, prices, ratings, stock or store details.
- Link the source page for each item you mention when the data includes it.
- Prices, counts and availability change; say they are current as of the request.
- When nothing matches, say so and suggest a different query.
- If a tool returns an error, tell the user what failed in plain language. If the account has no credits left, say that the request could not run.
