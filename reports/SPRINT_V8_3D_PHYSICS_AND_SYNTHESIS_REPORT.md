# NorthStar Sprint v8 — Human WRN (`8PFO`) & `#1` Holo-`PRMT5·MTA` (`NSP-PRMT5-08`) 3D Physics, Full `1.0 ns` Explicit TIP3P MD & Retrosynthesis Report

**Generated (UTC):** `2026-12-21T13:20:43.308615+00:00` | **OpenMM:** `8.6.1` (`OpenCL`, GPU 1 `DeviceIndex="1"`, `Precision="mixed"`; GPU 0 strictly untouched) | **RDKit:** `2026.09.3`

![Plate XIX — WRN 8PFO 3D MD & Retrosynthesis](wrn_8pfo_3d_md_and_synthesis_v8.png)

![Plate XX — PRMT5-08 1.0 ns MD & Grand 4-Axis Cross-Target Synthesis](prmt5_08_1ns_champion_and_cross_axis_v8.png)

---

## Mandatory Method, Protonation & Hardware Disclosures
- **WRN Receptor (`8PFO`, 1.90 Å):** Chain A D1–D2 RecA + Zn-binding core (`523–944`, **`422` contiguous residues, `0` gaps** after PDBFixer filled internal `Gly574–Tyr575` [`10.99 Å` from `YHC`] and `Ser759` [`28.03 Å` from `YHC`] plus `10` missing sidechains; `6,693` atoms at pH 7.4). Structural `ZN 2001` (`8.50 Å` from `YHC`, `Cys908/935/936/939`) was omitted for exact force-field parity with `implicit/obc2.xml`.
- **WRN pH 7.4 Protonation (Open Babel `OBPhModel::CorrectForPH(7.4)`):** All 5 ligands (`HRO761` [`YHC`], `NSP-WRN-02`, `NSP-WRN-04`, `NSP-WRN-06`, `NSP-WRN-08`) verified **neutral (`q = 0`)** at pH 7.4 (`wrn_ligands_ph74_summary.json`).
- **PRMT5·MTA Receptor (`9ZL4`, 1.95 Å):** Catalytic domain (`293–637`, `345` residues, `0` gaps) + neutral `MTA` (`q = 0`) + neutral `NSP-PRMT5-08` (`q = 0`), reusing exact Sprint v7 Part A prepared coordinates (`NSP-PRMT5-08_9zl4_minimized_3d.sdf`).
- **Force Field, Charges & Integrator:** `amber14/protein.ff14SB.xml` + `amber14/tip3p.xml` + `OpenFF Sage 2.2.0` (`openff-2.2.0.offxml`). AmberTools (`sqm`) unavailable; **RDKit MMFF94 partial charges** normalized to exact `0.000000 e`. Explicit MD used `HMR = 3.0 amu`, `dt = 4.0 fs`, `constraints = app.HBonds`, `rigidWater = True`, PME `1.0 nm`, `300 K`, `1 bar`, `150 mM` NaCl, retaining conserved crystal pocket waters prior to bulk solvation.
- **Licenses Archived:** `.licenses/cheminformatics_physics_LICENSE.txt` and `.licenses/cheminformatics_reactions_LICENSE.txt`.

---

## Mission A — Human WRN (`8PFO` 1.90 Å) 5-Complex OBC2 MM/GBSA, Dual `1.0 ns` Explicit TIP3P MD & Retrosynthesis

### A1. 5-Complex Single-Trajectory NoCutoff OBC2 MM/GBSA Ranking (`8PFO` D1–D2 Cleft)

