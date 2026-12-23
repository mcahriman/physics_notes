# Physics lecture notes — wiki schema and working agreement

The user writes lecture notes **by hand**. Claude maintains a study wiki that supports this: it finds the exact Ukrainian terms, structures each syllabus question as a one-page scaffold, and keeps the glossary, source maps and cross-links up to date. **Do not write finished notes.** The project runs for at least a year, so keep the wiki consistent and navigable.

Pattern: Karpathy's LLM wiki (https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f). There are three layers: raw sources (immutable) → `wiki/` (maintained by Claude) → this file (the schema). The workflows (query / ingest / lint), page templates and lookup scripts are in the **`physics-wiki` skill** (`.claude/skills/physics-wiki/`). Load it for any wiki work.

## Layout

```
Books/raw/kucheruk{1,2,3}.pdf    scans (immutable; NOT in git, fetch with Books/download.sh)
Books/text/kucheruk{1,2,3}/      OCR, NNN{L,R}.txt per printed page (derived, don't hand-edit)
Books/tools/ocr.sh               local OCR (max 2 parallel jobs)
Books/download.sh                fetches the scans (+ --library: the course reading list) from the links in README.md
Assignments/Lecture notest/      syllabi as given (immutable)
wiki/index.md                    catalog: read first, update on every change
wiki/log.md                      append-only: "## [YYYY-MM-DD] <op> | <subject>"
wiki/syllabi/                    assignment → topic pages + status
wiki/topics/<syllabus>/NN_*.md   one scaffold per syllabus question (electrostatics/, molecular/)
wiki/concepts/                   cross-topic ideas
wiki/sources/kucheruk{1,2,3}.md  chapter/§ → pages → spreads → topics
wiki/glossary.md                 exact terms, formula, EN, page
wiki-uk/                         Ukrainian-first mirror of wiki/ (topics, concepts, syllabi, glossary) for the uk book
.claude/skills/physics-wiki/     navigation skill + scripts (page.sh, find.sh)
.claude/agents/glossary-validator.md   checks the glossary against the scans
.claude/agents/translation-proofreader.md   checks wiki-uk/ against wiki/
demos/                           interactive demos; demos/math/PITCH.md = applied-calculus sidekicks (pitch + roadmap by physics topic)
Book/build.py, Book/make.sh        wiki -> one LuaLaTeX book -> Book/physics-notes.pdf (./make.sh) or physics-notes-uk.pdf (./make.sh uk)
Cards/<syllabus>/<NN>.tex          A7 quick-reference cards (uk), one per topic page; Cards/make.sh preview <syllabus>/<NN> | sheets (8 per A4, out/ not in git)
```

## Sources

- Кучерук et al., *Загальний курс фізики*: т. 1 Механіка + **Молекулярна фізика і термодинаміка** (part II, ch. 13–22); т. 2 Електрика і магнетизм; т. 3 Оптика + Квантова фізика.
- Each PDF page is a landscape spread of two printed pages. **Printed page p → spread ⌊p/2⌋ + 1, even = L, odd = R**, in all three volumes. Use `page.sh <vol> <p>`.
- The OCR (Tesseract `ukr+eng`) is good for prose but garbles formulas, drop caps and exponents. **Check the scan before quoting any formula or exact definition.** Topic frontmatter records `formulas_checked`.

## Conventions

- Page names are Ukrainian and match the syllabus wording. Links are relative markdown links (`[text](../topics/…md)`), so they work in the app and in Obsidian.
- Every wiki page has YAML frontmatter (`type`, `updated`, …) and a nav line under the title.
- Every concept is defined once and linked from elsewhere. Every claim from the book carries a page ref (`т. 2, с. 38`).
- Book blocks [A]–[F] hold only what the book prints. Our own shorthand, rewritten forms and derivations go to `## Addendum (not in the book)` (uk: `## Доповнення (не з книги)`) at the very bottom of the page, after the self-check. Each item points back to its block (→ [C]).
- Terms are written exactly as the book has them, e.g. «теорема Гаусса» with double с, even where the syllabus writes «Гауса».
- After any change: update `wiki/index.md` and the syllabus status, and append to `wiki/log.md`.

## OCR

Heavy OCR runs on the host **`orca`** (`ssh orca`; 24 cores; docker image `physics-ocr`; working dir `~/ocr-physics/`; `ocr_remote.sh <stem> [first] [last]`, which reads the page size from the PDF). It never runs on the laptop, which overheats. Sync with `rsync -a orca:ocr-physics/text/ Books/text/`. Status: all three volumes are fully OCRed (2026-10-25).
Use `pkill -x tesseract`, never a broad `pkill -f`, because the laptop also runs Steam.

## Git

