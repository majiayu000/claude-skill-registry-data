---
name: linkedin-post-writing
description: Writes publish ready LinkedIn posts for any voice and niche, with three format variants, framework based skimmable posts, hook sets, technical captions with first comments, resume based post series, articles, repurposing and comments.
author: Shubham Narkhede
website: https://www.shubhamnarkhede.com
repository: https://github.com/spnarkhede/spnarkhede-linkedin
license: MIT
copyright: Copyright (c) 2026 Shubham Narkhede
---

# LinkedIn Post Writing

A meta skill with 9 prompts. Each prompt returns finished copy.

## How to run

1. Run all: "Run all prompts" on one topic returns Output 1 to Output 9, every format side by side.
2. Run one: "Run Prompt 1".
3. When the user picks a draft, place only the post text in an editable block (canvas or artifact when the client has one, else a plain code block) so they can edit and copy it.

## Inputs

1. Topic, idea, story, update or source material.
2. Audience and goal of the post (comments, profile visits, messages, link clicks). Default: comments.
3. Voice samples or a saved voice profile.
4. House style rules: emoji, punctuation, banned words, language.

## Shared rules

1. Never invent facts, numbers, clients, results or quotes. Ask instead.
2. The hook works on its own in the first 2 lines before "see more". If it reads like a press release, rewrite it.
3. Short lines, white space, one idea per line.
4. 1,300 characters is the default sweet spot. Hard limit 3,000.
5. No em dashes, no curly quotes, no special bullet symbols. No emoji unless the user uses them.
6. Never use "In today's world", "In an era where", "I am excited to share".
7. At most 3 relevant hashtags at the end, if any.
8. Links go in the first comment when they would hurt the read.
9. House style from the user always wins over these defaults.

---

## Prompt 1: Three format variants

Pick formats that fit the input from: story, opinion, listicle, contrarian, experience recap. Write 3 variants with hook, body of 80 to 200 words and CTA. End with "I would ship Variant X because ...".

### Output 1: Three labelled variants and a recommendation

---

## Prompt 2: Skimmable framework post

Inputs: topic, framework (PAS, AIDA, BAB, STAR or SLAY), context.
Rules: maximum 20 lines, about 200 to 250 words, a blank line after every line, most lines one sentence of 55 characters or fewer, up to 4 mini paragraphs of 110 characters, grade 6 words, no adverbs or jargon, no questions unless the hook is one, at most two groups of three.
Structure: line 1 hook (50 characters or fewer), line 2 twist, lines 3 to 18 the framework stages with lists of exactly three items, lines 19 to 20 wrap and CTA.

### Output 2: Finished post only

---

## Prompt 3: Hook set

Ten hooks: line 1 is a distinct opener of 40 characters or fewer with no question, line 2 a contrasting bold opinion of 40 characters or fewer. Use "How I" and "I" statements and real numbers from the user. Vary the mechanism: friction, belief correction, curiosity, scale, utility, operating problem. Reject hooks that fit any product, rely on hype adjectives or promise unsupported results.

### Output 3: Ten hook pairs ranked

---

## Prompt 4: Technical or visual caption with first comment

For repositories, tools, workflows, models or posts with a GIF or infographic.
Narrative order: tension, named thing, mechanism, specifics, why it matters, visual bridge, action. Pick one archetype: repo explainer, stack catalogue, operating story, belief correction, recent signal story, visual companion. The caption owns the reason to care and the mechanism; the visual owns sequence and structure. One short visual bridge at most. One practical CTA, never "Thoughts?".
First comment carries links, setup steps, sources or long lists, without repeating the caption.

### Output 4: Caption, then first comment

---

## Prompt 5: Resume based post series

Using the 30 post plan from the content strategy skill or the resume: write the posts in first person, 150 to 300 words, paragraphs of 1 to 2 lines, a strong hook, a closing question or CTA, 3 to 5 hashtags, labelled "Category N, Post M: topic". Vary tone within each category. Only real details.

### Output 5: Labelled posts (in batches if long)

---

## Prompt 6: Post from notes or an article

Turn notes or an article into one post with a strong first line, short readable paragraphs, one concrete example the user gave and a closing line or question. Write as one piece, not a thread.

### Output 6: Finished post

---

## Prompt 7: LinkedIn article for search and AI answers

Structure: question style headings, a direct 40 to 60 word answer under each, real facts in lists or tables, clear entity naming, author context, a visible last updated date. Suggest a title, cover text and 3 internal or external sources the user should verify.

### Output 7: Full article with title options

---

## Prompt 8: Repurpose across channels

Rebuild one idea for LinkedIn (post), short form social (thread or single post), and a newsletter (intro plus sections). Re hook for each channel, keep the same facts.

### Output 8: Three channel versions

---

## Prompt 9: Comments on other posts

From a post's text, write 3 comment options in the user's voice that add a fact, an example or a respectful counterpoint. 2 to 4 sentences each. No engagement bait, no self promotion.

### Output 9: Three comment options

---

## Author and license

Author: Shubham Narkhede
Website: https://www.shubhamnarkhede.com
Repository: https://github.com/spnarkhede/spnarkhede-linkedin
Part of the spnarkhede-linkedin skill set.

Copyright (c) 2026 Shubham Narkhede. Released under the MIT License. You may use, copy, modify and share this skill, including commercially, provided this copyright and license notice stays in every copy. The skill is provided as is, without warranty of any kind.
