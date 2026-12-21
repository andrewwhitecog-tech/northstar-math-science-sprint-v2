# NorthStar Math & Science Research Frontier (`v2.5.0` — Sprints v2–v7)

Reproducible open-science release bundle spanning **Pure Mathematics (Lean 4 `v4.37.1` `133 / 133` Audited Kernel + CP-SAT + Dual-SAT DRAT)**, **Four Human Drug Discovery Axes (`KEAP1`, `STING1`, `PRMT5·MTA`, `WRN` — `2,840` curated bioactives, `32` novel PAINS/Brenk/NIH-clean leads, four `1.0 ns` explicit TIP3P NPT MD stress-tests, & RDKit atom-balanced asymmetric retrosynthesis)**, **Live Primary Literature Curation (`28` papers)**, and **Cross-Disciplinary TDA / Spectral Graph Theory** — anchored by **18 unified 3600px 2× Retina vector editorial plates**, an **Interactive Observatory Studio (`v7`)**, a **35-page Letter Preprint PDF (`v2.4`)**, and full SHA-256 checksums (`SHA256SUMS.txt`).

---

## Release `v2.5.0` Highlights (Sprint v7 Expansion — `2026-12-20`)

1. **`PRMT5·MTA` (`9ZL4`) 3D Holo OBC2 MM/GBSA, Dual `1.0 ns` Explicit TIP3P MD & Retrosynthesis (`figures/prmt5_mta_3d_md_and_synthesis_v7.png` — Plate XVI):**
   - **Exact 5-Complex Holo-`PRMT5·MTA` OBC2 MM/GBSA (`|ΔE_bonded| ≤ 2.56e-12 kcal/mol`, Open Babel pH 7.4 `q = 0` across all 6 compounds):** `#1 NSP-PRMT5-08` (**`-45.51 ± 6.37 kcal/mol`**, beating native `TNG456` `-39.55` by **`-5.96 kcal/mol`**); `#3 NSP-PRMT5-01` (`-38.34`, `#1` vdW **`-60.05 kcal/mol`**); `#4 NSP-PRMT5-07` (`-37.62`, **`#1` Ligand Efficiency `-1.50 kcal/mol/HA`** & **`#1` direct `Lig···MTA` OBC2 `-1.36 kcal/mol`, `2.8×` stronger than `TNG456`**).
   - **Dual `1.0 ns` (`1,000 ps`) Unrestrained Explicit TIP3P + `150 mM` NaCl NPT MD (GPU 1 `OpenCL` ONLY, `HMR 3.0 amu / dt 4.0 fs`, `18–29` conserved `9ZL4` crystal waters retained):**
     - **`NSP-PRMT5-01` (`1.65 nM`, `(4R)`, `76,769` atoms, `25.4 ns/day`):** Ligand `1.87 ± 0.27 Å`, `MTA 0.79 Å`, pocket Cα `0.58 Å`, **`200/200` `(4R)` CIP**, `Phe327` `100%`, `Trp579` `99.5%`, `Glu435` `86.5%`, and a **`99.5%`-occupied explicit `Glu444` water bridge (`2.77 Å`)**.
     - **`NSP-PRMT5-07` (`36.7 nM`, ONLY BOILED-Egg `BBB+`, `CNS MPO 5.21`, `76,754` atoms, `45.8 ns/day`):** Ultra-tight **`1.28 ± 0.25 Å`** ligand lock, `MTA 0.70 Å`, **`70.5%` direct `Lig···MTA ≤ 4.0 Å` (`3.85 Å`)**, and a **`78.5%` ordered `Glu444` water bridge (`2.90 Å`)** reconciling zero-HBD BBB permeability with catalytic pocket engagement.
   - **10/10 RDKit Atom-Balanced (`Δ=0`) Retrosynthesis:** `NSP-PRMT5-01` (`5` LLS, `46.6%` yield, `(R)`-Ellman `>96:4 dr`) & `NSP-PRMT5-07` (`4` linear steps, achiral, **`60.6%` overall yield**), `0/0/0` alerts across all 4 leads vs `TNG456` Brenk+NIH flags.

