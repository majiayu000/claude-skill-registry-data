---
name: social
description: Turn an article or URL into posts for each social network (Facebook, LinkedIn, Threads, Bluesky, Telegram and more), and publish them to connected channels through Wriai after your approval.
license: MIT
metadata:
  author: Wriai
  version: 0.2.0
---
<!-- shared: wriai-connection.md, vi-writing-rules.md -->

# Social posts from an article

Read `references/wriai-connection.md` and decide the tier. Vietnamese posts follow `references/vi-writing-rules.md` (no unproven superlatives).

## Step 1: source

An article URL, a Wriai article ID (`wriai_get_article_status`), or text pasted by the user. Read it and extract: the main promise, 3-5 concrete takeaways (numbers only with their source), the target reader, the link to share, and a featured image URL if there is one.

## Step 2: channels

**Wriai tier:** `wriai_list_social_channels` (free). Show `platform | name | status | last posted`. Skip channels with status `ERROR` or `EXPIRED` and tell the user to reconnect them in Wriai > Social. Ask which channels to use (default: all active).
`wriai_social_history` with `articleId` or the URL's article (free) shows if this article was already shared; warn about duplicates.

**Free tier:** ask which networks they use; write the posts for copy-paste; end with the setup hint (publishing to 10+ networks in one step).

## Step 3: write one post per platform

| Platform key | Style |
|---|---|
| `facebook` | Hook in the first line (problem or surprising fact), 3-5 short lines of value, a question or CTA. Link in the first comment works better than in the post. |
| `linkedin` | Professional angle: a lesson, data point or decision. 3-6 short paragraphs, no hashtag wall (max 3). |
| `threads`, `bluesky`, `mastodon` | One idea, under ~450 characters (Bluesky max 300), conversational. |
| `instagram` | Caption: hook, 3 takeaways, CTA "link in bio"; needs an image. |
| `community` (Telegram, Discord) | Title line + 3-5 bullets + link. |
| `blog` (Tumblr, Dev.to, WordPress) | Title + 2-3 paragraph excerpt + "Read the full article". |
| `google_business` | Short local update, 1-2 sentences, CTA. |

Rules: match the brand voice and language; no invented claims, quotes or numbers; no clickbait that the article does not deliver; emoji only if the brand uses them.

## Step 4: preview and publish (Wriai tier)

Show every post with its channel, plus: link, image, first comment (on/off and text), and the cost: **500 credits per channel that posts successfully** (failed channels are free). Let the user edit. Wait for a clear yes.

Then `wriai_publish_social` with:
- `channelIds`: the chosen channel IDs;
- `contents`: `{ "facebook": "...", "linkedin": "...", "threads": "...", "community": "...", "blog": "..." }`;
- `content`: a fallback text for any other channel;
- `url`, `imageUrl`, `title`, `articleId` (when it is a Wriai article);
- `firstComment: true` and `firstCommentText` (e.g. "Full guide: <url>") unless the user turned it off.

Report each channel: `POSTED` with the post URL, or `FAILED` with the error and the likely fix (reconnect the channel, image required on Instagram, text too long on Bluesky).

## Output

1. Summary block (channels, credits used).
2. Posts per platform (always shown, even after publishing, so the user can reuse them).
3. Results table after publishing.
