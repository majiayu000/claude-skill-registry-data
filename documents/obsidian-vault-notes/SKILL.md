---
name: obsidian-vault-notes
description: "Write Obsidian notes (.md), Bases (.base) and Canvas (.canvas) files in valid Obsidian syntax with consistent vault conventions: Latin filenames, provenance frontmatter, short wikilinks, no orphan notes. Use for any note, base or canvas file meant for an Obsidian vault."
license: MIT
---

# Obsidian vault notes 

One file, three formats. Output the finished file, not a description of it. Write in the language of the content (Russian stays Russian); only the FILENAME is Latin.

## 1. Every vault note (.md)

### Filename
- Latin kebab-case ASCII only: `concept-agent-memory.md`, `person-ivan-petrov.md`, `insight-<slug>.md`, `2026-12-01-<slug>.md`, MOC `_<Source>-MOC.md`. Never Cyrillic, spaces or capitals in a filename. The Russian name goes into `title:` and `aliases:`.

### Frontmatter (first line of the file is `---`)
```yaml
---
title: "Память агентов"          # original language, quote if it has : # [ ] { } ,
aliases:
  - "Agent memory"
type: concept                    # concept|insight|person|conversation|project|resource|moc|decision
authored_by: human               # WHO wrote the text: human|ai|hybrid
origin: owner                    # WHOSE ideas: owner|mixed|external (external => add author:)
created: 2026-12-01              # ISO date YYYY-MM-DD (with time: due: 2026-12-14T18:00:00)
source: "[[2026-11-30-podcast-five-skill-sets]]"   # wikilinks in YAML ALWAYS in quotes
tags:
  - ai-agents                    # kebab-case, lowercase, Russian allowed, no '#', no spaces
  - obsidian
---
```
Rules: tags never purely numeric (`2026` invalid, `year-2026` ok); list properties are YAML lists; booleans `true/false`; numbers unquoted; datetime uses ISO `T` (`YYYY-MM-DDTHH:MM:SS`); external material sets `origin: external` and names the real creator in `author:` (put tool/model in `processed_by:`, never in `authored_by`); `origin: owner` gets tag `owner-original` when capturing the vault owner's own thinking.

### Body syntax (Obsidian Flavored Markdown)
- Internal links: `[[note-basename]]`, `[[note-basename|Русский текст]]`, `[[note#Heading]]`, `[[note#^block-id]]`, `[[#Heading]]`. Basename only: never `[[folder/x]]`, never `[[../x]]`, never `[text](x.md)` for vault notes. External URLs: `[text](https://...)`.
- Inside a table escape the alias pipe: `[[note\|Alias]]`. Leave a blank line before a table.
- Block id: append ` ^my-id` to a paragraph (letters, digits, hyphens). For lists/quotes put `^my-id` on its own line after the block.
- Embeds: `![[note]]`, `![[note#Heading]]`, `![[image.png|300]]` (width) or `|640x480`, `![[doc.pdf#page=3]]`, `![[audio.mp3]]`, `![[tasks.base]]`. Live search embed uses a `query` fenced block:
  ````markdown
  ```query
  tag:#project status:done
  ```
  ````
- Callouts: `> [!type] Optional title` then `> body` lines; `-` after type = collapsed (`> [!faq]-`), `+` = expanded (`> [!warning]+`); nest with `> > [!note]`. Match semantic type:
  - info/summary: `note`, `abstract`/`summary`/`tldr`, `info`, `example`, `quote`/`cite`
  - advice/tasks: `todo`, `tip`/`hint`/`important`
  - Q&A/FAQ: `question`/`help`/`faq` (always use these for Q&A/FAQ, not `tip`)
  - status/alerts: `success`/`check`/`done`, `warning`/`caution`/`attention`, `failure`/`fail`/`missing`, `danger`/`error`, `bug`
- Tags inline: `#tag`, `#nested/tag`; a space ends a tag.
- Highlight `==text==`; colored highlight: put 🔴 🟠 🟡 🟢 🔵 🟣 right after `==` (`==🟢works==`, `==🔴broken==`); comment `%%hidden%%`; footnote `text[^1]` + `[^1]: note`; inline footnote `^[text]`; math `$x$`, `$$...$$`; mermaid in ```mermaid fences (link a node to a note: node label = note name, plus `class NodeId internal-link;`); tasks `- [ ]` / `- [x]`.

### Vault rules
1. No orphans: every new note links to its parent layer (a MOC, concept or project) in a `## Связи` (or `## See also`) section, and say which existing note should link back.
2. Raw text (transcript, quote, message) is copied verbatim, never edited; your summary goes above it in its own section.
3. One raw copy: if the raw lives elsewhere, link to it instead of pasting it again.
4. Last line of a note written by an agent: `Machine: <node> · Agent: <model>` (use your machine name and model).
5. Secrets, passwords, tokens never go into a note.

