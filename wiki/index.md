---
type: index
updated: 2026-10-25
---
# Physics wiki — index

A study wiki for the general physics course: handwritten lecture notes built from the Кучерук textbook. Read this page first. The conventions are in [`CLAUDE.md`](../CLAUDE.md) and the history is in [log](log.md).

**Now:** [Електростатика + постійний струм](syllabi/electrostatics.md) (23 questions, all pages formula-checked) · [МКР №2 Молекулярна фізика](syllabi/mkr2-molecular.md) (**all 23 pages written, all formula-checked**) · [МКР №1 Механіка](syllabi/mechanics.md) (**44 questions → 22 pages; blocks A–B written, 8 pages, formula-checked**)

## Syllabi (assignments)
- [Електростатика + постійний струм](syllabi/electrostatics.md): 23 questions → topic pages, with status. 🟢 now
- [МКР №2 Молекулярна фізика та термодинаміка](syllabi/mkr2-molecular.md): 30 questions → 23 pages, § and pages of т. 1 ч. II, terminology differences, study order. 🟢 written
- [МКР №1 Механіка](syllabi/mechanics.md): 44 questions → 22 planned pages, § and pages of т. 1 ч. I (ch. 1–10), notes from the photo, terminology, page order. ✅ all 22 pages written (questions 1–44)

