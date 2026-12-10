---
name: github-to-resume
description: Turns the user's git commits and public GitHub activity into resume bullets backed by evidence (XYZ form, real counts), a skills list ranked by proof and a one-line summary. Use when mining their repos or commit history for experience bullets.
---

# GitHub to Resume

Resume bullets that a hiring manager can check. The script collects facts from the user's own commits and public GitHub data. You write bullets only from those facts and from numbers the user gives you. Git cannot know business impact, so never guess it.

## 1. Find the repos, the emails and the target role

Ask for:

- Where their code lives: one folder such as `~/code`, or a few repos.
- Every email they commit with: work, personal, and the GitHub noreply address (`<id>+<user>@users.noreply.github.com`). Without `--email`, each repo's own `git config user.email` is used, which misses commits made under an old address.
- Their GitHub username, if they want open-source contributions included.
- The role they are applying for, and the job ad if they have one.

## 2. Run it

```bash
python3 scripts/evidence.py --repos ~/code ~/work/api --email me@home.dev --email me@work.com
python3 scripts/evidence.py --repos ~/code --email me@home.dev --since 2023-01-01   # last few years only
python3 scripts/evidence.py --repos ~/code --email me@home.dev --github <user>     # add public GitHub facts
python3 scripts/evidence.py --repos ~/code --email me@home.dev --json              # every fact as JSON
```

Folders are searched 4 levels deep (`--depth`). Merge commits are skipped, and a repo cloned twice counts once. Lockfiles, vendored, minified, generated and binary files are left out of lines and languages. If one asset dump or imported project dominates, rerun with `--exclude 'assets/*'` and tell the user why the numbers moved.

Per repo the report gives, from the user's own commits only:

- commit count and the date range
- **ownership**: their share of all the repo's commits in the same window
- lines changed, languages by lines changed, and the top directories
- the conventional-commit type mix
- test files and CI config they created
- the largest feature-like commits
- frameworks and tools found in the repo's manifests and config files, each with the number of the user's commits that touched those files

`--github USER` adds:

- stars and forks of their own public repos
- releases of their top repos
- merged pull requests to public repos they don't own, found with the search API (`type:pr author:USER is:merged is:public -user:USER`)

It uses public endpoints and sends `GITHUB_TOKEN` if set. Offline or rate limited, that section shows an error and the rest still works.

Exit codes: `0` report written · `1` git missing · `2` no repos found, or no commits by these emails.

## 3. Check the evidence with the user

Before writing anything, show the scope line, the ranked skills and each repo's headline numbers. Ask:

- Which repos are employer or client work? Which can be named?
- Is any repo not theirs, or a bulk import? An ownership of 100% on a repo that 10 people work on means the window or the emails are wrong.
- For each project they want on the resume: what was it for, who used it, and what changed because of it? Ask for users, requests per second, latency before and after, revenue, time saved, incidents avoided, or team size. Take only the numbers they give.

## 4. Write the bullets

Use the XYZ form: "Accomplished [X] as measured by [Y], by doing [Z]".

- **X** is the outcome.
- **Y** is a number: from the user, or from the report.
- **Z** is the work, taken from the evidence.

Rules:

- Every number comes from the report or from the user. Put the source next to each bullet in your draft (`report: api, ownership 78%` or `user: 40k daily users`). Remove these tags in the final paste-ready version.
- A missing impact number becomes `[ADD NUMBER]`. Never estimate, round up or infer one. For example, "cut p95 latency by [ADD NUMBER]% by adding a Redis cache layer" is acceptable. "Cut latency by 40%" is not, unless the user said 40%.
- Git numbers support the Z part, such as "wrote 46 test files" or "authored 78% of 412 commits". They are not impact on their own. Lines of code says little; use it only if the user insists, and say so.
- Claim a skill only when the ranked list shows the user's own commits behind it. A tool marked "none of your commits touched its files" was in the repo, not in their hands. Leave it out, or ask.
- Merged PRs to other people's projects are strong evidence. Name the project, because it is public. Note that `-user:USER` only skips repos the user owns personally, so PRs to their own organisation's repos may still be counted. Check with the user.
- Tailor to the target role: lead with the bullets and skills that match the job ad, and use its words where the evidence supports them. Drop what doesn't fit rather than stretching it.
- 3 to 5 bullets per project, each one line, starting with a strong verb. No "responsible for", and no "helped" unless that is the truth.

## 5. Privacy

- Employer and client repo names appear only with the user's consent. By default, describe the project: "a fintech payments API (private)", not `acme-ledger-svc`. Repos public on GitHub (`public_on_github: true` in the JSON) can be named.
- Do not copy code, commit messages or file paths into the resume without consent. Commit subjects in the report are there to help you understand the work, not to quote.
- The report never contains email addresses. It does contain repo names and commit subjects, so keep it local and do not paste it anywhere public.

## Output

Give the user, ready to paste:

1. **Summary**: a one-line "what I build" statement, built from the top languages and tools and the kinds of work in the evidence. Example: "Backend engineer building Go and PostgreSQL APIs, with CI and Kubernetes deployments."
2. **Experience bullets** grouped by project, in XYZ form, with `[ADD NUMBER]` wherever an impact number is still missing.
3. **Skills**: ranked by evidence, cut to the ones the user's commits support. Put the role's must-haves first.
4. **Open-source contributions**, if `--github` found merged PRs.

Then list what was not verified: every `[ADD NUMBER]`, repos the user has not confirmed as theirs, and GitHub sections that failed or were capped.

## Do not

- Invent, estimate or round up a metric, a user count, a team size or a percentage.
- Count commits that are not the user's, or a repo they did not confirm.
- Name an employer or client repo, or quote code or commit messages, without consent.
- List a skill that rests only on a dependency the user never touched.
- Read private data beyond the local repos given. `--github` uses public endpoints only.
