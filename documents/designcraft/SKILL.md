---
name: designcraft
description: >-
  DesignCraft is the ArtCraft team's clean-room, open-source InDesign-class page-layout app (pure
  Rust; `.designcraft`; IDML/INDD/INDT import, Save as IDML; PDF/X-4, PDF/X-1a, PDF/A-2b; EPUB 3 with
  Split Document; editable PPTX, HTML, PNG, JPEG; preflight; headless CLI, MCP server, JSON control
  channel). Trigger this skill whenever the user mentions DesignCraft — or a `.designcraft`/`.idml`
  file — asks what it can or cannot do, which formats it opens or writes, its shortcuts, how to
  automate or script it, or how to verify, repair or troubleshoot its output. Also trigger when the
  job is described without naming the app — "lay out a magazine", "thread this story across three
  columns", "export a PDF/X-4", "save this as IDML", "batch-export every page to PNG", "why did my
  white object vanish on press". Do not infer its capabilities from InDesign — read this first. Not
  for interface/UI design or prototyping — that is FigCraft's job.
---

Matches DesignCraft 0.23.0.

# DesignCraft

**Start here**
- DesignCraft is an InDesign-class page-layout app for long documents — spreads, parent pages, threaded stories, preflight, print, PDF and EPUB — but it is pre-alpha: treat every export as unverified until you reopen it or look at the render.
- Route ladder: `designcraft-cli run --cmd` / `script` (headless) → `designcraft-cli mcp` (stdio MCP) → `designcraft --control PORT` (loopback, unauthenticated) → GUI.
- Version check before anything else: `"/Applications/DesignCraft.app/Contents/MacOS/designcraft-cli" --version` must print `designcraft-cli 0.23.0`; a different installed build wins — re-check ids and flags with `designcraft-cli commands` and `describe` before trusting this file.
- Biggest limits: an IDML save is refused when editorial notes or endnotes would be lost (run `file.idmlLosses`, pass `allowLoss` only when accepted), and an own-file save is refused with `onDiskChanged` when another writer changed the file under you; INDD/INDT files and IDML round-trips are unproven on real files. Plain `designcraft-cli mcp` now refuses to start without **both** `--automation-read-root` and `--automation-write-root` (or `--connect PORT` for an agent window).
- Read `references/agent-surfaces.md` when you need exact CLI flags, all 26 MCP tools, control methods, coordinates/geometry, layer options, table targeting, shortcut import, EPUB splitting or save-as-IDML detail.
- Never guess a command's parameters: `designcraft-cli commands [FILTER]` lists ids and `designcraft-cli describe ID` returns the exact params.

## Overview

DesignCraft is a page-layout and publishing application written from scratch in Rust: "an open-source, modern desktop publishing and page layout studio" (`README.md`). It aims at full Adobe InDesign 2026 parity — "faster, open (documented JSON format + IDML), scriptable by agents (MCP), and available on the web" (`ROADMAP.md`) — as a ground-up reimplementation (`AGENTS.md`). It runs natively on macOS, Windows and Linux, and in a browser as WebAssembly (`README.md` §Web, `apps/designcraft-web`). The UI runs on egui 0.37 with craft-ui's shared docking. Maturity is **pre-alpha**: the alpha gate is still blocked by fixes to Smart Text Reflow on the Primary Text Frame (#165), ~5–7 h away (`ROADMAP.md:10`, `docs/gaps.md` §0); the maintainers estimate ~80% feature breadth and ~47% "ready for real work" (`docs/target-app-parity.md` §Headline). Source: GitHub `storytold/designcraft`, MIT OR Apache-2.0 (`Cargo.toml`), a layered Cargo workspace enforced by `cargo xtask layers`; shared craft-libs crates provide printing, ICC colour management, atomic writes, PDF writing (overprint/knockout/CMYK blending and spot gradients, plus the craft-prepress flattener for PDF/X-1a) and the native document format (`Cargo.toml`).

The one idea that governs everything: **every user-visible action is a command** with a stable id and JSON parameters (`crates/engine/src/cmd.rs` `command_specs`), and the UI, CLI, control channel and MCP all go through `Session::execute` (`crates/engine/src/lib.rs`). Prefer commands over GUI poking.

## Capabilities

### Layout, guides and the document model — implemented
- Facing/non-facing spreads, parent (master) pages with page-number markers, sections, layers, and frames typed text / graphic / unassigned; stories threaded across frames and spreads (`crates/doc/src/{page,story}.rs`; `crates/engine/src/cmd/{layout,thread}.rs`).
- Document setup, page-size presets (incl. A0–A2 posters), bleed/slug, start page, Page tool for pages of their own size (`layout.documentSetup`, `layout.pageSize`, `file.new`).
- **Binding is a document setting:** `file.new {binding: leftToRight|rightToLeft}` and Document Setup both set it; right-to-left puts page 1 on the left and runs spreads right to left. A misspelt binding is an error, not a silent left-to-right document (`crates/engine/src/cmd/file/new.rs`, `crates/doc/src/lib.rs` `right_to_left_binding`).
- Multi-document tabs: `file.activate {index}`, `document.list`, next/previous document (`Cmd+F6` / `Cmd+Shift+F6`) — `crates/engine/src/cmd/file.rs`, `crates/ui-egui/src/menus/`.
- **Page commands count what they did:** `layout.pages.delete {pages: [0-based indices]}` → `{deleted}`, `layout.pages.applyParent {pages, parent}` → `{applied}`; both refuse an index past the last page and a non-integer list entry (`crates/engine/src/cmd/layout/registry.rs` `page_indices`).
- **Split a spread, move pages between documents, adjust layout:** `layout.pages.splitSpread {spread?|page?}` → `{spreads}` turns each page of a facing spread into its own spread (side, margins, objects and ruler guides kept; facing pages stay on, the new spreads stop shuffling, and a single-page PDF then has bleed on all four sides). With two documents open, `layout.pages.moveToDocument {pages, document, before?|after?, deleteAfterMoving?}` and `layout.pages.copyFromDocument {document, pages, before?|after?}` carry pages with the styles, swatches, graphics, layers and parents they use (a same-named item in the other document is used as-is), one undo step in each document. `layout.adjust {width?, height?, margins?, bleed?, autoAdjustMargins?, adjustFontSize?, fontSizeLimits?, minFontSize?, maxFontSize?, adjustLockedContent?}` (Alt+Shift+P) resizes the page and optionally the fonts with it (`crates/engine/src/cmd/layout/{registry,other_document}.rs`).
- **Books and tables of contents:** a document can hold several TOCs (contents, list of figures, list of tables), each kept for Update, and saved TOC styles (`toc.styles`, `toc.style.save {name, entries|styles, title?, titleStyle?, pageNumbers?, scope?, createBookmarks? (Current Document only)}`, `toc.style.delete`; `toc.generate {style?}`, `toc.sourceStyles {scope?}`). A TOC can cover the **entire book** (`scope: "entireBook"`): headings from every chapter in book order with book page numbers, settled by `book.refreshToc` in at most four passes and refused rather than written unsettled; `book.tocFreshness`, `book.outsideFolder`, `book.move {from, to}` (Book panel reordering, manifest only) and `book.openDocument {index}` complete the set. IDML keeps every TOC style and TOC, including Include Book Documents (`crates/engine/src/cmd/book/toc.rs`, `crates/engine/src/cmd/toc/`).
- **Ruler guides:** `guide.add` (horizontal/vertical/both; page, spread or liquid guide), `guide.list`, `guide.select`, `guide.selectAll` (`Cmd+Alt+G`), `guide.deselect`, `guide.move`, `guide.moveBy`, `guide.delete`, `guide.deleteAll`, `layout.createGuides` (`crates/engine/src/cmd/guides.rs`; caps 10 000 guides, rows/columns ≤ 1000). Guides are selected like objects and a dragged guide snaps along its axis; Shift snaps to ruler ticks (10× the tick spacing), Cmd suspends snapping. A drawn or resized edge also snaps to the page's centre line.
- **Custom column guides:** a page keeps dragged column positions (`Columns.positions`, `crates/doc/src/page.rs`), `layout.moveColumnGuide {page, gutter, position, spread?|parent?}`, at most 216 columns (`MAX_COLUMNS`); `view.lockColumnGuides` is a document setting, **on by default**, saved in the document and IDML; `view.lockGuides` (`Cmd+Alt+;`) only stops pointer dragging.
- **Page view history:** `view.goBack` (`Cmd+PageUp`) / `view.goForward` (`Cmd+PageDown`) retrace page jumps at the current zoom (`crates/ui-egui/src/page_history.rs`).
- **Spread spine:** the canvas draws a hairline at each edge where two pages of a spread meet, in the spread edge's colour; right-to-left spreads and unequal page heights are handled, pages that do not touch get none. It is screen decoration only — never printed or exported (`crates/doc/src/page.rs` `page_seams`, `crates/ui-egui/src/canvas/page_decor.rs`).
- Styles (paragraph, character, object, table, cell, groups), swatches (process/spot/tints/gradients), text wrap, corner options, transparency effects, ICC colour management with working spaces and proof setups. Object, table and cell styles can be **duplicated and deleted by command** (`style.object.duplicate {name, to?}` / `style.object.delete {name, replaceWith?}`, `style.cell.duplicate/delete`, `style.table.duplicate/delete` — users take the replacement, default `[None]`/`[Basic Table]`, which keeps their look; based-on styles follow; built-ins refuse, as does `[None]` object/cell style duplication), and `style.cell.edit`/`style.table.edit` take `rename` and refuse a Based On that would loop (`crates/engine/src/cmd/style/`). Text wrap also follows a **saved image path** (`object.textWrap {contour: "photoshopPath", contourPath}`, IDML `ContourPathName`) or **detected edges** (`contour: "detectEdges", threshold, insideEdges`), warns why it fell back to the frame, and its outline is editable: `path.moveAnchors`/`addAnchor`/`deleteAnchor`/`deletePoints` take `wrap: true`, `selection.set` takes `wrapAnchors`, and `object.textWrapPath {id, path?|null}` reports or sets the outline whole (`crates/engine/src/cmd/wrap_path.rs`).
- Interactions: Pathfinder boolean ops, compound/clipping paths, gradients, stroke styles/arrowheads, tables with merges and graphic cells (gradient cell fills draw as gradients on screen and in PDF), footnotes, endnotes, notes, cross-references, index, TOC, text variables, conditional text, track changes, data merge, XML tags/DTD, articles, object libraries, books, object states, buttons and form fields, page transitions, Flex Layout.
- Generators: QR codes (`object.qrCode`), math expressions (`math.insert`/`math.svg`), colour themes from a placed image (`color.extractTheme`), live captions (`object.caption`).
- Graphics: placed rasters, PDF pages, SVG, PSD composites, EPS previews, image clipping paths read from IDML (`crates/images`, `crates/render`, `crates/idml/src/import.rs`).

