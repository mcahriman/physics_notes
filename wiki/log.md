# Log

Append-only. One entry per operation, newest at the bottom. Header format: `## [YYYY-MM-DD] <op> | <subject>`, where op ∈ {setup, ocr, ingest, topic, glossary, verify, query, lint, scope}.
Quick view: `grep "^## \[" wiki/log.md | tail -10`

## [2026-10-25] setup | Project started
- Sources: Кучерук т. 1, 2 (later т. 3) scans in `Books/raw/`. Syllabi in `Assignments/Lecture notest/`.
- Assessment: т. 2 §1.1 is genuinely hard to take notes from. The properties of charge are spread across pp. 14–21 among history and digressions, and the book never lists them.

## [2026-10-25] ocr | All three volumes
- Tesseract `ukr+eng`, spreads split into L/R. Runs on host `orca` in docker `physics-ocr`, because the laptop overheated.
- т. 1: 538 pages, т. 2: 458, т. 3: 522. Printed page p → spread ⌊p/2⌋ + 1 in every volume.
- Found that т. 1 part II = Молекулярна фізика і термодинаміка, the source for МКР №2.

## [2026-10-25] topic | 01 Електричний заряд
- Skeleton plus 15 glossary entries. Formulas (1.1)–(1.5), e, mₑ, r₀ checked against the scan.

## [2026-10-25] topic | 02–23 Електростатика + постійний струм
- Skeletons for all remaining syllabus questions (10–12 merged into one page). Built from the OCR of §1.2–1.14, 1.25–1.26, 2.1–2.6.
- ⚠️ Formulas not yet checked against scans (frontmatter `formulas_checked: false`).

## [2026-10-25] setup | Wiki created (Karpathy LLM-wiki pattern)
- Moved `Notes/` → `wiki/topics/` and `Glossary.md` → `wiki/glossary.md`. Added the index, the log, source maps for т. 1–3, syllabus pages and 2 concept pages.
- Schema: `CLAUDE.md`. Navigation skill: `.claude/skills/physics-wiki/`.

## [2026-10-25] scope | МКР №2 Молекулярна фізика: plan
- The user took the item from the backlog. Mapped all 30 questions to § and pages of т. 1 ch. 14–19, using section headings found in the OCR.
- 30 questions → 22 planned pages (merged: 7–9, 12–13, 17+19, 20–21, 23–25). Study order in blocks A–H. Skip list.
- Terminology differences: «ступені вільності» (not «свободи»), «адіабатний», «Максвелла», «Ван-дер-Ваальса».
- Added the § table for ch. 14–19 to `sources/kucheruk1.md`.

## [2026-10-25] setup | Topics split into per-syllabus folders
- `wiki/topics/*.md` → `wiki/topics/electrostatics/`; `wiki/topics/molecular/` created. All links rewritten; link check: 0 broken.

## [2026-10-25] topic | МКР №2 block A: 02, 01, 20–21
- Pages written in `topics/molecular/` from т. 1 §14.2–14.4, §14.6–14.7, §16.2 (pp. 375–377), §16.5 (pp. 390–392).
- Formulas checked against the scan at write time: (14.5), (14.6), (14.8)–(14.10), (14.14)–(14.18), (16.3), (16.4), (16.46), C_V values. The isoprocess laws (14.22)–(14.31) come from clear OCR.
- 21 glossary entries added (section 3, block A).
- Notes: the book doesn't name the isochoric law after Charles. The book uses both «рівного» and «рівномірного розподілу» (pp. 377, 392).

## [2026-10-25] topic | МКР №2 blocks B–H: all remaining pages
- 19 pages in `topics/molecular/`: 18, 17+19, 22, 23–25, 03, 04, 06, 05, 07–09, 10, 11, 12–13, 16, 14, 15, 26, 27, 28, 29, 30. All 30 questions are now covered on 22 pages.
- Formulas checked against the scan at write time on 17/22 pages. Not checked: 11, 15, 26, 28, 29, 30 (taken from clear OCR; those pages carry `formulas_checked: false`). Table 18.4 (syngonies) in particular needs a scan check.
- New concept pages: `isoprocesses-table`, `transport-phenomena`.
- 63 glossary entries for blocks B–H (99 in total).
- Findings worth knowing:
  - The book's (16.10) text calls d'A the work «над системою». This contradicts its own sign convention (p. 378); the page explains it.
  - The book never says «необернений цикл»; it uses прямий / обернений.
  - The reverse-Carnot ε = T₂/(T₁−T₂) is derived on the page, not quoted from the book.
  - Question 30 «Рідини» was handwritten on the sheet, so its scope is unclear. §19.3–19.4 (surface tension, capillarity) are not covered yet.

