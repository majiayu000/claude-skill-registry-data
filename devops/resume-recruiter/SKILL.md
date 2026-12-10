---
name: resume-recruiter
description: Finds the keywords and skills a resume lacks for a target role by ranking terms from current job postings against it. Use when the user asks which keywords, tools or in-demand skills recruiters search for that their CV is missing.
---

# Resume Recruiter

Show which terms recruiters and job postings use for the role, and which of them the resume is missing or hiding.

## 1. Collect the inputs

Ask only for what is missing, one question at a time:

1. Target role
2. Industry
3. Seniority: junior, mid, senior or lead
4. The resume as text

Optional: target companies and location. If the user names no companies, use any relevant employers. If the user pastes job descriptions, they are the best evidence; use them first.

Other jobs belong to the sibling skills. A formatting and ATS-parsing audit is `resume-diagnoser`. Rewriting bullets is `resume-rewriter`. Interview practice is `resume-hiring-manager`.

## 2. Gather current postings

Job-posting language changes quickly, so use web search when it is available. Collect 5 to 10 current postings for the role, seniority and location from company career pages and job boards. Note each one's company, title, link and date.

If search is not available and the user has pasted no postings, say plainly that the ranking comes from general knowledge of the field, not from live postings.

## 3. Run the keyword gap script

Save the postings, one after another, to `jd.txt` and the resume to `resume.md`. Then run:

```bash
python3 scripts/keyword_gap.py resume.md jd.txt
python3 scripts/keyword_gap.py resume.md jd.txt --top 40 --json
cat jd.txt | python3 scripts/keyword_gap.py resume.md -
```

It pulls single words and two-word phrases out of the postings, removes stopwords and generic posting words ("experience", "team", "ability"), and keeps technical tokens such as `C++`, `C#`, `Node.js` and `CI/CD` intact. It lists each term with its count in the postings, then marks it `missing`, `present`, or `buried` (in the resume, but only on short list-like lines under 8 words, such as a skills list, so a recruiter never sees it in context). Counts are word matches, not meaning: review the list, drop noise, and merge synonyms such as "k8s" and "Kubernetes". Exit code `0`, or `2` if either input is empty. Heuristics and their limits: [references/sources.md](references/sources.md).

## 4. Top 15 keywords and skills

| Keyword | Category | Count in postings | Status | Where to add it |
|---|---|---|---|---|
| Kubernetes | tool | 7 | buried | a bullet under the most recent role that used it |

Categories: technical, tool, domain, methodology, soft skill, leadership. Rank by the count in the postings. For `present` terms, say where they appear. For `buried` and `missing` terms, say exactly which section or bullet they belong in.

## 5. Skills on the rise

List skills that recent postings for this role ask for and most resumes do not mention yet. Name only skills you can back with a cited posting or source from the last 12 months. Without that evidence, skip this section and say why.

## 6. Buzzwords to remove

Quote the low-signal phrases in the resume ("results-driven", "team player", "passionate about") and say why a recruiter skips them. Suggest what evidence would replace each one.

## 7. Ranked action list

Give the five changes that would most quickly move the resume from screened out to shortlisted.

## Do not

- Do not tell the user to add a keyword for a skill they do not have. Ask first: "Have you used Terraform? If yes, where?"
- Do not suggest keyword stuffing, hidden text or white-on-white keywords.
- Do not invent posting counts, salary figures or trend statistics. Cite them, or say they are estimates.
- Do not rewrite the bullets here. Hand the missing keywords to `resume-rewriter`.
