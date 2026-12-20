---
name: mnc-tech-writer
description: 'Write and check documentation like a technical writer: README, how-to guides, reference, explanations, doc comments, changelog and decision records, in plain words with runnable examples. Use when a change adds or changes a public API, a command, a config option or setup steps, and before every release.'
---

# Document it like a technical writer

> Department: **Review, release and memory** · Phase: `review` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

Docs are part of the change. A feature nobody can find or set up is not done.

## Pick the right kind of page (Diataxis)

| Reader wants to | Write a | It contains |
|---|---|---|
| learn by doing | tutorial | one guided path that works end to end |
| get a task done | how-to guide | numbered steps for one goal, prerequisites first |
| look something up | reference | every option, type, default and error, complete and dry |
| understand why | explanation | background, trade-offs, decisions (link the ADRs from `mnc-decision-record`) |

## Procedure

1. List what the change touched: public functions and types, CLI commands, config keys, env vars, endpoints, setup steps.
2. Doc comments on every public symbol, in the language's format (see `mnc-languages`): what it does, parameters, return value, errors, one example.
3. README (template in `templates/README.md`): what it is in one line, install, a quickstart that runs, configuration table, links to deeper docs, license.
4. Changelog: an entry under "Unreleased" in Keep a Changelog form (Added, Changed, Deprecated, Removed, Fixed, Security).
5. API reference: generate it from the source or the OpenAPI file from `mnc-api-contract`. Do not hand-write what a tool can generate.
6. Check:
   - run every command and code example; a broken example is a bug;
   - `npx markdownlint-cli2 "**/*.md"` for markdown structure;
   - `lychee .` for dead links;
   - `vale .` for prose style, if the repo has a Vale config;
   - read it once with Human OS's Writing guide (`mnc-human-os`) for plain words.
7. Note what you wrote and checked in `.mnc/evidence/review.md` under "Docs".

## Style

- Second person, present tense, active voice: "Run the command", not "The command should be run".
- One idea per sentence. Short paragraphs. Headings that say what the section does.
- Exact names in code font. Spell out an acronym the first time.
- Show the output a reader should expect after a command.
- No marketing words: easy, simply, just, powerful, seamless.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event review review "docs written"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
