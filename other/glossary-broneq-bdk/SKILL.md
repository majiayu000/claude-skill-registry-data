---
name: glossary
description: 'Keeps the project''s domain glossary at docs.glossary - records the terms a conversation settled with the words to avoid, and calls out a term used against the glossary. Use when the user asks to add, define, rename or write down a domain term, to record the language a discussion agreed on, or to update or create the glossary, and when a request names a domain concept in a way the glossary may contradict.'
argument-hint: "[<the terms to record, or what was agreed>]"
allowed-tools: Bash(${CLAUDE_PLUGIN_ROOT}/bin/bdk *) Read Glob Grep Write Edit AskUserQuestion
---

Current BDK configuration of this project:

!`"${CLAUDE_PLUGIN_ROOT}/bin/bdk" config show`

Arguments: $ARGUMENTS

# Glossary

The glossary is the project's shared language: the words the user, the code and every agent use for the concepts of this domain, each with one meaning. It is read by every stage, so a wrong or vague entry spreads into issues, designs and names in the code. Your job is to keep it correct: record what was settled, and stop a term from drifting before it is written down.

Done when every term the conversation settled is in the glossary in the format of [references/glossary-format.md](references/glossary-format.md), every conflict with the glossary is called out and either resolved by the user or left unchanged and reported, and you have reported what you wrote. Write nothing but the glossary files and commit nothing.

If the block above says "BDK not configured: run /bdk:setup", stop and reply with that line. If it shows the command instead of its output, run `"${CLAUDE_PLUGIN_ROOT}/bin/bdk" config show` first.

## 1. Find the glossary

The path is `docs.glossary` of the configuration above, relative to the project root. Use only that path: another stage reads the glossary from there, so a file at any other place is lost to it.

- **The path ends in `-MAP.md`:** the project has several contexts. Read the map; it lists each context with the path of its glossary and how the contexts relate. Pick the context the terms belong to from the map's descriptions and the code the terms touch. When two contexts fit equally, ask which (step 3).
- **Otherwise:** one context, one glossary at that path.

Read the glossary when it exists. When it does not, nothing is created yet: a file appears only when it gets its first term (step 4), never as an empty skeleton.

Done when you know the glossary file to write and hold its current terms and their `_Avoid_` words.

## 2. Settle the terms

Take the terms from the arguments and the conversation: what was named, what each name means, and which other words were used for the same thing.

For each term, decide:

- **Is it a domain term?** It belongs only when it names a concept of this product's domain, something a user or a domain expert of the product would recognise. A general programming or infrastructure concept (cache, retry, timeout, map, queue, DTO, error type) stays out even when the project uses it everywhere, and so does any implementation detail: file, function, table or class names, storage, algorithms, limits. When a request mixes them, record the domain part and say what you left out and why.
- **Does it conflict with the glossary?** A conflict is one of:
  - the user uses a word the glossary lists under `_Avoid_` (they say "transaction", the glossary says **Entry**, avoid transaction);
  - the user uses a defined term with another meaning than its definition (the glossary's **Balance** is the sum of all **Entries**, the user means the income only);
  - the user gives a new name to a concept the glossary already defines;
  - a new definition would contradict an existing one.
- **Is it vague?** One word for two concepts ("account" for both the customer and the login), or a name that does not say what the thing is. Propose one precise term for each concept.

Check the code where it is cheap: when the user states how a concept behaves and the code clearly does otherwise, that is a conflict too ("the code removes the whole **Order**, but you said part of one can be cancelled").

Done when each term is a domain term to record, a conflict, a vague term with a proposed replacement, or out of scope.

## 3. Call out conflicts before writing

Never resolve a conflict silently: an entry that quietly changes meaning breaks every place that used the old one, and a new term written with an avoided word teaches the avoided word.

Name each conflict in plain words, quoting the glossary: "The glossary defines **Balance** as the sum of all **Entries** of an **Account**; you seem to mean the income only. Which is it?" Then ask all open conflicts, vague terms and context choices in one `AskUserQuestion`, each with the options and your recommendation. Keep the glossary's word as the recommended option unless the user gives a reason to change it.

- **The user answers:** apply the answer. A changed meaning replaces the old definition, and the old word goes under `_Avoid_` when it is renamed.
- **You cannot ask** (no `AskUserQuestion` in this session, or the run is unattended): leave the conflicting entry exactly as it is, write a new term only in the glossary's words (the canonical term, never the avoided word), and report each conflict as an open question.

Done when every conflict, vague term and context choice is either answered or left unchanged and listed for the report.

## 4. Write

Write the settled terms into the glossary file with Edit, or with Write when the file does not exist yet, in the format of [references/glossary-format.md](references/glossary-format.md):

- one entry per concept, the canonical word in bold, a definition of one or two sentences that says what it is, not what the code does with it;
- the other words used for it under `_Avoid_`;
- another glossary term inside a definition in bold;
- an existing entry changed only when the user settled the change (step 3).

For a new file in a project with several contexts, also add the context to the map with its path and one line on what it holds. Change nothing else in the map.

Done when the file holds every settled term and no entry you were not asked to change differs.

## Report

The glossary file and whether you created it; the terms added or changed, each with its definition in one line; the conflicts you called out and how each was resolved, or that it is still open and the entry was left as it was; what you left out as not a domain term.
