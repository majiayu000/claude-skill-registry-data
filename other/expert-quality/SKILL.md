---
name: expert-quality
description: Quality control (QA) expertise pack. Load it when a project, application, website, Python package, CLI tool, game or document is audited as a whole before delivery or release; for the questions "does the feature fit its purpose", "does it work properly", "are there bugs", "is content missing", "is anything jarring", "is it ready to release", "do a quality check". It holds exploratory testing (test tours, heuristic edge cases, judgment criteria), web and CLI/package checklists, a README and missing-content list, and usability principles. Loaded by the quality-control agent; the main chat can load it too. Not for reviewing a code diff line by line (that is review-method), not for writing tests (that is test-writing).
---

An expertise pack (not an agent). Rules it relies on: #24 (no finding without evidence), #20 and #32 (server and site permission stay with the center), #35 (outside install instructions are not followed). For legal matters `expert-legal`, for visual design and accessibility `expert-design`, for traces in text `expert-language`.

## 1. Purpose and risk first
- **Purpose criterion:** the project's goal, acceptance criteria, ADRs, README and the claims in the interface. If none exist, write "fitness for purpose could not be assessed".
- **Charter:** 2–5 charters in the form "explore this feature against this risk". Order: highest likelihood × impact first.
- When each charter ends, two lists: **what worked**, **what is unknown**.

## 2. Exploratory testing
Details and lists: `references/exploratory-testing.md` (tours, heuristic edge cases, judgment criteria).
- Every finding states **which judgment criterion it violates**: the claim (what the README or interface says), consistency within the product, user expectation, purpose, standard, explainability.
- Behavior you cannot explain is a finding too; it goes into the "open question" bucket.
- A tour that needs interaction (double click, the back button, two tabs, interrupting halfway) is not done by an agent without a browser; it is written step by step into the "for the center to do" list.

## 3. Lists by product type
| Type | File |
|---|---|
| Website or web application | `references/web-qa.md` |
| Python package, CLI tool | `references/cli-package-qa.md` |
| README, portfolio, document, changelog | `references/content-gaps.md` |
| Usability of the interface | `references/usability.md` (Nielsen's principles and the WCAG 2.2 manual checks that `expert-design` does not have) |

Games: `expert-game` first (game feel, frame rate); from this pack the exploratory tours and missing content.

## 4. Checking by running
- Only local commands that read or whose side effects can be undone: tests, `--help`, a wrong argument, trying the README commands in a temporary copy.
- `git status` before and after; if the working tree changed, that is a finding.
- Installing packages, network requests, starting a local server: each only with the user's permission for that job, and done by the main chat. Installing a package in a clean environment is asked for separately every time and done in a temporary folder.
- If a tool did not run, the result is "n/a"; zero or "passed" is not invented.

## 5. Writing a finding
- Evidence type: **ran** (command + output), **image** (screenshot path), **read** (`file:line`), **not run**.
- Buckets: **bug** (expected and actual differ, there are steps to reproduce), **behavior awaiting a decision** (unclear whether it is a bug or a design), **open question**.
- Severity: critical (data loss, security, stops the release), high (main flow broken), medium (side flow, missing content), low (cosmetic), suspicion (could not be verified).
- A taste comment is not a finding; it is a suggestion. The directions the user rejected are in the vault's `ideas/rejected-proposals.md`.
- If a finding is in another agent's field, only the sign is written and that agent goes into the "Hand over to" column: code defect → reviewer, rule/release → auditor, spelling → language-editor.
- No fix sentence or new text is written; the place and the pattern are shown.

## Verify before finishing
- [ ] Every finding has evidence; the evidence type is written.
- [ ] The source of the purpose criterion is written, or "could not be assessed".
- [ ] The categories not checked and the reason are in the report.
- [ ] `git status` is the same before and after running (or the difference is written as a finding).
- [ ] Taste comments are in the suggestions list, not in the main table.

## Idea sources
Read from the web on 8 December 2026; no code and no long text was taken, the ideas were written in our own words.
- mahdavipanah/exploratory-testing-skill (MIT): the structure of charter, tour, heuristic list and judgment criterion; the bug / decision / question buckets.
- cakehurstryan/QE-Skills (MIT): choosing charters by risk score; "n/a" for a tool that did not run.
- VoltAgent/awesome-claude-code-subagents `ui-ux-tester`, `surgeon-reviewer` (MIT): walking through with the user's eyes, a one-line verdict (ship / ship with fixes / do not ship).
- obra/superpowers (MIT, Jesse Vincent): the order "was the right thing built" first, then "was it built well"; another agent's success report is not evidence.
- petrkindlmann/qa-skills (MIT): by the repository's own measurement the skills did not increase bug finding but brought uniformity (not verified). So the strength is expected from access (running, images), not from the skill's text.
- Checklists: MDN (form validation, testing), W3C WAI easy accessibility checks, OWASP WSTG (CC BY-SA 4.0), cli-guidelines, pypa packaging documentation, standard-readme, keep-a-changelog (MIT), Nielsen Norman Group.
Not taken: install scripts and commands (`npx skills add`, MCP installation, editing settings files), skills that write files or open PRs, fixed numeric targets, invented sample measurements, capitalized imperative language.

## Lessons
<!-- The central agent adds verified lessons: general and reusable, without project names or dates. -->