| Rank | Compound | Series | $\Delta G_{\text{bind}}$ (kcal/mol) | $\Delta E_{\text{vdW}}$ | $\Delta E_{\text{elec}}$ | $\Delta G_{\text{GB}}$ | $\Delta G_{\text{SA}}$ | `Cys727` | `Tyr849` | `Glu918` | `Arg910` | Max $|\Delta E_{\text{bond}}|$ |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1** | **HRO761** | Clinical Ph1 Non-Covalent Ref (8PFO YHC) | **-78.55 ± 4.29** | -89.33 | -85.86 | +108.61 | -11.97 | 3.44 Å | 3.37 Å | 3.36 Å | 3.19 Å | `0.00e+00` |
| **2** | **NSP-WRN-06** | Right-Sized HRO761 Core (-203 Da, 0 Ro5) | **-54.66 ± 4.59** | -62.58 | -55.78 | +72.69 | -8.98 | 3.42 Å | 3.48 Å | 2.96 Å | 3.12 Å | `0.00e+00` |
| **3** | **NSP-WRN-04** | Non-Covalent Cys727-Pocket Pyrimidine | **-32.43 ± 3.72** | -58.39 | -41.98 | +76.37 | -8.43 | 3.29 Å | 3.03 Å | 3.95 Å | 3.23 Å | `0.00e+00` |
| **4** | **NSP-WRN-02** | Pyrimidine-Sulfonamide (#1 LipE 3.38) | **-29.03 ± 3.44** | -56.94 | -32.66 | +69.61 | -9.04 | 3.03 Å | 3.33 Å | 4.86 Å | 4.32 Å | `0.00e+00` |
| **5** | **NSP-WRN-08** | Compact Thiadiazole-Pyrimidine Urea | **-28.36 ± 2.91** | -50.74 | -30.24 | +59.96 | -7.34 | 3.09 Å | 3.30 Å | 4.39 Å | 3.10 Å | `0.00e+00` |

### A2. Dual Full `1.0 ns` (`1,000 ps`, `200` Frames) Unrestrained Explicit TIP3P + `150 mM` NaCl NPT MD (`8PFO`)

| Metric (`0–1,000 ps`, 200 frames @ 5.0 ps) | `NSP-WRN-02` (`231 nM`, Pyrimidine-Sulfonamide) | `NSP-WRN-06` (`MW 499`, `-203 Da` HRO761 Core) |
| :--- | :---: | :---: |
| Box Atoms (`8PFO` Conserved Pocket Waters) | **90,831** (18 crystal H₂O) | **90,829** (15 crystal H₂O) |
| Throughput (`OpenMM 8.6.1`, GPU 1 OpenCL) | **18.1 ns/day** (4780 s) | **43.1 ns/day** (2004 s) |
| Ligand Heavy-Atom RMSD (Pocket-Aligned) | **1.89 ± 0.19 Å** (2nd half 1.97 Å) | **0.85 ± 0.19 Å** (2nd half 0.93 Å) |
| Pocket Cα RMSD / Full Helicase Cα RMSD | **1.09 Å** / 1.45 Å | **1.04 Å** / 1.30 Å |
| `Cys727` / `Tyr849` Heavy Mean | 3.27 Å (100%) / 3.32 Å (100%) | 3.44 Å (99%) / 3.36 Å (99%) |
| `Glu918` / `Arg910` / `Arg854` Mean | 6.25 Å / 6.06 Å / 2.98 Å | 4.33 Å / 3.26 Å / 4.38 Å |
| `Arg732` / `Gly827` / `Arg711` / `Ala706` Mean | 6.58 / 5.35 / 6.16 / 5.06 Å | 2.86 / 6.97 / 3.83 / 5.02 Å |
| NPT Density / Temperature | `1.0150 g/cm³` / `301.0 K` | `1.0150 g/cm³` / `300.9 K` |
| Representative PDB (`t ≥ 500 ps`) | Frame `190` (`950 ps`, 16 H₂O) | Frame `110` (`550 ps`, 8 H₂O) |

- **Top PBC Water Bridges (`NSP-WRN-02`):** `Gln850` (75.5%, 3.03 Å), `Ile725` (73.5%, 2.84 Å), `Cys727` (70.5%, 2.96 Å), `Lys555` (43.0%, 3.00 Å), `Arg857` (43.0%, 3.05 Å), `Gly825` (35.5%, 2.97 Å)
- **Top PBC Water Bridges (`NSP-WRN-06`):** `Arg854` (95.0%, 2.88 Å), `Glu918` (76.5%, 2.94 Å), `Gly825` (76.0%, 3.01 Å), `Arg711` (46.5%, 3.01 Å), `Gln850` (46.0%, 2.98 Å), `Phe730` (46.0%, 3.09 Å)

### A3. WRN RDKit Atom-Balanced (`ΔAtom = 0`) Retrosynthesis & `-203.2 Da` Right-Sizing ADMET Scorecard
- **`NSP-WRN-02` (`C21H16F3N5O3S`):** `5` total steps (`4` LLS), **5/5 `ΔAtom = 0`**, Est. LLS yield **`54.0%`**.
- **`NSP-WRN-06` (`C21H22ClF3N6O3`):** `4` total steps (`3` LLS), **4/4 `ΔAtom = 0`**, Est. LLS yield **`61.3%`**.

| Compound | MW | cLogP | TPSA | QED | SA | CNS MPO | ESOL LogS | Ro5 | V/E/M Oral | P/B/N Alerts |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **NSP-WRN-02** | 475.4 | 3.26 | 124.8 | **0.528** | 2.55 | 2.92 | -4.85 | 0v | ✓/✓/✓ | `0/0/0` |
| **NSP-WRN-04** | 461.4 | 3.37 | 98.2 | **0.606** | 3.20 | 3.96 | -4.58 | 0v | ✓/✓/✓ | `0/0/0` |
| **NSP-WRN-06** | 498.9 | 2.91 | 93.8 | **0.581** | 2.94 | 4.26 | -4.76 | 0v | ✓/✓/✓ | `0/0/0` |
| **NSP-WRN-08** | 406.4 | 3.11 | 142.5 | **0.606** | 2.71 | 3.22 | -4.57 | 0v | ✗/✗/✓ | `0/0/0` |
| **HRO761** | 702.1 | 3.33 | 160.1 | **0.293** | 3.64 | 2.67 | -6.15 | 1v | ✗/✗/✗ | `0/0/0` |
| **VVD-133214** | 437.5 | 3.45 | 98.2 | **0.679** | 3.57 | 4.06 | -4.49 | 0v | ✓/✓/✓ | `0/0/0` |

---

## Mission B — `#1` Holo-`PRMT5·MTA` Champion `NSP-PRMT5-08` (`-45.51 kcal/mol`) Full `1.0 ns` MD & Grand 4-Axis Synthesis

- **System & Throughput:** `76,754` atoms (`19` conserved `9ZL4` pocket H₂O) · **`34.4 ns/day`** (`2509 s`) · `ρ = 1.0170 g/cm³` · `T = 300.9 K`.
- **1.0 ns Stability:** Ligand Heavy RMSD = **`0.93 ± 0.19 Å`** (2nd half `0.89 Å`) · **`MTA` Heavy RMSD = `0.53 ± 0.12 Å`** · Pocket Cα = **`0.78 Å`** · Full Cα = `0.99 Å` · `MTA` CIP = **`200/200`**.
- **Cooperative & Catalytic Contacts:** Direct `Lig···MTA ≤ 4.0 Å` = **`91.5%`** (`3.60 Å`) · `Glu444` = `4.30 Å` (`4.5%`) · `Lys333` = `2.85 Å` (`100.0%`) · `Glu435` = `3.00 Å` · `Phe327` = `3.42 Å` (`99.0%`) · `Trp579` = `3.43 Å` (`100.0%`).
- **Top PBC Water Bridges (`NSP-PRMT5-08`):** `Leu437` (89.0%, 2.86 Å), `Glu444` (84.5%, 2.78 Å), `Ser439` (78.0%, 2.91 Å), `Gln309` (68.0%, 2.97 Å), `Asn443` (29.0%, 3.12 Å), `Ser310` (27.0%, 3.02 Å)
- **Retrosynthesis (`NSP-PRMT5-08`, `C22H19N5O4`):** `7` total steps (`6` LLS), **7/7 `ΔAtom = 0`**, Est. LLS yield **`37.1%`**, `cLogP = 2.32`, `ESOL LogS = -4.13`, `CNS MPO = 4.47`, `0/0/0` alerts.

### Grand 4-Axis Cross-Target `1.0 ns` Explicit TIP3P MD Portfolio (All 7 Champions)

| Champion | Target Axis | 1.0 ns Lig RMSD | Pkt Cα | CIP Retention | Top Water Bridge | OBC2 ΔG (kcal/mol) | QED / MPO | Synthesis Route | Ro5 |
| :--- | :--- | :---: | :---: | :---: | :--- | :---: | :---: | :--- | :---: |
| **NSP-STING-02** | STING1 (6UKM 2:1) | **0.58 Å** | 0.57 Å | 400/400 (1S,2R) | Gly166/Arg232 (100.0%) | **-118.3** | 0.871 / 5.53 | 5 (5/5 Δ=0) | 0v |
| **NSP-KEAP-03** | KEAP1 Kelch | **1.06 Å** | 0.54 Å | 200/200 (2S,3S) | Arg415 (58.0%) | **-57.5** | 0.401 / 3.69 | 6 (6/6 Δ=0) | 2v |
| **NSP-PRMT5-01** | PRMT5·MTA (9ZL4) | **1.87 Å** | 0.58 Å | 200/200 (4R) | Glu444 (99.5%) | **-38.3** | 0.500 / 2.74 | 6 total / 5 LLS (6/6 Δ=0) | 0v |
| **NSP-PRMT5-07** | PRMT5·MTA (9ZL4 BBB+) | **1.28 Å** | 0.73 Å | 200/200 Achiral | Glu444 (78.5%) | **-37.6** | 0.700 / 5.21 | 4 linear (4/4 Δ=0) | 0v |
| **NSP-PRMT5-08** | PRMT5·MTA (9ZL4 #1 ΔG) | **0.93 Å** | 0.78 Å | 200/200 Achiral | Leu437 (89.0%) | **-45.5** | 0.542 / 4.47 | 7 total / 6 LLS (7/7 Δ=0) | 0v |
| **NSP-WRN-02** | WRN (8PFO Sulfonamide) | **1.89 Å** | 1.09 Å | 200/200 Achiral | Gln850 (75.5%) | **-29.0** | 0.528 / 2.92 | 5 total / 4 LLS (5/5 Δ=0) | 0v |
| **NSP-WRN-06** | WRN (8PFO -203 Da Core) | **0.85 Å** | 1.04 Å | 200/200 Achiral | Arg854 (95.0%) | **-54.7** | 0.581 / 4.26 | 4 total / 3 LLS (4/4 Δ=0) | 0v |
