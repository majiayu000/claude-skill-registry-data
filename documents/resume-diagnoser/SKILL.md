---
name: resume-diagnoser
description: Audits a resume for ATS parsing and recruiter-screen problems (layout, headings, dates, weak lines, missing signals) and ranks the fixes. Use when the user asks what is wrong or broken in their CV, why it gets auto-rejected, or for an ATS check.
---

# Resume Diagnoser

Find what stops a resume from getting through ATS parsing and a recruiter's first scan, then rank the fixes by impact.

## 1. Collect the inputs

Ask only for what is missing, one question at a time:

1. Target role
2. Industry
3. Seniority: junior, mid, senior or lead
4. The resume as text: pasted, or a `.md` or `.txt` file. If the user has only a PDF or DOCX, ask them to copy all the text out of it. If the copied text comes out jumbled or in the wrong order, that is already a finding: an ATS extracts the text in much the same way.

Do not start the diagnosis without the resume and the target role.

Other jobs belong to the sibling skills. To find keywords the market wants and the resume lacks, use `resume-recruiter`. To rewrite the experience bullets, use `resume-rewriter`. For interview practice, use `resume-hiring-manager`.

## 2. Run the checker

Save the resume text to a file and run:

```bash
python3 scripts/check_resume.py resume.md
python3 scripts/check_resume.py resume.md --json
python3 scripts/check_resume.py resume.md --max-pages 1          # junior roles: aim for one page
python3 scripts/check_resume.py resume.md --max-bullet-words 25  # a stricter bullet limit
```

It reports the word count and an estimated page count, plus these findings:

| Finding | What it means |
|---|---|
| `missing-section` | no Experience, Education or Skills heading that an ATS will recognise |
| `nonstandard-heading` | a heading such as "My Journey" that an ATS may not map to a section |
| `no-email`, `no-phone` | no email address or phone number found (it never prints the values) |
| `mixed-date-formats` | more than one date style, such as "Jan 2021" next to "03/2022" |
| `unclear-date` | dates like "Summer 2019" or "'19" that parsers often misread |
| `date-order` | a date range that ends before it starts |
| `few-numbers` | under half of the bullets contain a number |
| `long-bullet` | a bullet over 30 words |
| `first-person` | "I", "me" or "my" in the text |
| `table`, `columns`, `image`, `symbols` | Markdown tables, column layouts, images and icon characters that parse badly |
| `too-long` | estimated length over 2 pages |

Every threshold is a heuristic; see [references/sources.md](references/sources.md). Exit code `0`, or `2` when the file has no text. The script reads plain text only. It cannot see headers, footers, text boxes, fonts or the file type, so ask the user about those.

## 3. ATS-killers

List the formatting and parsing risks that could get the resume rejected automatically or buried. Start with what the checker found, then cover what it cannot see:

- tables, columns and text boxes
- contact details placed in a header or footer
- graphics, icons, skill bars and photos
- unusual fonts, or text rendered as an image
- date formats
- file type: PDFs exported from design tools and scanned PDFs often fail; a plain DOCX or text-based PDF is safer
- section names an ATS may not recognise
- keywords that appear only in a sidebar or skills graphic

Describe each one as a risk, not a certainty. ATS products parse documents differently.

## 4. Section-by-section diagnosis

Diagnose each section that is present: Summary, Experience, Skills, Education, and Projects, Certifications or Awards if they exist. For each section:

- quote the weakest sentence or bullet, exactly as written
- explain why it fails ATS scoring or a recruiter's scan (vague, no result, no scope, a duty instead of an outcome, buried keyword)
- say what the line should do instead

## 5. Missing signals

List the signals a hiring manager for this role and seniority expects but the resume does not show: technical depth, domain knowledge, impact, scope, leadership, tools, metrics and business results. Name the signal, not a made-up achievement. "No sign of owning a production system end to end" is a signal; "Add: reduced outages by 40%" is an invented fact.

## 6. Top 5 fixes, ranked by impact

For each fix: what to change, why it matters, and exactly how to change it. Include at least one before-and-after bullet built from the user's own text. When the "after" needs a number the user has not given, write `[metric?]` and ask for it.

Output, in this order: the checker summary, ATS-killers, the section diagnosis, missing signals, the top 5 fixes.

## Do not

- Do not invent experience, employers, tools, metrics or credentials.
- Do not soften a weak line until it means nothing. Be direct about the text, never about the person.
- Do not rewrite the whole resume here. Offer `resume-rewriter` for that.
- Do not claim that a named ATS will reject the file. Say what the risk is and why.
- Do not repeat the user's contact details or other personal data back in the report.
