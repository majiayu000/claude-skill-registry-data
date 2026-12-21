---
name: install-user
description: Adds the kit's personal baseline (deny and ask rules, working style, private-words file) to this computer's user settings, after showing the plan.
disable-model-invocation: true
---

Install the user baseline on this computer.

1. Run `node "${CLAUDE_PLUGIN_ROOT}/scripts/install-user.mjs"` (this only shows the plan).
2. Explain plainly: these settings apply to **every project** on this computer; Claude will be refused reading secret files,
   pushing and using sudo everywhere; bypass-permissions mode is switched off; `/ship` and `/steward` are switched off.
3. Ask whether to also delete chat transcripts older than N days (`--cleanup-days N`). Recommend **no**: old transcripts are
   how earlier work can be resumed.
4. Only after a yes, run it with `--apply`. Report the backup path.
5. If a `CLAUDE.md.catkit-proposed` appeared, compare it with the owner's file and merge only what they choose.
6. The private-words file is the owner's to fill in. Do not read it afterwards.
