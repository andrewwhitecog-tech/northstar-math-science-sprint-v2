# Human PRMT5·MTA Cooperative 3D Physics, 1.0 ns Explicit TIP3P MD & Asymmetric Retrosynthesis (Sprint v7)

**Generated UTC:** `2026-12-21T08:33:04.342272+00:00` | **OpenMM:** `8.6.1` (`OpenCL`, GPU 1 `DeviceIndex="1"`, `Precision="mixed"`, GPU 0 strictly untouched) | **RDKit:** `2026.09.3`

![Plate XVI — PRMT5·MTA 3D MD & Retrosynthesis](prmt5_mta_3d_md_and_synthesis_v7.png)

---

## Explicit Method & Hardware Disclosures
- **Experimental Receptor (`9ZL4`, 1.95 Å):** Human PRMT5 catalytic Rossmann + β-barrel domain (Chain A, residues `293–637`, **345 contiguous residues, 0 missing loops**). The N-terminal TIM barrel (`14–292`) is `≥13.85 Å` from `TNG456` and `≥29.20 Å` from `MTA`; regulatory subunit MEP50 (Chain B) is `≥43.51 Å` away.
- **pH 7.4 Protonation:** Independently verified via Open Babel `OBPhModel::CorrectForPH(7.4)` (`ligands_ph74.csv`): `MTA`, `TNG456`, `NSP-PRMT5-01`, `NSP-PRMT5-03`, `NSP-PRMT5-07`, and `NSP-PRMT5-08` are all **neutral (`q = 0`)** at bulk pH 7.4 (zero cross-charge MM/GBSA bias; 2-aminoquinolines carry `pKa ~7.3` allowing local H-bond/proton-sharing interaction with `Glu444`).
- **Force Field & Partial Charges:** `amber14/protein.ff14SB.xml` + `OpenFF Sage 2.2.0` (`openff-2.2.0.offxml`). AmberTools (`sqm`) AM1-BCC is unavailable on this workstation; **RDKit MMFF94 partial charges** normalized to exact `0.000000 e` were assigned to `MTA` and every ligand.
- **Explicit MD Integrator:** Hydrogen Mass Repartitioning (`HMR = 3.0 amu`, `dt = 4.0 fs`, `constraints = app.HBonds`, `rigidWater = True`), `amber14/tip3p.xml`, `0.8 nm` cubic pad, `150 mM` NaCl, PME `1.0 nm`, `300 K`, `1 bar` (`MonteCarloBarostat`), retaining conserved buried `9ZL4` crystallographic pocket waters before bulk solvation.

---

## Part A — 5-Complex Holo-`PRMT5·MTA` Single-Trajectory OBC2 MM/GBSA Ranking

Receptor = **`PRMT5 (293–637) + MTA`** (holo-complex), capturing cooperative ligand binding to the pre-formed `PRMT5·MTA` state, alongside exact **direct `Lig···MTA` pairwise interaction energies** on the same 20 MD snapshots (`20 ps`, `300 K`, `k_CA = 200 kJ/mol/nm²`).