### Placed PDFs and placed-graphic layer options — implemented, rendering caveat below
- **Object Layer Options** distinguishes a placed PDF's own defaults from an explicit choice: `object.layerOptions {ids?, hidden: [name], useDefaults?}` where `useDefaults: false` with `hidden: []` means *explicitly all on*, and legacy `hidden: []` resets to file defaults (`crates/engine/src/cmd/pdflayers.rs`). `object.pdfLayers {id?}` lists `{name, visible, default, overridden}`.
- Every explicit choice is validated with one real visibility rewrite per distinct source **before** any item is edited or undo recorded, so a mixed selection stays atomic and a PDF that lists layers but cannot be rewritten is refused.
- Output honours the choice: plain and PDF/X-4 exports keep vector artwork and optional content with per-placement overrides; booklet and book-merge output included; PDF/A-2b applies the choices to an export-only 300 ppi raster copy; embedded IDML stores a separate PDF variant per placement while external-only IDML export rejects active choices; `file.package` reports a placement whose choice an IDML copy cannot carry.
- **IDML `GraphicLayerOption`/`GraphicLayer` settings are retained per placement**; retention is not layer-aware rendering — read **Known limitations** before promising appearance fidelity.

### Text engine — implemented
- Knuth–Plass total-fit paragraph composer plus a single-line composer, with a shared compose cache; optical kerning measured from glyph outlines (`crates/compose/src/`).
- Dictionary hyphenation (Moby list + trained Liang patterns), language-dependent quotes, bidi/RTL with kashida and digit substitution, CJK composition with mojikumi/kinsoku, vertical type, ruby, kenten, warichu, tate-chu-yoko.
- **Anchored text frames own their stories.** A text frame anchored in text (also inside an anchored group, a footnote or a table cell) is in its story's thread like a page frame; copy, paste (also into another document, with the graphics it places), duplicate, release and delete keep story and ids consistent, nested up to 64 (`crates/doc/src/anchored.rs`, `crates/engine/src/cmd/anchored.rs`). `anchored.insert` also takes **text frames**, bringing their story, text, styles, corners and appearance; it validates the resulting threads and refuses a cycle before committing the edit (`check_anchored`). `anchored.select {story, index}` selects an anchored object as an object; `anchored.resize {story?, index?, from, to, content?}` resizes it in its own space and the text reflows around it; `anchored.contentTransform {story?, index?, dx?, dy?, scale?}` moves or scales its graphic content inside the unchanged frame; `anchored.linkCaption {image, caption?}` explicitly links (or, with `caption: null`, unlinks) a graphic and its text-frame caption in the same text scope — explicit links survive copied text, adoption and repair, and deleting a caption clears its link.
- **Editing an anchored text frame's story no longer leaves stale pixels:** the damage pass cannot give an anchored frame a spread area (it is drawn inside its anchor's text), so it repaints the whole view instead — a full repaint, not an incremental one (`crates/render/src/damage.rs` `changed_frame_areas`). Deleting a grouped anchor unthreads the text frame inside it (`crates/engine/src/cmd/anchored.rs`).
- **Numbering across stories is one pass:** named lists that continue across stories, footnotes that never restart and endnotes are resolved in page order into `Document::number_starts()`, built once per document version — a large catalogue no longer rescans the item tree per story and per list (`crates/doc/src/numbering.rs`).
- **Hyperlink and data-merge ranges follow edits:** `Document::adjust_text_ranges` shifts story-external source ranges on insert/delete/replace, so editing text no longer leaves a link on the wrong bytes (`crates/doc/src/edit.rs`, `crates/engine/tests/hyperlink_offsets.rs`).
- **Story-level Optical Margin Alignment:** `story.options {story?, frame?, opticalMargin?, opticalMarginSize?}` sets hanging punctuation/edges for every paragraph of a story except paragraphs with `ignoreOpticalMargin`; the **Story** panel and `type.selectionAttrs.storyOptions` expose it, and IDML carries `StoryPreference` (`crates/engine/src/cmd/text.rs`).
- **Hyphenation covers 23 languages:** English (own dictionary + patterns), Spanish, Portuguese, Norwegian, Danish, Dutch, Greek, French, Italian, German 2006, Croatian (`hyph-hr`, syllable-based: dž/lj/nj stay whole, prefixes detach, syllabic r counts; its bundled long-jat `ije` splits deviate from strict pravopis and are pinned by a test), **Estonian**, and **11 Indic languages** — Hindi, Marathi, Bengali, Assamese, Gujarati, Punjabi, Odia, Tamil, Telugu, Kannada and Malayalam (hyph-utf8 patterns through `hypher`; syllable breaks only, never inside a conjunct, and a split Indic word takes **no hyphen** and keeps no room for one at the line end). German unqualified/`de` counts as 2006 reform; traditional German still gets none (`crates/compose/src/hyphen.rs`, `crates/compose/Cargo.toml`, `docs/typography-parity.md`).
- Hyphenation Settings (`app.hyphenationDialog`) sets limits, zone, the Better Spacing ↔ Fewer Hyphens slider, Hyphenate Capitalized/Last Word/Across Column and Preview as one undo step.
- **Bulleted/numbered list buttons:** `list.bullets` / `list.numbers {on?}` apply InDesign's default hanging indent and remove it again (`crates/engine/src/cmd/lists.rs`).
- **Notes:** `note.convertFromText {author?}`, `note.next`, `note.previous`, and `note.split`; deleting a note or converting it to text keeps the caret on the same text; footnote caret edits no longer drop untyped formatting (`crates/engine/src/cmd/editorial.rs`).
- **Convert Variable to Text:** `variables.convertToText` and `variables.convertAllToText {name}` replace each instance with the value it shows on its page; the variable stays defined.
- **Key Object for alignment:** `selection.key {id}` makes a selected item the key object (needs ≥ 2 selected); `object.align`'s `to` defaults to `keyObject` while one is set.
- Column rules (top line's ascent to the bottom line's descent) and Span Columns, Paragraph Rules above/below, Based on Parent, custom anchored objects with **Relative to Spine**.
- **Story Editor depth ruler and paragraph marks:** View › Story Editor › Show/Hide Depth Ruler (`view.storyEditorDepthRuler`) and Show/Hide Paragraph Break Marks (`view.storyEditorParagraphMarks`, a ¶ after each paragraph a break ends) (`crates/ui-egui/src/story_editor.rs`).
- Fonts: own font DB, shaping (harfrust), outlines (skrifa), variable-font instances, `Document Fonts` folders beside a document (case-insensitive, and a bare document filename looks in the current directory), missing Korean sans falls back to a sans face, and Type › Reload Fonts (`font.reload`). `font.loadDocumentFonts {files: [{path, base64}], index?}` loads a handed-over folder's fonts as one document's own (replacing any it had; an error naming every skipped file when none loads), and `file.openPackage {files}` opens a handed-over package the same way (`crates/engine/src/cmd/file/{package,place}.rs`).
- **Spelling checks each run in its own language:** `spelling.status {}` → `{languages: [{language, tag, checked}]}` for the languages the document uses, `spelling.at {story, at}` reports the language, dictionary coverage and any misspelling with suggestions at a byte offset, and `spelling.ignoreWord {word}` ignores a word until the app closes (not saved). English is built in; other languages are checked only with an installed Hunspell dictionary or one in the settings folder's `dictionaries/` folder (read at startup) — text in a language with no dictionary is **unchecked, not correct** (`crates/engine/src/cmd/preflight/hyphenation.rs` neighbours, `docs/spelling.md`).
- **Paragraph and character styles take a shortcut:** `style.paragraph.create`/`edit` and `style.character.create`/`edit` take `shortcut` (`""` clears; Cmd/Ctrl count as one; a chord another style, an app command, a text-editing or a system chord holds is refused naming the holder); `style.list` reports `shortcuts`, and the chord applies the style at a caret or selection (`crates/engine/src/cmd/style/shortcut.rs`).

