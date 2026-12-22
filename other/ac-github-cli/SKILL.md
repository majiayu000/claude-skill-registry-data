---
name: ac-github-cli
description: Work with GitHub through the gh CLI instead of web fetches. Use for GitHub repositories, issues, PRs, releases and Actions runs; local history is ac-commit.
---

# GitHub CLI

Use `gh` for every GitHub lookup. A GitHub page fetched through the web is rate-limited, truncated and stripped of structure, while `gh` returns the exact file text or JSON and authenticates with the user's own token. Check it is usable before the first call: `command -v gh && gh auth status`. If either fails, say so and fall back to web fetch rather than guessing.

Every command takes `--help`, and `gh <cmd> --json` with no value lists the available JSON fields. Outside a git checkout, pass the repository explicitly: `-R OWNER/REPO` on `issue`, `pr`, `release`, `run`, `workflow` and `label` commands, `OWNER/REPO` to `gh repo view` and `gh repo clone`, and a literal `repos/OWNER/REPO/...` path to `gh api`. The `{owner}` and `{repo}` placeholders resolve from the current directory's remote and would silently point at the wrong repository.

This file covers reading. Anything that changes state on GitHub is in `@@AC_ROOT@@/skills/github-cli/references/write-ops.md` (see Writing to GitHub below).

## Research recipes

Pin reads to a commit SHA, not a branch, so the lines you cite stay the lines you read.

### Read many files of a repository

```bash
node @@AC_ROOT@@/cli/ac.js repo OWNER/REPO@<ref>     # prints: REPO <path> sha=<sha>
```

Then `rg` (through `execute_bash`) and `read_file` on the path it prints. It downloads the tarball once into `${TMPDIR:-/tmp}/ac-repos/`, a shared cache you leave in place. Cite `https://github.com/OWNER/REPO/blob/<sha>/<path>#L<a>-L<b>` with the printed sha. A repository over 200 MB exits 3 (`--max-mb` raises the limit). The tarball has no history; for `git log` or `blame` use a clone.

### Resolve a ref and read files

```bash
SHA=$(gh api repos/OWNER/REPO/commits/main --jq .sha)        # branch, tag or short SHA all work
gh api -H 'Accept: application/vnd.github.raw+json' "repos/OWNER/REPO/contents/path/to/file.ts?ref=$SHA"
gh api "repos/OWNER/REPO/contents/src?ref=$SHA" --jq '.[] | .type + " " + .path'     # one directory
gh api "repos/OWNER/REPO/git/trees/$SHA?recursive=1" --jq '.tree[].path'            # every path
```

Files over 1 MB come back without content; use `repos/OWNER/REPO/git/blobs/<blob-sha>` or a clone. Check `.truncated` on the recursive tree. For more than a handful of files use `repo` above; a shallow clone into a scratch directory (`gh repo clone OWNER/REPO /tmp/scratch -- --depth=1`) is for when you need history.

### History, comparing refs, search

```bash
gh api "repos/OWNER/REPO/commits?path=src/app.ts&per_page=10" --jq '.[] | .sha[0:7] + " " + (.commit.message | split("\n")[0])'
gh api repos/OWNER/REPO/compare/v1.0.0...v1.1.0 --jq '.files[].filename'
gh search code "NewCmdApi" --repo OWNER/REPO --language go    # --extension, --filename, --owner, --match file|path
gh search issues "memory leak" --repo OWNER/REPO --state open --json number,title,url   # also: prs, repos, commits
```

Code search runs on GitHub's legacy engine: no regex, and a small quota (10 requests a minute; check with `gh api rate_limit --jq .resources`), so use it to find the file, then read the file with the core API. `gh search issues` includes issues only unless you add `--include-prs`. To exclude a qualifier put `--` before the query: `gh search issues -- "crash -label:bug"`.

### Issues and pull requests