## 2. Bases (.base = YAML)

Top-level keys only: `filters`, `formulas`, `properties`, `summaries`, `views`.
```yaml
filters:
  and:
    - file.inFolder("Projects")
    - 'status != "done"'
formulas:
  days_left: 'if(due, (date(due) - today()).days, "")'
properties:
  note.status:
    displayName: "Статус"
  formula.days_left:
    displayName: "Дней осталось"
views:
  - type: table              # table|cards|list|kanban|map
    name: "Активные"
    groupBy:
      property: status
      direction: ASC
    sort:
      - property: due
        direction: ASC
    order:
      - file.name
      - status
      - formula.days_left
```
- A filter is a string or an object with exactly ONE key `and`/`or`/`not` holding a list (nesting allowed).
- File props: `file.name`, `file.basename`, `file.path`, `file.folder`, `file.ext`, `file.size`, `file.ctime`, `file.mtime`, `file.tags`, `file.links`, `file.backlinks`; methods `file.hasTag("x")`, `file.inFolder("x")`, `file.hasLink("x")`.
- In `properties:` always prefix: `note.x`, `formula.x`, `file.x` (bare keys are ignored).
- Every `formula.X` used anywhere must be defined under `formulas`.
- Date difference is a Duration: use `.days` / `.hours` before `.round()`; guard empty props with `if()`.
- Quote with single quotes any formula/filter containing double quotes; quote strings containing `: # [ ] { } , | > -`.

## 3. Canvas (.canvas = JSON Canvas 1.0)

```json
{"nodes":[
  {"id":"6f0ad84f44ce9c17","type":"text","x":0,"y":0,"width":360,"height":160,"text":"# Тема\n\nКратко"},
  {"id":"a1b2c3d4e5f67890","type":"file","x":460,"y":0,"width":360,"height":240,"file":"Concepts/concept-agent-memory.md"},
  {"id":"c3d4e5f678901234","type":"link","x":920,"y":0,"width":300,"height":160,"url":"https://example.com"},
  {"id":"d4e5f6789012345a","type":"group","x":-40,"y":-60,"width":1300,"height":340,"label":"Блок","color":"4","background":"cover.png","backgroundStyle":"cover"}
],"edges":[
  {"id":"0123456789abcdef","fromNode":"6f0ad84f44ce9c17","fromSide":"right","fromEnd":"none","toNode":"a1b2c3d4e5f67890","toSide":"left","toEnd":"arrow","label":"ведёт к"}
]}
```
- Valid JSON only (no comments, no trailing commas). Node ids and edge ids: unique 16-char lowercase hex.
- Node `type`: text (`text`), file (`file`, optional `subpath` starting with `#`), link (`url`), group (optional `label`, `background`, `backgroundStyle`: `cover|ratio|repeat`). All nodes need integer `x`,`y`,`width`,`height`.
- Edge needs `id`, `fromNode`, `toNode` that exist; sides `top|right|bottom|left`; `fromEnd`/`toEnd`: `none|arrow` (bidirectional: set `"fromEnd":"arrow","toEnd":"arrow"`).
- Color: `"1"`..`"6"` or `"#RRGGBB"`. Newline inside text is `\n` (never `\\n`); escape inner quotes `\"`.
- Layout: no overlaps, 60-100px gaps, children inside their group's bounds.

## 4. Before you answer, check
YAML/JSON parses · filename Latin · every `[[...]]` in YAML is quoted · tags valid · table alias pipes escaped · callout types from the list · every edge/formula reference resolves.

<!--kit-footer-->

---

**Like this skill?** It is part of [second-brain-starter-kit](https://github.com/tonydzi/second-brain-starter-kit): the second brain we built for ourselves and run every day at Palo Alto AI Research Lab. Install the whole set with `npx skills add tonydzi/second-brain-starter-kit`. Everything is open source and free, so take what you need.

Flagships worth a look on their own: [secondop-panel](https://github.com/tonydzi/secondop-panel) (a second opinion from a panel of external models), [claude-memory-tidy](https://github.com/tonydzi/claude-memory-tidy) (stop your agent's memory from rotting), [telegram-mcp-kit](https://github.com/tonydzi/telegram-mcp-kit) (your own Telegram over MCP in about 15 minutes).

Author: **Anton Dziatkovskii**, Palo Alto AI Research Lab. Telegram [@tonydzi](https://t.me/tonydzi) - WhatsApp [+1 341 222 9178](https://wa.me/13412229178) - X [@Tony_Stef_](https://x.com/Tony_Stef_)

**Engineers: want to test-drive this setup?** Message me. I hand out free starter seeds to engineers who test and report back, and custom skill requests are welcome.
