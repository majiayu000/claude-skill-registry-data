---
name: article-to-markdown
description: Fetch a web article by URL and convert it to clean markdown with frontmatter (title, author, published, domain) for a notes vault. Use when asked to pull an article into the vault, save a page as markdown, or strip ads and navigation from a URL. Wraps the defuddle CLI.
license: MIT
version: 1.0.0
---

# article-to-markdown: clean web page to markdown

Uses the `defuddle` CLI (kepano, MIT). Node is the only dependency: `npm install -g defuddle`.

## Commands

```bash
# article to clean markdown on stdout
defuddle parse <url> --markdown

# with frontmatter (title, author, published, domain), good for a vault
defuddle parse <url> --markdown --frontmatter

# straight to a file
defuddle parse <url> --markdown --frontmatter --output "<path>.md"
```

## Flow: article into the vault

1. Run `defuddle parse <url> --markdown --frontmatter` and review the draft.
2. Save it as a note. Mark provenance as external (for example `origin: external` in frontmatter) so it is never confused with your own writing.
3. Link the note to at least one existing note so it is not an orphan, then reindex if your vault has a search index.

## Gotchas

- The exit code is 0 even on failure ("Error: fetch failed" is printed, but the code says success). In scripts, check stdout for `^Error:`, not the exit code.
- Empty input gives a vague destructure error, also with exit code 0.
- The binary is machine-local: on a new machine run `npm install -g defuddle` first.

## When not to use it

- A URL ending in `.md`: fetch it directly.
- JavaScript-heavy single-page apps, paywalls, logins: use a real browser tool instead.
- Identify yourself honestly if a site asks; do not spoof or evade bot protection.

<!--kit-footer-->

---

**Like this skill?** It is part of [second-brain-starter-kit](https://github.com/tonydzi/second-brain-starter-kit): the second brain we built for ourselves and run every day at Palo Alto AI Research Lab. Install the whole set with `npx skills add tonydzi/second-brain-starter-kit`. Everything is open source and free, so take what you need.

Flagships worth a look on their own: [secondop-panel](https://github.com/tonydzi/secondop-panel) (a second opinion from a panel of external models), [claude-memory-tidy](https://github.com/tonydzi/claude-memory-tidy) (stop your agent's memory from rotting), [telegram-mcp-kit](https://github.com/tonydzi/telegram-mcp-kit) (your own Telegram over MCP in about 15 minutes).

Author: **Anton Dziatkovskii**, Palo Alto AI Research Lab. Telegram [@tonydzi](https://t.me/tonydzi) - WhatsApp [+1 341 222 9178](https://wa.me/13412229178) - X [@Tony_Stef_](https://x.com/Tony_Stef_)

**Engineers: want to test-drive this setup?** Message me. I hand out free starter seeds to engineers who test and report back, and custom skill requests are welcome.
