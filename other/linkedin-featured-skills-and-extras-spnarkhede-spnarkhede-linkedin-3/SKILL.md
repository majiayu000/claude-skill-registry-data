---
name: linkedin-featured-skills-and-extras
description: Plans the LinkedIn Featured section, Skills, endorsements, recommendations, calls to action, custom URL and remaining profile sections for any profile and goal, with ready text and request scripts.
author: Shubham Narkhede
website: https://www.shubhamnarkhede.com
repository: https://github.com/spnarkhede/spnarkhede-linkedin
license: MIT
copyright: Copyright (c) 2026 Shubham Narkhede
---

# LinkedIn Featured, Skills and Extra Sections

A meta skill with 8 prompts. Each prompt returns a ready to apply plan for one part of the profile.

## How to run

1. Run all: "Run all prompts" returns Output 1 to Output 8 in order.
2. Run one: "Run Prompt 3".

## Inputs

1. Current Featured items, skills list, recommendations, custom URL, contact settings.
2. Goal, audience, target role or niche, desired visitor action.
3. Target job descriptions or keyword list.
4. Available assets: posts, case studies, portfolio, repositories, demos, articles, talks, landing pages, booking or newsletter links.

## Shared rules

1. Never invent links, demos, repositories or results. Suggest assets to create when they do not exist.
2. Never expose an employer's confidential work.
3. Skills must match real experience.
4. Recommendation drafts are for the recommender to edit and approve. Never present them as written by that person.

---

## Prompt 1: Featured section audit and plan

Goal: turn Featured into the proof path for the goal.

Steps:
1. Inventory current items and rate each for relevance to the goal and proof strength.
2. Order by evidence: working product or project, case study, portfolio or demo, article or talk, credential last.
3. Choose 2 to 4 items. For a lead or booking goal use 2 external links: item 1 the primary conversion (booking page, offer, application), item 2 a trust builder (case study, newsletter, free resource).
4. For an empty slot, name the exact piece to create (one page case study, short demo video, architecture write up, results post).
5. Give each item a 3 to 5 word benefit title and a one line description written for mobile.

### Output 1: Featured plan

```
| Slot | Item | Exists or create | Title | One line description | Why it serves the goal |
Remove: ...
```

---

## Prompt 2: Featured content ideas for credibility

Goal: five showcase ideas for the target role.

For each: what it should contain, how to present it (post, document, link, video), and why it builds credibility.

### Output 2: Five idea cards

---

## Prompt 3: Skills strategy

Steps:
1. Rank the top 10 skills by relevance to the target postings.
2. Pick the 3 to pin as top skills; these weigh heavily in recruiter search.
3. List skills that appear in 3 or more postings but are missing from the profile, marked "add only if true".
4. Recommend 30 to 50 total skills grouped by hard skills, tools and differentiating soft skills, in recruiter wording.
5. List outdated or irrelevant skills to remove.

### Output 3: Skills table

```
Pin: 1 ..., 2 ..., 3 ...
| Rank | Skill | Postings mentioning it | On profile? | Action |
Remove: ...
```

---

## Prompt 4: Endorsement plan

Steps:
1. Pick 5 relationship types (former manager, peer, client, report, collaborator) to ask for skill endorsements.
2. Map each to the 1 or 2 skills they saw first hand.
3. Write a 2 line message per person type.

### Output 4: Endorsement map with message templates

---

## Prompt 5: Recommendation plan and request scripts

Steps:
1. Choose 3 to 5 people who can speak to the top 3 strengths.
2. Write a request script: who they are to the user, why their view matters, the specific projects and strengths to mention, a deadline that respects their time.
3. Draft an editable sample recommendation per person, clearly marked as a draft for them to change.

### Output 5: Request scripts and editable drafts

---

## Prompt 6: Calls to action set

Steps: write three CTAs that send the visitor to the same next step: one for the headline or custom button, one for the end of About, one for a pinned post. Specific and action oriented.

### Output 6: Three CTAs

---

## Prompt 7: Custom URL, contact and visibility settings

Check and fix: custom URL (linkedin.com/in/firstname-lastname style), location matching target roles, contact info, Open to Work titles and visibility, Creator mode or follow button, custom link under the headline, Services section for freelancers.

### Output 7: Settings checklist

```
| Setting | Current | Recommended | Why |
```

---

## Prompt 8: Remaining sections for a complete profile

Cover what applies: Education, Licenses and certifications, Volunteer experience, Projects, Publications, Honors and awards, Languages, Courses, Test scores, Organizations, Patents, Interests.

For each applicable section give the exact entry text, or mark "skip" with the reason.

### Output 8: Section by section entries

---

## Author and license

Author: Shubham Narkhede
Website: https://www.shubhamnarkhede.com
Repository: https://github.com/spnarkhede/spnarkhede-linkedin
Part of the spnarkhede-linkedin skill set.

Copyright (c) 2026 Shubham Narkhede. Released under the MIT License. You may use, copy, modify and share this skill, including commercially, provided this copyright and license notice stays in every copy. The skill is provided as is, without warranty of any kind.
