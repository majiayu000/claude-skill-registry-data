---
name: dream
description: Optional vault upkeep, links, orphans, frontmatter, now.md, memory claims, secrets. Invoke on /dream, "clean the vault", "tidy the brain", "fix the links".
---

# dream

optional, only with the brain installed. keeps the vault honest, edits vault files only, and `brain`'s never list holds. `V` below is `$VAULT`, else `~/vault`.

## first

- no vault: `brain`'s first step, then stop.
- another session writing the vault right now: run the read only checks and stop before the passes that write.

## the two scripts, first

plain python 3, no packages, beside this file (usually `~/.claude/skills/dream`):

- `python3 -I <this skill>/linkcheck.py "$V" -v`: broken links, duplicate names, orphans, cloud-evicted files. read only, exit 1 if anything is broken.
- `python3 -I <this skill>/index.py "$V"`: rewrites only the `<!-- auto:index -->` blocks in every hub and `HOME.md`, and `now.md`. creates a missing log or tbd beside a hub.

## passes, in order

1. **links:** every `[[x]]` resolves to one file. broken: fixed when the target is obvious (renamed, moved), else listed.
2. **duplicate basenames:** both listed. the newer renamed only when nothing links it by the bare name.
3. **backlinks:** the hub links back every note that links it.
4. **orphans,** no inbound link: linked from the project hub or `HOME.md` when obvious, else listed.
5. **frontmatter.** `type`, `project`, `date`, `status` on every note, filled from the path and name where they tell. `memory/` keeps its own format: lint it, never reshape it.
6. **now.md,** rebuilt by `index.py` from every `projects/*/*-tbd.md`: the open `- [ ]` items by project, each linking its tbd. only `now.md` is overwritten.
7. **memory claims,** per memory file:
   - a git sha: `git -C <repo> cat-file -e <sha>`, and whether it is still the branch head it claims.
   - a path: exists or not.
   - a claim about code (a bug is live, a function exists): read the code.
   - wrong: fix the line, add `checked YYYY-MM-DD`. not checkable: add `as of YYYY-MM-DD` if undated.
8. **secrets.** grep for key shapes: `sk-`, `sk_live_`, `ghp_`, `github_pat_`, `xox[bp]-`, `AKIA`, `eyJ` jwt bodies, `-----BEGIN`, `password\s*[:=]`, recovery code blocks. flag the **path and line number only**: never quote or print any part of the match, never edit it out. the user decides.
9. **inbox.** each note goes to its typed folder per `brain`'s table, linked both ways. not sure: it stays, listed.
10. **logs.** two entries with one heading in a log (two sessions wrote at once): merge under one heading, every line kept.

## report

`sessions/YYYY-MM-DD-dream.md`, frontmatter `type: session`, linked from `HOME.md` (index.py lists it).

```
## fixed
- 6 broken links, 4 backlinks, 12 frontmatter blocks, now.md (41 items, 9 projects)
## for the user
- secret shape in projects/x/research/notes.md:14, look at it
- duplicate name: export-plan.md in two folders
- 3 orphans with no obvious home: [[a]], [[b]], [[c]]
## memory
- a project note claimed main was <old sha>, it is <new sha>, fixed
- a note said a bug was live, the code has the fix, note fixed
```

then three lines in chat: what was fixed, how many items wait on the user, the report link.

## never

- `rm`, or anything outside the vault.
- a commit or push of the vault. a git vault: say what changed and stop.
