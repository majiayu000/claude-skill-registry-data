---
name: wordcraft
description: >-
  WordCraft is a Rust reimplementation of Word (alpha): a ribbon word processor that reads and writes
  .docx (password-protected, AES-encrypted), opens legacy .doc,
  reads/writes .odt/.ott/.fodt/.rtf/.html/.md/.tex, exports PDF/PNG with a strict silent-loss check,
  and ships wordcraft-cli (11 subcommands, incl. a structural .docx validator), a 19-tool MCP server
  driving the open window or a headless session, and a 29-method localhost control channel/agent
  link. Trigger on any mention of WordCraft, .docx/.doc/.odt/.rtf documents, wordcraft-cli, its MCP
  tools/control channel, templates, the Normal template, Set As Default, mail merge, macros or track
  changes, or a request to script, automate, batch-convert, validate, verify or repair it — even
  plain word-processor work ("write a .docx", "convert this .doc to PDF"). Not for PDF editing,
  organizing or PDF-to-Word (PdfCraft): PDF is only an export here.
---

Matches WordCraft 0.21.0.

# WordCraft

**Start here.**
- WordCraft is the WordCraft app — a Word-shaped word processor for `.docx` and other document formats, driven by a command engine, not a `.docx` library.
- Route ladder: `wordcraft-cli` headless → `wordcraft-cli mcp` (stdio; drives the open window when the launcher's AI-agents switch is on, for a windowless session pass `--headless --automation-read-root DIR --automation-write-root DIR`) → the authenticated `--control <port>` channel → the GUI.
- Installed-version check: `/Applications/WordCraft.app/Contents/MacOS/wordcraft-cli --version` must print `wordcraft-cli 0.21.0`; if it differs, the installed build wins — re-run `commands --json` and re-check every count and id here before acting.
- Biggest limit: real-world `.docx` fidelity is unverified (no Word-made corpus, no comparison), so round-trip the user's own file; `--strict` proves only that every character and picture would be drawn, not layout.
- Prefer headless for scripted work; agent requests through the live window are confined to its agent folders, and the `--control` channel is not.

## Overview

WordCraft is an open-source reimplementation of Microsoft Word (Microsoft 365) in pure Rust — "writing and document design" — by the ArtCraft team (`README.md`). It is at **alpha** (`ROADMAP.md`: ~60% ready for real work, ~55% for a mainstream practitioner's week, ~63% for everyday essentials), with **517 of 529** ribbon/menu catalog features wired to live commands (97.7%, from `crates/engine/src/catalog.rs` against the registry). One codebase serves macOS, Windows, Linux, BSD and the web: egui/eframe through the craft UI framework on the GPU, no Electron. Source: GitHub **storytold/wordcraft**, MIT OR Apache-2.0. It reads and writes Microsoft's formats; Word 6.0/95 `.doc` has no public specification, so its reader follows observed file layouts. The format engines live in `storytold/craft-libs` (`craft-docx`, `craft-doc-binary`, `craft-rtf`, `craft-odf`, `craft-image-codecs`, `craft-zip`, `craft-pdf`, `craft-proof`), all pinned to one shared revision; the in-tree `crates/docx`, `crates/docbin` and `crates/formats` are adapters that keep the public APIs stable (`crates/docx/src/lib.rs`, `crates/docbin/src/lib.rs`, `crates/formats/src/odt.rs`).

Everything user-visible is a **command with an id**; the ribbon, keyboard, command search, CLI, control channel and MCP all dispatch the same registry. **Several documents can be open at once**, each in its own native window, and one document can have several windows (`crates/ui-egui/src/windows.rs`). Automation addresses a *document* by id and a *window* by the key `ui.inspect` reports.

## Capabilities

### Automation surface at a glance

| Surface | Count | Evidence / ids that matter |
|---|---|---|
| Engine commands (live ids) | **685** | includes `format.setDefault`, `para.setDefault`, `layout.setDefault`, `styles.setDefault`, `defaults.reset`, `view.textSmoothing`; 689 `CommandSpec::new` sites give 686 unique literals, minus 3 fixtures plus 2 ids by constant |
| Catalog coverage | **517 / 529 (97.7%)** | 12 missing rows / 11 distinct ids, listed below; live `parity` |
| CLI subcommands | **11** | `apps/wordcraft-cli/src/main.rs` `SUBCOMMANDS` |
| CLI flags | **23** (`-h/--help`, `--version` extra) | `--headless` and `--when-closed`; `--connect` accepted but deprecated and ignored |
| MCP tools | **19** on desktop (18 in the web build) | includes `agent_folders` (`crates/mcp/src/tools.rs`) |
| Control-channel methods | **29** | includes `ui.quit`; the agent link adds the challenge handshake and `agent-connection.json` around the same channel (`docs/control-protocol.md`) |
| Interface languages | **30** | `crates/ui-egui/src/i18n.rs` |
| Proofing-menu languages | **17** | `crates/ui-egui/src/ribbon/language.rs`; Hindi proofing unverified |
| Default shortcuts | **144** commands with a shortcut | all unique |
| Open / save extensions | **23 / 16** literals | `.doc` also reads Word 6.0/95 (`crates/engine/src/io.rs`) |
| Dialog names | **106** | includes `designSetDefault`, `resetDefaults` (`crates/ui-egui/src/dialogs.rs`) |
| Validate rules | **60** | `crates/validate/src/lib.rs` `RULES` |

Do not quote the repo's command counts: `README.md` says "422 commands", `ROADMAP.md` "433 commands" and "493 / 508", and `docs/mcp.md` "over 270" for `list_commands`. Count with `wordcraft-cli commands --json` on the build you drive. Dialog names run the other way: `docs/gaps.md` gap 7 says "61 modal dialogs", while the `route` table in `crates/ui-egui/src/dialogs.rs` answers to **106** names. Shortcuts also drift: gap 24 says 140 (macOS) / 158 (Linux/Windows), and the live macOS build reports **144**. The source's `.key(` occurrences under `crates/engine/src/cmd/` are not a binding count — 50 pass computed arguments, and only 122 pass a shortcut literal.

### Editing, formatting, document features

- Writing: typing/IME, AutoCorrect, list autoformat, selections, clipboard with formatting (HTML/RTF from other programs) and images, undo/redo including an undo-history list (`edit.undoTo`, `edit.undoHistory`), regex find & replace with capture-group expansion; typing behaviour is pinned to Word's by `crates/engine/src/tests/typing.rs`. `text.deleteSentenceBack` deletes to the sentence start and never crosses a paragraph or cell boundary.
- **Default font is Inter**, bundled in every build (`crates/doc/src/styles.rs` `BODY_FONT`/`HEADING_FONT`; `assets/fonts/`). New documents name Inter; documents that name Aptos are drawn in Inter where Aptos is missing and are still flagged, so their line breaks and page counts can differ from Word's (`docs/adr/0002-inter-default-font.md`).
- **Set As Default and the Normal template**: `format.setDefault`, `para.setDefault`, `layout.setDefault`, `styles.setDefault`, `design.setDefault` and `defaults.reset` save font/paragraph/page/style/theme defaults into `<settings>/Normal.dotx` (≤ 8 MiB, read with the same DOCX reader; `crates/engine/src/normal_template.rs`, `crates/engine/src/cmd/defaults.rs`). They take `"scope": "document" | "new"` (default `new`). **Headless sessions have no template store**, so `scope: "new"` and `defaults.reset` fail there; pass `scope: "document"` for a one-document change.
- **Markdown Source view** (`view.markdownSource` / `view.markdownSourceText`): a Markdown document's source as editable text (≤ 2 MB). Entering writes the document out as text; leaving reads a changed text back as one Undo step. While it is open the text *is* the document: editing commands are refused, read-style commands apply the text first (`crates/engine/src/cmd/md_source.rs`).
- **Paragraph tools** (`crates/engine/src/cmd/para/tools.rs`): convert line breaks to paragraphs, insert blank paragraphs, separate paragraphs, delete blank paragraphs, remove leading spaces, remove extra spaces, spaces to indent and back, remove line breaks. Each works on the selection or `{"scope": "all"}`, is one undo step, respects Track Changes, and refuses more than 10,000 paragraphs.
- Formatting, paragraphs, styles/themes/style sets, lists, tables (styles, band sizes, merge/split, sort, formulas, Convert to Text), pages/sections (margins, columns, headers/footers, watermark, line numbers, hyphenation, drop caps, page borders), objects (pictures with crop/recolour/background removal, shapes, text boxes, groups, drawing canvases, wrap, free rotation), references (TOC, footnotes/endnotes, citations APA/MLA/Chicago/IEEE, captions, table of figures, index, cross-references, Zotero), review (spelling/grammar, comments, track changes including moves and formatting revisions, accept/reject, compare, restrict editing), mail merge, Draw-tab ink, Read Aloud, Print/Web/Draft/Read/Focus/Full Screen views (`crates/engine/src/cmd/`).
- **Format Painter** follows Word's paragraph-selection rules: a partial source selection copies character formatting; a whole paragraph (mark included) copies paragraph formatting too; tested against Word for Mac 16.114.4 (`docs/format-painter-reference.md`).
- Tables: Table Sort refuses vertically merged cells before moving rows and rejects invalid explicit column selectors; nested tables in older-mode documents keep their cell edge; a table copied with inline pictures pastes into the destination grid; tracked cell-merge authors survive a paste (`crates/engine/src/cmd/table.rs`, `crates/engine/src/tests/table_sort.rs`; release notes #5535/#5443/#9901/#9867).
- Fonts: `font.missing` reports the fonts a document asks for that are not installed, the family each is drawn in and whether that substitute measures the same (`metricCompatible`) (`crates/engine/src/cmd/font.rs`). Emphasis marks are a real text property (`format.emphasisMark`).
- Content controls (`w:sdt`), move tracking (`w:moveFrom`/`w:moveTo`), formatting revisions and glossary/building blocks round-trip. `insert_table` / `insert.spreadsheet` fills a table in one call (1–1000 rows × 1–63 cells a row, rectangular; `crates/engine/src/cmd/tools/actions.rs`).

### Import / open (by extension, `crates/engine/src/io.rs` `OPEN_EXTS`, 23 literals)

- `.docx` / `.docm` / `.dotx` / `.dotm` (Word package; Strict Open XML read via namespace mapping, including shapes, text boxes, groups and canvases), `.doc` / `.dot` (Word 97-2003 binary reader plus **Word 6.0/95** text, paragraphs, fields, tables, paragraph styles and basic character/paragraph formatting; no character styles, sections, headers/footers, notes, pictures, borders, shading or tabs from 6/95; password-protected and East Asian double-byte 6/95 files are refused — `crates/docbin/src/lib.rs`, `docs/file-format-parity.md`), `.txt`, `.md`, `.markdown`, `.html`/`.htm`, `.rtf`, `.odt`/`.ott`/`.fodt`, `.mht`/`.mhtml` (**read only**), `.tex`/`.latex`/`.ltx`, `.xml` (Word XML Document / Flat OPC or Word 2003 XML), `.json` (WordCraft's native document model), and `*.wcraft.json`.
- Extensionless or unknown-extension files open **by content** when they are Word/RTF/XML/HTML/text, with encoding detection.
- Passwords: `.docx` opens and saves with a password — **agile** (Word 2010+) and **Standard** (Word 2007-era AES) (`crates/docx/src/lib.rs` re-exporting `craft_docx`; `docs/file-format-parity.md`); `.odt`/`.ott` open and save with a password (AES-256-CBC; `crates/formats/src/odt.rs`); `.doc` protected with XOR/RC4/RC4 CryptoAPI opens (`crates/docbin/src/lib.rs`), untested on Word-written files; an AES `.doc` is refused (`docs/gaps.md` gap 9).
- Pictures: PNG, JPEG, GIF, WebP, BMP, TIFF, plus Windows/Enhanced Metafile `.wmf`/`.emf` at their frame size. Not SVG, ICO, HEIC (`crates/engine/src/cmd/insert/objects.rs` `image_ext`).
- Pictures a DOCX names but cannot bring in (missing part, external target, link-only with no embedded copy) are recorded beside the document and reported by strict export, never fetched.

### Save / native format / export (`crates/engine/src/io.rs` `SAVE_EXTS`, 16 literals)

- Native-lossless: `.docx`/`.docm`/`.dotx`/`.dotm` via `crates/docx`, Word XML Document (Flat OPC) and Word 2003 XML `.xml`, and `.json` for agents. A file opened with a password is saved with it again.
- **A save that would drop the password is refused** when the target cannot carry one (anything but `.docx`, `.docm`, `.dotx`, `.dotm`, `.odt`, `.ott`): `file.save`/`file.saveAs` return a parameter error. Pass `"copy": true` to write a plain copy (`crates/engine/src/cmd/file.rs` `check_keeps_password`). The CLI's `convert` and `run --save` set `copy` automatically for such targets, so `convert locked.docx out.pdf --password …` works.
- `.odt`/`.ott`/`.fodt` are read and written nearly whole (repo self-estimate ~90%, `docs/file-format-parity.md`); a document saved without edits keeps what WordCraft does not model. A password-protected `.odt`/`.ott` saves encrypted.
- Copies/export: `.pdf` (krilla through the pinned `craft-pdf`), `.png` page images, `.txt`, `.md`, `.html`, `.rtf`, `.tex` (partial fidelity), `.json`, `.xml`. PDF/PNG follow the Numeral setting for digit shapes.
- `file.save` additionally takes **`ifUnchanged: true`** (refuse if another program changed or removed the document's own file since it was opened or saved here; AutoSave uses it) and **`metricFontNotices: true`** (a PDF save reports `[core family, drawn family]` pairs for fonts whose substitute measures differently).
- **Strict export**: add `"strict": true` to `file.save`, `file.saveAs`, `file.exportPdf` or `file.exportPng` (a `.pdf` or `.png` target only; any other target is a parameter error). Nothing is written if the output would draw a character no installed face can draw or drop a picture (missing or undecodable); `file.strictReport {"markup"?, "page"?}` returns the schema-1 report without writing (`crates/engine/src/strict.rs`). In the CLI, `convert --strict` and `render --strict` exit **3** with the report on stderr; exit 1 is an ordinary error.
- Print Markup (`--markup` / `markup: true`): comments and tracked changes in PDF/PNG, a comment list in HTML/Markdown/text. `.doc` cannot be written; saves are atomic-by-design (temp file + replace; a failed save keeps the original bytes; `crates/engine/src/io/safe_save.rs`).

### Personal templates

- `file.listTemplates {"dir"?}` lists `.dotx`/`.dotm` in the user templates folder (top level plus one subfolder level as categories, ≤500 templates, ≤64 categories; network folders and relative paths refused; the automation read root applies). Without `dir` it uses the folder saved in File ▸ Options and **errors if none is saved** — always pass `dir` headlessly.
- `file.newFromTemplate {"path", "data"?, "password"?, "replaceBlank"?}` opens the file as a new, untitled, **dirty** document attached to that template (no extension check). `file.saveTemplate {"path"}` **appends `.dotx` unless the path already ends `.dotx` or `.dotm` (any case)** — `out.docx` becomes `out.docx.dotx`. The GUI path is `ui.saveAsTemplate` (system dialog) — unusable headlessly. ODT templates are not listed.
- A Word template (`.dotx`, `.dotm`, `.dot`) opened from the platform (macOS "Open with") starts a new document based on it and is never written over; `file.open` opens the template itself for editing (`crates/ui-egui/src/documents.rs`).

### Automation surfaces (all drive the same commands)

- **CLI**: `wordcraft-cli convert|info|text|inspect|render|run|commands|parity|validate|mcp|zotero` with flags `--markup`, `--strict`, `--update-fields`, `--format wordml2003|flatopc`, `--page`, `--scale`, `--file`, `--template`, `--cmd 'id={json}'`, `--save`, `--print`, `--author`, `--password`, `--password-file`, `--script FILE|-`, `--json`, `--markdown`, `--automation-read-root`, `--automation-write-root`, `--headless`, `--when-closed`, and Zotero's `--trace`, `--port` (`apps/wordcraft-cli/src/main.rs` usage text is authoritative; 23 flags). `--connect HOST:PORT` is accepted but prints a deprecation note and is ignored.
- **Save confirmations on stdout**: `wrote <path>` goes to **stdout**, not stderr, for `convert`, `run --save` and `zotero --save` (`apps/wordcraft-cli/src/main.rs`). `run --print` writes `id: <JSON>` records on the same stream; without `--print`, a command's `warning` goes to stderr.
- **`validate`**: `wordcraft-cli validate FILE [--json]` reads a `.docx` package as bytes and reports provable structural problems (OPC/content types, relationships, XML well-formedness and prefixes, comment/bookmark/note/style id spaces, field/table/markup structure, media magic). 60 stable rule ids (`crates/validate/src/lib.rs` `RULES`); verdicts **0 pass / 1 fail / 2 incomplete**, with 3 for usage or I/O errors. A clean sample document exercised 58 of the 60 rules (two are conditional); it never panics and never modifies the file. It does not validate `.doc`, `.odt`, `.rtf` or Word 2003 XML.
- **`parity`**: `wordcraft-cli parity [--markdown]` prints the catalog coverage above and the headless-reach summary (RFC-0052): every live catalog feature is `headless: yes`; the 12 missing ones carry `no` with reach `window` (3), `os` (8) or `engine-gap` (1), from `HEADLESS` in `crates/engine/src/catalog.rs`.
- **`run --script`**: a JSON job file or stdin — `{"file"?, "template"?, "commands": […], "save"?: […]}` — runs the commands, then saves to each output, format by extension. Relative `file`/`save` paths resolve against the script's folder; capped at 4 MiB, 100,000 commands, 64 outputs (`apps/wordcraft-cli/src/script.rs`). A failing command stops the run with `command N (id): …` and exit 1 before any output is written. `--print` echoes each command's `id: <json>` result. Repeated `--save` writes every listed output in order.
- **MCP server** over stdio. **19 tools**: `list_commands`, `execute`, `insert_table`, `batch`, `new_document`, `open_document`, `save_document`, `type_text`, `select_text`, `get_text`, `inspect_document`, `render_page`, `list_documents`, `parity`, `agent_folders`, and app-only `screenshot`, `click`, `key`, `ui_inspect` (`crates/mcp/src/tools.rs`). `agent_folders` returns the session's read/write folders. Protocol revision `2025-06-18`; resources `wordcraft://document` and `wordcraft://commands` (`crates/mcp/src/server.rs`).
- **MCP modes**: plain `wordcraft-cli mcp` is a **live client** while ArtCraft Launcher ▸ Settings ▸ AI agents ▸ "Let AI agents use Craft apps" is on (and the suite's `AI-MCP` flag): each call goes to the open WordCraft window, found through `<settings>/agent-connection.json` before every call. With `--headless`, or with the switch off, it is a headless session and **requires both** `--automation-read-root DIR` and `--automation-write-root DIR`; given with the switch on, the roots replace the agent folder for headless work. `--when-closed launch|headless|error` overrides the File ▸ Options ▸ Agents choice for one server (default `launch`, waiting up to 45 s). `--author` names a headless session's tracked changes. `--connect` is deprecated and ignored (`crates/mcp/src/live.rs`, `docs/mcp.md`).
- **MCP delivery semantics**: a bridged mutation whose delivery or reply is unknown returns `outcome unknown` and is never replayed; only `document.inspect`, `engine.commands`, `ui.inspect`, `ui.parity` and path-less `ui.render`/`ui.screenshot` retry (`crates/mcp/src/backend/remote.rs`). Inspect the document before repeating an operation yourself. An extra top-level `tools/call` argument the schema does not declare is ignored (the call runs); declared arguments are still type/required checked (`crates/mcp/src/server.rs`).
- **Control channel**: app started with `--control <port>`, JSON lines over `127.0.0.1` (File ▸ Options ▸ Agents ▸ Allow Agent Control off refuses the server). **Authenticate once per connection** either with `{"id":1,"method":"auth","params":{"token":"…"}}` or with the challenge handshake (`auth.challenge` → `auth` proof); later requests carry no token. The legacy per-request `"key"` field is refused (`apps/wordcraft/src/control_server.rs` tests). The token comes from `--control-token`/`--control-token-file` (or `WORDCRAFT_CONTROL_TOKEN`/`WORDCRAFT_CONTROL_TOKEN_FILE`); otherwise the app writes a random token to `<settings>/control-key.<instance>` (mode 0600, removed on exit). **29 documented methods** (`docs/control-protocol.md`): `engine.execute`, `engine.commands`, `document.inspect`, `ui.inspect`, `ui.click`, `ui.clickText`, `ui.move`, `ui.drag`, `ui.release`, `ui.wheel`, `ui.key`, `ui.type`, `ui.ime`, `ui.capsLock`, `ui.drop`, `ui.screenshot`, `ui.render`, `ui.parity`, `ui.resize`, `ui.focus`, `ui.accessTree`, `ui.dialog.set`, `ui.dialog.confirm`, `ui.dialog.cancel`, `ui.closeWindow`, `ui.clipboard`, `ui.replayAt`, `app.quit`, **`ui.quit`**. Any other method name is treated as a command id.
- **The agent link**: while the launcher's switch is on, the window serves the same channel for agents without `--control`; the token lives in `<settings>/agent-control.token` (owner-only, kept across launches), the location in `<settings>/agent-connection.json` (no secret), and clients sign in with the nonce/HMAC challenge above. Everything arriving through the link is confined to the **agent folders** — `Documents/ArtCraft/Agents/WordCraft` by default, or File ▸ Options ▸ Agents — including commands, saved screenshots and the input frames that replay clicks and keys (`crates/ui-egui/src/agents.rs`). The person's own work is not confined. A `--control` server is **not** confined.
- **Control limits**: a line over 1 MiB gets an error and the connection closes; a connection must authenticate within 10 s; an idle connection closes after 30 s; at most 16 connections are served at once. A request still queued when it times out is cancelled and can never run; one that had started reports an unknown outcome. Pointer defaults: `ui.click`, `ui.wheel` and `ui.drag` default `x`/`y` to `0` (window or page top-left), while `ui.release`/`ui.drop` use the current pointer when coordinates are omitted.
- **`ui.inspect`** reports `agentLink` (`port`, `launchFlags`, `error`, `mcpFlag`, `launcher`) alongside the window, dialogs and documents state.
- **Macros**: `tools.recordMacro` / `tools.macros` record and replay command sequences.
- **Headless UI screenshots**: `cargo run -p wordcraft-ui-egui --example ui_shot -- script.jsonl` — JSON lines of control requests plus `{"shot": "<path>.png"}`, `{"steps": n}`, `{"wait": ms}`, `{"empty": true}`, `{"width": w}`, `{"height": h}`, `{"ppp": s}` (`crates/ui-egui/examples/ui_shot.rs`).
- **DOCX corpus harness**: `cargo xtask docx-corpus --dir corpus/docx` opens, inspects, renders, saves and reopens every `.docx` in child `wordcraft-cli` processes, writing a JSON report and a Markdown summary (`xtask/src/docx_corpus.rs`).

### Platform

- WebAssembly web build exists and is CI-checked: `apps/wordcraft-web`. `window.wordcraft` exposes `request`, `execute`, `commands`, `docInspect`, `uiInspect` and `screenshot` as promises over the same control requests (`apps/wordcraft-web/src/api.rs`); there is no TCP control channel in the browser. `?host=parent` embeds it, and `data-host="page"` serves a page's own document over DOM `CustomEvent`s (`apps/wordcraft-web/src/host.rs`). The page helper's screenshot `data` flag is accepted and normalised (`apps/wordcraft-web/src/page_params.rs`).
- Local recovery of unsaved work (desktop only), **per document**, covers new drafts and edits; snapshots at most every ten seconds; password-protected documents get no plaintext recovery copies; headless/CLI/web sessions create none (`crates/engine/src/recovery/desktop.rs`).
- Native printing through craft-libs' `craft::print`: `ui.printSettings`, `ui.printPage`, `ui.printSubmit`/`ui.print`, `ui.printCancel`, and `file.printPdf` (also takes `paper` and `pagesPerSheet`: 1|2|4|6|9|16|`"booklet"`|`"bookletReverse"`; `crates/engine/src/cmd/file.rs`). A print job with no CUPS destinations answers `noPrinters` (`crates/ui-egui/src/printing.rs`).
- Zotero integration (`crates/zotero`, `docs/zotero.md`) — needs the Zotero desktop app running; loopback-only client. In-app: `ui.zotero.*`; from a terminal: `wordcraft-cli zotero <command> <file>` (`addEditCitation`, `addEditBibliography`, `addNote`, `refresh`, `removeCodes`, `setDocPrefs`).
- Language packs: `proof.packs`, `proof.installPack {"locale"}`, `proof.removePack {"locale"}` install spelling/hyphenation from the suite's font store (language-packs-2, 75 languages). Installation requires the person's download consent; an agent can never turn it on (`docs/mcp.md`).
- Startup update prompt with direct self-updating (craft-update); Windows installs per-user by default. A Nightly build (`craft-nightly`, version suffix `-nightly.…`) is a separate channel, **refuses a control server**, and takes no agents (`apps/wordcraft/src/main.rs`, `docs/mcp.md`).

## Known limitations and not-implemented

Ranked shortfalls are in **docs/gaps.md** — read it before promising anything. The blocking (beta) list:

1. **DOCX has no real-world corpus test**: no corpus of files from Word, Google Docs, LibreOffice and Pages is committed; `crates/docx/tests` are synthetic fixtures. The opt-in `cargo xtask docx-corpus` harness exists, but nothing is checked in and there is no Word comparison. Treat fidelity on files you did not create as unverified and round-trip the user's file.
2. **Word's native ink is not drawn from its strokes** (its picture fallback shows) and **OLE objects show only their picture**; ink, canvases, groups, charts and SmartArt are preserved and written back with all parts.
3. **Field crashes and freezes remain open**: startup crash on Intel UHD Graphics (#170), macOS 12.7.6 Intel crash (#979), Thai-font and font-selector freezes (#59, #31). Save-path fixes have not closed these crashes.
4. **Pagination differs from Word**: no metric-matched Aptos, and the default **Inter is wider** than Aptos, so new documents and Aptos documents drawn in Inter may wrap earlier and grow page counts (`docs/adr/0002-inter-default-font.md`); legacy compatibility options are partial and there is no page-by-page comparison harness.
5. Still missing from the review/data model: drag-and-drop moves (no text drag), custom-XML binding evaluation (opaque backing stores survive saves).
6. Print dialog depth: driver tray/options and device-specific settings (n-up and booklets exist).
7. Dialog depth: **106** names in the table against Word's ~100; the repo's own gap text says 61.

Catalog features with **no command** (12 rows, 11 distinct; `insert.inkEquation` is listed twice): `tools.dictate`, `insert.onlinePicture`, `insert.model3d`, `insert.screenshot`, `addins.get`, `insert.video`, `insert.inkEquation`, `draw.inkToMath`, `review.translate`, `review.blockAuthors`, `view.readLayout` (`crates/engine/src/catalog.rs`).

Other gaps:
- **Strict export is not a completeness proof**: it checks drawn characters and pictures only. It depends on the fonts installed on the host, reports pictures dropped on DOCX open for DOCX input only, and a PNG of any page is refused for a missing or undecodable picture anywhere in the document. It does not detect dropped tables, fields, styles or formatting.
- **`validate` is DOCX-only** and proves structural integrity, not fidelity: a clean verdict does not mean Word opens the file identically.
- **Charts/SmartArt from Word are read-only** (no embedded-workbook editing); no combo/3D/stock charts.
- **`.doc` is read-only** — WordCraft never writes Word 97-2003. Word 6.0/95 files open but without character styles, sections, headers/footers, notes, pictures, borders, shading or tabs; password-protected and East Asian double-byte 6/95 files are refused. Word 6/95 is read from observed layouts, not a published specification. No PDF Reflow, no Works/WordPerfect. **MHT opens but cannot be saved.**
- **No VBA execution** (macros in `.docm` are preserved, never run), no Office add-ins, no cloud storage, no real-time co-authoring.
- **Proofing**: built-in rules cover English variants, Polish, Portuguese (Brazil), Italian, Croatian, Turkish, Russian, Czech, Indonesian and Spanish; every other language needs a Language pack (75 pinned) and none has full grammar rules (`docs/gaps.md` gap 8). Hindi has an interface in 30 languages but `docs/localization-parity.md` says Hindi proofing is not included while `PROOFING_LANGUAGES` lists `hi-IN` — treat Hindi proofing as unverified.
- **Writing fidelity is partial for non-Word formats**: ODT ~90% (repo self-estimate), RTF ~50%, HTML ~65%, MHT ~60%, Word 2003 XML ~55% and lossy (never opened in Word), Flat OPC ~65% (`docs/file-format-parity.md`).
- **RTL/East Asian depth** is incomplete: kashida; RTL in HTML/RTF (ODT RTL paragraphs are read and written; the Arabic interface's dialogs mirror).
- Mail merge sources: CSV/TSV/TXT and `.xlsx/.xlsm/.xls/.ods` only; no Outlook/Access/database sources, no email merge (`crates/formats/src/sheet.rs`).
- No in-app AI assistant (agent control is external, over CLI/MCP/control channel).
- Default shortcuts: **144** commands carry one, against Word's ~250 (live `commands --json`). `docs/gaps.md` gap 24 says 140 (macOS) / 158 (Linux/Windows), so its macOS number is four short of the build.
- Screen-reader access is exposed through AccessKit and `ui.accessTree` but has not been tested with real NVDA/VoiceOver/Orca sessions.
- **Personal templates are narrow**: `.dotx`/`.dotm` only, one subfolder level, ≤500 entries, network folders refused, and the GUI picker needs a saved folder.
- **Headless sessions cannot change the Normal template**: `format.setDefault`/`para.setDefault`/`layout.setDefault`/`styles.setDefault`/`design.setDefault` with the default `scope: "new"` and `defaults.reset` fail with "this session has no Normal template"; use `scope: "document"` or drive the running app.
- **The two automation paths differ in confinement**: a `--control` server is not confined to folders; the agent link and headless MCP are (agent folders or the roots you pass). `mcp --connect` does not bridge — it is deprecated and ignored. Plain `mcp` only reaches the window while the launcher's AI-agents switch (and the suite's `AI-MCP` flag) is on; otherwise it is headless and needs both roots.
- **Saving a password-protected document to another format is refused** unless the call is a copy (`copy: true`, or the CLI's `convert`/`run --save`).
- Interface translations come from `storytold/craft-i18n`; without the `CRAFT_I18N_DIR` checkout the build is English only. 30 interface languages ship; Indonesian (`id`), European Portuguese (`pt-PT`) and Hebrew are missing (`crates/ui-egui/src/i18n.rs`).
- The View ▸ Window commands are **desktop-only**; in the web, CLI and a headless MCP session they are disabled.
- A **Nightly** window refuses `--control` (exit 2) and takes no agents, so do not script a Nightly install.

## How to operate

Launch (macOS):
- App: `open -a WordCraft` or `open -a WordCraft --args <file.docx>`. Binary inside the bundle: `WordCraft.app/Contents/MacOS/WordCraft`. Bundle id `ai.storyteller.wordcraft`.
- App flags: `wordcraft [--sample] [--control PORT] [--control-token TOKEN | --control-token-file PATH] [FILE…]`; `--version`, `-h|--help` (`apps/wordcraft/src/main.rs` usage). A bad `--control` port (0, non-numeric, out of range) or a missing option value exits with status 2.
- Environment variables that matter to agents: `WORDCRAFT_CONTROL_PORT`, `WORDCRAFT_CONTROL_TOKEN`, `WORDCRAFT_CONTROL_TOKEN_FILE`, `WORDCRAFT_PROFILE_DIR` (isolated profile incl. recovery/keys), `WORDCRAFT_NO_PREFS`, `WORDCRAFT_REGION=en-US`, `WORDCRAFT_LANGUAGE`, `RUST_LOG`. `WORDCRAFT_PASSWORD` is read by `wordcraft-cli` only, not by the app.

### Getting the CLI

The macOS app bundle ships the CLI: `/Applications/WordCraft.app/Contents/MacOS/wordcraft-cli` (`packaging/macos/package.sh` copies and signs it). The ArtCraft Launcher does **not** put it on `PATH`, so find it in this order:

1. **In the bundle** — `/Applications/WordCraft.app/Contents/MacOS/wordcraft-cli --version`. Use this exact path, or add `Contents/MacOS` to `PATH` for the shell that scripts it. This is the copy that matches the app.
2. **On `PATH`** — `command -v wordcraft-cli`. A different version means the CLI and app have drifted: re-check the command set with `wordcraft-cli commands --json` before trusting ids.
3. **Install the release asset** — user-local, no `sudo`:

```sh
APP_VER=0.21.0
REL="https://github.com/storytold/wordcraft/releases/download/v$APP_VER"
ASSET="wordcraft-cli-$APP_VER-macos-universal.zip"
mkdir -p "$HOME/.local/bin" "$HOME/Downloads/wordcraft-cli" && cd "$HOME/Downloads/wordcraft-cli"
curl -fLO "$REL/$ASSET" && curl -fLO "$REL/SHA256SUMS.txt"
expected=$(grep -F "$ASSET" SHA256SUMS.txt | awk '{print $1}')
actual=$(shasum -a 256 "$ASSET" | awk '{print $1}')
[ "$expected" = "$actual" ] && echo "checksum OK" || { echo "checksum MISMATCH — stop"; exit 1; }
unzip -oq "$ASSET"
install -m 0755 "wordcraft-cli-$APP_VER-macos-universal/wordcraft-cli" "$HOME/.local/bin/wordcraft-cli"
"$HOME/.local/bin/wordcraft-cli" --version
```

`~/.local/bin` must be on `PATH`. Never `sudo` into `/usr/local`, never unzip into `/Applications`, and never replace an existing `wordcraft-cli` of another version without telling the user. Building from source (`cargo install --path apps/wordcraft-cli --locked`) is a developer path only.

Document and window model: **several documents at once, each in a native window**, and a document can have several windows (`crates/ui-egui/src/windows.rs`). `file.new` opens a document in a new window; `view.newWindow` adds a window on the same document; `view.switchWindows {id?|window?}` lists documents and switches either; `file.closeDocument {id, force?}` closes a document (all its windows). Automation targets a document with `doc` (engine commands name it `id`), and a window with the key `ui.inspect` → `windows`. Recovery is per document.

Core commands (exact ids, from `crates/engine/src/cmd/file.rs`, `crates/engine/src/cmd/defaults.rs`, `crates/engine/src/cmd/tools/specs.rs`, `crates/engine/src/cmd/user_templates.rs`, `crates/engine/src/cmd/view.rs`, `crates/engine/src/cmd/font.rs`): `file.new {"template": "blank|sample|letter|resume|report"}` (an unrecognised name silently yields a blank document), `file.open {"path", "data"?, "password"?}`, `file.save {"path"?, "password"?, "markup"?, "format"?, "strict"?, "copy"?, "ifUnchanged"?, "metricFontNotices"?}`, `file.saveAs`, `file.encrypt {"password": string | null}`, `file.rename {"name"}`, `file.exportPdf {"path", "markup"?, "strict"?}`, `file.exportPng {"path", "page"?, "scale"?, "strict"?}`, `file.strictReport {"markup"?, "page"?}`, `file.printPdf`, `file.close {"save"?, "force"?}` / `file.closeDocument {id, force?}`, `file.setAuthor {"name"}`, `file.properties`, `file.info`, `document.inspect`, `document.text`, `font.missing {}`, `review.trackChanges {"value": true}`, `review.restrict {"mode"?|"stop": true}`, `references.updateFields`, `file.listTemplates {"dir"?}`, `file.newFromTemplate`, `file.saveTemplate`, `format.setDefault {"props": CharProps, "scope"?}`, `para.setDefault`, `layout.setDefault {"scope"?}`, `styles.setDefault {"style", "scope"?}`, `design.setDefault`, `defaults.reset {}`, `view.textSmoothing {"value": "system|grayscale|subpixel"}`, `mailings.first|last|goToRecord|printDocuments`, `view.switchWindows`, `view.stylesPaneDock`, `view.paperColor`.

Positions in command params and `document.inspect` are `{"story": "body" | {"part": n}, "path": [block, row, cell, block, …], "off": byteOffset}` (`docs/control-protocol.md`).

CLI recipes:
```sh
wordcraft-cli convert report.docx report.pdf        # docx, doc [read], pdf, odt, rtf, html, md, tex, txt, json, png, xml
wordcraft-cli convert report.docx report.pdf --strict   # exit 3 and no file if a character or picture would be lost
wordcraft-cli render report.docx out.png --page 2 --scale 2 --strict
wordcraft-cli convert report.docx out.xml --format wordml2003   # or flatopc (the default Word XML Document)
wordcraft-cli convert report.odt report.docx        # ODT is read and written; .ott/.fodt are save targets too
wordcraft-cli text report.docx                      # plain text, list labels kept
wordcraft-cli info report.docx                      # pages, words, paragraphs, properties (JSON)
wordcraft-cli inspect report.docx                   # structure as JSON
wordcraft-cli validate report.docx --json           # structural .docx check: exit 0/1/2 (3 = usage/IO)
wordcraft-cli run --template sample --cmd 'select.text={"text":"Membership"}' \
  --cmd format.bold --save out.docx                 # prints "wrote out.docx" on stdout
wordcraft-cli run --script job.json                 # commands + saves from a JSON file (- = stdin)
wordcraft-cli run --file in.docx --cmd 'file.strictReport={}' --print   # report, writes nothing
wordcraft-cli convert locked.docx out.pdf --password '…'      # or --password-file / WORDCRAFT_PASSWORD; writes a plain copy
wordcraft-cli commands --json                       # every command id, label, params, shortcut
wordcraft-cli mcp --headless --automation-read-root project --automation-write-root project/out
wordcraft-cli zotero refresh paper.docx --save paper.docx
```

Exit status: 0 on success, 1 on error with the message on stderr, **2** for `validate` incomplete, **3** for a strict refusal and `validate` usage/IO; a failing `run` writes nothing; `wrote <path>` goes to **stdout** only after a successful save. Through `run`, MCP or the control channel a strict refusal is an ordinary command error (`strict: …`), not exit 3.

Personal templates headlessly (no `file.new` template name exists for these; `listTemplates` demands a full path):
```sh
T="$PWD/templates"
wordcraft-cli run --cmd "file.listTemplates={\"dir\":\"$T\"}" --print   # discovery
wordcraft-cli run --cmd "file.newFromTemplate={\"path\":\"$T/Contract.dotx\"}" \
  --cmd 'select.text={"text":"[Client]"}' --cmd 'text.insert={"text":"Acme Ltd"}' --save out.docx
```
`file.newFromTemplate` leaves the document untitled and dirty; save it outside the templates folder. Pass `replaceBlank: true` only when an untouched blank document is active.

MCP, headless (agent's world is the two roots):
```sh
wordcraft-cli mcp --headless \
  --automation-read-root "$PWD/project" --automation-write-root "$PWD/project/out"
```
Plain `wordcraft-cli mcp` is what the launcher starts: with the AI-agents switch on it drives the open window in its agent folder (`agent_folders` says where), and with it off it behaves like the headless form and needs both roots. Use `--when-closed launch|headless|error` to override the closed-app choice.

Driving the running app (control channel):
```sh
open -a WordCraft --args --control 7981
# The app writes control-key.local-7981 (mode 0600) beside its settings. Give a client the path,
# never a copy of the value: WORDCRAFT_CONTROL_TOKEN_FILE="$HOME/Library/Application Support/WordCraft/control-key.local-7981".
# Prefer plain `wordcraft-cli mcp` (the agent link) or that env var; the raw channel below is the
# last resort, and a key read for it belongs in no log, commit or message:
cat "$HOME/Library/Application Support/WordCraft/control-key.local-7981"
# then one JSON object per line to 127.0.0.1:7981, authenticating once per connection:
{"id":1,"method":"auth","params":{"token":"<token>"}}
{"id":2,"method":"engine.execute","params":{"command":"text.insert","params":{"text":"Hello"}}}
{"id":3,"method":"engine.execute","params":{"command":"document.inspect","doc":1}}
{"id":4,"method":"ui.accessTree"}
{"id":5,"method":"ui.click","params":{"label":"Bold"}}
{"id":6,"method":"ui.screenshot","params":{"path":"shot.png"}}
{"id":7,"method":"ui.quit","params":{"force":true}}
```
A first line that is not `auth`, or a wrong token, gets `authentication required` and the connection closes; a second `auth` gets `already authenticated`; a line over 1 MiB closes the connection. `ui.screenshot` captures the root viewport; select a secondary window first (`view.switchWindows {"window": <key>}`). `file.close {save: true}` writes then closes, and `file.close`/`file.closeDocument` refuse unsaved changes unless `force: true`. `ui.quit` has the same unsaved-work guard as `app.quit`. Input methods (`ui.click`, `ui.move`, `ui.drag`, `ui.key`, `ui.type`, `ui.ime`, `ui.capsLock`, `ui.drop`, `ui.focus`) defer their successful reply, and `ui.clickText` replies *before* the click is processed — check the resulting document/widget state before a dependent step rather than replaying an edit that merely looks late.

Reading the app's own diagnostics: `<settings>/logs/wordcraft.log` (rotated, 16 MiB cap; the macOS settings folder is `~/Library/Application Support/WordCraft`, `WORDCRAFT_NO_PREFS` logs to stderr only). Unreadable `.docx` parts, pictures/fonts a PDF export left out, and recovered panics land there.

## Working with an AI agent

Legitimate, reliable agent work with WordCraft:
- **Do document work headlessly.** `wordcraft-cli mcp --headless`, `wordcraft-cli run` (flags or `--script`) and `wordcraft-cli validate` need no window, no focus and no GUI driving. Verify your own work with `inspect_document` / `get_text` / `render_page` instead of screenshots.
- **Or use the live window deliberately.** With the launcher's AI-agents switch on, plain `wordcraft-cli mcp` shows the person each change, and `screenshot`, `click`, `key` and `ui_inspect` work; it is confined to the agent folders. When you need a fixed, known folder set, pass roots (they replace the agent folder for headless work) or use `--headless`.
- **Prove a PDF or PNG is complete.** Run `file.strictReport {}` (or the CLI's `--strict`) before delivering: the report says `"strict": "failed"` and names the code points and picture parts that would be missing (the CLI exits 3). This is the one check WordCraft offers against silent render loss; it covers glyphs and pictures, not layout or semantic loss.
- **Prove a `.docx` is structurally sound** with `wordcraft-cli validate` before handing it to another program. A pass says the package is internally consistent, not that Word renders it identically.
- **Work across documents**: open several with `open_document`/`file.new`, address each with `"doc"` (`list_documents` enumerates), close with `file.closeDocument {id, force?}`. A second window on one document is a desktop-only view, not a second document.
- **Clean up text with the paragraph tools** instead of retyping: `para.removeExtraSpaces`, `para.removeBlank`, `para.convertBreaks`, `para.spacesToIndent` and the rest take `{"scope": "all"}` and run as one undo step, preserving tracked changes.
- **Prepare inputs**: write Markdown/HTML/CSV/text in the shell and bring them in (`open_document`, `insert.textFromFile`, `mailings.recipients` for `.csv/.tsv/.txt` with encoding detection and `.xlsx/.xlsm/.xls/.ods`, `insert.picture` with a path or base64 bytes).
- **Produce deliverables**: convert/export to PDF/ODT/RTF/HTML/MD/tex/txt/PNG from the CLI (docx and pdf in one `run --script`), insert a filled table in one MCP call with `insert_table`, impose n-up sheets or booklets with `pagesPerSheet`, and hand the `.docx` on for Word.
- **Attribute your edits**: pass `--author "Claude (copyedit)"` (or `file.setAuthor`) and turn tracking on explicitly with `review.trackChanges {"value": true}`. Under Restrict Editing the author cannot be changed and most `file.*` commands are refused.
- **Confine yourself**: headless MCP requires `--automation-read-root`/`--automation-write-root` (missing roots grant none of that access; the roots must exist). The live window is confined by the app to its agent folders. The `--control` channel is **not** confined.
- **Repair/interpret native projects**: the native format is `.docx` itself; `.json` is the engine's own model (media bytes and opaque parts included as base64). Recovery snapshots are per-document versioned JSON under `recovery/`, taken at most every ten seconds; the newest edits can be lost.
- **Check fonts before blaming layout**: `font.missing {}` lists the fonts the document asks for that are not installed; a `metricCompatible` substitute keeps line breaks, anything else can move pages. New documents ask for **Inter**, which every build bundles; a DOCX that names Aptos is drawn in Inter where Aptos is missing but still flagged. The same fonts decide what a strict export can draw.
- **Drive the GUI by names, not pixels, when you must**: `ui.inspect` reports the open dialogs (`id`, `parent`, `key`, `fields`) and `ui.accessTree` gives every control's id, role and name; open a dialog with `engine.execute {"command":"ui.dialog","params":{"name":"…"}}` and answer it with `ui.dialog.set` / `ui.dialog.confirm` / `ui.dialog.cancel`.
- **Do not**: drive the GUI blind by clicking at guessed coordinates — prefer commands or `ui.accessTree` nodes; assume SVG/ICO/HEIC images load (they don't); assume `.doc` can be written (it can't); assume Word 6/95 `.doc` keeps its headers, notes or pictures (it doesn't); assume MHT can be saved (it can't); assume charts, SmartArt, OLE or native ink *from Word* can be edited (they are preserved through saves, not editable); assume `.docx` fidelity on real-world files (gap #1); assume a headless session writes recovery copies or changes the Normal template (it does neither); call `ui.saveAsTemplate` headlessly (it opens a system dialog); expect `view.arrangeAll`/`view.sideBySide`/`view.syncScroll` to work headlessly.
- **Watch these footguns**: `file.saveTemplate` appends `.dotx` (`out.docx` → `out.docx.dotx`); `file.new {"template": "MyTemplate"}` silently gives a blank document — use `file.newFromTemplate {"path"}`; `file.listTemplates` without `dir` errors when no folder is saved; `review.trackChanges` without `value` *toggles*; `format.highlight` without `color` toggles; `file.close`/`file.closeDocument` error on unsaved changes unless `{"force": true}`; a save to a non-encryptable format while the document has a password is refused unless `copy: true` (use `convert` or `run --save`); property commands (`format.set`, `para.set`, `styles.modify`, table-style `para`, the `setDefault` props) reject unknown field names; `wrote <path>` is on **stdout**; `mcp --connect` is accepted but ignored; plain `mcp` may be routed into the open window when the launcher switch is on; after an `outcome unknown` from the control channel, re-running a mutation may apply it twice; `strict` on any target other than PDF/PNG is a parameter error; a Nightly build refuses `--control` and agents.

## Verification protocol

Alpha software, unproven on files it did not make: trust nothing you did not re-open. Engine command ids such as `file.strictReport` are documented in Capabilities.

1. **Check the installed version first**: `/Applications/WordCraft.app/Contents/MacOS/wordcraft-cli --version` prints `wordcraft-cli 0.21.0` on the build this skill matches. If the installed build differs, it wins: re-run `wordcraft-cli commands --json` and `wordcraft-cli parity --markdown`, and re-check every count and id quoted here before scripting it. If `command -v wordcraft-cli` finds another copy, use the bundle path so CLI and app cannot drift.
2. **Throwaway round-trip first**: new → type/format → save `.docx` → reopen → export `.pdf`, all in a scratch directory (`wordcraft-cli run --template blank --cmd 'text.insert={"text":"Verification round"}' --save t.docx`, then `wordcraft-cli info t.docx`, `wordcraft-cli inspect t.docx`, `wordcraft-cli convert t.docx t.pdf`). Repeat the round trip in `.odt` when ODT is the deliverable — its fidelity is self-estimated, not measured.
3. **Never trust a silent export**: the CLI prints `wrote <path>` on stdout only after the command returned Ok, and a failing command writes nothing; still check that the file exists, is non-zero and re-reads. For PDF/PNG deliverables run `--strict` (exit 3) or `file.strictReport` and act on the report; a pass covers glyphs and pictures, not layout. A PDF conversion may also print a metric-font note on stderr when a font is drawn in a differently measuring face.
4. **Validate the package**: `wordcraft-cli validate out.docx` before shipping a `.docx` to Word, LibreOffice or an ATS. Exit 0 is a structural pass (a clean sample exercised 58 of the 60 rules), 1 is a corrupt/error finding, 2 means a required input could not be examined.
5. **Compare structure, not just text**: `inspect`/`document.inspect` shows styles, tables and sections — use it to catch silent loss (content dropped without a warning is the known failure mode; gap #1).
6. **Keep the user's original and a backup**: work on a copy; WordCraft's save replaces the file in place (atomically, but in place). Recovery copies exist for the desktop app only, are unencrypted, and the newest edits before a crash can be lost. Update the app only between projects and re-check the command set you script against with `wordcraft-cli commands --json`.