## [2026-10-25] proofread | pre-PDF proofreading of topics, concepts, glossary, syllabi, index
- Page count fixed: the molecular section has 23 pages, not 22 (index, syllabus, CLAUDE.md).
- Checked against the scan: т. 1 pp. 335–336, 394, 412, 448, 454–455, 463, 466; т. 2 pp. 23, 25, 33, 35, 43, 47–48, 52, 102, 113, 121, 123.
- Formula fixes: T_пост ≪ T_оберт ≪ T_колив (05); (2.20) is ρ = ρ₀αT (21); τ = Ae^{ΔW/kT} (19.1) and oscillation period 10⁻¹² с (30); n_в, W_в notation in (18.4) (29); the 6-molecule example is in the text on p. 412, not on рис. 16.15 (14); v_кв ratio notation (18).
- The book's (14.73) is misprinted (dh inside the exponent); flagged on 17,19.
- Table 18.4 (28) and the σ exponents (21) confirmed against the scan; quote «у вакуумі» fixed (06); syllabus notation ⟨l⟩/λ aligned with the pages.
- Small wording, unit-letter (Cyrillic А, К) and link fixes; link check: 0 broken.

## [2026-10-25] setup | PDF book
- `Book/build.py` (wiki → LuaLaTeX) and `Book/make.sh` (compiles on orca in docker `physics-tex`). Output: `Book/physics-notes.pdf`, 103 pages: both parts, 4 concept appendices, glossary.
- Opus proofreading pass over the wiki before the build (see the `proofread` entry). A Sonnet pass over the PDF found no must-fix defects. Fixed after it: stray rules, plain-text subscripts, long running headers, an orphaned heading.
- Known cosmetic issues: the ASCII layout boxes have ragged right edges (hand-drawn in the source), and the 9-column process table is cramped.

## [2026-10-25] verify | Scan check of all remaining pages
- Electrostatics 02–23: every formula checked against т. 2 pp. 21–131. Molecular 11, 15, 26, 28, 29, 30: checked against т. 1 pp. 397–399, 414–415, 419–421, 446–448, 453–456, 462–467. All 44 topic pages now have `formulas_checked: true`.
- Two **misprints in the book**, flagged on the pages (the wiki forms are correct):
  - (1.37), p. 40: printed E = η/(4πε₀r), should be η/(2πε₀r) (page 10–12);
  - (1.60), p. 51: printed φ₁ − φ₂ = −∫E dl, which contradicts (1.53) and (1.59) (page 08).
- Wiki fix: page 23, w = ρj² is (2.48) and w = σE² is (2.49); they were both labelled (2.49).
- Index, both syllabus status tables and CLAUDE.md updated.

## [2026-10-25] setup | Ukrainian-first edition
- `wiki-uk/`: all 44 topic pages, 4 concepts, both syllabi and the glossary translated into Ukrainian. English equivalents of key terms are kept as «(англ. …)», and the glossary uses «(англ.)». Formulas, eq. numbers, page refs and quotes are unchanged.
- `Book/build.py uk` / `Book/make.sh uk` → `Book/physics-notes-uk.pdf` (103 pages, 0 errors, 0 missing glyphs).
- New agent `translation-proofreader` (`.claude/agents/`) checks `wiki-uk/` against `wiki/`.

## [2026-10-26] fix | 02 Диполь у неоднорідному полі — (1.26)
- (1.26) was written as $F = p\,\partial E/\partial x$, which is not the book's form. Replaced it with the book's derivation $F = q\frac{dE}{dx}l$ (с. 35, checked against the scan), with $p\,dE/dx$ marked as our shorthand.
- Flagged a book inconsistency: the F₁/F₂ labels in the text vs рис. 1.14. Mirrored in wiki-uk/.

## [2026-10-26] fix | 03 Напруженість — (1.12)
- The scalar form $E = q/(4\pi\varepsilon_0 r^2)$ is not on p. 28; the book gives only the vector form. Marked the scalar form as our shorthand and added where (1.12) comes from: (1.8) ÷ q₀ via (1.11). Mirrored in wiki-uk/.

