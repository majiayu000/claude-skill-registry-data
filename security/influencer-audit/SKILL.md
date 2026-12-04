---
name: influencer-audit
description: Fact-check a trader or crypto influencer on X. Checks the track record they claim against their own dated posts and real prices, and audits their recent tweets for substance versus hype and for a real trading edge. Use when the user shares an X account or tweet and asks whether the person predicted correctly, is legit, or has real skill, or how much of their content is facts versus emotion.
---

# influencer-audit

Judge a trader by the **dated record**: what they posted *before* a move, checked against what price did next. Their own recap is a claim, not evidence. Branch A checks the calls one tweet claims. Branch B audits months of tweets. Both use the tools and wording rules below.

## Tools

- **X: the `twitter` CLI** (uv tool `twitter-cli`). `twitter tweet <url|id> --json` gives one post and its replies; `twitter search QUERY --from HANDLE --since D --until D -t latest -n 40 --json` searches. Read `twitter user HANDLE` first: the account's creation date bounds which claimed calls it could have posted.
  - Search also returns other accounts' posts: keep only `author.screenName == HANDLE`.
  - Empty or invalid JSON means X is rate-limiting. Retry after 20 s or more, and run long sweeps in the background.
  - One query returns about 40 posts, newest first, so a wide window silently drops its oldest posts. Search a month or less per query, and narrow the window when it fills.
  - `twitter user-posts` stops at 200 posts. Use search for history.
  - The full text of a post you quote comes from `twitter tweet <id>`: search output is easy to cut short.
- **Prices:** `scripts/prices.py SINCE BTC ETH …` writes OKX daily candles. For a quick look, call OKX `market/history-candles?instId=BTC-USDT&bar=1W` directly with a browser User-Agent. For HYPE, use Hyperliquid's `candleSnapshot` (coin `@107`). Binance refuses requests from some locations.
- **Images:** download attached media with `?name=orig` and Read them. A screenshot of profits or a balance shows the exchange, and often when the account was funded.

## Branch A: check claimed calls

1. Fetch the tweet. List each claim as: asset, price when called, claimed target or outcome, claimed profit.
2. For each claim, get the price history. Did the move happen, and on which dates did the top and the target trade?
3. Search the author's posts in the weeks before each move, one month per query:
   - the target in each form (`80k`, `80K`, `80,000`);
   - `short`, `shorted`, `dump`, `bearish`, `top`, `bull trap`;
   - the ticker.
   Also search after the move for the first time the claim appears.
4. Test each claim against these patterns:
   - **Late call:** the call exists, but at a later and easier price.
   - **Retrofit:** the target posted before the move differs from the target claimed after it. Look for posts like "no way below $60K" before a drop to $55K.
   - **Borrowed trade:** earlier, the author described the same trade as someone else's.
   - **Drifting profit:** one trade's profit changes from post to post.
   - **Omitted misses:** failed calls on the same asset in the same period.
   - Read phrases in context: "small account" often means follower count, not trading capital.
5. Report one row per claim: the claim, dated quotes with prices, and the verdict. Done when every claim has a verdict backed by a dated quote, or by "no such post found on X in <window>".

## Branch B: audit recent tweets

Work in `<cwd>/<handle>/`. Run the scripts from inside it.

1. Run `scripts/fetch.py HANDLE SINCE UNTIL` in the background. It sweeps 1-day windows for originals and replies, retries after rate limits, and can resume. Afterwards, look for days with no posts and refetch them: reply coverage from search is always partial.
2. Run `scripts/prices.py SINCE <assets the author trades most>`.
3. Run `scripts/labels.py split 4`. Then send four labelers with [`references/labeler-prompt.md`](references/labeler-prompt.md), all in one message.
4. Run `scripts/labels.py summary`. **Verify** the labels:
   - Read every `fact_based=true` tweet at about 300 characters, and about 40 random `false` ones.
   - Fix systematic errors, such as a token the author holds labeled as analysis.
   - A large swing in the fact-based share between chunks points to rater drift. Give the share as a range.
5. Run `scripts/score.py`. Its docstring lists the bias fixes. Compare *hit ignoring stops* with the *random-day baseline*. A gap under about 10 points means no timing edge: the calls only rode the period's trend. The baseline moves with the choice of days, so always report the period and its trend.
6. Report:
   - the `tweets.json` path, with counts of retweets and replies;
   - the category table, with shares of all tweets and of originals;
   - the fact-based share;
   - the number of profit posts and how many report losses (never sum them: updates of one trade repeat);
   - the scored calls against the baseline, by month;
   - a verdict on rationality, skill and insight;
   - the author's incentives: their own token, a paid group, exchange partnerships, paid shoutouts;
   - the limits.

## Wording

- Write "no such post found on X in <window>", not "never said it". Search misses deleted posts, Binance Square, Telegram, and results past the cap.
- Call profit figures unverifiable unless the author shows an exchange statement.
- Write "no measurable edge on checkable calls", not "no skill". Small-cap calls without price data stay unscored.
- When the market moved mostly one way, a caller who always picks that direction looks skilled. State the trend beside every hit rate.
