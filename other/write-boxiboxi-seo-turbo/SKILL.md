---
name: write
description: Write an SEO article from an outline or a keyword - answer-first sections, sources for every number, human tone, schema JSON-LD and a self-check. Can run the Wriai article pipeline with AI images.
license: MIT
metadata:
  author: Wriai
  version: 0.2.0
---
<!-- shared: wriai-connection.md, eeat-ymyl.md, vi-writing-rules.md, output-formats.md -->

# Write an SEO article

Input: an outline from the `outline` skill, or a keyword (then build a short outline first, following the same rules). Read `references/wriai-connection.md`, `references/eeat-ymyl.md`, and for Vietnamese content `references/vi-writing-rules.md`. Load the brand profile (`seo-turbo-brand.md`) if present.

## Step 0: choose how to write

| Option | When | How |
|---|---|---|
| **A. Write here** | Default. Full control, uses your Claude plan only. | Steps 1-5 below |
| **B. Wriai pipeline** (Wriai tier) | The user wants AI images, the site's E-E-A-T author and tone, and one-step publishing. | Step 6 |

If Wriai is connected, offer both in one line with the cost of B (about 1 credit per character + 5,000 per standard image; a 1,500-word article with 2 images is roughly 20,000 credits). Default to A if the user does not choose.

## Step 1: check before writing

1. The outline matches the search intent (page type, angle).
2. Every fact the outline needs has a source, or is marked to look up.
3. Topic risk level (High/Medium/Low) and what it requires.

## Step 2: gather sources

Read the sources you will cite (web search and fetch). Keep a list: `Claim → source URL → date read`. No source, no number: write around it or mark `[NEEDS: source for …]`.

## Step 3: write

- Follow the outline order and headings.
- **Answer first**: the first 40-60 words of the article and of each H2 answer that section's question.
- Each paragraph understandable on its own; 2-4 sentences.
- Use the brand voice and address form; plain words; concrete examples, numbers with sources, steps that can be followed.
- Use tables for comparisons, numbered lists for steps.
- Main keyword in H1, intro, one H2 and naturally elsewhere; no stuffing. Use variants and related entities.
- Internal links from the outline with natural anchor text. External links to the primary sources.
- Never invent experience, quotes, reviews, prices or statistics. Missing facts become `[NEEDS: …]`.

## Step 4: clean up

Remove filler openers, inflated adjectives, vague authorities, hollow summaries, and repeated connectors. For Vietnamese, run the 14-pattern check in `references/vi-writing-rules.md` and the absolute-claims rule.

## Step 5: schema and self-check

1. JSON-LD: `BlogPosting` (headline, description, author, datePublished, dateModified, image if known, publisher) plus `FAQPage` when the article has a FAQ. Use only content visible in the article.
2. Self-check, score each 0-2 and fix anything below 2 before delivering:
   intent match · answer-first · sources for all numbers · no invented facts · E-E-A-T for the risk level · readability · on-page (title/meta/H1/slug/links) · clean language.

### Output (option A)

**Part A, the article (ready to publish):** meta title, meta description, slug, then the article in Markdown, then the FAQ, then the JSON-LD block.

**Part B, working notes (not for publishing):** source list, `[NEEDS: …]` items, self-check scores, suggested images (what each should show and its alt text).

Claude Code: save Part A as `seo-turbo-reports/article-<slug>.md`.

Then offer the `publish` skill (Wriai tier) or the setup hint (Free tier, phrased around publishing in one step).

## Step 6: Wriai pipeline (option B)

1. Find the site: `wriai_list_sites` and confirm which one.
2. Confirm settings in one message: keyword, mode (`KEYWORD_FOCUS`, `NEWS_KEYWORD`, `COMPARISON` + compare target), word count, number of images, image quality, language, and estimated credits. **Do not** set `autoPublishCMS` or `autoIndexGoogle` here; publishing goes through the `publish` skill after the user sees the article.
3. On yes: `wriai_generate_article`. Then poll `wriai_get_article_status` about every 30 seconds (tell the user progress at 25/50/75%), up to about 10 minutes.
4. When finished: show title, meta, word count and the first section; run the Step 5 self-check on the content; fix small issues with `wriai_update_article` (free) after telling the user what changes.
5. Offer `publish`.