## [2026-10-26] schema | Addendum section for our own additions
- New convention: book blocks hold only what the book prints. Our shorthand goes to `## Addendum (not in the book)` / `## Доповнення (не з книги)` at the bottom of the page. Recorded in CLAUDE.md and the skill template.
- Moved $F = p\,dE/dx$ (02) and $E = q/(4\pi\varepsilon_0 r^2)$ (03) there, in wiki/ and wiki-uk/.

## [2026-10-26] lint | Formulas vs scans, all 44 topic pages; book content vs our additions
- Re-checked every formula and claim in the book blocks against the scans (т. 1 and т. 2). Fixes, mirrored in wiki-uk/:
  - 01: quantization is Δq = n|e| (с. 18), also in the glossary. 02: (1.9) wording; ε₀ = 8,854·10⁻¹². 04: (1.53)/(1.54) as printed (U, not W); the U/q₀ definition quoted. 05: (1.25) as printed [p·E]; W vs U; (1.66) uses α. 07: (1.38) as printed. 15: capacitor formulas as in Examples 1.2–1.3 (vacuum first, η). 17: (1.133) is $W_п = ½CΔφ²$. 18: $W_п$, (1.136) = ½ED. 20: $v_д$, ℰ = A/q. 21: $P_{дж}$. 23: (2.50) jE.
  - Molecular 01: R = 8,31451, (14.17) pV = νRT. 07–09: polytropic C = ±∞ (T), n → ∞ (V). 12–13: ε for reverse Carnot moved to addendum. 14: (16.81)–(16.83) are strict > and = (book has no ≥), Example 16.5 as printed, I/Z for enthalpy and Gibbs; glossary entry fixed. 17,19: ISA lapse rate printed 5,6 К/км vs 6,5 (digits swapped), aerospace facts from с. 334. 22: (15.3) is d = d₀√(1 + C/T). 23–25: (15.29)–(15.30) as printed. 27: reduced temperature θ (17.17)–(17.18). 28: (18.1) r_mnp; Fe in both lattice lists. 30: (19.2)–(19.4) as printed.
- Our own shorthand, derivations and summaries moved out of book blocks into `## Addendum (not in the book)` at the page bottom; summary tables labelled "our summary". Convention notes (notation, signs, units) added to the addenda.
- New concept page [Позначення, знаки й одиниці](concepts/notation.md), also in the book appendix (build.py CONCEPTS).

## [2026-10-29] backlog | demo of partial derivatives
- Added to the backlog in CLAUDE.md: an interactive demo of partial derivatives, as a prerequisite for every demo that uses ∂ (rule from the user: no physics with ∂ before a demo of ∂).
- New demo `demos/electrostatics/grad-div-rot.html` (grad, div, rot, Stokes, rot grad = 0, ∇²φ, nabla; topics 07–09 of electrostatics). Added to `demos/index.html`.

## [2026-10-29] demos | separate math section
- The math behind the processes (grad, div, rot, nabla, later partial derivatives) gets its own demo section: `demos/math/`, with its own block «Математика до фізики» in `demos/index.html`. `grad-div-rot.html` moved there from `demos/electrostatics/`.

## [2026-10-29] demos | applied-calculus sidekick track pitched
- New `demos/math/PITCH.md`: calculus helpers that follow the physics topics (not a calculus course), starting with molecular physics/thermodynamics; roadmap by topic; first sidekick planned = partial derivatives for topics 3–6 (backlog item 4 in CLAUDE.md). CLAUDE.md references the pitch.

## [2026-10-29] demos | first sidekick: partial derivatives
- New `demos/math/t03-06-partial-derivatives.html` (5 steps: ∂φ/∂x, ∂φ/∂y from the difference quotient with a Δ slider, total differential, mixed partials, (∂U/∂T)_V for ideal gas and van der Waals). Linked from `grad-div-rot.html` (prerequisite) and `first-law-3d.html`; added to `demos/index.html`, whose math block is now «Прикладний аналіз — помічники до тем». CLAUDE.md backlog item 4 done and removed; PITCH.md roadmap row marked ✅.

## [2026-12-17] scope | mechanics (т. 1, part I) taken from the backlog
- Moved from the backlog to "Scope: now" in CLAUDE.md. Source map `wiki/sources/kucheruk1.md` status changed to "in scope, syllabus pending".
- No syllabus exists yet (`Assignments/Lecture notest/` has only electrostatics and molecular), so no topic pages were created. Waiting for the user's syllabus or a go-ahead to draft one from the book's chapter list.