## Topics, Електростатика (т. 2, розд. 1) — `topics/electrostatics/`
- [01 Електричний заряд та його властивості](topics/electrostatics/01_Електричний_заряд.md): two kinds, quantization, invariance, conservation, ρ/σ/τ. ✅
- [02 Закон Кулона. Диполь в неоднорідному полі](topics/electrostatics/02_Закон_Кулона_диполь_в_неоднорідному_полі.md): (1.6)–(1.10), ε, F = p ∂E/∂x ✅
- [03 Напруженість поля](topics/electrostatics/03_Напруженість_електричного_поля.md): E = F/q₀, point charge, superposition, field lines ✅
- [04 Потенціал](topics/electrostatics/04_Потенціал_електричного_поля.md): work is path-independent, φ, U, equipotentials ✅
- [05 Диполь в однорідному полі](topics/electrostatics/05_Диполь_в_однорідному_полі.md): p = ql, M = p×E, W = −p·E ✅
- [06 Потік E. Теорема Гаусса](topics/electrostatics/06_Потік_вектора_E_теорема_Гаусса.md): flux, solid angle, ∮E dS = q/ε₀ ✅
- [07 Дивергенція E](topics/electrostatics/07_Дивергенція_вектора_E.md): div E = ρ/ε₀, sources and sinks ✅
- [08 Зв'язок E і φ](topics/electrostatics/08_Звязок_напруженості_і_потенціалу.md): E = −grad φ, Poisson, Laplace ✅
- [09 Теорема Стокса](topics/electrostatics/09_Теорема_Стокса.md): circulation, rot, rot E = 0 ✅
- [10–12 Поля площини, двох площин, сфери](topics/electrostatics/10-12_Поля_площини_двох_площин_сфери.md): the Gauss recipe, σ/2ε₀, σ/ε₀, q/4πε₀r² ✅
- [13 Теорема Остроградського–Гаусса](topics/electrostatics/13_Теорема_Остроградського-Гаусса.md): ∮A dS = ∫div A dV ✅
- [14 Провідник у зовнішньому полі](topics/electrostatics/14_Провідник_у_зовнішньому_полі.md): E = 0 inside, induction, sharp points ✅
- [15 Конденсатори та ємність](topics/electrostatics/15_Конденсатори_ємність.md): C = q/U, flat, cylindrical, spherical ✅
- [16 З'єднання конденсаторів](topics/electrostatics/16_Зєднання_конденсаторів.md): parallel ΣC, series Σ1/C ✅
- [17 Енергія зарядженого провідника](topics/electrostatics/17_Енергія_зарядженого_провідника.md): W = ½Σqφ, q²/2C ✅
- [18 Енергія електростатичного поля](topics/electrostatics/18_Енергія_електростатичного_поля.md): w = εε₀E²/2, the energy is in the field ✅

## Topics, Постійний струм (т. 2, розд. 2)
- [19 Струм. Закони Ома](topics/electrostatics/19_Електричний_струм_закони_Ома.md): I = U/R, j = σE, I = ℰ/(R + r) ✅
- [20 Сила струму, густина, ЕРС](topics/electrostatics/20_Сила_струму_густина_ЕРС.md): I = dq/dt, j = nev, external forces, ℰ = A/q ✅
- [21 Опір. Потужність](topics/electrostatics/21_Поняття_опору_потужність.md): R = ρl/S, ρ(T), P, efficiency, R = r ✅
- [22 Правила Кірхгофа](topics/electrostatics/22_Правила_Кірхгофа.md): ΣI = 0, ΣIR = Σℰ ✅
- [23 Закон Джоуля–Ленца](topics/electrostatics/23_Закон_Джоуля-Ленца.md): Q = I²Rt, w = jE ✅

## Topics, Механіка (т. 1, ч. I) — `topics/mechanics/`
МКР №1: 44 questions on 22 planned pages, in **syllabus order** (by first question; see §4 of the [syllabus](syllabi/mechanics.md) for naming and thematic groups). ✅ = formulas checked against the scan.

- [01–03 Основи кінематики](topics/mechanics/01-03_Основи_кінематики.md): mechanics and its branches, material point, rigid body, radius vector, kinematic equations, displacement, velocity (1.1)–(1.8); misprint in (1.6). ✅
- [04 Прискорення](topics/mechanics/04_Прискорення.md): a = dv/dt, a_τ and a_n = v²/R, uniformly variable motion (1.9)–(1.20). ✅
- [05, 07 Додавання швидкостей · принцип відносності](topics/mechanics/05,07_Додавання_швидкостей_принцип_відносності.md): Galilean transformations, v = v′ + v₀, invariants, the principle; relativistic (9.17); misprint in (9.16). ✅
- [06 Закони Ньютона](topics/mechanics/06_Закони_Ньютона.md): limits of classical mechanics (2.1), inertial frames, dp/dt = F (2.7)–(2.10), impulse (2.11)–(2.16), action–reaction (2.18). ✅
- [08 Сила, маса, імпульс](topics/mechanics/08_Сила_маса_імпульс.md): inertia, comparing masses (2.3)–(2.4), density (2.5), momentum (2.6), force, Hooke, resultant (2.17). ✅
- [09 Закон збереження імпульсу](topics/mechanics/09_Закон_збереження_імпульсу.md): systems (2.19)–(2.23), centre of mass (2.32)–(2.35), grenade example, reduced mass. ✅
- [10–12 Робота, енергія, потужність](topics/mechanics/10-12_Робота_енергія_потужність.md): energy, work (3.1)–(3.8), power (3.9), kinetic energy (3.10)–(3.14), conservative forces, potential energy, −grad U (3.15)–(3.28); misprint in Example 3.1. ✅
- [13, 22, 25 Неінерціальні системи відліку](topics/mechanics/13,22,25_Неінерціальні_системи_відліку.md): transport and relative motion (8.1)–(8.17), Coriolis theorem, inertial forces (8.18)–(8.20), centrifugal and Coriolis forces, the rotating Earth, Foucault; misprints in (8.15) and the Foucault angle. ✅
- [14–16 Моменти сил](topics/mechanics/14-16_Моменти_сил.md): moment about a point (2.45)–(2.46), about an axis (2.49), the couple (4.35)–(4.39), equilibrium (4.40). ✅
- [17, 20 Динаміка обертального руху](topics/mechanics/17,20_Динаміка_обертального_руху.md): moment of inertia, Steiner, table of bodies, M_z = Iε, work and power, Iω²/2, plane motion (4.15)–(4.34), Example 4.4; misprints in Example 4.2 and on p. 101. ✅
- [18–19 Момент імпульсу](topics/mechanics/18-19_Момент_імпульсу.md): L = [rp], dL/dt = M, conservation, law of areas (2.43)–(2.56), L = Iω (4.25), Zhukovsky bench, collisions (3.34)–(3.39). ✅
- [21 Кутова швидкість і прискорення](topics/mechanics/21_Кутова_швидкість_і_прискорення.md): ω, ε, polar vs axial vectors, v = ωR, a_τ = εR, analogy table (1.21)–(1.36). ✅
- [23 Реактивний рух](topics/mechanics/23_Реактивний_рух.md): Meshchersky (2.42), thrust, Tsiolkovsky; the two meanings of dm. ✅
- [24, 29–31 Вільні осі. Гіроскоп](topics/mechanics/24,29-31_Вільні_осі_Гіроскоп.md): free rigid body (4.4)–(4.7), intrinsic angular momentum and the inertia tensor (4.8)–(4.13), principal axes (4.14), free axes and stability, gyroscope, gimbal, gyroscopic effect, precession (4.41), Example 4.5; misprints in (4.10) and (4.13). ✅
- [26–28 Гравітаційне поле](topics/mechanics/26-28_Гравітаційне_поле.md): law of gravitation (6.8)–(6.12), γ, inertial vs gravitational mass (6.13)–(6.14), field strength (6.15)–(6.18), Gauss (6.19)–(6.24), work and potential energy (6.25)–(6.31), potential, G = −grad φ (6.32)–(6.36); book error on p. 140 (grad φ), Example 6.3 approximation. ✅
- [32, 35, 36 Маятники](topics/mechanics/32,35,36_Маятники.md): simple pendulum (10.25)–(10.28), physical pendulum (10.29)–(10.32), reduced length and centre of oscillation (10.33)–(10.34), torsion pendulum, the tunnel through the Earth (84 хв); question 36 = 32 for now. ✅
- [33 Космічні швидкості](topics/mechanics/33_Космічні_швидкості.md): central field, effective U(r), finite/infinite motion (6.37)–(6.41), trajectories (6.42)–(6.43), v₁ (6.44)–(6.45), v₂ (6.46), third cosmic speed, geostationary orbit; slips on pp. 145–146. ✅
- [34, 39 Коливання: загальне, гармонічні](topics/mechanics/34,39_Коливання_загальне_гармонічні.md): oscillations, linear systems, harmonic law (10.1)–(10.3), v, a, F = −kx (10.4)–(10.10), free and natural oscillations, spring pendulum (10.11)–(10.14), complex form, oscillator and phase plane (10.22)–(10.24), spectrum. ✅
- [37–38 Складання коливань](topics/mechanics/37-38_Складання_коливань.md): rotating amplitude vector, same-direction addition (10.35)–(10.39), beats (10.40)–(10.43), Example 10.3, perpendicular oscillations (10.44)–(10.52), Lissajous figures, energy (10.53)–(10.55). ✅
- [40, 43 Згасаючі коливання. Добротність](topics/mechanics/40,43_Згасаючі_коливання_Добротність.md): resistance F = −bv, equation (10.56)–(10.58), energy and amplitude decay (10.59)–(10.64), ω = √(ω₀² − β²) (10.65)–(10.67), aperiodic motion, decrement, δ, τ (10.68)–(10.69), quality factor (10.70)–(10.71). ✅
- [41, 44 Вимушені коливання. Резонанс](topics/mechanics/41,44_Вимушені_коливання_Резонанс.md): driving force, equation (10.72)–(10.74), steady state A(ω), φ(ω) (10.75)–(10.81), resonance (10.82)–(10.83), resonance and phase curves, Q = A_рез/A₀, flutter, Tacoma, parametric resonance; Tacoma figures flagged. ✅
- [42 Енергія коливань](topics/mechanics/42_Енергія_коливань.md): E = W + U, W and U at 2ω, E = kA²/2 (10.15)–(10.20), averages (10.21); where energy reappears in § 10.6–10.9. ✅

## Topics, Молекулярна фізика (т. 1, ч. II) — `topics/molecular/`
All 30 МКР №2 questions on 23 pages, in study order. ✅ = formulas checked against the scan.

**A. Молекулярно-кінетична теорія**
- [02 Основне рівняння МКТ](topics/molecular/02_Основне_рівняння_МКТ.md): the ideal gas, p = ⅔n₀⟨ε⟩, temperature, ⟨ε⟩ = 3/2 kT. ✅
- [01 Закони ідеальних газів](topics/molecular/01_Закони_ідеальних_газів.md): Clapeyron–Mendeleev, the isoprocess laws, Avogadro. ✅
- [20–21 Ступені вільності · U ідеального газу](topics/molecular/20-21_Ступені_вільності_внутрішня_енергія_ідеального_газу.md): ½kT per degree of freedom, U = (i/2)RT. ✅

**B. Статистичні розподіли**
- [18 Розподіл Максвелла](topics/molecular/18_Розподіл_Максвелла.md): f(v), v_н, ⟨v⟩, v_кв, Stern's experiment. ✅
- [17, 19 Больцман, Максвелл–Больцман](topics/molecular/17,19_Розподіл_Больцмана_Максвелла-Больцмана.md): the barometric formula, n = n₀e^(−U/kT). ✅

**C. Явища переносу**
- [22 Довжина вільного пробігу](topics/molecular/22_Довжина_вільного_пробігу.md): ⟨l⟩ = 1/(√2πd²n₀), σ = πd². ✅
- [23–25 Дифузія, в'язкість, теплопровідність](topics/molecular/23-25_Явища_переносу.md): Fick, Newton, Fourier; D, η, λ. ✅

**D. Перший закон**
- [03 Внутрішня енергія ТД системи](topics/molecular/03_Внутрішня_енергія_ТД_системи.md): a function of state, ∮dU = 0. ✅
- [04 Теплота, робота, теплоємність](topics/molecular/04_Теплота_робота_теплоємність.md): d'A = p dV, functions of the process, C, c. ✅
- [06 Перший закон ТД](topics/molecular/06_Перший_закон_ТД.md): dU = d'Q − d'A (⚠️ a sign mistake in the book). ✅
- [05 Теплоємність ідеальних газів](topics/molecular/05_Теплоємність_ідеальних_газів.md): Mayer, γ, C_V(T) steps, quantum. ✅

**E. Процеси**
- [07–09 Ізопроцеси](topics/molecular/07-09_Ізопроцеси.md): A, Q, ΔU for each; polytropic. ✅
- [10 Адіабатний процес](topics/molecular/10_Адіабатний_процес.md): Poisson pV^γ, adiabat vs isotherm. ✅

**F. Цикли, II і III закони**
- [11 Колові процеси](topics/molecular/11_Колові_процеси.md): reversible and irreversible, direct and reverse cycles. ✅
- [12–13 Цикл Карно](topics/molecular/12-13_Цикл_Карно.md): η = 1 − T₂/T₁, refrigerator, heat pump. ✅
- [16 Другий закон ТД](topics/molecular/16_Другий_закон_ТД.md): Clausius, Thomson, Ostwald, Carnot's theorem, ∮d'Q/T ≤ 0. ✅
- [14 Ентропія](topics/molecular/14_Ентропія.md): dS = d'Q/T, dS ≥ 0, S = k ln w. ✅
- [15 Теорема Нернста](topics/molecular/15_Теорема_Нернста.md): S → 0, 0 К can't be reached. ✅

**G. Реальні гази**
- [26 Реальний газ](topics/molecular/26_Реальний_газ.md): own volume, attraction, van der Waals forces. ✅
- [27 Рівняння Ван-дер-Ваальса](topics/molecular/27_Рівняння_Ван-дер-Ваальса.md): (p + a/V²)(V − b) = RT, isotherms, critical state. ✅

**H. Конденсовані стани**
- [28 Класифікація кристалів](topics/molecular/28_Класифікація_кристалів.md): 7 syngonies, 14 Bravais lattices, types of bond. ✅
- [29 Дефекти в кристалах](topics/molecular/29_Дефекти_в_кристалах.md): point, line, planar, volume; Burgers vector. ✅
- [30 Рідини](topics/molecular/30_Рідини.md): short-range order, Frenkel, transport in liquids. ✅

## Concepts (cross-topic)
- [Інтегральна ↔ диференціальна форма](concepts/integral-vs-differential.md): Gauss/div, Stokes/rot, continuity, Ohm, Joule
- [Принцип суперпозиції](concepts/superposition.md): F, E, φ, two plates, dipole
- [Процеси в ідеальному газі: одна таблиця](concepts/isoprocesses-table.md): A, Q, ΔU, C, n for 5 processes. The best МКР cheat sheet
- [Явища переносу: один закон](concepts/transport-phenomena.md): flux = −coefficient × gradient; D, η, λ, and Ohm
- [Позначення, знаки й одиниці](concepts/notation.md): letters with several meanings, book vs English notation, sign conventions, units (incl. aviation). Read before using other sources

## Sources
- [т. 1 Механіка. Молекулярна фізика і термодинаміка](sources/kucheruk1.md): chapter map + § table for ch. 14–19 → МКР questions
- [т. 2 Електрика і магнетизм](sources/kucheruk2.md): § table for chapters 1–2 → topics; chapters 3–14 backlog
- [т. 3 Оптика. Квантова фізика](sources/kucheruk3.md): chapter map

## Reference
- [Glossary](glossary.md): exact Ukrainian terms with formulas, EN equivalents and page refs (electrostatics topic 1; molecular physics, all blocks)
- [Log](log.md): what was done and when