Repository: github.com/mcahriman/physics_notes (**public**). Never commit the scans (`Books/raw/`, `Books/library/`) or the МКР photo (it shows classmates' names); `.gitignore` covers these.

## Mirrors

At every milestone (a finished topic page, a rendered A4 sheet of cards), rsync the project to `~/Work/physics-notes/` on **orca** and **ravioli**: `for h in orca ravioli; do rsync -a --exclude='__pycache__/' ./ $h:Work/physics-notes/; done` (from the project root). Both hosts have rsync and git (user's request, 2026-12-23).

## PDF book

`Book/make.sh` converts the wiki (`Book/build.py`, a converter for the wiki's Markdown subset) and compiles it with LuaLaTeX on **orca** in the docker image `physics-tex` (`~/physics-book/`). Neither the laptop nor orca's own TeX Live can build it: orca lacks luaotfload and Cyrillic support. Rebuild after any wiki change. A clean build reports 0 errors and 0 missing characters; about 7 small overfull lines remain, mostly in the 9-column process table. Keep wiki Markdown inside the subset build.py handles: one list nesting level, `$$…$$` on its own line, pipe tables.

## Ukrainian edition

`wiki-uk/` mirrors the book pages of `wiki/` with all explanations in Ukrainian. Key terms keep English equivalents as «(англ. …)», and the glossary uses «(англ.)». Formulas, equation numbers, page refs and «quotes» are identical to `wiki/`. **`wiki/` is the source of truth:** after changing a page there, update its `wiki-uk/` counterpart, run the `translation-proofreader` agent, then rebuild with `Book/make.sh uk`.

## Scope: now

**Електростатика + постійний струм**: 23 questions, [wiki/syllabi/electrostatics.md](wiki/syllabi/electrostatics.md), т. 2 ch. 1–2. All topic skeletons exist. All 21 pages are formula-checked against the scans.

**Молекулярна фізика та термодинаміка (МКР №2)**: 30 questions, [wiki/syllabi/mkr2-molecular.md](wiki/syllabi/mkr2-molecular.md), т. 1 ch. 14–19 (pp. 298–484). **All 23 skeleton pages are written** (blocks A–H) in `wiki/topics/molecular/`, with 99 glossary entries in total. All pages are formula-checked against the scans. Use the book's terms («ступені вільності», «адіабатний», «Максвелла»). Open question: does МКР question 30 «Рідини» include surface tension (§19.3–19.4)? Ask the user.

**Механіка (МКР №1)**: 44 questions, [wiki/syllabi/mechanics.md](wiki/syllabi/mechanics.md), т. 1 ch. 1–10 (pp. 3–245), taken on 2026-12-17. The syllabus is mapped to §§ and pages (22 topic pages planned, in `wiki/topics/mechanics/`). **All 22 pages are written and formula-checked** (questions 1–44; 2026-12-17 to 2026-12-23), with a uk mirror. **After mechanics: A7 quick-reference cards**, one per topic (main formula with a short origin note, book pages, illustration if needed, meaning of symbols, short definitions), 8 per A4 sheet with cut marks. Workflow the user asked for (2026-12-23): build one card at a time, run fact-check and sanity-check agents on it, then the next; render an A4 sheet as soon as 8 cards exist, so work survives context limits. **Page order = syllabus order** (by first question, like electrostatics; decided 2026-12-19): file names sort into it, nav and the PDF follow it; merged names use `-` for consecutive and `,` for non-consecutive questions. Thematic groups and naming are in §4 of the syllabus. The photo marks (✓ at 4, 10, 22, 41; dots at 3, 17, 39) have no known meaning, and questions 32 and 36 are worded identically: ask the user before relying on either. Mechanics will need its own calculus sidekicks (derivative as velocity, integral as work, vectors) in `demos/math/`; not planned yet.

## Demos: applied calculus sidekicks

Calculus is the user's gap (linear algebra is fine). Sidekick demos in `demos/math/` follow the physics topics, starting with molecular physics/thermodynamics; they are not a calculus course. The pitch, rules and per-topic roadmap are in [demos/math/PITCH.md](demos/math/PITCH.md). Rule: a physics topic does not use a calculus object before its sidekick exists. Update the roadmap status there when a sidekick lands. Landed: `t03-06-partial-derivatives.html` (topics 3–6: ∂, total differential, mixed partials, (∂U/∂T)_V), linked as a prerequisite from `grad-div-rot.html` and `first-law-3d.html`. Next in the roadmap: averages (topics 2, 20–21), exact vs inexact differential (6, 11); take it up when the user says so.

## Quick-reference cards

A7 landscape (105 × 74,25 mm), 8 per A4 (2 × 4, edge to edge, grey cut lines), Ukrainian, one per topic page, same order as the book (mechanics → molecular → electrostatics). Content (user's spec): main formula with a short "Звідки" note if needed, book §/pages in the header, a TikZ sketch if useful, symbol meanings with units, short definitions; book misprints as a grey ⚠ line. Body 6,4 pt; `make.sh preview` prints CARD-OK/CARD-OVERFULL (content must fit 191 pt). Workflow per card: write from the verified uk page → preview → fact-check agent (glossary-validator against the scans) + sanity-check agent (general-purpose, looks at the PNG) → apply fixes → next card. After every 8th card: `make.sh sheets`, look at the sheet, rsync to orca and ravioli.

## Backlog (do not start until the user says so)

1. Fill the glossary for electrostatics topics 02–23. Only topic 1 has entries so far.
2. т. 2 ch. 3–14 (magnetism, induction, waves): mapped in `wiki/sources/kucheruk2.md`, not studied.
3. т. 3 (optics, quantum): mapped only, no syllabus yet.

When the user takes on a backlog item, move it to "Scope: now", update this file and log it.
