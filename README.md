# NorthStar Math & Science Research Frontier (`v2.3.0` — Sprints v2–v5)

Reproducible open-science release bundle spanning **Pure Mathematics (Lean 4 `v4.37.1` + CP-SAT + Dual-SAT DRAT)**, **Biophysical Drug Discovery (`KEAP1` & `STING1`)**, **Live Primary Literature Curation (`28` papers)**, and **Cross-Disciplinary TDA / Spectral Graph Theory** — anchored by **12 unified 3600px 2× Retina vector editorial plates**, a **multi-chapter Letter Preprint PDF (`v2.2`)**, and full SHA-256 checksums (`SHA256SUMS.txt`).

---

## Release `v2.3.0` Highlights (Sprint v5 Expansion — `2026-12-20`)

1. **Pure Math Deepening (Wave 11 — `124 / 124` Lean 4 Kernel Theorems, `5/5` `pytest` PASS):**
   - **Lean 4 `v4.37.1` Collatz Mod-16,384 (`2^14`) Universal Theorem:** Formally proved **`15,650 / 16,384 = 95.5200%`** of all integers $\forall n \ge 16,384$ drop strictly below $n$ within $\le 14$ compressed steps (`8,192` even + `4,096` $r \equiv 1 \pmod 4$ analytical + `3,362 / 4,096` $r \equiv 3 \pmod 4$ depth-12 binary tree in `lean_proofs/Campaign4Mod16384.lean`), lifting the audited kernel to **`124 / 124` theorems (`72` zero-axiom, `0` warnings, `0` banned axioms)**.
   - **Frankl Union-Closed Conjecture `n = 8` (`2^{256}` Space):** Injecting our Lean-4-verified tripleton cut ($x[\{a,b,c\}] \Rightarrow c_a+c_b+c_c \ge m$) expanded machine-proved coverage from `166/255 (65.1%)` to **`183 / 255` (`71.76%`, `+17` new sizes)**, sealing `m = 100..256` (`157` consecutive sizes) 100% solid + `100%` of even sizes `80..256` + `m = 9, 14, 16, 18, 20, 24, 26`.
   - **Conway 99-Graph `K_{1,6}` 64-Cube Parallel CaDiCaL 1.9.5 Sweep:** **`22 / 64` (`34.38%`) UNSAT** (`8/32` Branch A + `14/32` Branch B), **`0` SAT**, across **`3,150,047` total CDCL conflicts**.
   - **Editorial Plate XII:** `figures/math_frontier_sprint_v5.png` (`3600 × 2200 px`).

2. **Novel Prospective Oral `STING1` Leads (`NSP-STING-01..08`), `6UKM` 2:1 Closed-Lid MM/GBSA & `250 ps` Explicit TIP3P MD:**
   - **3D Crystallographic Discovery & 8 Novel Oral Leads:** Geometric analysis of `1.74 Å` crystal `6UKM` (`MSA-2` / `QAD`) showed a folded `+58.58°` U-turn (`C8···C11 = 2.969 Å`) matched within `0.065 Å` by **`(1S,2R)-cis`-1,2-cyclopropyl** (`3.034 Å`). Designed **8/8 brand-new, 100% PAINS/Brenk/NIH-clean, `0`-Ro5** leads (`NSP-STING-01..08`) scored by our verified `N = 1,186` Tier A QSAR ensemble (`QED` up to `0.878`, `EC50/IC50` down to `165.8 nM`).
   - **Exact `6UKM` Biological Homodimer 2:1 OBC2 MM/GBSA (OpenMM `8.6.1`, `Amber14 ff14SB` + OpenFF Sage `2.2.0` + disclosed RDKit MMFF94 charges, max bonded error `7.57e-12 kcal/mol`):** **`NSP-STING-02`** (`4-F,5-Cl`, `QED = 0.871`) scored **`-118.32 ± 2.94 kcal/mol`** (`2.4×` tighter variance than native `MSA-2` `-119.70 ± 7.00` with stronger cooperative `L–L` $\pi$-stack `-8.27` vs `-7.13 kcal/mol`), while `NSP-STING-01` delivered peak vdW packing (`-81.4 kcal/mol`).
   - **`250 ps` Unrestrained Explicit TIP3P + `150 mM` NaCl NPT MD (`59,295` atoms, `14` conserved buried `1.74 Å` `6UKM` crystal waters + `17,753` bulk waters, GPU 1 `OpenCL` `34.53 ns/day`):** Sub-Angstrom stability on both bound copies (**`LigA = 0.67 ± 0.17 Å`**, **`LigB = 0.81 ± 0.11 Å`**, **`Pocket Cα = 0.59 ± 0.08 Å`**), **`100.0%` closed-lid `Arg238(A/B)` salt bridge (`2.77 / 2.77 Å`)**, **`100.0%` `Tyr167` & head-to-tail `L–L` $\pi$-stack**, **`100.0%` `(1S,2R)` CIP retention (`200/200`)**, and **`99–100%` conserved buried water bridges** at `Gly166`, `Arg232`, `Tyr240`, and `Arg238`.
   - **Editorial Plate XI:** `figures/sting1_prospective_leads_3d_md_v5.png` (`3600 × 2200 px`) + `structures/STING1_6UKM_NSP_STING_01_tip3p_rep.pdb` (+11 explicit bridging waters).

3. **Master Preprint PDF `v2.2` (All 12 Embedded 3600px Editorial Plates):**
   - `NorthStar_Math_Science_Sprint_V5_Preprint_20261220.pdf` — complete multi-chapter Letter manuscript spanning Sprints v2–v5 (Lean 4 `124/124`, Frankl `n=7` & `n=8`, Erdős–Straus Mod-360,360 & `10^8`, Conway 99, Collatz Mod-16,384/65,536, Schur `S(3)–S(5)`, KEAP1 `N=437` + Boltz-2 + 7-complex MM/GBSA + `250 ps` explicit TIP3P MD, `STING1` `N=1,186` + `NSP-STING-01..08` + `6UKM` `250 ps` explicit TIP3P MD, TDA/Spectral Bridge, and 28 live-verified 2024–2026 primary literature citations).

All files are SHA-256 checksummed in [`SHA256SUMS.txt`](SHA256SUMS.txt).
