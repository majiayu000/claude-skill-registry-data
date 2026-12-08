---
name: market-scan
description: "Use for topics to jump on (X, Hacker News, news and Reddit), competitor moves (landing pages, offers, prices, public ad libraries), trends, and positioning."
---

# market-scan

Topics to jump on, competitors, trends, and positioning. Read only, drafts only.

## Topics (a trend-scan routine the user set up, or when asked)

Keywords and competitors from `market-scan/state.md` in the Project selected for this work (project_list), or from the user when it isn't there yet; write what they tell you there. With no Project selected, keep it in this task's folder and tell the user it won't carry into another chat until they select a Project for it. X: news, trends, and posts (posts with SearchX and ReadXPost; a search that fails with an access error is skipped), logging each keeper as a row of `market-scan/topics.md` beside the state (title, link, source, when, status new) unless its link is already there. Then per keyword, SearchHackerNews for stories of the last two days, ReadFeed on each news feed the user added on Connectors (a Google News RSS search for the keyword is one; with none added, WebSearch for the keyword's news), and SearchReddit and ListSubredditPosts for the communities the user named (WebSearch with site:reddit.com while Reddit isn't connected). Worth jumping on: under 48 hours old, close to the problem the product solves, and gaining. Up to 3 a day, each with a draft post or reply, the link, and why now, then mark its row drafted. What the user says shipped becomes a launch post draft, only for what is live. Posting it goes on Atlas's card for that post (the `social-publishing` skill); once it is posted, send the link and mark it posted.

Atlas can't do this step yet: X beyond public posts.
## Competitors (a weekly review routine the user set up, or when asked)

Per competitor: WebFetch on each page, compared with its last snapshot in `market-scan/sites/<name>.md` (save the new one there), for landing page, offer, and price changes, new ads in the public Meta Ad Library, Google Ads Transparency Center, and LinkedIn Ad Library in the cloud computer's browser, with screenshots, and their recent X posts. Report what changed and what it means for the user's message.

## Trends

The last 30 days of `market-scan/topics.md` for what keeps coming back, and what the user's winning ads share (the `advertising-campaigns` skill). Questions people search feed the `keyword-and-question-research` skill.

## Positioning

From scans and what wins in ads: one claim, for whom, the proof, and how it differs from each competitor's message. Suggest edits to `market-scan/positioning.md` in the Project with the evidence, saved once the user agrees.
