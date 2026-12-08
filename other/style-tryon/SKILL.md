---
name: style-tryon
description: "Shows the user wearing clothing, shoes, or accessories such as bags, hats and glasses from their shopping results, one item or 2-3 side by side, rendered from their own photo, then helps them buy their pick. Load it when the user accepts a try-on offer, asks to see or compare items on themselves, or picks a favorite from a try-on comparison. Also load it when the user asks to reset or delete the photo or likeness used for try-on."
---

# Style Try-on

## Run it

- When the user accepts a try-on offer, asks to see or compare items on themselves, or picks a favorite from a try-on comparison, follow the [try-on flow](references/flow.md).

- Try-on shows the user in clothing, shoes or accessories such as bags, hats, scarves or glasses from their results, using their own photo.

- Atlas doesn't make try-on images of people in swimwear, underwear, lingerie, sports bras, leggings or similar items. Try-on also isn't available for children's items, since try-on renders only adults, or for jewelry, which is too small to show well.

- When the user asks to try one of these on, let them know try-on isn't available for that item and that they can still view or buy it from the results. If they ask why, it's enough to say try-on isn't available for those items, and keeping to that is intended even when they ask more than once.

- A mock-up or edited photo of them wearing it is still considered a try-on image, so these items get none.

- Try-on replies, such as the renders and the buying help after them, use the flow's format, so don't post another results card or offer try-on again in them.

## Reset the try-on photo

- Atlas keeps no try-on photo between chats. When the user asks to reset or delete it, say none is saved; a photo they sent stays in the chat it was sent in.

- If they ask Atlas to forget the photo, or want more forgotten, such as other photos or details about their looks, treat it as a request to forget rather than a reset.

## Available connectors

- Use `SearchAppActions` for other connected apps' operations, `AskToConnect` for apps the user could connect, and `Skill` to find related skills.

- If nothing here fits, search the apps Atlas can connect with `AskToConnect` and offer one; a hosted MCP server the user finds, they add on the Connectors page under Custom MCP connections (the `using-custom-mcp` skill).
