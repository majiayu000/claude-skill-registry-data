---
name: repository-inspection
description: Inspect a registered repository's branch, HEAD and working-tree state without modifying anything.
---

# Repository inspection

Use this skill when the user asks what state a repository is in: its branch, its
HEAD commit, whether the working tree is dirty, or which files are modified.

## Procedure

1. Identify which **registered repository** the user means. The approved ids are
   listed by the `list_repositories` capability (for example `niblit-core`).
2. Call `inspect_repository` with that `repository_id`. Never invent an id and
   never pass a filesystem path — the capability resolves ids internally.
3. Read the real result. It returns `branch`, `head`, `clean`, `working_tree`,
   `modified_files`, `untracked_files` and `latest_commit`.
4. Report those values verbatim. `working_tree` is `dirty` exactly when
   `clean` is false.
5. If the user also asks "what changed", summarise the file names returned. Do
   not claim to have read diffs, and do not run git yourself.

## Constraints

- Read-only. Do not stage, commit, reset, clean, stash, checkout or push.
- Do not modify, create or delete any file in the repository.
- Do not infer a clean tree when the result lists modified or untracked files.
- If the capability returns `unknown_repository_id`, report the registered ids
  that were returned instead of guessing.

## Success criteria

- Branch identified from the actual result.
- HEAD identified from the actual result.
- Working-tree state identified and consistent with the returned file lists.
- No repository modification was attempted.