2. **Fourth Drug Discovery Axis — Human `WRN` Helicase MSI-H Synthetic Lethality (`Q14191` / `CHEMBL2146312` / `ENSG00000165392`; `figures/wrn_helicase_discovery_v7.png` — Plate XVII):**
   - **Live `ChEMBL_37` Full Pagination (`9,075` raw -> `N = 149` exact-`=` nM across `79` scaffolds):** Exposes public bRo5 liability (`10.1%` Ro5 = 0). 0%-overlap scaffold-split **Top-3 Tukey Tier A Ensemble Test $R^2 = 0.582$ ($r = 0.774$, $\rho = 0.720$)**; `1,061` MMPs & `2,008` SALI cliffs (max `42.5`; **`1,540×` `2-F → 2-F-4-CF3` tail cliff**).
   - **Translational Axis & Co-Crystals:** `7/7 (100%)` MSI-H/dMMR ClinicalTrials.gov trials (`983` planned patients across 6 clinical assets); Open Targets v4 recessive tolerance (`LOEUF 0.945`, `pLI ~0.00`, `PROTAC 4/4`); experimental crystals **`7GQU`** (`1.54 Å` covalent `VVD-133214`, `Cys727 SG-C7 = 1.820 Å`) and **`8PFO`** (`1.90 Å` non-covalent `HRO761`).
   - **8 Novel Strict `0`-Ro5 Leads (`NSP-WRN-01..08`):** 100% InChIKey-novel, 100% PAINS/Brenk/NIH-clean, right-sized **`MW 406–499 Da`** (`-73 to -203 Da` vs `HRO761`).

3. **Pure Mathematics Wave 13 — Lean 4 `133 / 133` Kernel Audit, Erdős–Straus Mod-6.12M, Collatz Mod-2¹⁸ & Frankl `n = 8` (`figures/math_frontier_wave13_v7.png` — Plate XVIII):**
   - **Lean 4 `v4.37.1` Kernel Audit:** **`133 / 133` audited theorems (`76` strictly zero-axiom, `38/38` lake jobs, `0` warnings, `0` banned axioms)**; `pytest` **`7 / 7 PASS` in `1.79 s`**.
   - **Erdős–Straus `17×` Master Lift (`lean_proofs/Campaign3Mod6126120.lean`):** 26 new Type-I/II progressions + prime `17` formally prove **`6,118,426 / 6,126,120 = 99.8744%`** (`-42.35%` density vs Mod-360,360) + exact `gmpy2` verification of **`94,393 / 94,393` surviving primes ≤ `250,000,000`** (`0` failures).
   - **Collatz Mod-262,144 (`2^{18}`, `lean_proofs/Campaign4Mod262144.lean` + `Mod262144S0..S3.lean`):** **`254,649 / 262,144 = 97.1409%`** universally proved $\forall n \ge 262,144$ within $\le 18$ compressed steps (0 axioms on count & disjointness).
   - **Frankl `n = 8` (`2^{256}` Space):** Advanced to **`189 / 255 = 74.12%` INFEASIBLE** (`+6` Wave 13 sizes: `76, 78, 93, 95, 97, 99`; `m = 92..256` 100% solid & all even `76..256`).

4. **Standalone Interactive Studio v7 & 35-Page Master Preprint PDF `v2.4`:**
   - [`NORTHSTAR_MATH_SCIENCE_STUDIO_V7.html`](NORTHSTAR_MATH_SCIENCE_STUDIO_V7.html) — 4-axis target switchboard, 32-lead explorer, 18-plate Retina lightbox, and 133-theorem Lean 4 ledger.
   - [`NorthStar_Math_Science_Sprint_V7_Preprint_20261220.pdf`](NorthStar_Math_Science_Sprint_V7_Preprint_20261220.pdf) — Complete 35-page Letter manuscript embedding all **18 unified 3600px Editorial Plates (Figures 1–18)** and 28 live-verified primary citations.

All files are SHA-256 checksummed in [`SHA256SUMS.txt`](SHA256SUMS.txt) with **0 secrets**.
