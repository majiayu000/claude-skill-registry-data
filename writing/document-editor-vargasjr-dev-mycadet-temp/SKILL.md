---
name: document-editor
description: Use whenever the user wants to write or draft an article, blog post, essay, report, or any long-form content. Creates the content in a rich text editor instead of dumping it in chat, so it can be streamed, reviewed, edited, and exported.
compatibility: "Designed for Cadet personal assistants"
metadata:
  emoji: "✍️"
  cadet:
    display-name: "Document Writer"
    category: "content"
    activation-hints:
      - "User asks to write, draft, or compose an article, blog post, essay, report, story, or any long-form content — always create it in the document editor, not as a chat reply"
      - "User wants written content they will iterate on, review, or export — use the editor instead of inline markdown"
      - "A file attachment contains a draft or document the user wants to revise — open it in the editor"
    avoid-when:
      - "The user wants an interactive app, dashboard, calculator, game, or anything with state or data — use app-builder instead"
      - "A one or two sentence answer is enough — just reply in chat"
---

Write and edit long-form documents in the built-in rich text editor. Documents open in workspace mode with chat docked to the side. When a request is about writing prose, create it here rather than writing it into the chat response.

All commands use the `bash` tool. The conversation id is injected for you — never guess or invent one. Every command prints one JSON line: `{ "ok": true, "data": … }` on success, `{ "ok": false, "error": "…" }` on failure.

- `bun {baseDir}/scripts/cli.ts documents create [--title "…"] [--content "…"]` — create a document (and open the editor). `create` is the entry point for any new piece of writing; call it immediately, before conversational preamble.
- `bun {baseDir}/scripts/cli.ts documents update [--surface-id <id>] --content "…"` — append a chunk to a document (`--mode replace` overwrites everything). Stream long content as MANY appends of 200-300 words: each append carries ONLY the new chunk, so never resend text the document already shows. While writing into the document you just created, omit `--surface-id` — it targets the conversation's most recent document.
- `bun {baseDir}/scripts/cli.ts documents read --surface-id <id>` — print a document's full Markdown.
- `bun {baseDir}/scripts/cli.ts documents find --surface-id <id> --query "…"` — list literal/regex matches with line numbers (`--regex`, `--case-sensitive`). Preview matches before replacing.
- `bun {baseDir}/scripts/cli.ts documents replace-text --surface-id <id> --find "…" --replace "…"` — targeted find-and-replace (`--regex`, `--case-sensitive`, `--max-replacements N`). The default choice for edits; reserve `update --mode replace` for full rewrites.
- `bun {baseDir}/scripts/cli.ts documents list [--query "…"]` — list this conversation's documents, optionally filtered by title substring. Never search the filesystem or chat history for a document.
- `bun {baseDir}/scripts/cli.ts documents delete --surface-id <id>` — delete a document.
- `bun {baseDir}/scripts/cli.ts comments list --surface-id <id>` — list a document's open comments.
- `bun {baseDir}/scripts/cli.ts comments reply --surface-id <id> --comment-id <id> --content "…"` — reply to a comment as the assistant.
- `bun {baseDir}/scripts/cli.ts comments resolve --surface-id <id> --comment-id <id>` — resolve a comment after addressing its feedback (edit first, resolve second).
