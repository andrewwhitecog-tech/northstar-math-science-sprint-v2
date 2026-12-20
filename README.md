# NorthStar Math & Science Research Frontier (`v2.2.0` — Sprints v2–v4)

Reproducible open-science release bundle spanning **Pure Mathematics (Lean 4 `v4.37.1` + Dual-SAT DRAT)**, **Biophysical Drug Discovery (`KEAP1` & `STING1`)**, **Live Primary Literature Curation**, and **Cross-Disciplinary TDA / Spectral Graph Theory** — backed by **10 unified 3600px 2× Retina vector editorial plates** and SHA-256 checksums (`SHA256SUMS.txt`).

---

## Release `v2.2.0` Highlights (Sprint v4 Expansion — `2026-12-20`)

1. **Pure Math Campaign #4 — Collatz Modular Sieve & Classical Schur Numbers (`122 / 122` Lean 4 Theorems):**
   - **Lean 4 `v4.37.1` Kernel Audit:** **`122 / 122` theorems verified** (`71` zero-axiom, `0` warnings, `0` `sorryAx` / `trustCompiler` / `ofReduceBool`) in `lean_proofs/Campaign4CollatzAndSchur.lean` + `AuditAxioms.lean`.
   - **Collatz Symbolic Terras Parity-Tree Sieve:** Mod-4,096 (`3,870 / 4,096 = 94.4824%`) formally proved universally $\forall n \ge 4096$ in Lean 4; extended to Mod-65,536 (**`63,422 / 65,536 = 96.7743%`**) + exact `10,000,000` glide scan (`9,999,999 / 9,999,999` verified, `0` fail; champion `n = 8,088,063`, `246` comp / `401` std steps).
   - **Classical Schur Numbers:** Dual-SAT + DRAT exact upper bounds for `S(3) = 13` (`14 UNSAT`, `144` DRAT steps) and `S(4) = 44` (`45 UNSAT`, CaDiCaL `219,407` conflicts, Glucose 4.2 **`462,543` DRAT steps**) + zero-axiom Lean 4 kernel certification of `S(3) ≥ 13`, `S(4) ≥ 44`, and Exoo (1994) symmetric `S(5) ≥ 160` (`0 / 6,400` violations; `pytest`: `4/4 PASS`).
   - **Editorial Plate VIII:** `figures/campaign4_collatz_schur_v4.png` (`3600 × 2200 px`).

2. **KEAP1 Kelch Exact 7-Complex OBC2 MM/GBSA & `250 ps` Explicit TIP3P Water-Box NPT MD:**
   - **Exact Single-Trajectory OBC2 MM/GBSA (`7 × 20 = 140` snapshots, `0.00e+00` bonded cancellation error, RDKit MMFF94 partial charges explicitly disclosed):** `#1 NSP-KEAP-06 (q=-2): -83.70 ± 6.19`, `#2 NSP-KEAP-05 (0 Ro5): -72.43 ± 6.24`, `#3 NSP-KEAP-03 (4-F): -57.45 ± 2.93` (exceeding `70 pM` parent `#4 CHEMBL4644995: -57.36 ± 3.39`), `#5 NSP-KEAP-01: -54.58`, `#6 NSP-KEAP-02: -53.97`, `#7 NSP-KEAP-04 (0 Ro5, #1 LipE / #1 LE -1.48 kcal/mol/HA): -53.12 ± 3.29 kcal/mol` (`100%` 3D CIP retention on all 7).
   - **Explicit TIP3P + `150 mM` NaCl NPT MD (`NSP-KEAP-04`, `32,587` atoms, `9,374` TIP3P H₂O, `250 ps` unrestrained on OpenMM `8.6.1` `OpenCL` GPU 1 @ `69.45 ns/day`):** Ligand RMSD **`1.56 ± 0.35 Å`**, 17-res pocket Cα RMSD **`0.59 ± 0.09 Å`**, `T = 300.2 ± 1.7 K`, `ρ = 1.0380 ± 0.0025 g/cm³`, `100%` `(2S,3S)` retention, direct `Arg483` (`100%`), `Ser508` (`100%`), `Ser602` (`100%`), `Gln530` (`98%`), and a **`97.0%`-occupied explicit structural water bridge (`Ligand ··· H₂O ··· Arg415`, `2.88 Å`)**.
   - **Editorial Plate IX:** `figures/keap1_explicit_md_and_mmgbsa_v4.png` (`3600 × 2200 px`) + `structures/KEAP1_NSP_KEAP_04_explicit_tip3p_rep.pdb` (+10 explicit bridging waters).

3. **Human `STING1` (`TMEM173` / `Q86WV6` / `CHEMBL4523377`) Full-Series Drug Discovery Axis:**
   - **Full-Series ChEMBL_37 Curation (Zero Downsampling):** **`N = 1,186` unique modulators** across `385` Bemis–Murcko scaffolds (`540` agonists, `424` binders, `222` antagonists; `54`-point PAINS-clean Pareto front).
   - **Nested-CV QSAR & Tukey HSD:** `Morgan Circular FP + RidgeCV` (Tier A, 3 tied) achieves Nested CV `Q² = 0.632` and unseen-scaffold Test **`R² = 0.545` (`r = 0.753`, `ρ = 0.725`, `N = 237` test)**.
   - **MMPA & SALI Cliffs:** **`4,235` Hussain–Rea MMPs** and **`24,131` SALI cliffs** (max **SALI = `167.72`** sulfamate-phosphorothioate CDN swap; **`Δ = 7.07` / `11.7M×`** monomer → bivalent diABZI dimerization cliff).
   - **Translational Axis & Crystals:** `32` verified STING1 clinical trials (`41%` terminated attrition), Open Targets v4 (`1,263` diseases; SAVI `0.743`), and open- vs closed-lid homodimer crystals `6DXL` (`2.45 Å`, diABZI) vs `6UKM` (`1.74 Å`, oral `MSA-2` direct `Arg238` `2.98 Å` salt bridge).
   - **Editorial Plate X:** `figures/sting1_discovery_sar_v4.png` (`3600 × 2200 px`).

---

## Prior Sprint v2–v3 Foundations Included

- **Frankl Union-Closed Conjecture:** `n = 7` `100%` exhaustive (`127 / 127 INFEASIBLE`, `243 / 243` for `n ≤ 7`); `n = 8` frontier (`166 / 255 = 65.1%`).
- **Erdős–Straus Mod-360,360 (`99.7822%` Lean 4 coverage)** + exact `10^8` prime scan (`64,956 / 64,956`, `0` fail) + **Conway 99 `K_{1,6}`** (`2.16M` conflicts, `8/32 UNSAT`).
- **KEAP1 `N = 437` Full-Series QSAR (`2D SVR Test R² = 0.605, r = 0.791`)**, `1,030` MMPs, `3,040` SALI cliffs, GPU-1 Boltz-2 stereo-locked co-folding (`NSP-KEAP-02`, `NSP-KEAP-04`), `100 ps` implicit MD (`Arg483` spontaneous closure `6.29 → 2.78 Å`), `28` live 2024–2026 primary literature papers (`100%` verbatim abstracts), TDA/Spectral Bridge (`3.1×` pocket $H_1$ separation), and 15-page Letter Preprint PDF `v2.1`.

All files are SHA-256 checksummed in [`SHA256SUMS.txt`](SHA256SUMS.txt).