## [2026-12-17] syllabus | МКР №1 Механіка (44 questions)
- The user supplied the syllabus as a photo («Питання до МКР №1»). New page [mechanics](syllabi/mechanics.md): the 44 questions copied as written, each mapped to a § and printed pages of т. 1 ч. I from the book's table of contents (spread 265L–266L) and the body headings; 22 topic pages planned by merging questions that share a derivation. No topic pages written yet.
- Photo notes recorded: handwritten «зіткнення двох тіл» at question 19 (→ § 3.7); unexplained marks at 4, 10, 22, 41 (tick-like) and 3, 17, 39 (dots); questions 32 and 36 are identical.
- Terminology differences noted (пара сил, вільні осі обертання, відцентрова сила інерції, неінерціальні). Items marked "≈" or "check" still need a scan check. Q42 (energy of oscillations) is inferred (§ 10.2, also pp. 224, 233).
- Updated: `wiki/index.md`, `wiki/sources/kucheruk1.md` (part I status), CLAUDE.md "Scope: now". Orca is not running at the moment, so the PDF book (`Book/make.sh`) was not rebuilt; the mechanics syllabus is not in the book yet.

## [2026-12-17] topic | Механіка, block A (kinematics): 01–03, 04, 21, 05+07
- New pages in `wiki/topics/mechanics/`: [01–03 Основи кінематики](topics/mechanics/01-03_Основи_кінематики.md), [04 Прискорення](topics/mechanics/04_Прискорення.md), [21 Кутова швидкість і прискорення](topics/mechanics/21_Кутова_швидкість_і_прискорення.md), [05, 07 Додавання швидкостей, принцип відносності](topics/mechanics/05,07_Додавання_швидкостей_принцип_відносності.md). All formulas checked against the scans (т. 1, с. 3–28, 49–51, 197–198). Our own notes are in the addenda.
- Book misprints flagged: (1.6) integrates $\vec r$ instead of $\vec v$ (с. 17); (9.16) y, z components have $\sqrt{1 - v_0^2c^2}$ for $\sqrt{1 - v_0^2/c^2}$ (с. 198).
- Glossary: new section «4. Механіка», block A (22 entries), in both languages. Also fixed (18.1) to $\vec r_{mnp}$ in both glossaries.
- Syllabus: block A rows linked and marked ✅; § 2.6 is с. 49–51 (not 49–52). New `wiki-uk/syllabi/mechanics.md` and `wiki-uk/topics/mechanics/` (Ukrainian mirror), so the uk book gets the mechanics part.

## [2026-12-19] topic | Механіка, block B (dynamics): 06, 08, 09, 23
- New pages: [06 Закони Ньютона](topics/mechanics/06_Закони_Ньютона.md), [08 Сила, маса, імпульс](topics/mechanics/08_Сила_маса_імпульс.md), [09 Закон збереження імпульсу](topics/mechanics/09_Закон_збереження_імпульсу.md), [23 Реактивний рух](topics/mechanics/23_Реактивний_рух.md), with uk mirrors. All formulas checked against the scans (т. 1, с. 32–57): (2.1)–(2.23), (2.32)–(2.42), Tsiolkovsky.
- Noted: in § 2.8 the book uses dm first for the ejected mass, then for the change of the rocket's mass (addendum on 23); a minor slip on p. 35 (6,14·10⁻³ for 2π·10⁻³ = 6,28·10⁻³). Example 2.2 numbers re-computed and correct.
- Glossary: «4. Механіка», block B (21 entries), both languages. Syllabus rows 6, 8, 9, 23 linked and ✅; index, CLAUDE.md scope updated.

## [2026-12-19] lint | Mechanics structure: switched to syllabus order
- Sanity check against electrostatics: pages were uniform, but three orders disagreed (syllabus numbers, study blocks A–F used by nav and the PDF, and the file list). The user chose syllabus order, like electrostatics.
- Now: pages sorted by first question number (01-03, 04, 05,07, 06, 08, 09, 10-12, 13,22,25, … 21, 23, … 42); file-name sort = nav = PDF (`Book/build.py` uses a plain sort). Nav lines rebuilt, with "(not written yet)" for missing neighbours; "Block X, page n of m" removed from intros (en, uk); syllabus §4 now explains page order, the `-`/`,` naming and thematic groups (en, uk); glossary sub-headings renamed to Кінематика / Динаміка; index lists pages in syllabus order with ⬜ for unwritten ones; CLAUDE.md records the rule.
- Fixed a stale nav link (05,07 → 06).