### Preflight and links — implemented
- **`preflight.run {minPpi?, inkLimit?}`** returns `issues [{severity, kind, message, item?, page?}]`: overset/unplaced text, missing fonts and glyphs, missing or low-resolution graphics, RGB content in print documents, empty text frames, unsupported placed-graphic layers, **`hyphenationUnavailable`** (hyphenation asked for in a language with no patterns), **`inkLimit`** (a spread separated at 72 dpi whose total ink is over the given percentage — a 400% rich black), and **`whiteOverprint`** — a fill, stroke, stroke gap, ruby or kenten in [Paper] or a colour that lays down no ink, set to overprint, which would disappear on press. White text in a frame set to Overprint Fill still knocks out and prints and is not reported; `[None]`, gradients and spot inks above a 0% tint are not white (`crates/engine/src/cmd/preflight.rs`, `crates/engine/src/cmd/preflight/white_overprint.rs`, #2401).
- **Links:** `links.list` returns every used placed graphic with `{asset, name, path, status: ok|modified|missing|embedded, refused?, pixels, pdfCrop?, uses: [{id, page, ppi}]}` and linked text files with `{story, name, path, status (also tooLarge), edited, uses}`. The panel's statuses come from a background worker so a dead network share cannot freeze the UI; the document keeps the size and time of the file each link's bytes came from, so once recorded an unchanged link needs no read, even on the first check after opening (`crates/engine/src/cmd/links.rs`, `crates/ui-egui/src/links_worker.rs`, `crates/doc/src/assets.rs`).
- **Relink three ways:** `links.relink {asset|story, path}`, `links.relinkFolder {dir?, extension?, assets?, missingOnly?}` (a folder, defaulting to each link's own; reports `{relinked, notFound}`), and `links.relinkFiles {files: [{name, base64, path?}], asset?}` for files handed over by name — the web build's file/folder pickers and headless agents — matching each missing graphic to the file whose path ends most like its link, in one undo step (`crates/engine/src/cmd/links.rs`).
- **Edit Original / Reveal, Update All:** Properties' placed-image Quick Actions run the UI commands `links.editOriginal` and `links.reveal` (the system opener, absolute paths so a leading `-` is never an option; Reveal runs off the UI thread and reports failure on the status line). The Links panel's Update All reloads every modified link (graphics and linked text) in one undo step, its column headers sort, and a file edited elsewhere shows modified as soon as the window regains focus. `links.relinkFolder` also finds files for Windows/server link paths on macOS/Linux and lists unloadable finds under `failed` instead of stopping the relink.
- **Link Badge:** View › Extras › Show/Hide Link Badge (`view.linkBadge`, control `ui.set {linkBadge}`, MCP `ui_set`; on by default) draws a badge on the top edge of every frame showing a linked file, in its layer's colour — a warning for a modified link and a stop for a missing one. It follows frame, group and layer visibility (`crates/ui-egui/src/canvas/frames.rs` `link_badges`, `crates/ui-egui/src/menus/ui_commands.rs`).

### Import / open — implemented
`file.open` decides by content, not extension (`crates/engine/src/cmd/file.rs` `open_path`):
- Native `.designcraft` (zip or legacy single JSON) — `crates/format`.
- `.idml` InDesign Markup imported into the native model — `crates/idml/src/import.rs`; `.indd`/`.indt` converted to IDML in memory by `storytold/indd-utils` (real-file fidelity unmeasured — `docs/gaps.md` §2).
- Placed graphics: PNG, JPEG, GIF, WebP, TIFF, BMP, PSD/PSB composite, SVG, PDF (any page, crop-box choice), PDF-compatible Illustrator files detected as PDF, EPS (TIFF preview or placeholder — no PostScript interpreter; a DOS EPS TIFF preview is read where the spec puts it) (`crates/images/src/lib.rs`, `crates/images/src/eps.rs`). A multi-artboard `.ai` asks which artboard to place, and `object.pdfPage {ids?, page, crop?}` (with `object.pdfPageInfo {id?}` → `{page, pages, crop, artboards}`; `links.list` reports `pdfPage`) switches a placed PDF's shown page/artboard in place, in one undo step, leaving other placements alone — choosing several pages at once is not supported. A PDF that opens only with a user password is refused saying it is password-protected (owner-password-only PDFs place as before).
- Text: `.txt`/`.text` (UTF-8 or UTF-16), `.md`/`.markdown` (placed through the shared Markdown reader into the word-processing model — headings, lists and block quotes as paragraph styles, emphasis as character formatting, pipe tables as real tables, not literal `#`/`**` text), `.docx`, `.rtf`, `.xlsx` (first used range becomes a table), Tagged Text; Data Merge sources CSV, TSV, text, `.xlsx` (CSV/text in a Windows code page or UTF-16 with BOM are read, with a warning that some letters may be wrong; multiple records per page now also merge on facing-page documents). The importers are strict about malformed input: DOCX signed numeric character references are dropped, XLSX signed row numbers are rejected, and RTF header/footer groups (`headerl`, `headerr`, `headerf`, `footer*`) are skipped (`crates/textimport/src/{docx,xlsx,rtf,markdown}.rs`). Spreadsheets also place directly: legacy `.xls` (BIFF8, first worksheet's used range; part-placed with a warning over the limits, malformed/encrypted/BIFF5 refused) and `.ods` (first sheet, repeated and merged cells; limits likewise part-place or refuse) (`crates/textimport`, craft-xls/craft-ods).
- Media (poster/placeholder frames, no playback): mp4, m4v, mov, webm, ogv, mp3, m4a, wav, ogg, oga, aac.
- Swatches `.ase`, ICC `.icc`/`.icm`, XML (with DTD), libraries `.dclib`, books `.dcbook`, and a page of an IDML or `.designcraft` document (`file.place {layoutPage}`) as a group of objects.
- `file.openRecent {index}` backs File › Open Recent (at most `recentFilesMax`, default 20).
- **With `saveFormat: idml`, opening an `.idml` makes that file the document's file**, so Save writes IDML back to it; a converted `.indd`, or a file not named `.idml`, still starts unsaved and is never overwritten (`crates/engine/src/cmd/interchange.rs`).
- Whole-file reads (open, place, import) accept **regular files only, at most 4 GiB**; a device, FIFO or endless stream returns an error instead of hanging (`crates/engine/src/io.rs`).

### Native format and Save — implemented (format version 5)
`.designcraft` is a zip (`crates/format/src/lib.rs`, delegating to `craft-designcraft-format` in craft-libs): `mimetype` (stored, first), `document.json` (pretty JSON), `assets/` entries (byte-for-byte, each file once), `meta.json` (format version and generator) and an optional `preview.png`. Reader capability is **version 5** (`craft_designcraft_format::VERSION = 5`; v0.20.1 and earlier wrote version 4). Save **refuses** (`FormatError::Unsaveable`) to write a document that would not reopen; `required_version` pins a file only when it needs a newer capability. Readers upgrade older versions and still open the legacy single-JSON form. Read limits: 100 000 entries, 256 MiB `document.json`; deflated entries share a 4 GiB expansion budget (1 GiB per deflated asset), while a **stored** entry is charged to the archive's own size, so a saved document opens at any placed-image size. Writes are atomic. **Own-file writes are conflict-checked:** Save, Save As, Save a Copy and Export IDML to the document's own file refuse with `onDiskChanged` (or `diskVersionUnavailable` when the file cannot be verified) if another writer changed it since this document opened or last saved — the disk bytes, edits and undo history stay intact, and writing to a *different* path is still the way to keep the edits; `file.saveACopy {embedLinks?}` copies every linked file in and fails when one is missing or changed (`crates/engine/src/{disk_version.rs,cmd/file/save.rs}`).

**Save as IDML** is the second save format (`crates/engine/src/cmd/file/bytes.rs` `bytes_for_path`): a `.idml` name is written as an IDML package with images embedded (the same writer as `file.exportIdml`), anything else gets `.designcraft` added if it lacks it. IDML cannot hold editorial notes (not written) or endnotes (become plain text in the endnote frame), so such a save is **refused** unless `allowLoss: true`; `file.idmlLosses` answers `{editorialNotes, endnotes}` up front. During a data-merge preview, Save and Export IDML write the unfilled template — the preview fill is session state (`crates/engine/src/cmd/interchange.rs`).

### Export — implemented
- **PDF** (`file.exportPdf`): real selectable text with embedded font subsets, DeviceCMYK/RGB/Gray, spot `/Separation`, bleed boxes, crop/bleed marks and page info, pages or spreads, `standard: "none" | "x4" | "x1a" | "a2b"` (**PDF/X-1a:2003** — the PDF/X-4 print file flattened by craft-prepress, with overprint/knockout and CMYK blending preserved), tagged structure tree, transparency flattening, hyperlink annotations and outlines, interactive options, `created` (Unix seconds) for reproducible files, `file.printBooklet` imposition. **PDF export writes the File Info title, author, description and keywords** (`file.info`); it also writes ruby and kenten overprint. **Output colour conversion** (`file.exportPdf {output: {conversion: none|destination|preserveNumbers, …}}`) converts RGB — and working-space CMYK when the destination is another profile — into any loaded CMYK destination profile (it becomes the PDF/X output intent and blending space), or into **sRGB IEC61966-2.1** (the Screen and Email preset; every colour becomes sRGB except placed PDF/SVG content, which keeps its own, and PDF/X leaves the sRGB destination out with a warning). `file.flattenerPreview {flatten?, page?}` lists, without a window, the regions the export flattener rasterises and the transparent/affected object ids per spread — the same decision the export makes; the Flattener Preview panel (`view.flattenerPreview {on, highlight, preset}` → `{on, highlight, preset, ppi}`) highlights them beside Separations Preview. **It warns about text the exported pages had no room for** — read `warnings`; the same applies to PowerPoint export (`crates/engine/src/cmd/preflight.rs` `overset_warnings`). Hyperlink rectangles are found in anchored text frames too (`crates/pdf/src/links.rs`).
- **PDF/X checks:** `designcraft-cli validate-pdf FILE.pdf [--standard x4|x1a]` prints `{path, standard, valid, issues, warnings}` and exits non-zero on failure; without `--standard` it picks the standard from the file's own `GTS_PDFXVersion` (PDF/X-1a:2003 gets the 1a checks). Checks include PDF version, output intent, Info/XMP identification, interpolation, encryption, trim boxes, Type 3 fonts, device RGB under a CMYK output intent, and fonts that draw visible text without an embedded font program (including inside placed PDF forms), with font names and pages; render-mode-3 invisible text is exempt (`crates/pdf/src/pdfx.rs`, `crates/pdf/src/pdfx/fonts.rs`, `crates/pdf/src/pdfx1a.rs`).
- **Inks and separations:** the document's inks are a `craft_prepress::InkSet` (four process inks plus each spot swatch; `crates/pdf/src/inks.rs`); **Separations Preview shows the exported PDF's plates, spot plates included** (`ink.separations`). It keeps each image's plate cache and converts only the part of a large image the view can show (`crates/render/src/color.rs`).
- **Export Layouts and Versions** (`file.exportBatch`): one job writes several **alternate layouts** and several **versions** at once — PDF (marks crop/bleed/page-info, spreads, `standard: none|x4|a2b`, `ppi`, `quality`), PNG or JPEG — with a `{document}/{layout}/{version}/{date}` name template, a folder per version by default, `dryRun` to list the files only; at most 5 000 files, 24 versions, 120-character names. Jobs are saved as DesignCraft export presets (100 max; `file.exportPresets`, `file.saveExportPreset`, `file.deleteExportPreset` — not Adobe `.joboptions`).
- **EPUB 3** reflowable (`file.exportEpub`) and fixed layout (`file.exportFixedEpub`). **Split Document:** `document.epubSplit {split?}` stores off / before each export-tagged paragraph / before each paragraph of one style; `file.exportEpub {split}` overrides it for one export and `style.exportTag {split}` marks the styles; navigation and note links point across the files. CSS class names for styles that slug alike are numbered uniquely even across thousands of names (`crates/epub/src/css.rs`).
- **HTML** (`file.exportHtml`): one self-contained page, styles as CSS, images embedded, stories and graphics in reading order; returns `warnings`.
- **PowerPoint** (`file.exportPptx`): every page becomes a slide of editable shapes, pictures, tables and text boxes; `lineBreaks: keep|reflow`, `rasterize` (default true), `embedFonts` (default true); approximations and text its slides had no room for are reported in `warnings`.
- **PNG / JPEG per page or spread:** `file.exportPng {path?, pages?, spreads?, ppi? (72..=1200, default 300), colorSpace?: rgb|gray, transparent?, bleed?}` and `file.exportJpeg {…, quality?: 1..=100 (default 85), colorSpace?: rgb|cmyk|gray (CMYK converts to the working CMYK space, profile embedded when it has one)}` write one numbered file per page/spread (`out-1.jpg`, `out-2-3.jpg` for a spread), record the ppi as the print resolution, and return `{files, pages, warnings}` (no path: base64 `images`). The renderer route still works too (`designcraft-cli run --export out.png`, `--all-pages DIR`; MCP `render_page` / `export_png`; control `ui.render`). `render_page`/`export_png` page 0 is the first page — the same page is position 1 in `file.exportPdf`'s `pages`.
- **IDML** (`file.exportIdml`, `embedImages`; or Save to a `.idml` path) carrying the document's **hyperlinks** (page destinations, page-item and text sources) — **Text** `.txt`/`.rtf`/tagged (`file.exportText`), **XML** (`file.exportXml`). IDML import keeps a hyperlink on a page item or a text run.
- **Print** (`file.print`, `file.printers`, `dryRun`, `created`) through the shared `craft-print` spooler — `docs/gaps.md` §10. The dialog and `file.print` take a **two-sided** setting (`duplex: default|off|longEdge|shortEdge`, plus `media` from the new `file.printerMedia {printer}` and CUPS options from `file.printerOptions {printer}`); `file.printBooklet` additionally takes `paper` (a preset, the printer spread's own size, or `[w,h]`), `orientation`, and `print` (send it to a printer with copies/duplex instead of writing a PDF; Automatic flips on the short edge for landscape sheets, long edge for portrait).

### Automation surfaces — implemented
- **CLI** `designcraft-cli` (`apps/designcraft-cli/src/main.rs`): `run`, `commands [FILTER]`, `describe COMMAND`, `script`, `app`, `mcp`, `perf`, `bench`, `validate-pdf`, `thumbnail`, `links`, `--version` — **11 subcommands**. It refuses the desktop launcher's `--launch-profile`/`--profile-root` before any subcommand parses them (`designcraft-cli: nightly-v1 is supported only by the DesignCraft desktop launcher protocol`, exit 2). On macOS the app bundle installs it at `Contents/MacOS/designcraft-cli` (`docs/mcp.md`); the same binary is also the release asset `designcraft-cli-0.23.0-macos-universal.zip`, and *Getting the CLI* under *How to operate* covers finding, verifying and installing either one. `mcp` takes `--automation-read-root`/`--automation-write-root` more than once, in `--flag DIR` and `--flag=DIR` spellings; a non-UTF-8 MCP line answers a parse error instead of dying.
- **MCP server** `designcraft-cli mcp` — stdio JSON-RPC through the shared `craft-mcp-server`, **26 tools**, serving `resources/list` and `resources/read` as well (`designcraft://document`, `designcraft://commands`; batches cap at 1 000): command discovery/execution (`list_commands`, `execute`, `batch`), document I/O and inspection (`inspect_document`, `get_story`, `set_story_text`, `new_document`, `open_document`, `save_document`, `place_image`), rendering (`render_page`, `export_png`, `screenshot`), input/UI tools (`select_tool`, `pointer`, `key`, `type_text`, `ime`, `click`, `drag`, `menu_list`, `ui_inspect`, `ui_set`, `dialog_set/confirm/cancel`). `new_document` takes `binding`; `ui_set` takes `linkBadge` and the appearance keys (`theme`, `appearanceMode`, `contrast`, `motion`, `scope`). **Plain `mcp` refuses to start without both automation roots**, whatever the window's agent settings say: with both roots it works in the open window while agents may use it (Preferences › AI Agents › Let AI agents use this window — off by default — or the launcher's AI-MCP switch) and the window's agent folders lie inside the roots, else headless inside the roots; `--headless`/`--sample` is always headless, and `--when-closed launch|headless|error` overrides what happens with no window. `mcp --connect PORT` needs no roots: it drives the window that **takes agents** on that port inside its agent folders, refuses a `--control` window, and never falls back headless (roots given as well must contain the agent folders). A session that starts headless stays headless — restart the MCP server to move into a window opened later. Agents in a window cannot run `app.agentSettings` (the command that chooses their folders). Every input schema is **closed** (`additionalProperties: false`) and keys are checked at every level; every tool carries all four MCP hints (`crates/mcp/src/{tools,server,agents}.rs`, `docs/mcp.md`).
- **Control channel**: `designcraft --control PORT` serves JSON lines on `127.0.0.1` only; 4 MiB line limit, 16 connections, no authentication (`apps/designcraft/src/control_server.rs`). `crates/ui-egui/src/control.rs`: **29 dispatch arms / 32 accepted method strings** (31 dotted names plus the `command` alias); the new method is `ui.objectStyleWitness`; `ui.set` takes `linkBadge` (`view.linkBadge`) and the appearance keys (`theme`, `appearanceMode`, `contrast`, `motion`, `scope`; `brightness` keeps the earlier levels), and `ui.inspect` reports `appearance`. An HTTP request line — a browser's cross-origin `fetch`, `GET /`, junk — is rejected and the connection closed **before** the body runs, so a web page cannot drive the channel (`control_server.rs` tests). Use `engine.commands` / `ui.inspect` to discover live behaviour.
- **Scripts**: one command per line with `$N.path` references to earlier results (`crates/engine/src/script.rs`; `script.run {text}`). A compact line's parameters must be a JSON object (`command.id {...}`, `command.id={...}`), not bare values. The Scripts panel runs a script as one undo step and restores the document on failure. Bounds: nesting depth 8, 100 000 steps for a script and the scripts it runs, 16 MiB per `${…}` interpolation, 64 MiB per `$N.path` copy, 256 MiB per resolved step parameter tree (`MAX_SCRIPT_DEPTH`, `MAX_SCRIPT_STEPS`, `MAX_INTERPOLATED_BYTES`, `MAX_REFERENCED_BYTES`, `MAX_STEP_PARAM_BYTES`).
- **Tables without a selection:** a command whose params list `story?` and `table?` runs with `table` (the id `table.insert`/`table.get` return) and optionally `story`, even when nothing in a table is selected; without a cell range it targets the whole table. A missing table, or one not in the given story, is an error (`crates/engine/src/cmd/table/target.rs`, `docs/mcp.md` §Tables without a selection).
- **Shortcuts on the shared craft-keymap crate:** panel shortcuts and **editable tool keys**, the shared **Keyboard Shortcuts dialog with shortcut sets** (`window.shortcutSets`), and InDesign shortcut import (`window.importShortcuts {path | text}`) which reads an InDesign Show Set `.txt` (UTF-8/BOM or UTF-16; ≤ 8 MiB), applies its Default context, and reports `{set, imported, changed, conflictsCleared, skipped, unmatched, unmatchedWithoutShortcut, unreadable}` (`crates/ui-egui/src/shortcut_import.rs`, `crates/ui-egui/src/menus/keys.rs`).
- Surface size: **612 engine command ids** (the live registry — `designcraft-cli commands` returns 612; the same set extracted from `cmd!(` in `crates/engine/src` is 611 sites, one of them the `#[cfg(test)]` `test.nestedFailure` registration and two ids registering through the multi-line spec form in `cmd/links.rs`/`cmd/layout/registry.rs`) and **219 UI command rows** in `UI_COMMANDS` (`crates/ui-egui/src/menus/ui_commands.rs`; among the +21: `window.theme`/`appearanceMode`/`contrast`/`motion`/`appearance`/`appearanceApplyMine`, the Control bar's `window.controlBarMode`/`Dock`/`Focus`, `app.agentSettings`, `app.exportImages`, `app.exportBookPdf`, `links.editOriginal`/`reveal`). MCP has 26 tools; the control surface has 29 arms / 32 method strings. Interface theme/appearance is suite-shared automation now: `window.theme {theme: id|null, slot?, mode?, scope?: suite|app}` picks any suite theme, `window.appearanceMode`/`contrast`/`motion` set mode, contrast and motion, `window.appearance {}` reports suite/app/shown state and the pickable themes, and `window.brightness` refuses an unknown level instead of showing Dark. Discover the live list with `designcraft-cli commands` and `describe`.

### Platforms — implemented
- macOS, Windows, Linux native (`apps/designcraft`); WebAssembly web build via trunk (`apps/designcraft-web`: WebGPU with a WebGL2 fallback, `?webgl` to force it, `?sample` for the sample magazine). The web build has no control channel, and Save/Export download files instead of writing them (in the "Save documents as" format). On the desktop, dialogs now open in their own OS windows (movable to another display; they stay in-window in the web build, full-screen, maximized-on-Wayland, and while a control channel or agents drive the window — Keyboard Shortcuts and the update-check result still open inside), and the interface colours come from the Craft suite's shared themes (built-in or library, `.crafttheme` dropped on a window installs one). Runtime environment variables: `RUST_LOG`, `WGPU_BACKEND`, `WGPU_POWER_PREF`, `WGPU_ADAPTER_NAME`, `WGPU_VALIDATION_INDIRECT_CALL`, `DESIGNCRAFT_CONTROL_PORT`, `DESIGNCRAFT_CONFIG_DIR`, `DESIGNCRAFT_NO_PREFS`, `DESIGNCRAFT_NO_NATIVE_MENU`, `DESIGNCRAFT_WAYLAND` (Linux). Windows installs per-user by default.

## Known limitations and not-implemented

Ranked shortfall list: `docs/gaps.md` (kept current by the maintainers — read it before promising work). Headline items:

- **Pre-alpha.** The alpha gate is blocked by Smart Text Reflow on the Primary Text Frame adding pages users cannot delete (#165). Threading by hand and autoflow fill-the-following-pages-first work.
- **Basic canvas editing still fails for some users** — object copy/paste on Windows and Linux, right-click context menus, formatting at a caret discarded (`docs/gaps.md` §1).
- **Placed graphic layer options are retained, not rendered.** IDML per-placement layer visibility is preserved and warns on import/preflight/PDF export, but the renderer and PDF exporter still use the asset's composite/default appearance; layer-comp choices and a layer-options UI are missing. Placed **PDF** layer choices *are* applied — do not generalise that to IDML/PSD layer options.
- **IDML save is lossy for two kinds of content:** editorial notes are not written and endnotes become plain text, so the save is refused unless `allowLoss` — check `file.idmlLosses` first, and never promise an exact IDML copy of a document with notes. Only the **Save** path runs that guard; `file.exportIdml` (and the CLI's `--export out.idml`) write without asking, so check `file.idmlLosses` yourself before an IDML export.
- **INDD/INDT opening is unmeasured on real files**; **INDB/INDL are not read**; no QuarkXPress import. **IDML round-trip is not proven on real files** — opened IDML can reflow.
- **EPS is preview-only** — no PostScript interpreter. **No ExtendScript/UXP compatibility**: InDesign scripts do not run; the script language is DesignCraft's own command language. **No plug-in model**. **No in-app media playback**.
- **PDF standards:** PDF/X-1a:2003, PDF/X-4 and PDF/A-2b exist, and Output conversion now reaches any loaded CMYK destination profile or sRGB (it becomes the PDF/X output intent), but there is still no PDF/X-3, PDF/UA validation or Adobe `.joboptions` presets, and placed PDF/SVG content is not converted into the destination; PostScript printing is absent. **Placed-PDF font repair is missing** (gap 28): export and `validate-pdf` *detect and name* visible unembedded fonts, but nothing embeds, substitutes or outlines them automatically.
- **HTML export is one basic page; fixed-layout EPUB writes page images** rather than live text and CSS; neither output has animation or timing (gap 17).
- **Hyphenation** covers **23 languages** — English, Croatian, Danish, Dutch, Estonian, French, German (2006 reform only), Greek, Italian, Norwegian, Portuguese, Spanish, and Hindi, Marathi, Bengali, Assamese, Gujarati, Punjabi, Odia, Tamil, Telugu, Kannada, Malayalam; other languages do not hyphenate. **Spelling** dictionaries are bundled for English only (gap 13): other languages are checked only with an installed Hunspell dictionary or one in the settings folder's `dictionaries/` folder, and unchecked text gets no marks — that is not "correct". Esperanto is a text language (quotes, locale) but has no hyphenation (#1201), and German 1901/traditional variants fall back to no hyphenation. **No screen-reader exposure**; PDF/UA unverified (gap 25).
- **Alternate layouts are page-range copies, not liquid redesigns**: `layout.createAlternate` copies the source layout's pages at the new size and objects follow the liquid (auto-fit) rules; `layout.alternate.options` only renames or resizes them, and a layout's pages keep their source pages' parents. **Export Layouts and Versions** writes PDF/PNG/JPEG only (`standard` none/x4/a2b — no X-1a, EPUB, HTML or PPTX in a batch job).
- **Startup crashes and blank canvases on some GPU/driver combinations** remain a partly mitigated class (backend fallback + `gpu.json` skip list; gap 5). **Performance**: no incremental composition and no GPU raster — the canvas is CPU-rendered with `vello_cpu`, the GPU only composites the UI (gap 20).
- **Font discovery** reads the platform catalog folders and the suite font store the launcher installs fonts into (skipping its `.staging` folder), and on Windows also fonts the system font service holds; it still misses fonts that some services/managers activate and, on Linux, fonts the system lookup lists (gap 6). Disk changes are noticed only on request (`font.reload`).
- **Books, partially:** an Entire Book TOC exists, but refresh involving other *open* chapters and more than one Entire Book TOC per book are still missing, as is a book-wide index (gap 15).
- **Localization** is partial: **16 non-English interface languages** are selectable (`crates/ui-egui/src/i18n.rs` `LANGUAGES`, now including Hebrew — an RTL interface, `is_rtl` covers `ar|he` — plus a shared-catalog Turkish offered only when its catalog is embedded in the build). pt-BR is **2,936 of 2,939 strings (~100%)**, AI-drafted with native-speaker review still pending; the maintainers' translation report gives Japanese 95%, Arabic 85%, French/German 83%, Czech 69%, Italian 68%, Ukrainian 65%, Polish 64%, Hungarian 65%, Russian 63%, Georgian 98%, Swedish 98%. Hindi, Indonesian, Korean and Vietnamese interfaces are absent. A missing string shows English and fails no check.
- **Scripts have hard limits**: nesting depth 8, 100 000 steps across nested scripts, 16 MiB per interpolation, 64 MiB per reference, 256 MiB per resolved step. A generated script that pastes a story into itself stops with an error rather than growing until memory runs out (`crates/engine/src/script.rs`).
- **GREP styles and Find/Change refuse subroutine calls and recursion** (`\g<name>`, `\g<1>`, `\g<-1>`): the pattern errors instead of compiling, because the regex engine inlines each call. Empty-match scanning is also budgeted (`crates/compose/src/grep.rs`).
- **Whole-file reads refuse non-regular files**: `file.open`, `file.place` and every whole-file read reject a device, FIFO or other endless source and anything over 4 GiB; use a regular file (`crates/engine/src/io.rs`).
- **Link statuses can lag**: the panel shows the last statuses a worker found until new ones arrive, so right after renaming a file on a slow share the panel may still say OK. Poll with `links.list` when the answer must be current; it is synchronous.
- **Shortcut limits**: the InDesign importer reads only Show Set `.txt` (not `.indk`), applies only the Default context (Text for type/text commands), and rejects macOS Control-key chords (`crates/ui-egui/src/shortcut_import.rs`).
- **Custom column guides** are horizontal column gutters only; locked by default and `layout.moveColumnGuide` refuses while locked; changing column count or gutter discards the custom positions.
- **`file.close` is not a safe "close tab"**: it closes without asking and discards the document's recovery data. The UI's File ▸ Close / tab × asks when the document is dirty; `app.quit` asks per dirty document, while the control method `app.quit` quits without asking.
- **The control channel has no authentication** and only binds loopback. It rejects HTTP request lines before running them, but any local process that can open the port can run every command — enable it only while in use and never expose the port.
- **Verify a dialog before promising it**: README says "every menu item, tool gesture, panel control and dialog" can be driven over the control channel and MCP. The command registry and control methods are broad, but treat a specific dialog as unverified until `ui.dialog.open` / `ui_inspect` confirms it.
- **Stale documentation to distrust**: `docs/target-app-parity.md` still quotes old command counts (446 engine + 99 UI, and ~200); `docs/agents.md` and the CLI's `SCRIPT_HELP` say most commands ignore unknown parameters, while the CLI, MCP and control channel reject them; `docs/localization-parity.md`'s "Other shipped languages" table still prints pre-catalogue percentages. Verify with `designcraft-cli describe` against your build.

## How to operate

### Launch on macOS
- GUI: `open -a DesignCraft` (bundle id `ai.storyteller.designcraft`); to open a file: `open -a DesignCraft brochure.designcraft`. The executable inside the bundle is `Contents/MacOS/DesignCraft`.
- Real flags of the desktop binary (`apps/designcraft/src/main.rs`): `--sample`, `--control <port>` (also `DESIGNCRAFT_CONTROL_PORT`), `--version`, `--gpu-skip=<list>` (internal restart bookkeeping), plus any number of file paths. `--launch-profile`/`--profile-root` belong to the ArtCraft Launcher's nightly protocol and are consumed before the ordinary parser (`apps/designcraft/src/launch_profile.rs`); do not pass them to `designcraft-cli`, which refuses them with exit 2.
- **The CLI ships inside the macOS app bundle** at `Contents/MacOS/designcraft-cli`, the same build as the app. An independently installed CLI is not changed by app updates; the bundled one is. *Getting the CLI* below covers the bundle path, the release asset and the install recipe.
- State lives in the app's settings folder (`~/Library/Application Support/DesignCraft/` on macOS): `ui.json`, `prefs.json`, `logs/designcraft.log` (rotates, 16 MiB cap), `gpu.json`, and `Recovery/`. `portable.txt` next to the app switches to a `DesignCraftData` folder; `DESIGNCRAFT_CONFIG_DIR` overrides both.

### Getting the CLI (the launcher installs the app, not the CLI)

The ArtCraft Launcher installs `DesignCraft.app`; it does not put `designcraft-cli` on your `PATH`.
It **does** ship a copy inside the bundle at `/Applications/DesignCraft.app/Contents/MacOS/designcraft-cli`,
the same build as the app, so a launcher install can use that binary directly. The CLI is published
on the app's GitHub release, `designcraft-cli-0.23.0-macos-universal.zip` — **148,782,449 bytes
(141.9 MiB)** — so `designcraft-cli` answering *command not found* means "not installed yet", not
"not supported".

Find it, in this order:

1. **On `PATH`** — `command -v designcraft-cli`. If it answers, `designcraft-cli --version` must
   report the version this skill was written against (0.23.0). A different version means the CLI and
   the app have drifted: re-read the version pin at the top of this skill before trusting ids.
2. **Bundle copy** — `"/Applications/DesignCraft.app/Contents/MacOS/designcraft-cli" --version`; to
   make it callable as `designcraft-cli`, link it: `mkdir -p ~/.local/bin && ln -sf
   "/Applications/DesignCraft.app/Contents/MacOS/designcraft-cli" ~/.local/bin/designcraft-cli`.
3. **Install it from the release** — user-local, no `sudo`:

```sh
APP_VER=0.23.0
REL="https://github.com/storytold/designcraft/releases/download/v$APP_VER"
ASSET="designcraft-cli-$APP_VER-macos-universal.zip"
mkdir -p "$HOME/.local/bin" "$HOME/Downloads/designcraft-cli" && cd "$HOME/Downloads/designcraft-cli"
curl -fLO "$REL/$ASSET" && curl -fLO "$REL/SHA256SUMS.txt"
expected=$(grep -F "$ASSET" SHA256SUMS.txt | awk '{print $1}')
actual=$(shasum -a 256 "$ASSET" | awk '{print $1}')
[ "$expected" = "$actual" ] && echo "checksum OK" || { echo "checksum MISMATCH — stop"; exit 1; }
unzip -oq "$ASSET"
install -m 0755 "designcraft-cli-$APP_VER-macos-universal/designcraft-cli" "$HOME/.local/bin/designcraft-cli"
"$HOME/.local/bin/designcraft-cli" --version
```

The expected line in `SHA256SUMS.txt` for v0.23.0 is
`c8ebd8a51514d32f5947359c9b7acd9d00832525d7448b7ecedddab7d009cabf  designcraft-cli-0.23.0-macos-universal.zip`.

`~/.local/bin` must be on `PATH` for the shell that runs the skill:
`export PATH="$HOME/.local/bin:$PATH"` (put it in your shell profile to keep it).

Rules: never `sudo` into `/usr/local`, never unzip into `/Applications`, and never replace an
existing `designcraft-cli` of a different version without telling the user. Prefer the bundle copy
(step 2) — it is the same commit as the app; a downloaded CLI is only needed on a machine without
the app. Building from source (`cargo install --path apps/designcraft-cli --locked`) is a developer
path only — full Rust toolchain, minutes of compiling; prefer the release binary above.

### CLI reference (exact, from `apps/designcraft-cli/src/main.rs`)
```
designcraft-cli run [--in FILE(.designcraft|.idml|.indd|.indt) | --sample] [--cmd ID[=JSON]]...
                   [--page N] [--scale S] [--pdf-options JSON] [--export OUT] [--all-pages DIR]
designcraft-cli commands [FILTER]          # engine commands as JSON; FILTER matches id/label/menu
designcraft-cli describe COMMAND           # label, menu path, shortcut and parameters of one command
designcraft-cli script [FILE|-] [--in FILE | --sample] [--connect PORT] [--save OUT]
                       [--export OUT] [--keep-going] [--help]
designcraft-cli app [--port PORT] COMMAND [JSON] | app --method METHOD [JSON]
designcraft-cli mcp [--connect PORT] [--sample] [--headless] [--when-closed launch|headless|error]
                      [--automation-read-root DIR]... [--automation-write-root DIR]...
designcraft-cli perf [--pages N] [--frames N] [--chars N] [--images N] [--runs N] [--strict]
designcraft-cli bench FILE [--runs N]
designcraft-cli validate-pdf FILE.pdf [--standard x4|x1a] | thumbnail FILE.designcraft OUT.png [SIZE]
designcraft-cli links | --version
```
- `--page`, `--scale` and `--pdf-options` apply to the `--export`s that **follow** them; one left after the last export is an error.
- `--export` picks the writer from the extension: `.png`/`.jpg`/`.jpeg` (a page), `.pdf`, `.designcraft` (Save As), `.idml`, `.epub`, `.pptx`, `.html`/`.htm`, `.rtf`/`.txt`; an unknown extension is an error and *nothing runs*; a name with no extension is a PNG of the page.
- `run --cmd ID=JSON` uses `$N.path`/`$last.path` references; a params key the command's description doesn't name is an error (checked by the CLI, MCP and control channel).
- `script` prints `{"completed": n, "results": [...]}` plus `failedIndex`/`failedCommand`/`error` and exits non-zero on failure; `--keep-going` records failures as results instead. Scripts are subject to the depth/step/byte limits above.
- `mcp` roots may each be repeated; a path inside any root of its kind passes. Plain `mcp` **refuses to start without both roots** (`mcp needs folders to keep to…`); `--connect PORT` needs none, and roots given with it must contain the agent window's agent folders. `--headless` forces the windowless session; `--when-closed` overrides the closed-app choice for one run.
- `thumbnail` writes the document's **saved** first-page preview (fitted to `SIZE` px, never rendered) and refuses an output that names the input document; a file without a preview is an error. `validate-pdf` defaults to the file's own `GTS_PDFXVersion` and prints `standard` plus a separate `warnings` array.

### Document and window model
- Several documents open in tabs; each tab is its own `DocState` with its own undo history, selection and (optionally) its own `Document Fonts` scope. A document is spreads → pages → items; text lives in **stories** threaded through text frames; parent pages contribute items behind a page's own.
- **Coordinates are points (1/72 in), y down, in spread space**: on a facing spread the right page starts at `x = page width`; on a right-to-left spread page 1 is the left page and the order runs right to left. **Text offsets are UTF-8 byte offsets**, not character counts (`docs/mcp.md` §Text offsets).
- Commands that create items take `spread`: an integer, or `{"kind":"parent","index":N}`. `page` in guide/column commands is the page's **index within its spread**; `document.inspect` page `index` is absolute.
- **Page indices are 0-based and validated** in `layout.pages.delete` / `layout.pages.applyParent`: an index at or past `page_count` errors with the count in the message, and a repeated index counts once in the reply.
- **Tables have ids.** `table.insert` and `table.get` return a `table` id; table commands accept `{table, story?, row?, col?, rows?, cols?}` and, without a cell range, act on the whole table.
- **Saving:** the document's save format is Preferences › File Handling › Save documents as (`prefs.set {saveFormat}`), and a `.idml` path always wins over it. An `.idml` opened under the IDML default is the document's file, so Save writes back to it; otherwise the document starts unsaved. A save/export to the document's own file is refused with `onDiskChanged` when another writer changed that file since the document opened or last saved (a different path still writes).
- **Closing:** `file.close {index?}` closes without prompting and discards recovery data; the UI's File ▸ Close / tab × and `app.quit` ask when dirty; the control `app.quit` does not. Save first.

### Worked recipes
```sh
# Save a copy as IDML, but only after checking what IDML cannot keep
designcraft-cli run --in brochure.designcraft \
  --cmd 'file.idmlLosses={}' \
  --cmd 'file.saveACopy={"path":"handoff.idml"}'

# Save as IDML anyway when the notes are not needed (loss accepted for this write)
designcraft-cli run --in brochure.designcraft \
  --cmd 'file.saveAs={"path":"handoff.idml","allowLoss":true}'

# A right-to-left book document, then a link to a page the document has
designcraft-cli run --cmd 'file.new={"pages":8,"facingPages":true,"binding":"rightToLeft"}'

# Relink missing graphics from files an agent hands over (web pickers use the same command)
designcraft-cli run --in catalogue.designcraft \
  --cmd 'links.relinkFolder={"dir":"artwork","extension":"tif"}'

# Explicitly show every layer of the selected placed PDF, then read the state back
designcraft-cli run --in brochure.designcraft \
  --cmd 'object.layerOptions={"useDefaults":false}' \
  --cmd 'object.pdfLayers={}'

# Split a reflowable EPUB before paragraphs of one style, for this export only
designcraft-cli run --in brochure.designcraft \
  --cmd 'document.epubSplit={"split":{"style":"Heading 1"}}' \
  --export book.epub

# Press-ready PDF/X-1a (flattened), then validate it
designcraft-cli run --in brochure.designcraft \
  --cmd 'file.info={"title":"Brochure","author":"A. Designer","keywords":"print"}' \
  --export press.pdf
designcraft-cli validate-pdf press.pdf

# Split a facing spread into single pages for a print shop, then export pages as JPEGs and check the flattener
designcraft-cli run --in brochure.designcraft \
  --cmd 'layout.pages.splitSpread={"spread":0}' \
  --cmd 'file.exportJpeg={"path":"pages/page.jpg","ppi":150,"quality":90}' \
  --cmd 'file.flattenerPreview={}'

# Preflight with a total-ink limit, and ask which of the document's languages spelling actually checks
designcraft-cli run --in brochure.designcraft \
  --cmd 'preflight.run={"inkLimit":300}' \
  --cmd 'spelling.status={}'

# Story-wide hanging punctuation, then a list and a variable converted to text
designcraft-cli run --in brochure.designcraft \
  --cmd 'story.options={"opticalMargin":true,"opticalMarginSize":12}' \
  --cmd 'list.bullets={"on":true}' \
  --cmd 'variables.convertAllToText={"name":"Running Header"}' \
  --export page.pdf
```
- `file.save`/`saveAs`/`saveACopy` to a `.idml` path are refused when `file.idmlLosses` is non-zero unless `allowLoss`; the error starts "saving as IDML would lose content" and names both counts.
- `links.relinkFiles` takes `{files: [{name, base64, path?}], asset?}`; without `asset` it matches each missing graphic to the file whose path ends most like its link and leaves genuinely ambiguous ones missing (`ambiguous`), unreadable files in `failed`, unused files in `unused`.
- `file.new {binding}` accepts only `leftToRight`/`rightToLeft`; a saved preset stores and reports it.
- `object.layerOptions` returns `{hidden, useDefaults}`; `useDefaults` cannot be combined with a non-empty `hidden`. Read `object.pdfLayers` — its `overridden` flag separates a per-placement choice from the file's defaults.
- `document.epubSplit` with no `split` is a query; `off`, `"exportTags"` or `{"style": name}` sets it. After export, unzip the EPUB and count `OEBPS/content*.xhtml`.
- `story.options` also accepts `story`/`frame`; omit both to use the selection. Per-paragraph `ignoreOpticalMargin` opts a paragraph out.
- `selection.key {id}` then `object.align {edge, to?}` — with a key object set, `to` defaults to `keyObject`.
- `list.bullets`/`list.numbers` are toggles: with no `on` they turn off when every selected paragraph already has the list, else on.
- `file.info` sets the document's title/author/description/keywords (File Info dialog); PDF export writes them into the PDF's Info dictionary.
- `file.exportJpeg`/`file.exportPng` default to the whole document at 300 ppi; a spread becomes one `out-2-3.jpg`; with no `path` they return base64 images instead of files. `file.flattenerPreview {}` lists every spread; `page` (1-based) limits it to one page's spread.
- `layout.pages.splitSpread` takes `{spread}` (0-based) or `{page}` (1-based) and returns `{spreads}`; `layout.pages.moveToDocument`/`copyFromDocument` need a second open document (`document.list` gives indices).
- `preflight.run {inkLimit}` separates each spread at 72 dpi like `ink.separations`; `spelling.status` unchecked ≠ correct — check its `checked` flag per language.

### Open / save / export flows
- Open: `File ▸ Open…` (`Cmd+O`, `file.open {path}`) — content-sniffed; `.idml` and `.indd`/`.indt` route through the IDML interchange module.
- Save: `File ▸ Save` (`Cmd+S`, `file.save`) and `Save As…` (`Cmd+Shift+S`, `file.saveAs {path}`) write the native `.designcraft` package, or IDML for a `.idml` path; `file.saveACopy` writes a copy without changing the open document; writes are atomic.
- IDML safety: the UI asks before a lossy IDML save and offers "save in DesignCraft's format instead"; a headless save must pass `allowLoss` or it fails. `file.idmlLosses` is the query (`crates/engine/src/cmd/file/bytes.rs`, `crates/ui-egui/src/menus/run.rs`).
- Recovery: unsaved documents are written to the recovery folder every 30 s by default (`recoveryMinutes`, minimum 5 s) and reopened after a crash (`crates/engine/src/recovery.rs`; `file.recovery.{save,list,open}`, `file.revert`).
- Export: the `file.export*` commands above, or the CLI's `--export`. Every export returns `{path, bytes, …}` plus a `warnings` array where applicable — **read it**.
- Package: `File ▸ Package` (`app.packageDialog`, `Cmd+Alt+Shift+P`; `file.package {dir, idml?, pdf?, instructions?}`) relinks to a `Links` folder with package-relative link paths, copies placed files and document fonts, writes an IDML copy and a report. It copies the bytes the document loaded, not whatever is at the path now, and refuses to overwrite a font destination that changed after loading.

### End-to-end examples
```sh
# Headless: build a page and export it three ways (--scale applies to the exports after it)
designcraft-cli run --sample \
  --cmd 'frame.create={"rect":[36,36,540,300],"content":"text","text":"Hello"}' \
  --export page.png --scale 2 --export page@2x.png --export page.pdf

# Discover then call a command (never guess params)
designcraft-cli commands links && designcraft-cli describe links.relinkFiles

# Drive a running app (start it with a control port first)
designcraft --sample --control 7979 &
designcraft-cli app document.inspect
designcraft-cli app --method ui.render '{"page":0,"scale":2}'
```
MCP registration (`docs/mcp.md`):
```sh
claude mcp add designcraft -- designcraft-cli mcp \
  --automation-read-root "$PWD" --automation-write-root "$PWD/out"
claude mcp remove designcraft    # undo the registration; the app and its files stay
```

## Working with an AI agent

**Legitimate and productive**
1. **Prepare inputs.** Convert to formats `crates/images` reads (PNG, JPEG, GIF, WebP, TIFF, BMP, PSD composite), author SVG or single-page PDF for vector/print art, write `.docx`/`.rtf`/`.txt`/`.md` (UTF-8 or UTF-16) for copy, and CSV/TSV/XLSX for Data Merge. Generate a test document with `file.newSample`.
2. **Drive it through commands, not pixels.** Prefer `designcraft-cli run --cmd`, `script` with `$N.path` wiring, MCP `batch`, or the control channel. Gesture paths exist (`ui.pointer`, `key`, `text`, `ime`, `dialog_*`), but commands are deterministic and return JSON.
3. **Look at the result.** `render_page`/`export_png`/`ui.render` return or write PNGs — read the image after layout work; `ui.screenshot` gives the whole window.
4. **Inspect programmatically.** `document.inspect` (pages incl. `columnRects`/`customColumns`, items, stories with `overset`, styles, swatches, selection incl. `guides`), `story.get`, `links.list`, `font.list`, `preflight.run {minPpi?}`, `document.preferences`; view state is UI-only (`ui.inspect`). `designcraft-cli describe` gives exact parameter names.
5. **Set up geometry programmatically.** `guide.add`/`guide.move`/`guide.moveBy`, read back with `guide.list`; move column gutters with `layout.moveColumnGuide` after `view.lockColumnGuides {on:false}`, then verify `columnRects`.
6. **Type work.** `story.options` for story-wide hanging punctuation, `list.bullets`/`list.numbers` for list buttons, `note.*` (incl. `note.split`) for notes, `variables.convertToText` when a client wants the running headers flattened, `style.exportTag`/`document.epubSplit` before an EPUB deliverable, and set `type.char {language}` to Croatian/Danish/Dutch/Estonian/French/German 2006/Greek/Italian/Norwegian/Portuguese/Spanish — or Hindi/Marathi/Bengali/Assamese/Gujarati/Punjabi/Odia/Tamil/Telugu/Kannada/Malayalam for Indic scripts, where a split word takes no hyphen — to get hyphenation (23 languages in all, English included).
7. **Address tables by id.** Use `table.insert`/`table.get`'s `table` (plus `story` when ambiguous) rather than selecting cells with pointer gestures; verify with `table.get` after structural edits.
8. **Repair and analyse native files.** A `.designcraft` is a zip: unzip, read `document.json`, `meta.json` and `assets/`. **Re-zipping by hand is risky**: the reader requires `document.json`, honours `meta.json`'s version (above 5 is refused), and runs `Document::check()` plus asset wiring on load. Prefer open → re-save through a command.
9. **Verify exports.** `designcraft-cli validate-pdf out.pdf`, `preflight.run` (including `whiteOverprint`), `story.get` for overset text, `links.list` for missing images, every export's `warnings`, and an EPUB content-file count after `document.epubSplit`.
10. **Check an IDML handoff before writing it.** `file.idmlLosses {}` reports the editorial notes and endnotes an IDML save would lose; pass `allowLoss` only when the client has accepted the loss, and re-open the written `.idml` to confirm it loads.
11. **Work on throwaway copies.** Copy the project file before a session; isolate a run with `DESIGNCRAFT_CONFIG_DIR` pointed at a scratch folder.

**Do not attempt**
- Do not assume parity: check `docs/gaps.md` and `designcraft-cli describe`. ExtendScript, UXP, `.joboptions` presets, plug-ins and Adobe cloud features do not exist (gaps 9, 22, 23).
- Do not promise layer-aware output for IDML/PSD layer options: only placed-**PDF** layer choices render and export; retained IDML graphic-layer settings warn instead.
- Do not promise PDF font repair: unembedded fonts in placed PDFs are detected and named, not fixed (gap 28).
- Do not claim an IDML save is lossless: editorial notes are dropped and endnotes flattened, and the engine refuses such a save unless you pass `allowLoss`. Use `.designcraft` when the document must stay complete.
- Do not assume a separate CLI install is needed: on macOS the app bundle carries `designcraft-cli` in `Contents/MacOS/`. Use that path (or a separately installed CLI), and say which one you used.
- Do not run `file.close` or the control method `app.quit` on a dirty document — both discard unsaved work and recovery data. The `app.quit` command (and the UI) asks first.
- Do not expect the shortcut importer to read `.indk`, apply non-Default contexts, or handle macOS Control-key chords; check `changed` and test a shortcut after importing.
- Do not move column guides on a locked document; unlock first and re-lock. Do not interpret EPS/PostScript or expect `.indd`/`.indt` fidelity, INDB/INDL, or QuarkXPress import.
- Do not feed a GREP style subroutine calls (`\g<…>`) or expect a pattern that matches empty at every character to return every position; the engine refuses or budgets those.
- Do not generate an unbounded script: nesting stops at 8, steps at 100 000 and interpolated/referenced text at 16/64 MiB. Split the work or write intermediate files instead.
- Do not point `file.open`/`file.place` at a device or FIFO, and do not drive the GUI blind (no screenshot/inspect feedback). Never run `--control` on a port you do not control: the channel has no authentication (`docs/control-protocol.md`).

## Verification protocol

DesignCraft is pre-alpha: treat every export as unverified until you have looked at it.

1. **Print the installed version first.** `"/Applications/DesignCraft.app/Contents/MacOS/designcraft-cli" --version` must print `designcraft-cli 0.23.0` (on `PATH`: `command -v designcraft-cli && designcraft-cli --version`). A different version means drift: the installed build wins — re-check ids and flags with `designcraft-cli commands` and `describe` before trusting this skill, and say which copy you used. The bundled CLI updates with the app; a separately installed one does not.
2. **Throwaway round-trip.** `designcraft-cli run --sample --export scratch.designcraft`, then `designcraft-cli run --in scratch.designcraft --export page.png --export page.pdf`; look at the PNG (step 3 proves the PDF standard). If a step fails or geometry moved, stop and report — a failed *step* in a non-`--keep-going` script still leaves earlier steps applied in the live app, so re-inspect before retrying. Isolate runs with `DESIGNCRAFT_CONFIG_DIR` at a scratch folder, `DESIGNCRAFT_NO_PREFS`, and `--automation-read-root`/`--automation-write-root` for MCP.
3. **Prove the PDF.** `designcraft-cli run --sample --pdf-options '{"standard":"x4"}' --export press.pdf` (or `--in yourfile.designcraft`), then `designcraft-cli validate-pdf press.pdf`: a valid file prints `"valid": true` and `"issues": []`. A plain `--export` writes an ordinary PDF that *fails* PDF/X-4 checks — expected, not a bug. Command results (`file.exportPdf`, MCP `execute`) carry `bytes`, `pages` and `warnings`; `run` prints `wrote … (N pages, bytes)` to stderr. Read the warnings and confirm the file exists and is non-empty.
4. **Reopen the native file instead of hand-editing it.** The reader validates and upgrades on load, so save → reopen is the cheapest proof that an edit produced a valid document. `meta.json` records the format level the file declares (a plain sample written by 0.23.0 reports `"version": 2`), while the reader accepts up to capability 5. Keep a copy at the start of a session; to deliver files to someone on an older build, round-trip one file on that build first.
5. **Verify geometry and settings, not just "no error".** After guide or column edits read `guide.list` and `document.inspect`'s `columnRects`/`customColumns`; after `story.options` re-read `type.selectionAttrs.storyOptions`; after `document.epubSplit` unzip the EPUB, count `OEBPS/content*.xhtml` and follow one cross-file link. Run `preflight.run` and read the `whiteOverprint` issues — a white object set to overprint looks fine on screen and vanishes on press. Read-back works headless via `designcraft-cli run --cmd`; only `ui.inspect`, window and screenshot tools need the running app — GUI-only.
6. **Check counts and handoffs.** `file.exportBatch` returns `files` (use `dryRun` first); `layout.pages.delete`/`applyParent` return `deleted`/`applied` — compare with the request. Before an IDML handoff run `file.idmlLosses`; after writing the `.idml`, reopen it (`--in handoff.idml`) and check page count, stories and links — IDML round-trip is not proven on real files.
7. **Verify a placed-PDF layer choice in the output.** Export PDF, then check the exported file's optional content (or the warnings) — a choice that could not be applied is an error, and external-only IDML export refuses active choices.
