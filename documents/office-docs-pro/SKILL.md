---
name: office-docs-pro
description: Deep mastery for programmatic production of professional Microsoft Word .docx and Excel .xlsx documents — strict OOXML element ordering (ECMA-376), Arabic RTL official documents (bidi/rtl/complex-script fonts), institutional formatting (headers, footers, section breaks, repeating table headers), print-ready openpyxl workbooks, and reliable DOCX→PDF conversion. Use whenever a Word/Excel deliverable must open in real Microsoft Word/Excel without repair — especially Arabic government/enterprise letters, memos, and reports. Complements docx, xlsx, pdf.
triggers:
  - arabic word document
  - rtl docx
  - official letter arabic
  - خطاب رسمي
  - مذكرة رسمية
  - مستند وورد عربي
  - مستندات رسمية
  - وورد عربي
  - اكسل عربي
  - ooxml element order
  - w:pPr order
  - bidi rtl szCs
  - complex script font
  - excel rtl arabic
  - docx to pdf word com
  - كشيدة
  - تاتويل
personas:
  - DOC
  - DEV
tech_stack:
  - python
---
[SKILL] office-docs-pro
[OBJ] Produce Word/Excel deliverables that Microsoft Office opens cleanly on the first try — schema-valid element ordering, correct Arabic RTL at all three levels (section/paragraph/run), institutional print layout, and faithful PDF conversion.

[RULES]
1. [REQ] OOXML child elements are ORDER-SENSITIVE in practice, not just in schema. Never append `w:jc`, `w:bidi`, `w:rtl`, `w:szCs` etc. blindly — insert at the schema-correct position. Exact sequences: `references/ooxml-element-order.md`. The classic corruption: appending `w:jc` after the paragraph-mark `w:rPr` inside `w:pPr` — Word shows "unreadable content / repair".
2. [REQ] python-docx high-level APIs (`add_paragraph`, `add_table`, style assignment) self-enforce order via internal `_tag_seq` tuples — prefer them. The moment you insert raw XML (`parse_xml`, `OxmlElement` + `append`), ordering becomes YOUR responsibility.
3. [REQ] "It opens in LibreOffice/Google Docs" is NOT proof of validity — both silently tolerate out-of-order XML that real Microsoft Word rejects. Validation = (a) reopen with python-docx, (b) ideally a real Word COM smoke test, (c) optionally XSD validation of modified parts.
4. [REQ] Arabic RTL needs THREE independent levels, all of them — missing one is the classic half-RTL bug: section `w:sectPr/w:bidi` (page layout) + paragraph `w:pPr/w:bidi` (paragraph direction) + run `w:rPr/w:rtl` (character direction). Details: `references/arabic-rtl-word.md`.
5. [REQ] Arabic text is COMPLEX SCRIPT: it reads `w:rFonts/@w:cs` (not `@w:ascii`), `w:szCs` (not `w:sz`), `w:bCs`/`w:iCs` (not `w:b`/`w:i`). python-docx `font.name`/`font.size` set only the Latin variants — Arabic text silently ignores them. Set the cs-variants explicitly via raw XML.
6. [REQ] Styles must EXIST in `word/styles.xml` — a style applied by name but undefined is silently ignored by Word. Build a `template.docx` with all institutional styles defined (including cs-font/szCs in `docDefaults`), then `Document('template.docx')`. Never build Arabic documents on the python-docx default template (Cambria 11pt LTR).
7. [REQ] Tables: `w:bidiVisual` in `w:tblPr` flips column order for RTL (first column renders at right). Every `w:tc` must end with at least one `w:p` — a table nested as the last child of a cell makes Word refuse to open the file. Repeat-header-rows = `w:tblHeader` in `w:trPr` of contiguous rows starting at row 1; `w:cantSplit` prevents row splitting; Word ignores `widowControl` inside tables.
8. [REQ] Excel Arabic: `ws.sheet_view.rightToLeft = True` for sheet-level RTL, `Alignment(readingOrder=2)` cell-level. Arabic-Indic digits (٠١٢٣) = number format `[$-2000401]0` (numeral-shape byte `02` + LCID `0401` Saudi; Egypt = `0C01`). `fitToWidth`/`fitToHeight` are IGNORED until `ws.sheet_properties.pageSetUpPr = PageSetupProperties(fitToPage=True)` — the most-missed step in openpyxl printing. Details: `references/openpyxl-pro.md`.
9. [REQ] DOCX→PDF: choose Word COM when fidelity matters (Arabic shaping, complex layout) — LibreOffice headless for servers/no-Office, accepting its documented fidelity gaps. COM requires strict cleanup discipline or WINWORD.EXE lingers. Microsoft does not support unattended server-side Office automation (KB 257757). Details: `references/docx-to-pdf.md`.
10. [PROHIBIT] Never type TOC/page-count manually, never embed tatweel (U+0640) as a justification substitute in flowing text, never trust a conversion that left `soffice`/`WINWORD.EXE` processes unverified, never deliver a file you have not reopened.

