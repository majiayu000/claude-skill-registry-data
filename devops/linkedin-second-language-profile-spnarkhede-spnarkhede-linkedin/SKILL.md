---
name: linkedin-second-language-profile
description: 'Decides the primary LinkedIn profile language and creates a second language version, for example English and German, adapted to local job title keywords. Use when the user targets recruiters in more than one language. Not for writing a single section in one language (use a section skill, for example section-about).'
license: MIT
metadata:
  author: Shubham Narkhede
  version: "1.0.0"
  homepage: https://www.shubhamnarkhede.com
  github: https://www.github.com/spnarkhede
---

# LinkedIn Second Language Profile

Recruiters search in the language of their postings. "Softwareentwickler" and "Software Engineer" are different keywords. LinkedIn lets a member add profiles in other languages, and viewers whose interface uses that language see that version. The work is choosing the primary language and adapting, not translating, the second one.

## Step 1: Choose the primary language

| Situation | Primary | Second |
| --- | --- | --- |
| International roles, English working language | English | Local language, optional |
| Local companies, public sector, customer facing | Local language | English |
| Mixed targets | English | Local language, recommended |
| Local language below B2 | English | Local only with native proofreading |

## Step 2: Adapt the content

- Use job titles from postings in the target language.
- Keep technical terms in English where local postings do (React, Kubernetes, CI/CD).
- Apply local grammar. In German, hyphenate compounds: Frontend-Architektur, CI/CD-Pipelines, KI-Agenten.
- Use neutral first person. Keep numbers and claims identical to the primary profile.
- Translate: name if written differently, headline, About, Experience descriptions, Projects, Education descriptions.

## Step 3: Setup steps (verify against current LinkedIn Help if tools allow)

1. On desktop, click Me, then View profile.
2. Click "Add profile in another language" on the right side.
3. Choose the language.
4. Check name and translate the headline.
5. Click Create Profile, then edit each section.
6. Repeat every later change in both profiles. They do not sync.

The feature is not available in the mobile app. LinkedIn does not translate content for the user.

## The refusals

- No machine translation delivered as final without saying a native speaker should proofread.
- No different claims or numbers between language versions.

## Output

The language recommendation with one reason, the adapted text section by section, the list of keyword swaps made, and the setup steps.

---

Copyright (c) 2026 Shubham Narkhede. Released under the MIT License, see LICENSE.
