---
name: release
description: Load when publishing a new version of a software project (release) - bumping the version number, writing the release notes or CHANGELOG, tagging, publishing to a package index (PyPI, npm) or GitHub Releases, publishing installers, checking after the release. Also load when the user says "ship the release", "publish it", "prepare a release", "new version", "tag it", "push to PyPI", "draft release". Loaded by the main chat. Not for publishing writing (blog, LinkedIn); that is expert-content.
---

Method skill (not an agent). Rules: #14 (no signature), #24, #32, #46 (push, tag and release only on the user's explicit word), #48 (text published under the user's name goes through the writer and the language-board agents), #49.

Project-specific details (version file, tag format, pipeline, draft or direct) live in the release section of the project's `-rules.md` in the vault ("Release", "Repository and release" and the like); read it first. If it is missing, check the steps below in the project and write that section with the user's approval.

## 1. Preparation (locally, commit it)
1. **The version number lives in one place:** the project's version file (e.g. `pyproject.toml`, `version.py`, `package.json`). Numbering follows the project's rule (fix / feature / major).
2. **Release notes:** in the project's format (`docs/releases/X.Y.Z.md`, a CHANGELOG or both). A date line, no placeholders (`[TODO]`, `[...]`). Text published under the user's name goes through the writer and the language-board agents (#48). Do not open a file the project does not want (e.g. no separate CHANGELOG if it was declined).
3. **Version-bound constants:** install examples in the README, action or pre-commit version pins move to the new tag.
4. **Match check:** do the tag name, the version file and the release notes name the same version? If the project has a script for it (e.g. `check_release.py`), run it locally too.

## 2. Checks (before the release, with evidence)
- Tests and lint locally; but **CI is wider than local** (other Python versions, other operating systems, the formatter also checks the README): do not tag before the latest CI run is green.
- **Clean clone:** a file missing from the repository because of `.gitignore` or LFS hides locally. Run the validation script and the package smoke test in a clean clone (with LFS: `GIT_LFS_SKIP_SMUDGE=1`).
- **auditor release mode:** leftovers, AI traces (`Co-Authored-By`, "Generated with" in `git log --format=%B <last-tag>..HEAD`), secrets, tests. For a web app or API the `expert-security` pre-release list. For a package `expert-quality` `references/cli-package-qa.md`. Do not repeat them here; run them.
- If something is found, fix it, commit and run the checks again.

## 3. Approval (#46)
Push, tag and release **only on the user's explicit word**. Ask in one message (#41): version, a summary of the release notes, CI status, check results, the way back (a tag can be deleted and set again; a version on a package index cannot be taken back, only yanked). An approval does not carry over to the next version.

## 4. Release
1. Push to the main branch; wait for CI to be green.
2. Set the tag in the project's format and push it (e.g. `vX.Y.Z`, `setup-X.Y.Z`). The tag triggers the release workflow; building happens in CI, not locally.
3. If the package index has an approval environment (required reviewers), the user approves; you wait.
4. For a project that opens a draft release, check the project's rule for who publishes it; if the rule does not say, leave it to the user.

## 5. After the release (before saying done, `verification`)
- Did every step of the release run succeed (`gh run view`)?
- Is the GitHub release a draft or not, are the expected assets (wheel, sdist, installer) there (`gh release view`)?
- Does the package index show the new version? Its general endpoint may show the old version for a while; also try the version-specific endpoint. Ask before visiting the site (#32).
- If the project produces a file after the release (e.g. a file manifest), download it, compare the sha256, commit it.

## 6. Records
In the vault: a version entry in the project progress, the project main page and version table, `log.md`, commit, dashboard. If the project needs separate records when the draft opens and when it is published, its rule says so.

## Common mistakes (general, from real releases)
- The tag rule of the approval environment has the wrong type (branch instead of tag): the pipeline waits or refuses.
- A relative image path does not open on the package page; use an absolute URL in the README.
- Faking a missing module in a test (`sys.modules`) can break other libraries; fake it at the narrowest point.
- A `command | tail` chain swallows the command's failure; check the exit code separately.
- If an AI signature gets into a commit, the history must be rewritten (force push, on the user's word); prevent it from the start.

## Verify before finishing
- [ ] The version file, the release notes and the tag name the same version.
- [ ] CI is green, the clean-clone check passed, auditor release mode is clean.
- [ ] The user explicitly agreed to push, tag and release.
- [ ] The after-release steps were checked with evidence; the vault record is written.

## Idea sources
- Drawn from our own releases (the progress notes, ADRs and problem notes of two projects; 10 December 2026). No outside source.

## Lessons
<!-- The central agent adds verified lessons: date — project — lesson. -->
