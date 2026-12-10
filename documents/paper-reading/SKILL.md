---
name: paper-reading
license: MIT
compatibility: Python 3.10+ (stdlib only); macOS native PDFKit/CoreGraphics for local PDF rendering, cross-platform for arXiv/web discovery and archiving.
description: "Multilingual research paper discovery, guided reading companion, and Obsidian-ready local archiver (any source language -> any target language, including plain-English mode) for arXiv, PDF, DOI, OpenReview, and technical blogs. Supports frontier AI lab & trending radar (Hugging Face Daily Papers + OpenAlex + arXiv affiliation verification), 5-minute triage, 4-layer deep reading notes with white-backed HD figures and plain-language math breakdowns, paragraph-by-paragraph language coaching, and assumption stress-testing (论文精读 / 双语伴读 / 大厂热门论文 / 論文解説 / 논문 리뷰). Do not trigger for routine code/API docs, product PRDs, or drafting papers from scratch."
---

# paper-reading

Resolve relative paths against this `SKILL.md` directory; run scripts via absolute paths.

## Language Contract

- Detect `source_lang` (BCP-47). Resolve `target_lang`: **this-turn request** > `--target-lang` > `PAPER_TARGET_LANG` > non-`auto` `config.json` > **`auto` (chat language)**.
- Write all user-facing output in `target_lang`; keep source quotes/terms in `source_lang`. Never write `"auto"` in YAML.
- If `source_lang == target_lang` (e.g. `en -> en`), switch Layer 2 & Mode 3 to **Plain-Language Deconstruction** (no fake paraphrasing).

## 0. First-Run Setup (Once)

Before Mode 0/2/4, run `archive_manager.py config --show`. If `needs_first_run_prompt: true`, ask once (in user's language) to confirm library folder (`<effective_library_root_display>` or custom/Obsidian path) and default language (`auto`/`zh-CN`/`en`/`ja`), then save via `config --set-library <dir> --set-language <lang> --create` (or `--confirm-default`). Never re-prompt once initialized.

## 1. Mode Routing (Lazy-Load)

| Mode | Trigger | Archive | Read First |
| :--- | :--- | :---: | :--- |
| Mode 0 · Radar | Trending / labs | No | [discovery-guide.md](./references/discovery-guide.md) |
| Mode 1 · Triage | Screen / worth it? | No | [reading-modes-guide.md](./references/reading-modes-guide.md) |
| Mode 2 · Companion | Deep read 1 paper | Yes | [note-template.md](./references/note-template.md) |
| Mode 3 · Coach | Paragraph coaching | No | [reading-modes-guide.md](./references/reading-modes-guide.md) |
| Mode 4 · Deep-Dive | Math / sync | Append | [reading-modes-guide.md](./references/reading-modes-guide.md) |
| Blog / Obsidian | Blog / Base / Canvas | Varies | [obsidian-integration.md](./references/obsidian-integration.md) |

## 2. Mode 2 Pipeline

1. **Ingest** (`/tmp/paper-work/<id>/`): arXiv -> `fetch_paper.py arxiv`; local PDF -> `pdf_toolkit.py info` (upgrade if `detected_arxiv_id`); title/DOI -> `search_web`; blog -> `fetch_paper.py web`.
2. **Dedup & Init**: `archive_manager.py init` with ASCII `<YYYY-MM>_<Org>_<Short-Title>` (translate non-ASCII titles to 2–4 English words). Exit 2 -> never overwrite; confirm append vs `--force`.
3. **Read & Figures**: Read TOC/`.tex` in chunks. Track A (non-`.eps`): 5–10 figures via `pdf2png` (white-backed 1800px PNG). Track B (no source/`.eps`): `render --grid` -> `x1,y1,x2,y2` -> `crop --pdf`. **`read_file` every `./figures/*.png` first.**
4. **Write & Index**: Follow [note-template.md](./references/note-template.md) -> `<slug>_reading-notes.md` (+ `<slug>.pdf`; optional `~/.paper-reading/reader-profile.md`). Run `validate` (0 errors), then `index --from-note <note>`.

## 3. Scripts (`--help` for Flags)

- [discover_papers.py](./scripts/discover_papers.py): `lab`, `trending`, `citations`, `verify-lab`
- [fetch_paper.py](./scripts/fetch_paper.py): `arxiv`, `inspect-tex`, `web`
- [pdf_toolkit.py](./scripts/pdf_toolkit.py): `info`, `extract`, `pdf2png`, `render --grid`, `crop`
- [archive_manager.py](./scripts/archive_manager.py): `config`, `slug`, `check-dup`, `init`, `validate`, `index`

## 4. Redlines & Reply

- **Redlines**: (1) `read_file` every figure first, never run `sips`/`qlmanage` on `.eps`; (2) stop on 401/403/429/CAPTCHA/paywall (exit 3); (3) never overwrite duplicates or edit notes unasked; (4) no absolute/`file://` paths, no `\bm`, escape `\$`, quote YAML `arxiv`/`: `; (5) separate paper claims from analogies/critiques.
- **Reply & Write-Back**: After Mode 2, reply only with a 30-sec brief (thesis + 3 insights), `file://` links (note/PDF/`README.md`), and 3 next steps. Append follow-up takeaways to Sec 5 via `edit_file`, then re-run `validate` + `index`.
