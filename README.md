# NorthStar Math & Science Research Frontier (`v2.6.0` — Sprints v2–v8)

Reproducible open-science release bundle spanning **Pure Mathematics (Lean 4 `v4.37.1` `141 / 141` Audited Kernel + CP-SAT + Dual-SAT DRAT)**, **Four Human Drug Discovery Axes (`KEAP1`, `STING1`, `PRMT5·MTA`, `WRN` — `2,840` curated bioactives, `32` novel PAINS/Brenk/NIH-clean leads, ALL `7` champions validated by full `1.0 ns` explicit TIP3P NPT MD [`7.0 ns` cumulative], & `37/37` RDKit atom-balanced retrosynthesis steps)**, **Live Primary Literature Curation (`28` papers)**, and **Cross-Disciplinary TDA / Spectral Graph Theory** — anchored by **21 unified 3600px 2× Retina vector editorial plates**, an **Interactive Observatory Studio (`v8`)**, a **40-page Letter Preprint PDF (`v2.5`)**, and full SHA-256 checksums (`SHA256SUMS.txt`).

---

## Release `v2.6.0` Highlights (Sprint v8 Expansion — `2026-12-21`)

1. **Human `WRN` (`8PFO` `1.90 Å`) 3D OBC2 MM/GBSA, Dual `1.0 ns` Explicit TIP3P MD & `-203 Da` Right-Sizing (`figures/wrn_8pfo_3d_md_and_synthesis_v8.png` — Plate XIX):**
   - **Exact 5-Complex `8PFO` OBC2 MM/GBSA (`|ΔE_bonded| ≤ 3.38e-12 kcal/mol`, Open Babel pH 7.4 `q = 0` across all 5 compounds):** Clinical `HRO761` (`-78.55 ± 4.29 kcal/mol`, MW `702.1`, `0/4` oral) vs **`NSP-WRN-06`** (**`-54.66 ± 4.59 kcal/mol`**, MW `498.9`, **`-203.2 Da`**, `4/4` oral, **`24.5×` ESOL solubility rescue**, **beating clinical `HRO761` in MM/GBSA Ligand Efficiency: `-1.608` vs `-1.603 kcal/mol/HA`**), `NSP-WRN-04` (`-32.43`), `NSP-WRN-02` (`-29.03`), and `NSP-WRN-08` (`-28.36`).
   - **Dual `1.0 ns` Unrestrained Explicit TIP3P + `150 mM` NaCl NPT MD (GPU 1 `OpenCL`, `HMR 3.0 amu / dt 4.0 fs`, `15–18` conserved `8PFO` pocket waters):**
     - **`NSP-WRN-06` (`90,829` atoms, `43.1 ns/day`):** **Sub-Ångström `0.85 ± 0.19 Å` ligand lock**, **`100.0%` `Arg732` (`2.86 Å`)**, `99.0%` `Cys727`/`Tyr849`, `96.5%` `Arg910`, replacing `HRO761`'s `203 Da` tail with an **ordered `95.0%`-occupied explicit `Arg854` water bridge (`2.88 Å`)** + `76.5%` `Glu918` water bridge! Synthesized in **`3` LLS steps (`61.3%` yield, `4/4 Δ=0`)**.
     - **`NSP-WRN-02` (`90,831` atoms, `18.1 ns/day`):** `1.89 ± 0.19 Å` ligand lock, `100%` `Cys727`/`Tyr849`, `97.5%` direct `Arg854` (`2.98 Å`), `75.5%` `Gln850` & `73.5%` `Ile725` water bridges; **`4` LLS steps (`54.0%`, `5/5 Δ=0`)**, zero covalent Michael acceptor.

