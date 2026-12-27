---
name: obsidian-vault
description: Search, create and organize notes in an Obsidian vault with wikilinks and index notes. Use when the user wants to find, create or organize notes in Obsidian.
---

# Obsidian vault

## Vault location

The vault is the directory `$OBSIDIAN_VAULT` names. When it is unset or is not a directory, ask the user for the path before any search or write.

## Conventions

The vault's own layout wins: read its folders, templates and index notes before adding to them. Where it shows no convention of its own:

- **Names**: Title Case.
- **Daily notes**: `YYYY-MM-DD.md` under `Daily Logbook/`, from the template in `Templates/` when there is one.
- **Index notes**: a list of wikilinks, named for the topic (`RAG Index.md`).
- **Links**: `[[Note Title]]`, related notes at the bottom of the note.

## Workflows

- **Search**: Glob for file names, Grep for content, both under the vault.
- **Create**: one note per unit of learning, in the folder its neighbours are in (else the vault root), linked to its related notes.
- **Backlinks**: Grep the vault, ignoring case, for `\[\[([^\]\[|#]*/)?Note Title(\.md)?(\]\]|#|\\?\|)`, the title's regex characters escaped. This also finds embedded, folder-qualified, heading and aliased links, the `\|` of a table included.
- **Indexes**: Glob `**/*Index*.md`.
