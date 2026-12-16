---
name: dedot
disable-model-invocation: true
description: "Review the middle dots (U+00B7) in a Korean passage, field, section, file or folder the writer names, and propose a per-dot replacement only where a dot strings together an open list, keeping every legitimate or protected dot and leaving the text unedited."
---
## Goal & Scope
Review every middle dot (U+00B7) in the Korean text/path named by the writer, assign one verdict per dot, and propose replacements only for open lists without editing the text. Runs only when asked for a middle-dot/punctuation review (never bleed into summaries, translations, rewrites, or general copyedits; if asked to edit dots directly in the file, edit only those dots keeping legitimate/protected ones). Keep exact writer scope; missing paths stop with a question about similarly named files without creating/editing files. Pass partial file ranges with `--lines`.

## Finding & Classifying Dots
Run `node scripts/find.mjs <file-or-folder> [--lines A-B] [--json]` (reads UTF-8; set `PYTHONUTF8=1` for Python). It classifies mechanical protected contexts (`code`, `url`, `quote`, `digits`, `formula`, `catalan`, `bullet`), counts out-of-scope dots separately, and ignores look-alikes (`U+318D` ㆍ, `U+2027` ‧, `U+30FB` ・, etc. — mention only as out of scope). Judge every `review` dot in its full sentence (also check unflagged protected names). Never mention script internals, kinds, or exit codes in the writer's report.

- **Legitimate (keep)** per National Institute of Korean Language rulings **온라인가나다 324634 and 327303**: (1) closed set under one criterion (explicit count like `국어·영어·수학` or common knowledge like `동·서·남·북`, 12 months, weekdays, 4 seasons — keep without asking); (2) paired words (`남·녀`, `노·사`, `여·야`, `수입·수출`); (3) shared element written once (`출·퇴근`, `국·공립`, `장·단점`, `3·4분기`). Closure is semantic, not dot-count.
- **Open lists (change):** items are examples of a larger class (e.g. markers `등`, `같은`, `처럼`, `따위`, `을 비롯한`, `예를 들면`, or separate brands/products/tools). If closure is ambiguous and only the writer knows, ask without proposing any conditional/later replacement (counts as undecided).
- **Protected (never propose):** inside quotes, proper names containing a dot, formulas/math, dotted dates/digits (`6·25`, `4·19`, decimals), Catalan `l·l`, markup, code, URLs.

## Proposals, Report, Rules & Verification
- One proposal per open list (all its dots): file + line, exact copied span (including `등`/`같은`), proposed span, short reason, re-checked for particles/spacing. Prose uses comma (`A·B·C 등` -> `A, B, C 등`); optional connective only if natural and meaning-preserving (`및`/`와`/`과` for conjunctive, `이나`/`또는` for alternatives, noting meaning shift and avoiding heavy `및 ... 등`). Label rows already separated by layout (tags/chips/nav/cells) drop dots for plain spacing (closed/paired label rows stay).
- **Report (in writer's language):** (1) opening count line (`total`, `change`, `kept`, `protected`, `undecided` summing to in-scope total, including digit/date dots, excluding look-alikes/out-of-scope); (2) proposals; (3) questions without replacements; (4) kept roles + excluded protected categories with line/span; (5) Evidence basis (`온라인가나다 324634` and `327303`, noting label-row spacing is this skill's own rule and `와/과`/`이나`/`또는` follow sentence meaning rather than ruling tests; cite no detector studies/extra benefits) + unedited confirmation. Say nothing about spelling, spacing, grammar, or other punctuation.
- **Verify:** counts sum to total; proposals have location, exact span, replacement, reason; questions have no replacements; file unchanged unless direct fix was requested.