```bash
gh issue view 123 -R OWNER/REPO --comments
gh issue list -R OWNER/REPO --state all --search "is:closed label:bug" --limit 50 --json number,title,url
gh pr view 456 -R OWNER/REPO --json title,body,files,commits,reviews,comments,statusCheckRollup
gh pr diff 456 -R OWNER/REPO                                     # --name-only, --patch, -e '*.lock'
gh pr checks 456 -R OWNER/REPO                                   # one-off read
gh api repos/OWNER/REPO/pulls/456/comments --paginate --jq '.[] | .path + ":" + (.line|tostring) + " " + .body'   # inline review comments
```

To wait for checks, run the watch with `execute_bash` in the foreground with a timeout: `timeout 1800 node @@AC_ROOT@@/cli/ac.js pr-watch 456 --repo OWNER/REPO`.

`gh pr view --json comments` returns the conversation; line-level review comments live in `reviews` only as summaries, so use the `pulls/N/comments` endpoint for them. Whether a line comment's thread is resolved or outdated is GraphQL only: read the threads in one compact list with `node @@AC_ROOT@@/cli/ac.js pr-threads <n> [--repo OWNER/REPO] [--all]`. Replying (`pr-reply`) and resolving are under Review threads in `@@AC_ROOT@@/skills/github-cli/references/write-ops.md`. Issue and PR numbers share one number space per repository.

### Releases, CI runs, repository facts

```bash
gh release list -R OWNER/REPO --limit 10 --json tagName,publishedAt,isPrerelease
gh release view v1.2.0 -R OWNER/REPO --json body --jq .body     # no tag argument shows the latest release
gh run list -R OWNER/REPO --workflow ci.yml --branch main --limit 5 --json databaseId,conclusion,headSha,url
gh run view 12345 -R OWNER/REPO --log-failed                    # only failed steps
gh repo view OWNER/REPO --json description,defaultBranchRef,latestRelease,licenseInfo,pushedAt
```

For job ids, waiting on a run, artifacts, caches, workflow files, secrets, variables, triggering and rerunning, read `@@AC_ROOT@@/skills/github-cli/references/actions.md` when the task is more than a status check.

## gh api essentials

`gh api <endpoint>` calls any REST path (`repos/OWNER/REPO/...`, no leading host) or `graphql`.

- GET is the default, but any `-f` or `-F` field switches it to POST. For a GET with parameters write `gh api -X GET search/issues -f q='repo:OWNER/REPO is:open'`, or put them in the URL.
- `-f key=value` sends a string as is. `-F key=value` converts `true`, `false`, `null` and integers to JSON types and reads `@file`. Arrays: `-f 'labels[]=bug'`. A whole JSON body goes in with `--input file.json`.
- `--paginate` follows every page and prints each separately; add `--slurp` to wrap them in one JSON array. `--jq '<expr>'` filters; `-i` prints status and headers.

GraphQL passes the query with `-f query=` and every other field as a variable (`-F owner=OWNER`), which is why `-F` matters there. For pagination declare `$endCursor: String`, pass `after: $endCursor` and select `pageInfo { hasNextPage endCursor }`.

## Writing to GitHub

Creating, editing, closing, merging, commenting, releasing, triggering workflows and changing secrets, variables, labels or repository settings are outward actions visible to other people. Run one only when the user asked for that action in this conversation, and pass every title, body and flag explicitly because prompts hang a non-interactive shell. Read `@@AC_ROOT@@/skills/github-cli/references/write-ops.md` before the first write (flags and examples per command), and `@@AC_ROOT@@/skills/github-cli/references/actions.md` for workflows, runs, caches, secrets and variables.

## Common mistakes

- Cite a SHA, not a branch: a ref moves and line numbers drift.
- Use the contents API instead of fetching `github.com/.../blob/...`, and the tree recipe instead of code search to list files.
- `-f` on a GET silently turns it into a POST; add `-X GET`.
- `--draft` on `gh pr list` means only drafts; write `--draft=false` for the rest.
- List commands default to 20 or 30 items; pass `--limit`, or `--paginate` on `gh api`.
