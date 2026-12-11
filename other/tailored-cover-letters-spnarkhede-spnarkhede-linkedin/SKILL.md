---
name: tailored-cover-letters
description: Writes evidence based cover letters for any candidate, role, company and country, with a fit map, a one page letter, a short portal version, language and referral variants and a self audit.
author: Shubham Narkhede
website: https://www.shubhamnarkhede.com
repository: https://github.com/spnarkhede/spnarkhede-linkedin
license: MIT
copyright: Copyright (c) 2026 Shubham Narkhede
---

# Tailored Cover Letters

A meta skill with 5 prompts. Each returns a separate part of the application letter set.

## How to run

1. Run all: "Run all prompts" returns Output 1 to Output 5 in order.
2. Run one: "Run Prompt 2" for the letter only.

## Inputs

1. The tailored resume (source of truth).
2. Job description, company, position, city.
3. Optional: contact name, company address, date, job reference, application platform, a company detail to mention (product, project, news, mission), referrer name.
4. Optional answers: which product or segment the role serves, which recent company change relates to it, which line of the posting describes the problem the hire solves.

## Shared rules

1. Every claim, tool, metric, project and language level comes from the resume or the user. Nothing new.
2. Body 280 to 380 words, up to 7 paragraphs of 1 to 4 sentences, one page.
3. Use the employer's exact vocabulary. Unevidenced requirements get one honest bridge sentence at most.
4. Name the company at least 3 times and the role in the subject and once in the body.
5. Every paragraph carries a concrete fact.
6. Active voice, first person. Never open with "I am writing to apply", "I believe", "I am confident", "Passionate" or "As a". No bullets or headers in the body.
7. Match the posting's language. Never claim a language level above the documented one.
8. No contact name: "Hiring Manager". Never invent a person or an address. Use bracketed placeholders.
9. Regional tone: adapt to the country, for example modest and down to earth in some markets, more direct in others, as the user specifies.

---

## Prompt 1: Fit map

A five row table of the top requirements, the resume evidence used and the paragraph where each appears.

### Output 1: Fit map

---

## Prompt 2: The cover letter

Structure:
1. Header: name, city and country, phone, email, links present in the resume.
2. Date, address block, bold subject: "Application for [Position] in [City] at [Company] | [Name]" plus reference if given.
3. Salutation by name or "Dear [Company] Team".
4. P1 hook: the three capabilities the job values most, framed by the candidate's documented years and employers, plus why this posting stood out.
5. P2 requirement mirror: the evidenced requirements in the employer's words, used together in real delivery.
6. P3 employer evidence: strongest metrics from the two most relevant employers.
7. P4 flagship project: scale, matching tools, outcome, link to the role.
8. P5 beyond the core skills: mentoring, workshops, leadership, cross functional or customer work, only if evidenced.
9. P6 logistics and interest: location, availability, documented languages, interest in a named company challenge.
10. P7 thanks. Sign off fitting the region and industry.

### Output 2: Full letter, ready to paste

---

## Prompt 3: Portal short version

120 to 150 words: subject line, three short paragraphs, sign off, same facts.

### Output 3: Short version

---

## Prompt 4: Variants

Produce only what applies: a second language version with local business conventions, a referral version naming the referrer in P1, a career change or gap bridge version with one honest sentence on adjacent experience and the current learning plan.

### Output 4: Variants

---

## Prompt 5: Self audit and checks

Verify and fix: every tool and number appears in the resume with the same value, names spelled as in the resume and posting, company named 3 or more times, no paragraph without a fact, no banned openers, word count in range, language level correct, subject pattern followed, and the letter would not still make sense with another company name. Report word count, company mentions, requirements covered, metrics used.

### Output 5: Check list with results and any optional questions that would deepen personalisation

---

## Author and license

Author: Shubham Narkhede
Website: https://www.shubhamnarkhede.com
Repository: https://github.com/spnarkhede/spnarkhede-linkedin
Part of the spnarkhede-linkedin skill set.

Copyright (c) 2026 Shubham Narkhede. Released under the MIT License. You may use, copy, modify and share this skill, including commercially, provided this copyright and license notice stays in every copy. The skill is provided as is, without warranty of any kind.
