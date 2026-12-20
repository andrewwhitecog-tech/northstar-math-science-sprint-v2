# Human STING1 (`TMEM173`) Prospective Lead Design, 3D Closed-Lid Homodimer Modeling & Explicit-Water OpenMM MD — Sprint v5

**Generated:** `2026-12-20T17:23:58.696357+00:00`  
**Target:** `Human STING1 (TMEM173, UniProt Q86WV6, CHEMBL4523377, 6UKM 1.74 A Closed-Lid Homodimer)`  
**Engines:** OpenMM `8.6.1` · Amber14 (`ff14SB`) · OpenFF Sage (`openff-2.2.0`) · Exact `implicit/obc2.xml` (`NoCutoff` MM/GBSA) & Explicit `amber14/tip3p.xml` (`150 mM` NaCl, PME `1.0 nm`) · RDKit `2026.09.3`  
**Hardware Governance (Rule 16):** Display GPU 0 strictly untouched (`gpu0_untouched = True`). Part B1 executed on **`OpenCL`** (`{'DeviceIndex': '1', 'Precision': 'mixed'}`); Part B2 executed on **`OpenCL`** (`{'DeviceIndex': '1', 'Precision': 'mixed'}`, `NVIDIA GeForce RTX 3060`).  
**License Record:** [cheminformatics_physics_LICENSE.txt](file:///F:/NORTHSTAR_OS/Projects/NSP_MATH_SCIENCE_SPRINT_V2_20261219/sting1_discovery/prospective_leads_3d/.licenses/cheminformatics_physics_LICENSE.txt)  
**Editorial Plate (`3600 × 2200 px`, Playwright 2x Retina, Rule 65 Verified):** [sting1_prospective_leads_3d_md_v5.png](file:///F:/NORTHSTAR_OS/Projects/NSP_MATH_SCIENCE_SPRINT_V2_20261219/sting1_discovery/prospective_leads_3d/sting1_prospective_leads_3d_md_v5.png)

![STING1 Prospective Leads 3D MD Editorial Plate v5](file:///F:/NORTHSTAR_OS/Projects/NSP_MATH_SCIENCE_SPRINT_V2_20261219/sting1_discovery/prospective_leads_3d/sting1_prospective_leads_3d_md_v5.png)

> **Charge Policy Disclosure:** CHARGE POLICY DISCLOSURE: AmberTools (sqm) AM1-BCC unavailable (AmberTools (sqm/antechamber) not installed on workstation.). Assigned RDKit MMFF94 partial charges (net charge -1.000000 e/ligand, -2.0 e total for 2:1 dimer) with OpenFF Sage (openff-2.2.0).

---

## 1. Part A — 8 Novel Prospective Oral `STING1` Leads (`NSP-STING-01` .. `NSP-STING-08`)

### 1.1 Tier A QSAR Ensemble Verification (`N = 1,186` Curated `CHEMBL4523377`)
- **Balanced Bemis–Murcko Scaffold Split Verification (0% Scaffold Overlap):** `RidgeCV` `Test R² = 0.5449` (`RMSE = 0.7514`, `Spearman ρ = 0.7276`), `SVR (RBF)` `Test R² = 0.4697`, `ElasticNetCV` `Test R² = 0.4230`, **`Tier A Ensemble Mean` `Test R² = 0.5238` (`RMSE = 0.7686`)**.
- **3D Crystallographic Stereochemical Discovery (`6UKM` `QAD`):** Crystallographic `MSA-2` adopts a folded U-turn in the closed-lid dimer cleft (`C8–C9–C10–C11` dihedral = `58.58°`, `C8···C11 = 2.969 Å`), which is matched within `0.065 Å` by the **`(1S,2R)-cis`-1,2-cyclopropyl** lock (`C···C = 3.034 Å`, vs `3.852 Å` for `trans` diastereomers).
- **Strict Med-Chem & Novelty Audit:** **8/8 exact InChIKey novel** vs all `1,186` curated ChEMBL STING1 compounds · **8/8 PAINS + Brenk + NIH clean (`0` alerts)** · **8/8 `0` Lipinski Ro5 violations** · **8/8 inside Applicability Domain** (`Max Tanimoto = 0.607–0.878`).

| Lead ID | Series / Role | CIP | `Pred pAct ± SD` | `Pred EC50/IC50 (nM)` | `LipE` | `QED` | `SA` | `cLogP` | `MW` | `TPSA` | `Max Tan` | Filters / Ro5 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `NSP-STING-01` | cis-cPr-MSA-2 Oral Agonist | `@9:S,@11:R` | **`5.921 ± 0.090`** | `1200.6` | `2.21` | `0.830` | `3.65` | `3.71` | `373.2` | `63.6` | `0.776` | Novel · 3/3 · 0 Ro5 |
| `NSP-STING-02` | cis-cPr-MSA-2 Oral Agonist | `@9:S,@11:R` | **`5.885 ± 0.183`** | `1302.0` | `2.28` | `0.871` | `3.58` | `3.61` | `328.8` | `63.6` | `0.776` | Novel · 3/3 · 0 Ro5 |
| `NSP-STING-03` | Oxazole-MSA-2 Oral Agonist | `@9:S,@11:R` | **`6.042 ± 0.055`** | `907.1` | `2.78` | `0.738` | `3.63` | `3.26` | `331.4` | `89.6` | `0.607` | Novel · 3/3 · 0 Ro5 |
| `NSP-STING-04` | cis-cPr-MSA-2 Oral Agonist | `@9:S,@11:R` | **`5.839 ± 0.084`** | `1448.3` | `2.37` | `0.878` | `3.30` | `3.47` | `310.8` | `63.6` | `0.814` | Novel · 3/3 · 0 Ro5 |
| `NSP-STING-05` | Anthranilic Oral Agonist | `Achiral` | **`5.230 ± 0.251`** | `5893.1` | `2.17` | `0.702` | `2.64` | `3.06` | `396.2` | `110.0` | `0.849` | Novel · 3/3 · 0 Ro5 |
| `NSP-STING-06` | Anthranilic Oral Agonist | `Achiral` | **`5.572 ± 0.042`** | `2680.9` | `2.66` | `0.637` | `2.90` | `2.91` | `413.3` | `110.0` | `0.815` | Novel · 3/3 · 0 Ro5 |
| `NSP-STING-07` | Indolyl-Urea Oral Antagonist | `Achiral` | **`6.780 ± 0.160`** | `165.8` | `2.04` | `0.627` | `2.09` | `4.74` | `321.7` | `56.9` | `0.681` | Novel · 3/3 · 0 Ro5 |
| `NSP-STING-08` | Indolyl-Urea Oral Antagonist | `Achiral` | **`6.642 ± 0.211`** | `228.2` | `2.37` | `0.647` | `2.52` | `4.27` | `349.3` | `75.4` | `0.878` | Novel · 3/3 · 0 Ro5 |

---

## 2. Part B1 — Biological Homodimer Reconstruction (`6UKM`) & Exact 2:1 OBC2 MM/GBSA

### 2.1 `6UKM` (`1.74 Å`) Closed-Lid Biological Homodimer Verification
Applying the exact crystallographic proper 2-fold rotation `2_654` (`x' = -x + 107.2020`, `y' = y`, `z' = -z - 35.1656`, `det(R) = +1`) reconstructed the complete C2-symmetric closed-lid STING1 homodimer (Chains A & B, residues `154–336`, internal distal surface loop `317–323` rebuilt via `PDBFixer`) bound to **two head-to-tail $\pi$-stacked `MSA-2` (`QAD`) ligands** (`QAD_A ··· QAD_B` min heavy dist = **`3.121 Å`**, centroid = `3.484 Å`), preserving every canonical closed-lid contact identically across both monomers:
- **Chain A / Chain B Crystallographic Contacts:** `Arg238` = **`2.98 / 2.98 Å`** · `Thr263` = **`2.707 / 2.707 Å`** · `Ser162` = **`2.998 / 2.998 Å`** · `Tyr167` = **`3.398 / 3.398 Å`**.

### 2.2 Exact Single-Trajectory 2:1 OBC2 MM/GBSA Energetics (`20` Snapshots/Complex)
- **Exact Energy-Splitting Identity Audit (`60/60` snapshots):** Max single-trajectory bonded-energy cancellation error = **`7.57e-12 kcal/mol`** · Max `NonbondedForce` (`vdW + Elec`) split error = **`0.03107 kcal/mol`**.

| Complex (2:1 in `6UKM` Homodimer) | CIP Pass (A / B) | `ΔE_vdW` | `ΔE_elec` | `ΔG_GB` | `ΔG_SA` | **`ΔG_bind Total` (kcal/mol)** | **`ΔG_bind / Ligand`** | `L–L Coop ΔG` | `Arg238` (A/B, Å) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Native MSA-2 (6UKM QAD)` | `20/20` / `20/20` | `-78.2` | `-111.9` | `+82.9` | `-12.5` | **`-119.70 ± 7.00`** | **`-59.85`** | `-7.13` | `2.78 / 2.81` |
| `NSP-STING-01 (4-F,5-Br cis-cPr)` | `20/20` / `20/20` | `-81.4` | `-51.4` | `+42.4` | `-12.3` | **`-102.67 ± 4.28`** | **`-51.33`** | `-8.14` | `2.78 / 2.76` |
| `NSP-STING-02 (4-F,5-Cl cis-cPr)` | `20/20` / `20/20` | `-77.5` | `-112.7` | `+84.2` | `-12.3` | **`-118.32 ± 2.94`** | **`-59.16`** | `-8.27` | `2.79 / 2.78` |

---

## 3. Part B2 — Explicit TIP3P Water-Box (`150 mM` NaCl) Unrestrained NPT MD on `NSP-STING-01` (`250 ps`)

The 2:1 `6UKM` STING1 homodimer + `2 × NSP-STING-01 (COO⁻)` complex was solvated in an explicit `amber14/tip3p.xml` cubic box (`0.8 nm` padding, neutralized + `150 mM` NaCl: **`17,767` explicit TIP3P waters**, `60` Na⁺, `48` Cl⁻; **`59,295` total atoms**), minimized, equilibrated (NVT + NPT), and propagated for **`250 ps` of 100% unrestrained NPT production MD** (`100` frames, PME `1.0 nm`, MonteCarloBarostat `1 bar`, `300 K`, `2 fs`, `HBonds`, `OpenCL`, wall time `625.5 s`, **`34.53 ns/day`**).

### 3.1 Explicit-Solvent Stability & Thermodynamic Telemetry

| Telemetry Metric | Measured Mean ± SD (Min – Max, Final) |
| :--- | :---: |
| **Ligand A Heavy-Atom RMSD (Pocket-Cα aligned)** | **`0.665 ± 0.172 Å`** (`0.334–1.183`, final `1.001`) |
| **Ligand B Heavy-Atom RMSD (Pocket-Cα aligned)** | **`0.810 ± 0.111 Å`** (`0.462–1.242`, final `0.765`) |
| **Ligand A / B Internal Conformer RMSD** | `0.304 ± 0.079 Å` / `0.665 ± 0.093 Å` |
| **Dimer Pocket Cα RMSD (16 × 2 residues)** | **`0.585 ± 0.080 Å`** (max `0.830`) |
| **Full Homodimer Backbone Cα RMSD** | `0.883 ± 0.099 Å` |
| **NPT Box Density (`1 bar`) & Box Edge** | **`1.0250 ± 0.0020 g/cm³`** (`8.3980 nm`) |
| **Temperature (`300 K` target)** | `300.30 ± 1.14 K` |
| **First-Shell Waters (`≤ 3.5 Å` of ligands)** | `5.9 ± 0.3` waters/frame (`5.92` active bridging waters/frame) |
| **Post-MD 3D CIP `(1S,2R)` Retention (Copy A / B)** | **`100.0%`** (`100/100`) / **`100.0%`** (`100/100`) |

### 3.2 Closed-Lid Anchor & π-Stacking Occupancies in Competing Explicit TIP3P Solvent

| Closed-Lid Interaction | Mean ± SD (Å) | Occupancy `≤ 3.5 Å` (or `≤ 4.5 Å` π) | Occupancy `≤ 4.0 Å` (or `≤ 5.0 Å` π) |
| :--- | :---: | :---: | :---: |
| `Arg238(A) ··· COO⁻` (Closed-Lid Salt Bridge) | `2.77 ± 0.07` | **`100.0%`** | `100.0%` |
| `Arg238(B) ··· COO⁻` (Closed-Lid Salt Bridge) | `2.77 ± 0.06` | **`100.0%`** | `100.0%` |
| `Thr263(A) ··· Polar` (H-Bond Anchor) | `3.37 ± 0.85` | **`66.0%`** | `69.0%` |
| `Thr263(B) ··· Polar` (H-Bond Anchor) | `2.94 ± 0.38` | **`93.0%`** | `96.0%` |
| `Ser162(A) ··· Polar` (Pocket Floor H-Bond) | `4.24 ± 0.46` | **`4.0%`** | `30.0%` |
| `Ser162(B) ··· Polar` (Pocket Floor H-Bond) | `4.08 ± 0.35` | **`7.0%`** | `36.0%` |
| `Tyr167(A) ··· Benzothiophene` (π-Stack Centroid) | `3.74 ± 0.22` | **`100.0%`** | `100.0%` |
| `Tyr167(B) ··· Benzothiophene` (π-Stack Centroid) | `3.70 ± 0.21` | **`100.0%`** | `100.0%` |
| `NSP-STING-01(A) ··· (B)` (2:1 Head-to-Tail π-Stack) | `3.79 ± 0.15` | **`100.0%`** | `100.0%` |

### 3.3 Top Explicit Water-Mediated H-Bond Bridges (`Ligand N/O ··· H₂O ··· STING1`, Both Legs `≤ 3.5 Å`)

| Rank | STING1 Residue (Chain) | Occupied Frames | Bridge Occupancy (%) | Mean Bridge Leg Distance (Å) |
| :---: | :--- | :---: | :---: | :---: |
| #1 | **`Gly166(B)`** | `100/100` | **`100.0%`** | `2.71 Å` |
| #2 | **`Gly166(A)`** | `100/100` | **`100.0%`** | `2.73 Å` |
| #3 | **`Arg232(B)`** | `100/100` | **`100.0%`** | `2.75 Å` |
| #4 | **`Tyr240(A)`** | `100/100` | **`100.0%`** | `2.75 Å` |
| #5 | **`Tyr240(B)`** | `100/100` | **`100.0%`** | `2.75 Å` |
| #6 | **`Arg232(A)`** | `100/100` | **`100.0%`** | `2.76 Å` |
| #7 | **`Arg238(B)`** | `100/100` | **`100.0%`** | `2.88 Å` |
| #8 | **`Arg238(A)`** | `99/100` | **`99.0%`** | `2.90 Å` |
| #9 | **`Thr263(B)`** | `30/100` | **`30.0%`** | `2.92 Å` |
| #10 | **`Thr263(A)`** | `16/100` | **`16.0%`** | `2.93 Å` |

---

## 4. Verified Output Artifacts

- **Prospective Leads Table:** [nsp_sting_prospective_leads.csv](file:///F:/NORTHSTAR_OS/Projects/NSP_MATH_SCIENCE_SPRINT_V2_20261219/sting1_discovery/prospective_leads_3d/nsp_sting_prospective_leads.csv) & [nsp_sting_prospective_leads.json](file:///F:/NORTHSTAR_OS/Projects/NSP_MATH_SCIENCE_SPRINT_V2_20261219/sting1_discovery/prospective_leads_3d/nsp_sting_prospective_leads.json)
- **Master 3D & MD Results JSON:** [sting1_prospective_3d_md_results.json](file:///F:/NORTHSTAR_OS/Projects/NSP_MATH_SCIENCE_SPRINT_V2_20261219/sting1_discovery/prospective_leads_3d/sting1_prospective_3d_md_results.json)
- **Representative Explicit-Water PDB (Frame `29`, `t = 72.5 ps`, retaining `11` explicit first-shell/bridging `HOH` within `3.5 Å`):** [STING1_6UKM_NSP_STING_01_tip3p_rep.pdb](file:///F:/NORTHSTAR_OS/Projects/NSP_MATH_SCIENCE_SPRINT_V2_20261219/sting1_discovery/prospective_leads_3d/STING1_6UKM_NSP_STING_01_tip3p_rep.pdb) (mirrored to brain `structures/`)
- **3600 × 2200 px Editorial Plate (Rule 65 QC Verified):** [sting1_prospective_leads_3d_md_v5.png](file:///F:/NORTHSTAR_OS/Projects/NSP_MATH_SCIENCE_SPRINT_V2_20261219/sting1_discovery/prospective_leads_3d/sting1_prospective_leads_3d_md_v5.png) (mirrored to brain dir & `SHARE_PACK_V2/figures/`)