| Rank | Compound | Series | $\Delta G_{\text{bind}}$ (kcal/mol) | $\Delta E_{\text{vdW}}$ | $\Delta E_{\text{elec}}$ | $\Delta G_{\text{GB}}$ | $\Delta G_{\text{SA}}$ | Direct `Lig···MTA` $\Delta E_{\text{gas}}$ / $\Delta G_{\text{OBC2}}$ | `Lig···S5'(MTA)` | `Glu444` | Max $|\Delta E_{\text{bond}}|$ |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1** | **NSP-PRMT5-08** | Dihydrofuro-Aminoquinoline (9ZL4 Hybrid) | **-45.51 ± 6.37** | -57.63 | -21.98 | +42.33 | -8.23 | -0.95 / -0.33 | 4.69 Å | 2.92 Å | `0.00e+00` |
| **2** | **TNG456** | Clinical GBM Ref (9ZL4 Native) | **-39.55 ± 2.88** | -49.20 | -33.95 | +51.78 | -8.17 | -2.22 / -0.49 | 4.86 Å | 3.49 Å | `0.00e+00` |
| **3** | **NSP-PRMT5-01** | 2-Aminoquinoline Indazole (#1 Potency) | **-38.34 ± 4.43** | -60.05 | -17.56 | +48.31 | -9.05 | -0.93 / -0.51 | 4.36 Å | 2.94 Å | `0.00e+00` |
| **4** | **NSP-PRMT5-07** | Quinazolin-2-one (#1 QED 0.70 / CNS MPO 5.21) | **-37.62 ± 2.88** | -47.23 | -10.10 | +27.25 | -7.54 | -1.22 / -1.36 | 4.55 Å | 4.60 Å | `0.00e+00` |
| **5** | **NSP-PRMT5-03** | 2-Aminoquinoline Oxazolone (#1 LipE 5.30) | **-36.80 ± 3.71** | -51.29 | -14.04 | +37.26 | -8.73 | -0.11 / -0.14 | 5.82 Å | 2.89 Å | `0.00e+00` |

---

## Part B — Full `1.0 ns` (`1,000 ps`, `200` Frames) Unrestrained Explicit TIP3P + `150 mM` NaCl NPT MD

| Metric (`0–1,000 ps`, 200 frames @ 5.0 ps) | `NSP-PRMT5-01` (`1.65 nM`, `(4R)`) | `NSP-PRMT5-07` (`36.7 nM`, BBB+) |
| :--- | :---: | :---: |
| Box Atoms (Conserved `9ZL4` Pocket Waters Retained) | **76,769** (29 crystal H₂O) | **76,754** (18 crystal H₂O) |
| Throughput (`OpenMM 8.6.1`, GPU 1 OpenCL) | **25.4 ns/day** (3405 s) | **45.8 ns/day** (1886 s) |
| Ligand Heavy-Atom RMSD (Pocket-Aligned) | **1.87 ± 0.27 Å** (2nd half 2.02 Å) | **1.28 ± 0.25 Å** (2nd half 1.36 Å) |
| **`MTA` Cofactor Heavy-Atom RMSD** | **0.79 ± 0.15 Å** | **0.70 ± 0.17 Å** |
| Pocket Cα RMSD / Full Catalytic Domain Cα RMSD | **0.58 Å** / 1.02 Å | **0.73 Å** / 1.06 Å |
| **Direct `Lig···MTA` Heavy Contact (`≤ 4.0 Å`)** | **42.5%** (4.23 ± 0.79 Å) | **70.5%** (3.85 ± 0.37 Å) |
| `Lig···S5'(MTA)` Cooperative Sulfur Distance | **5.74 ± 0.67 Å** | **4.01 ± 0.52 Å** |
| Catalytic `Glu444` / `Glu435` / `Lys333` Polar Mean | 3.52 Å (48%) / 3.15 Å (86%) / 6.79 Å (0%) | 4.89 Å / 5.40 Å / 7.62 Å |
| Aromatic Clamp `Phe327` / `Trp579` / `Leu436` Mean | 3.44 Å (100%) / 3.27 Å (100%) / 4.63 Å | 3.37 Å (100%) / 3.40 Å (98%) / 4.19 Å |
| 3D CIP Stereochemical Retention (Lig / MTA) | **200/200 `(4R)`** / **200/200 MTA** | **Achiral** / **200/200 MTA** |
| NPT Density / Temperature | `1.0170 g/cm³` / `300.9 K` | `1.0160 g/cm³` / `301.1 K` |
| Representative PDB (`t ≥ 500 ps`) | Frame `165` (`825 ps`, 21 H₂O) | Frame `200` (`1000 ps`, 9 H₂O) |

### Top Explicit PBC Water Bridges (`≤ 3.5 Å` Both Legs)
- **`NSP-PRMT5-01`:** `Glu444` (99.5%, 2.77 Å), `Ser439` (33.5%, 3.09 Å), `Gln309` (21.0%, 3.08 Å), `Ser310` (20.5%, 3.03 Å), `Phe577` (18.0%, 2.82 Å), `Arg505` (16.5%, 2.90 Å)
- **`NSP-PRMT5-07`:** `Glu444` (78.5%, 2.90 Å), `Leu312` (47.0%, 3.15 Å), `Ser310` (27.0%, 3.05 Å), `Gln309` (14.0%, 3.08 Å), `Ser578` (5.0%, 3.09 Å), `Phe577` (4.5%, 3.19 Å)

---

## Part C — RDKit Atom-Balanced (`Δ = 0`) Retrosynthesis & Head-to-Head ADMET/BBB Scorecard

### Route 1: `NSP-PRMT5-01` (`C25H23N7O`, `(4R)`) — 6 Total Steps (5 LLS), Est. **46.6%** LLS Yield, **6/6 `ΔAtom = 0`**

| Step | Branch | Transformation | Conditions & Precedent | Est. Yield | AE% | CIP | `ΔAtom` |
| :---: | :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| 1 | Fragment A (Warhead) | Friedländer Nitrilic Cyclization (2-Amino-3-methylquinoline-6-carboxylic Acid) | KOtBu (2.5 eq), DMSO, 25 -> 60 C (or methyl ester + LiOH saponification) (*Amgen AM-9747 PRMT5·MTA synthesis (J. Med. Chem. 2023; WO2021/050915)*) | 82% | 91.8% | `Achiral` | **0** |
| 2 | Fragment B (Chiral Core, LLS-1) | Ellman Chiral Sulfinimine Condensation | Ti(OEt)4 (2.0 eq), anhydrous THF, 65 C, 16 h (*Ellman Acc. Chem. Res. 2002 / Chem. Rev. 2010; PRMT5 patent WO2022/169948*) | 86% | 93.0% | `R` | **0** |
| 3 | Fragment B (Chiral Core, LLS-2) | Diastereoselective Hydride Reduction to (4R, R_S)-Sulfinamide (>96:4 dr) | NaBH4 (1.5 eq), THF/MeOH, -40 C -> 0 C (>96:4 dr; single recryst. >99:1) (*Ellman Chem. Rev. 2010, 110, 3600; 4-aminotetrahydroindazole PRMT5 routes*) | 88% | 100.0% | `R,R` | **0** |
| 4 | Fragment B (Chiral Core, LLS-3) | Acidic Ellman Sulfinyl Methanolysis (100% (4R) Retention) | 4 M HCl in 1,4-dioxane, MeOH, 0 -> 25 C, 2 h; sat. NaHCO3 freebase (*Standard Ellman auxiliary cleavage (Robak et al., Chem. Rev. 2010)*) | 94% | 50.2% | `R` | **0** |
| 5 | Fragment B (LLS-4) | Reductive Amination with 6-Formylnicotinonitrile | NaBH(OAc)3 (1.5 eq), AcOH (1.0 eq), DCE, 25 C, 12 h (>99% ee) (*Abdel-Magid J. Org. Chem. 1996; Amgen/Tango PRMT5 secondary amine assembly*) | 84% | 93.4% | `R` | **0** |
| 6 | Convergent Coupling (LLS-5) | Convergent HATU Amide Coupling -> NSP-PRMT5-01 ((4R) Locked) | HATU (1.2 eq), DIPEA (3.0 eq), DMF, 0 -> 25 C, 4 h (optional N1-THP guard on scale) (*Amgen AM-9747 / CHEMBL4872234 amide coupling (J. Med. Chem. 2023)*) | 78% | 96.0% | `R` | **0** |

### Route 2: `NSP-PRMT5-07` (`C18H19ClN4O2`, Achiral) — 4 Linear Steps, Est. **60.6%** Overall Yield, **4/4 `ΔAtom = 0`**

| Step | Transformation | Conditions & Precedent | Est. Yield | AE% | `ΔAtom` |
| :---: | :--- | :--- | :---: | :---: | :---: |
| 1 | Buchwald–Hartwig Pd-Catalyzed N-Arylation | Pd2(dba)3 (2 mol%), Xantphos (4 mol%), Cs2CO3 (1.5 eq), 1,4-dioxane, 100 C, 12 h (*Buchwald–Hartwig ortho-ester amination (Ruiz-Castillo & Buchwald, Chem. Rev. 2016)*) | 89% | 79.1% | **0** |
| 2 | Urea Cyclocondensation to 1-Aryl-7-chloroquinazoline-2,4-dione | Urea (3.0 eq), NMP, 175 C, 6 h (alt.: KOCN/AcOH then NaOH) (*1-Arylquinazoline-2,4-dione PRMT5/MAT2A core synthesis (CHEMBL5085027 patent series)*) | 85% | 86.6% | **0** |
| 3 | Chemoselective C4 Chlorination (POCl3 Activation) | POCl3 (3.0 eq), DIPEA (1.5 eq), MeCN, 80 C, 3 h (*Selective 4-chloroquinazolin-2(1H)-one activation (CHEMBL5085027 patent series)*) | 87% | 71.4% | **0** |
| 4 | Chemoselective C4 SNAr Amination -> NSP-PRMT5-07 | N-Ethylmethylamine (2.0 eq), DIPEA (2.0 eq), DMF, 50 C, 2 h (*C4 SNAr displacement of 4-chloroquinazolin-2(1H)-ones (CHEMBL5085027 series)*) | 92% | 90.8% | **0** |

### Head-to-Head ADMET, ESOL Solubility, BBB & Safety Scorecard

| Compound | Role | MW | cLogP | TPSA | HBD | QED | SA | CNS MPO | BOILED-Egg BBB | ESOL LogS | PAINS/Brenk/NIH | hERG |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **NSP-PRMT5-01** | Potency Champion (1.65 nM) | 437.5 | 3.83 | 124.6 | 2 | **0.500** | 3.48 | **2.74** | No | -5.18 | `0/0/0` | MODERATE |
| **NSP-PRMT5-03** | LipE Champion (5.30, 4.19 nM) | 413.4 | 3.08 | 118.2 | 1 | **0.549** | 2.96 | **4.06** | No | -4.58 | `0/0/0` | LOW |
| **NSP-PRMT5-07** | Brain-Penetrant Champion (36.7 nM) | 358.8 | 3.29 | 60.2 | 0 | **0.700** | 2.72 | **5.21** | **BBB+** | -4.28 | `0/0/0` | LOW |
| **NSP-PRMT5-08** | 9ZL4 Dihydrofuro Hybrid (39.2 nM) | 417.4 | 2.32 | 116.5 | 1 | **0.542** | 3.23 | **4.47** | No | -4.13 | `0/0/0` | LOW |
| **TNG456** | Clinical GBM Ref (9ZL4, Ph1/2) | 406.4 | 2.72 | 117.0 | 3 | **0.578** | 3.35 | **3.68** | No | -4.26 | `0/1/1` | LOW |
| **MRTX1719** | Clinical Ph3 Ref (7S1S, BMS-986504) | 464.9 | 3.65 | 122.6 | 2 | **0.464** | 3.23 | **2.91** | No | -5.17 | `0/0/0` | MODERATE-HIGH |
