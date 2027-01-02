---
name: normalize-md
description: Clean up AGENTS.md, CLAUDE.md, design docs, READMEs, and guides, alone or together with the memory files, by deleting what is not needed, correcting what is wrong, and rewriting what stays into short rules, when docs drift from the code, grow with every change, or run too long.
argument-hint: "[scope]"
---

## Context

Markdown and caps: !`out=$(d="${CLAUDE_SKILL_DIR}"; python3 "${d:-$HOME/.agents/skills/normalize-md}/scripts/measure.py" . 2>/dev/null | sed -n '1,30p;/^## Markdown inventory/,$p' | head -70); echo "${out:-(measure script unavailable)}"`

Uncommitted markdown: !`out=$(git status --short 2>/dev/null | grep -E '\.md$' | head -8); echo "${out:-(none)}"`

Docs homes present: !`out=""; for f in README.md CONTRIBUTING.md ARCHITECTURE.md DESIGN.md docs; do test -e "$f" && out="$out $f"; done; echo "${out:-(none)}"`

Doc hook registered in: !`out=$(grep -l 'normalize-md/scripts/measure.py' "$HOME/.claude/settings.json" "$HOME/.codex/hooks.json" 2>/dev/null; find "$HOME/.grok/hooks" -name '*.json' -exec grep -l 'normalize-md/scripts/measure.py' {} + 2>/dev/null); echo "${out:-(none)}"`

## Instructions

**The one rule: every markdown file and every line in it earns its place against the code, its readers, and its cost, and nothing stays because it was there.** A good pass leaves docs that stop growing with the code, which `measure.py --since` shows a week later.

Before writing, open the closest example: [examples/challenge.md](examples/challenge.md) for judging files and rules, [examples/rewrite.md](examples/rewrite.md) for an instruction file, [examples/read-path-doc.md](examples/read-path-doc.md) for a doc agents are pointed at. Check the draft against [examples/rejected.md](examples/rejected.md).

### Process

1. **Measure the docs.** `$ARGUMENTS` is a scope path, by default the repository root. Files above it are read for inheritance only. For the home directory or the global instructions, never scan the directory; read the files that User-level files below names, in full. Run `python3 <this skill's directory>/scripts/measure.py <scope> --since "7 days ago"`, or since the last pass when history shows one, and start with the docs that grew. Tell the user the file count, the bytes, and a time estimate before going on.

2. **Protect uncommitted work.** Rewrite a file with uncommitted changes on top of the working copy, and keep its `git diff` for the report. Skip it (`skip: uncommitted changes`) only when another session may own it: its `git hash-object` value changes before you write it, or another worktree holds uncommitted changes to it.

3. **Read the standard and the records.**
   - [references/standard.md](references/standard.md), in full. It says what belongs in which file, and the steps below apply it.
   - The project memory index. Mark each topic that states a rule every agent here needs and the repository can publish, once it recurred, was caught in review, or is a standing prohibition.
   - What the repository's rules cost: `gh run list --json name,createdAt,updatedAt,conclusion`, timing files its scripts write, and the last runs of each gating command.

4. **Redraw the doc set**, because judging file by file accepts the current split as given. List the questions readers arrive with and name the one file that should answer each. Two files answering one question merge, a file answering none goes, and a question no file answers is reported.

5. **Challenge each file.** Name its purpose, its readers with proof, and what breaks if it goes, and check a sample of its claims against the tree. The measurement lists the readers it can prove. A file without one may still be loaded by convention (an eval runner, a docs site, a release step) or linked from outside.

   | Finding | Disposition |
   |---|---|
   | No reader, no parser, no inbound link, and no rule | Delete in this pass |
   | Holds rules, but no agent is pointed at it | Move its rules to the file that governs them, then judge it again |
   | Its purpose is gone, but a person may open it without a link | Propose deleting it, with the evidence |
   | Its sampled claims are mostly false | Rewrite it from the code or delete it; do not patch it line by line |
   | A tool parses it, or an agent loads it through a link (a skill, an eval prompt, a shipped template) | Keep the format and conventions its owner sets, and challenge its lines only for truth and need |
   | History by design (a changelog, a decision record, an archive) | Keep as found |

