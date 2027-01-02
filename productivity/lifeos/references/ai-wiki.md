# LifeOS AI Wiki — maintenance rules

A LifeOS vault can host a **distributed AI-maintained wiki**: each topic /
index note gets a sibling `{filename}.AI.md` page that synthesises what the
vault knows about that topic. This file is the authoritative spec for how to
create, update, query and lint those pages.

Use it whenever the user asks you to "整理一下 X 主题"、"更新 AI Wiki"、
"看看 AI Wiki 怎么说" or anything similar.

## Contents

- [Source scope](#source-scope)
- [Wiki page schema](#wiki-page-schema)
- [Ingest flow](#ingest-flow)
- [Query flow](#query-flow)
- [Lint flow](#lint-flow)
- [Out of scope](#out-of-scope)

## Source scope

Resolve source directories through `config` and the detected profile. The
commands below use a fictional sample vault. Locate the wiki index and
changelog before writing. If either is missing, choose its path using the
vault's language and structure.

**Do not rewrite source notes** during AI Wiki ingestion unless the user
explicitly asks for source-note edits.

Only **topic or index notes** receive `.AI.md` companions. Do **not** create
`.AI.md` pages for individual capture notes, articles, imported sources,
meeting notes, or other non-index source files. If a source note contains
durable knowledge, use an existing authorized topic association or ask before
adding one; relevance alone does not authorize retagging or moving the source.

Create companions only for the requested topic/index scope. Derive the sibling
from the actual source basename: `X.md` -> `X.AI.md`, `README.md` ->
`README.AI.md`, `X.README.md` -> `X.README.AI.md`. Do not use the folder name when
it differs from the index basename. Section/archive-family overview pages need
an existing source index and appropriate user scope; do not populate every topic
or create another companion merely because an example uses a different name.

## Wiki page schema

Every `.AI.md` page must include all five required frontmatter fields below
(plus any additional fields explicitly requested by the user):

```yaml
---
type: wiki/主题
topic: '<主题名称>'
source: '[[同目录下的主题/索引笔记]]'
created: YYYY-MM-DD
updated: YYYY-MM-DD
---
```

Required frontmatter fields:

- `type` — allowed value: `wiki/主题` (cross-source synthesis page)
- `topic` — standalone topic name matching the subject/theme being synthesized
- `source` — wikilink to the sibling topic/index source note
- `created` — creation date (`YYYY-MM-DD`, preserved across updates)
- `updated` — actual local edit date (`YYYY-MM-DD`)

Body convention — **required** sections (in this order):

```markdown
## 一句话摘要

<one sentence: purpose + current focus>

## 核心判断

- <durable insight 1>
- <durable insight 2>
  (3–6 bullets; long-lived judgements, not status)

## 材料地图

- N 篇子笔记 (类别 / 类别)
- 关联主题:[[相关主题.AI]]
- 关键节点:<recent milestone>

## 复盘

- 做对了:<what worked, why>
- 做错了:<what didn't work, why>
- 学到:<takeaway worth keeping>
  (short, specific. If a phase just ended, anchor to the period.)

## 下一步行动

- [优先级] <具体动作> — <时间感:本周/本月/下季>
- [优先级] <具体动作> — <时间感>
  (2–5 bullets. Must be specific, owner-clear, time-anchored.
  The goal of this page is to drive the topic forward,
  not just summarise it.)
```

The last two sections — **复盘 / 下一步行动** — are what make this a
working wiki instead of an archive. Without them the page just summarises
the past; with them it steers the topic.

## Ingest flow

When maintaining a topic or index note in the AI Wiki:

1. **Read** the topic/index note and related local context.
2. **Create or update** the sibling `{filename}.AI.md` page — only when the
   source is a topic or index note.
3. **Link** to related topic `.AI.md` pages where the relationship is durable.
4. **Update** the resolved central wiki index with the page link and one-line
   summary.
5. **Append** an operation entry to the resolved wiki changelog.

Read the page, central index and changelog before updating. Preserve `created`,
unknown frontmatter and useful manual content; set `updated` to the actual local
edit date. Use `overwrite` only for a read-and-merged existing page, never for a
new page. Replace the existing central-index entry instead of appending a second
link; record each completed operation once. On interruption, inspect all three
files and resume only missing steps.

**Mandatory post-write field and disk verification**: directly read back the
saved `.AI.md` page, central wiki index, and changelog from the target vault on
disk (never rely on CLI write receipts alone). Explicitly verify every required
frontmatter field (`type`, `topic`, `source`, `created`, `updated`, plus any
user-requested fields) and all five required body sections (`一句话摘要`,
`核心判断`, `材料地图`, `复盘`, `下一步行动`) are present and non-empty. Never
claim “all fields are complete” without checking each field on the actual saved
file; fix any missing field before finishing or report the exact gap. Report
partial completion if any step fails. Do not report a full wiki update based on
the page write alone.

### Concrete lifeos CLI commands

```bash
# 1. locate the topic note and confirm vault layout
npx -y @life-os/cli config vault="<vault>" --json
npx -y @life-os/cli search query="示例色卡" type=file vault="<vault>" --json

# 2. read the topic note + any sibling that already exists
npx -y @life-os/cli read path="资料/示例色卡/示例色卡.md" vault="<vault>" --json
npx -y @life-os/cli read path="资料/示例色卡/示例色卡.AI.md" vault="<vault>" --json   # ok if missing — handle the error

# 3. update an existing, read-and-merged sibling; omit overwrite for a new page
npx -y @life-os/cli create vault="<vault>" path="资料/示例色卡/示例色卡.AI.md" content="---\ntype: wiki/主题\ntopic: \"示例色卡\"\nsource: \"[[示例色卡]]\"\ncreated: 2030-01-15\nupdated: 2030-01-15\n---\n\n## 一句话摘要\n..." overwrite --json

# 4. only if this page has no index entry yet, append under the resolved section
npx -y @life-os/cli append vault="<vault>" path="索引/主题目录.md" section="资料" content="- [[资料/示例色卡/示例色卡.AI|示例色卡]] — 按色系整理纸样，附三张对照图" --json

# 5. log the operation in the changelog
npx -y @life-os/cli append vault="<vault>" path="索引/变更记录.md" content="- 2030-01-15 update 资料/示例色卡/示例色卡.AI.md — refreshed core take + materials map" --json
```

Always use `overwrite` on step 3 only after reading the existing page — the
goal is incremental synthesis, not blind replacement.

## Query flow

When answering from the AI Wiki:

1. **Read the resolved central wiki index first**, when one exists. A missing
   index does not authorize creating one during a read-only query; locate the
   requested topic and its existing companion directly.
2. **Open** the relevant `.AI.md` pages.
3. **Read original source files** only when the wiki page is missing, stale,
   or insufficient.
4. If a query produces durable synthesis, update the relevant topic `.AI.md`
   page **when requested**. Do not create standalone non-topic `.AI.md` pages
   unless the user explicitly overrides this rule.

```bash
npx -y @life-os/cli read path="索引/主题目录.md"
npx -y @life-os/cli read path="资料/示例色卡/示例色卡.AI.md"
npx -y @life-os/cli search query="纸样" type=content limit=10   # fall back to source scan
```

## Lint flow

Run these checks during AI Wiki maintenance:

- `.AI.md` pages missing required frontmatter
- wiki pages not present in the resolved central wiki index
- `.AI.md` pages attached to non-topic source notes
- obsolete `updated` dates after content changes
- orphaned pages with no incoming index link
- duplicate topic pages that should be merged or cross-linked

Useful one-liners:

```bash
npx -y @life-os/cli search query=".AI.md" type=file limit=100   # bounded candidates, not a complete inventory
npx -y @life-os/cli search query="type: wiki/" type=content limit=100   # bounded frontmatter candidates
```

Search is capped at 100 results and has no pagination flag. Reaching the cap
means coverage is incomplete. For a requested full audit, use a host-supported
complete file inventory or read-only vault-scoped filesystem enumeration,
excluding nested demo vaults and system/generated directories outside scope.
Report the inspected count and any omissions; a sample cannot establish that
all wiki pages are consistent.

## Out of scope

- Do not generate `.AI.md` for captures, daily / weekly / monthly notes, or
  any individual source note that isn't a topic / index.
- Do not rewrite source notes during ingestion.
- Do not invent new `type:` values beyond `wiki/主题` without an explicit user
  decision.
