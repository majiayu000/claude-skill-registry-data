---
name: review-tips
description: "Review · 22 tips: PR, code, and plan reviews, bug scoring, skill audits and backtests."
disable-model-invocation: true
user-invocable: false
---

# Review · 22 tips

Copybook's 22 tips on review, most saved first. Each tip's text, where it goes and what the user should get are in its file in references/.

- If the user names a tip, use that tip. If they describe a task, choose the tip that best meets their goal and constraints from those that work with the agent doing the work. If several fit equally well, choose one. Tell the user in one sentence which tip you picked and why, then read its file and follow it. If another tip also fits and would materially change the approach or result, name it and say how it differs.
- If the user said nothing, show them the list below (each tip's name and what it does) and ask which to use.
- If none fits, say so and suggest copybook, which looks through all 136 tips.

| Tip | What it does |
| --- | --- |
| [Tailscale preview links on your phone: a rule](references/tailscale-preview-links.md) `tailscale-preview-links` | Agent links that say localhost: Tailscale links to previews, review pages and dashboards that open right on your phone. |
| [Post-quantum encryption map for your codebase](references/post-quantum-encryption-map.md) `post-quantum-encryption-map` | Code that still relies on RSA, ECC or Diffie-Hellman: one row per use with its post-quantum replacement, long-lived secrets first. |
| [Bug-score rule for Astra's code reviews](references/bug-score-rule-for-astra.md) `bug-score-rule-for-astra` | Astra flags bugs that almost never happen and Opus fixes each one: bugs scored, low scores filed as issues, code left alone. |
| [Blast radius, red team and 3 more prompts](references/blast-radius-and-4-more-prompts.md) `blast-radius-and-4-more-prompts` | 'Fix this bug' hands you defaults: what your diff touches, an end-to-end goal, a red-teamed plan, a user walk, a thinking budget. |
| [iOS simulator UI bug check with iPhone Duo](references/ios-simulator-ui-bug-check.md) `ios-simulator-ui-bug-check` | UI bugs in your iOS app: main screens tapped through, Duo poses checked if its simulator exists, smallest changes suggested. |
| [Perf review: the 5 slowest spots](references/perf-review-the-5-slowest-spots.md) `perf-review-the-5-slowest-spots` | Ask for faster code and you probably get a cache: timings from a profile, one matching fix each, its lines and expected speedup. |
| [One question before it answers](references/one-question-before-it-answers.md) `one-question-before-it-answers` | Ten questions at once get ignored: assumptions, missing info, the usual mistake, then the one question that changes its approach. |
| [Skill backtest against past Codex sessions](references/skill-backtest-on-codex-sessions.md) `skill-backtest-on-codex-sessions` | A skill written from memory drifts from how you work: compared with your past sessions, a dry-run diff, a recurring review. |
| [Code and direction review prompts](references/code-and-direction-review.md) `code-and-direction-review` | Code too complicated, or busy a long time with no clear direction: one finds what needn't exist, one rechecks the direction. |
| [/claude-api prompt-audit: skill audit for Fable 5.1](references/claude-api-prompt-audit.md) `claude-api-prompt-audit` | Skills for older models misfire on Fable 5.1: duplicate rules, dead commands and old model names listed, with a diff. |
| [Fake busy check from today's git history](references/fake-busy-check.md) `fake-busy-check` | A pile of sessions and nothing done: today's merges told apart from busywork, then one sentence on tomorrow's first task. |
| [Nightly routine reviewing the day's pushes](references/nightly-push-review-routine.md) `nightly-push-review-routine` | Today's pushes to main, reviewed while you sleep: a draft PR per bug with a test that fails first, in the cloud, laptop closed. |
| [Logging plan and daily fix list](references/logging-plan-and-daily-fix-list.md) `logging-plan-and-daily-fix-list` | Broken features, stuck users, slow steps: ranked by users affected, with log lines; the worst one already has a test. |
| [Skill score with yes/no questions](references/skill-score-by-yes-no-questions.md) `skill-score-by-yes-no-questions` | Did the skill edit help: 10 real tasks, 8 yes/no questions, a blind judge subagent; keep only a fix that raises the score. |
| [3 checks before installing a skill](references/3-checks-before-a-skill-install.md) `3-checks-before-a-skill-install` | Someone put 314 malicious skills on ClawHub: check the source, scan the code, question the permissions, in under five minutes. |
| [1:1 on your week from git log and sessions](references/1-1-on-your-week-from-git-log.md) `1-1-on-your-week-from-git-log` | Moving this week or just busy: 7 days of git log and sessions, every judgment backed by a commit or conversation, 3 commitments. |
| [State machine check: wrong transitions in red](references/state-machine-check.md) `state-machine-check` | Bugs between a feature's states: every state from UI to server on one HTML page, then a numbered list with file, line and why. |
| [Claude Code skills not triggering: audit](references/skill-audit-name-only-unused.md) `skill-audit-name-only-unused` | Extra skills cut to bare names: budget raised, descriptions rewritten trigger-first, unused listed; tested on 179 skills. |
| [AI code review checklist: 5 checks](references/ai-written-code-review-5-checks.md) `ai-written-code-review-5-checks` | An agent's diff can pass its tests and still break things: 5 fresh-session checks, APPROVE or CHANGES; tested on a planted diff. |
| [Divide-by-30 roadmap rewrite](references/divide-by-30-roadmap-rewrite.md) `divide-by-30-roadmap-rewrite` | Agents build faster but the plan runs at human pace: estimates cut to a thirtieth, blockers sorted, tests with kill dates. |
| [Parallel PR checks with claude --cloud](references/parallel-cloud-pr-checks.md) `parallel-cloud-pr-checks` | PRs wait their turn for one machine's checks: each head runs your gate in its own cloud session and gets a PASS or FAIL comment. |
| [Passing-check rule: what each check misses](references/passing-check-rule.md) `passing-check-rule` | All checks pass and a bug still ships: each check's command, output and coverage, and for each pass one bug it would let through. |