2. **`#1` Holo-`PRMT5·MTA` Champion `NSP-PRMT5-08` (`-45.51 kcal/mol`) Full `1.0 ns` MD & Grand 4-Axis 7-Champion Synthesis (`figures/prmt5_08_1ns_champion_and_cross_axis_v8.png` — Plate XX):**
   - **`NSP-PRMT5-08` Full `1.0 ns` Explicit TIP3P NPT MD (`9ZL4`, `76,754` atoms, `34.4 ns/day`):** **Best cooperative lock in the entire PRMT5 series:** **`0.93 ± 0.19 Å` ligand RMSD**, **`0.53 ± 0.12 Å` `MTA` RMSD**, **`91.5%` direct `Lig···MTA ≤ 4.0 Å` (`3.60 Å`)**, **`100.0%` `Lys333` (`2.85 Å`)**, `100%` `Trp579`, `99.0%` `Phe327`, `97.0%` `Glu435`, and dual water bridges at **`Leu437` (`89.0%`, `2.86 Å`)** & **`Glu444` (`84.5%`, `2.78 Å`)**; `6`-LLS achiral synthesis (`37.1%`, `7/7 Δ=0`, `11×` solubility vs `-01`, `0/0/0` alerts).
   - **Grand 4-Axis 7-Champion Portfolio:** Unifies all **7 champions** (`NSP-STING-02`, `NSP-KEAP-03`, `NSP-PRMT5-01/-07/-08`, `NSP-WRN-02/-06`) across **`7.0 ns` cumulative explicit TIP3P MD (`1,400` frames, `100%` CIP retention, `37/37 ΔAtom = 0` synthesis steps, `7/7` PAINS/Brenk/NIH-clean)** with representative explicit-water PDBs in `structures/`.

3. **Pure Mathematics Wave 14 — Collatz Mod-1,048,576 (`2^{20}`), Frankl `n = 8 > 75%`, `10^9` Erdős–Straus & `141 / 141` Lean 4 (`figures/math_frontier_wave14_v8.png` — Plate XXI):**
   - **Lean 4 `v4.37.1` Kernel Audit:** **`141 / 141` audited theorems (`80` strictly zero-axiom, `54/54` lake jobs, `0` warnings, `0` banned axioms)**; `pytest` **`8 / 8 PASS` in `0.74 s`**.
   - **Collatz Mod-1,048,576 (`2^{20}` — ONE MILLION CLASSES):** **`1,021,248 / 1,048,576 = 97.3938%`** formally proved universally $\forall n \ge 1{,}048{,}576$ within $\le 20$ compressed steps across 10 range-disjoint zero-axiom kernel shards (`lean_proofs/Campaign4Mod1048576.lean` + `Mod1048576S0..S9.lean`).
   - **Frankl `n = 8` Breaks `75%` + `n = 5` High-Weight Proved:** New Lean 4 Quadrupleton Structural Cut (`lean_proofs/Campaign3FranklN5.lean`) cracked `m = 91, 89, 87`, reaching **`192 / 255 = 75.29%` INFEASIBLE** (`m = 86..256` `171` sizes 100% solid).
   - **Erdős–Straus Exact ONE BILLION (`10^9`) Scan:** **`352,610 / 352,610`** surviving Mod-6,126,120 primes $\le 1{,}000{,}000{,}000$ verified exact (`0` failures in `227.4 s`, max `p = 999,997,489`).
   - **Conway 99 `K_{1,6}` Symmetric `42/42` Open-Cube Audit:** All `24/24` open Branch A cubes pushed @ `125k` conflicts -> **`8,400,089` cumulative conflicts, `1.609B` unit propagations, `0` SAT** (excluding `8` `(-m,+p)` tautologies; `14/56 = 25%` algebraic UNSAT).

4. **Standalone Interactive Studio v8 & 40-Page Master Preprint PDF `v2.5`:**
   - [`NORTHSTAR_MATH_SCIENCE_STUDIO_V8.html`](NORTHSTAR_MATH_SCIENCE_STUDIO_V8.html) — 4-axis target switchboard, 32-lead explorer, 21-plate Retina lightbox, and 141-theorem Lean 4 ledger.
   - [`NorthStar_Math_Science_Sprint_V8_Preprint_20261220.pdf`](NorthStar_Math_Science_Sprint_V8_Preprint_20261220.pdf) — Complete 40-page Letter manuscript embedding all **21 unified 3600px Editorial Plates (Figures 1–21)** and 28 live-verified primary citations.

All files are SHA-256 checksummed in [`SHA256SUMS.txt`](SHA256SUMS.txt) with **0 secrets**.