6. **Build the ledger** in the scratchpad, never in the repository, for every pass however short. Write one row per clause of every file that stays, per rule in every file to be deleted, and per claim of each marked memory topic: file, line, clause, disposition, reason. A rule's row also holds the failure it prevents, its cost, and the evidence that the failure can still happen.
   - Check each claim at its source. For a claim about a test, lint, or script, read the assertion.
   - A rule's cost is what obeying it takes each time (minutes, steps, tokens) times how often it applies. Take it from the step 3 records and name the source, or write it as unmeasured.
   - Weigh every rule about process or verification (what to run, when, how often) on that cost in every pass, because the cost recurs on every change while nobody rereads the rule.
   - For a doc over 32 KB, or more than a few dozen files, split the ledger across parallel fresh subagents, each given the standard, the records, and the marked topics.

7. **Give each row a disposition.** The pass decides wording and truth; the owner decides whether a rule lives.

   | The clause is | Disposition |
   |---|---|
   | True, needed, and worth its cost | `keep`, with why; "it was there" is not a reason |
   | An untrue statement of fact, including what a check asserts | `rewrite` to the truth, or `drop` |
   | A rule that the code or a measurement contradicts, whose failure can no longer happen, or that costs more than the failure it prevents | `propose` its removal or a cheaper form, with the failure, the cost, the evidence, and the replacement text |
   | A budget that no run meets | `propose` enforcing it or removing it |
   | A check that costs minutes on every change | `propose` running the part mapped to the change each time and the full check at merge or release. Narrowing one trigger inside it leaves the price on every change |
   | A rule that a match on code could enforce and no check asserts | `propose` a check, and keep the rule until it lands |
   | A repeat of a clause in the same file or one it links | `drop`, naming the line that keeps it, unless it states a routing or approval rule at the point of decision |
   | Content that the standard routes elsewhere or nowhere | `move` or `drop`, with the destination or the reason |

8. **Cover the tree.** Apply the standard's Coverage to every workspace package and app without an AGENTS.md, and record `covered by root` where none is needed.

9. **Apply the ledger.** Write each destination before touching its source. Rewrite instruction files and read-path docs to the standard's templates, retire every CLAUDE.md as its Layout says, and edit any other file only where its rows say.
   - Leave the text of a `propose` row as found, because the owner's answer changes it, not the pass.
   - Leave every memory topic in place. Once a promoted topic's claims have landed, list it for step 12, or in the report when the request leaves memory out, because `clean-memory` takes the snapshot that makes a deletion safe.

10. **Check for losses in a fresh subagent** with none of the rewriting context. Give it the old files, the marked topics, the new files, and the destinations, and ask for every obligation that went missing. Do not say which drops were intended, because a checker told what to expect waves it through.
    - An item whose row drops or rewrites it stays as the ledger left it.
    - An item whose row is `propose`, or that has no row, is an accident. Restore its text.

11. **Measure again** with `python3 <this skill's directory>/scripts/measure.py <scope> --strict`. It exits non-zero only on a hard cap, so read the rest: no generator left on beside a deleted block, no unexplained `claude-md` flag, and every overflow past a target named.

12. **Clean the memory** with `clean-memory` when installed, when the request covers memory files too. It comes after the docs, because a topic that repeats a rule in `AGENTS.md` can then be deleted.

13. **Report** in the user's language, in the shape of the examples, and stop at an uncommitted tree. Add what the examples leave out:
    - The growth table, the skipped files, and each `CLAUDE.local.md` found.
    - Each harness the Context line shows without the doc hook, because edits made there go unchecked. `measure.py --hook` is a PostToolUse hook, on the matcher `Write|Edit` in `~/.claude/settings.json` and `~/.codex/hooks.json` (Codex runs it only once it is trusted), and on `Edit|Write` in a `~/.grok/hooks/*.json` file.

### User-level files

Every harness loads these in every repository, so they are in scope only when the user names them, the home directory, or everything on this computer: `~/.claude/CLAUDE.md`, the files linked to it (`~/.codex/AGENTS.md`, `~/.grok/AGENTS.md`), and `~/.claude/rules/*.md`.

- Copy them to the scratchpad first, because they sit outside git.
- Challenge only their lines, under the constraints the files state themselves. They are never retired, merged into a repository, or given a template.
- Check each claim about a tool, a path, or a setting on this machine. A rule that a skill or the harness already enforces is a repeat.

### Rules

- A rule leaves only through its ledger row, never to meet a size target. Report the overflow instead.
- Edit markdown with the editing tool, never with a script or heredoc, because the doc hook sees only the editing tool's writes.
