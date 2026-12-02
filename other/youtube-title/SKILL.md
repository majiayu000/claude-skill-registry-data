---
name: youtube-title
description: "Pick the best YouTube title for a recorded video. Reads the transcript, learns the creator's business and audience, finds outlier titles in the niche (videos with 3x or more their channel's usual views), pulls real YouTube and Google searches (autocomplete), and returns 10 scored titles with one pick that fits the video, the search demand and the business. Use for \"youtube title\", \"title for this video\", \"best title\", \"title ideas\", \"SEO title\"."
when_to_use: "You have a YouTube video transcript (or the video file) and want a title that gets clicks, ranks in search and brings the right audience to your business or personal brand."
author: Johann (@johannships)
version: 1.0.0
---

# YouTube title

Give Claude the transcript of a video you recorded. It returns 10 titles scored on clicks, search
and business fit, with one pick and the evidence behind it.

## What you get
Folder: `titles/<video-slug>/`
1. `CONTEXT.md`: the video's promise, audience and key terms; the business or brand it should serve.
2. `OUTLIERS.md`: outlier videos in the niche with views, channel median, multiple and the title
   pattern each one uses.
3. `SEARCH.md`: real searches from YouTube and Google autocomplete for the video's topic.
4. `TITLES.md`: 10 titles in a table (title, characters, clicks 1-5, search 1-5, business fit 1-5,
   honest to the video yes/no, pattern borrowed), the pick, 2 backups, and thumbnail text that
   pairs with the pick.

## Steps

### 1. Read the transcript
If you only have a video file, transcribe it first (for example with whisper). Write down:
- the promise in one sentence (what the viewer gets),
- who it is for,
- the named tools, brands, numbers and outcomes that actually appear in the video,
- the strongest line said on camera (often the best title or thumbnail text).

### 2. Learn the business
Look for context before asking: CLAUDE.md, a README or brand doc in the project, memory, the
creator's website or channel About page. Capture: what they sell, who buys, the goal of this video
(leads, community joins, sponsors, personal brand), and words the brand should own. If nothing is
found, ask the creator 3 questions: what do you sell, who is your buyer, what should this video
lead to.

### 3. Find outlier titles
Requires yt-dlp (`brew install yt-dlp` or `pip install yt-dlp`). Public data, no login.
```
python3 scripts/outliers.py titles/<slug> "query 1" "query 2" ... --per 15 --min 3
```
- 5 to 8 searches across the topic and neighbouring niches.
- Outlier = views divided by the median of that channel's 20 latest long-form uploads. Keep 3x+.
- If the Agent Reach skill or tool is installed, also scan Reddit and YouTube comments for how the
  audience phrases the problem; those words make strong titles.
- For each outlier write the pattern: number list, "I tried", question, money or "free", vs, warning,
  "stop doing X", result with a timeframe, curiosity gap, brackets.

### 4. Pull real searches
```
python3 scripts/suggest.py "main topic" "topic for <audience>" "how to <outcome>" --expand
```
Autocomplete shows what people actually type (it has no volumes). Choose 1 primary phrase that the
video truly answers, and 1 or 2 secondary phrases for the description.

### 5. Write and score 10 titles
Mix: 4 search-first (the phrase leads), 3 outlier-pattern adaptations, 3 brand or curiosity angles.
Rules:
- Under about 60 characters so nothing is cut off; put the search phrase in the first 3 to 5 words
  for search titles.
- Honest: every claim, number and tool in the title appears in the video. No clickbait the video
  does not pay off.
- One idea per title. Brackets or a colon can add the second half of the hook.
- The title and thumbnail work as a pair: the thumbnail text must not repeat the title.
- Avoid words the brand would not say out loud.

Score each 1 to 5 on clicks (curiosity, specificity, emotion), search (matches a real search), and
business fit (attracts the buyer or community member, not just viewers). Pick the highest total
that is honest. Ties go to business fit.

### 6. Hand back
Reply with the pick, 2 backups (one search-first, one curiosity), why the pick wins (the outlier
and the search it borrows from), suggested thumbnail text, and the first line of the description
with the primary phrase in it.

## Example (a video on 8 free open-source AI tools for business owners)
Pick: `8 Free AI Tools for Small Business (And Their Hidden Costs)` (59 characters)
- Search: "free ai tools for small business" leads the title.
- Outlier pattern: free tools with a catch ("How is this free?", 24x its channel's median).
- Business fit: attracts owners who might hire help to set the tools up.
- Thumbnail text: "FREE... WITH A CATCH".