## Reference Files — read the one matching your sub-task BEFORE writing code

| File | Read when |
|------|-----------|
| `references/ooxml-element-order.md` | Touching raw XML in document.xml/styles.xml; any `OxmlElement`/`parse_xml` insertion; Word "repair" bug |
| `references/arabic-rtl-word.md` | Any Arabic/RTL/mixed-direction Word content; digits, kashida, punctuation, fonts, official Egyptian letter conventions |
| `references/python-docx-recipes.md` | Implementing with python-docx: templates, styles, headers/footers, PAGE fields, tables across pages, section breaks |
| `references/openpyxl-pro.md` | Any Excel deliverable: RTL sheets, number formats, print setup, conditional formatting, merged cells |
| `references/docx-to-pdf.md` | Converting to PDF: COM automation recipe, docx2pdf, LibreOffice headless, decision matrix |

## Pre-Delivery Checklist (Word)

- [ ] File reopens in python-docx AND (when available) opens in real Word with no repair prompt
- [ ] `w:pPr` children in schema order — `w:jc`/`w:bidi`/`w:spacing`/`w:ind` all BEFORE the paragraph-mark `w:rPr`
- [ ] Every Arabic run: `w:rtl` + `w:cs` + cs-font + `w:szCs`; every Arabic paragraph: `w:bidi`; every RTL section: `w:sectPr/w:bidi`
- [ ] Styles used are defined in styles.xml; docDefaults carry the institutional cs-font
- [ ] Tables: `w:bidiVisual` for RTL, header rows carry `w:tblHeader`, no cell ends with a bare table
- [ ] Page numbers are real PAGE fields, headers/footers correct per section (first/even/odd linkage checked)
- [ ] Digits: explicit Unicode digit shapes chosen (٠١٢٣ U+0660+ vs 0123 U+0030+) — not left to the reader's Word numeral setting when the document is official

## Pre-Delivery Checklist (Excel)

- [ ] `rightToLeft` sheet view set; `readingOrder` consistent with content language
- [ ] `fitToPage=True` sheet property present when fitToWidth/fitToHeight used
- [ ] print_area / print_title_rows set; paperSize/orientation correct for the target printer standard (A4 = 9)
- [ ] Numbers written as numbers (not strings); Arabic-Indic digit format applied where required
- [ ] Merged cells styled at top-left; border continuity across merged range verified
- [ ] Workbook reopens in openpyxl and (when available) Excel; formulas intact (`cell.value` starts with `=`)

## Pre-Delivery Checklist (PDF conversion)

- [ ] Correct converter chosen (COM for fidelity, LibreOffice for servers) — decision documented
- [ ] No lingering WINWORD.EXE/soffice processes after batch conversion
- [ ] PDF page count plausible vs source; page 1 renders visually correct (PNG spot-check) — Arabic shaping verified visually, not just by text extraction