## [2026-12-19] topic | Механіка: 10-12, 13,22,25, 14-16, 17,20, 18-19
- New pages (en + uk): [10–12 Робота, енергія, потужність](topics/mechanics/10-12_Робота_енергія_потужність.md) (§ 3.1–3.4), [13, 22, 25 Неінерціальні системи відліку](topics/mechanics/13,22,25_Неінерціальні_системи_відліку.md) (§ 8.1–8.4), [14–16 Моменти сил](topics/mechanics/14-16_Моменти_сил.md) (§ 2.9, 4.3, 4.5), [17, 20 Динаміка обертального руху](topics/mechanics/17,20_Динаміка_обертального_руху.md) (§ 4.2–4.4), [18–19 Момент імпульсу](topics/mechanics/18-19_Момент_імпульсу.md) (§ 2.9, 4.3, 3.7). All formulas checked against the scans. Nav chain now runs 01-03 → 23.
- Book misprints flagged: Example 3.1 (v₁ for v′); (8.15) prints a₀ for a_e (с. 180); Foucault turn 2π sin α for 2π sin φ (с. 187); Example 4.2 cites (4.1) for (4.17) and prints the limit R² for R₂ (с. 96); p. 101 cites (1.39) for (4.4).
- Noted for 24,29-31: «головні осі» defined on p. 91; (4.10) prints L^c_zx for I^c_zx; (4.13) third equation prints dL_x/dt for dL_z/dt.
- Glossary «4. Механіка»: three new groups (work and energy 8, non-inertial frames 8, rotation 15 entries), both languages. Syllabus rows 10–20, 22, 25 linked and ✅ (24 of 44 questions); index, CLAUDE.md scope updated.
- Checks: translation-proofreader made 30 small fixes in wiki-uk/ (quotes, glosses, style) and found no errors in wiki/. glossary-validator: fixed 7 page refs (E = W + U с. 73; (4.22) с. 96–97; (2.48) с. 59; inelastic collision с. 81, 83–84; central field с. 68–69; v_e с. 179; Coriolis force с. 181, 184); «плече» and M = rF sin α are not printed for the moment of a force, so they moved from block [A] of 14-16 and its glossary entry to the addendum. New misprint: the weight on p. 185 is printed $\vec P = \vec P_з + m[\vec\omega[\vec\omega\vec r']]$; by F_вц = −m[ω[ωr′]] (p. 183) the sign is minus. Flagged on 13,22,25 and in the glossary.

## [2026-12-22] topic | Механіка: 24,29-31 Вільні осі. Гіроскоп
- New page (en + uk): [24, 29–31 Вільні осі. Гіроскоп](topics/mechanics/24,29-31_Вільні_осі_Гіроскоп.md), from § 4.1 (pp. 86–90), § 4.2 (p. 91, principal axes) and § 4.6 (pp. 105–110). (4.4)–(4.14), (4.41) and Example 4.5 checked against the scans. Nav: 23 → 24,29-31 → 26–28 (not written).
- Book misprints flagged on the page: (4.10) third line prints L^c_zx for I^c_zx (p. 89); (4.13) third equation prints dL_x/dt for dL_z/dt (p. 90).
- Addendum: inertia tensor as a symmetric matrix (principal axes = eigenvectors), intermediate-axis theorem, Explorer 1, propeller gyroscopic torque, gimbals and control-moment gyroscopes.
- Glossary «4. Механіка»: new group «Вільні осі, гіроскоп» (10 entries), both languages. Syllabus rows 24, 29–31 linked and ✅ (28 of 44 questions); index and CLAUDE.md scope updated.
- Checks: translation-proofreader made 5 small fixes in wiki-uk/. glossary-validator: «карданів підвіс» → «кардановий підвіс» (the book's form, с. 106; also on both pages), added «центр карданового підвісу», precession entry now carries the book's definitions and symbols (с. 107–108), (4.11) ref → с. 90. Syllabus: the «головні осі» terminology row resolved (с. 91); rows 30–31 page ranges aligned with the page.
