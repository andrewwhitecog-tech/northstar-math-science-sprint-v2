# Human STING1 (`TMEM173`) Innate-Immunity Drug Discovery Dossier — Sprint v4

**Generated:** 2026-12-20T13:20:09Z  
**Target:** Human `STING1` (*Stimulator of interferon genes protein*, `TMEM173`, `UniProt Q86WV6`, `ENSG00000184584`, verified `ChEMBL_37` single-protein target **`CHEMBL4523377`**)  
**Figure Plate:** [sting1_discovery_sar_v4.png](file:///F:/NORTHSTAR_OS/Projects/NSP_MATH_SCIENCE_SPRINT_V2_20261219/sting1_discovery/figures/sting1_discovery_sar_v4.png) (`3600 × 2200 px`, Playwright 2x Retina, Rule 65 Verified)

![STING1 Discovery Editorial Plate](file:///F:/NORTHSTAR_OS/Projects/NSP_MATH_SCIENCE_SPRINT_V2_20261219/sting1_discovery/figures/sting1_discovery_sar_v4.png)

---

## 1. Executive Summary & Target Verification

- **Live Target Resolution:** Prompt placeholder `CHEMBL3562184` returned HTTP 404 on live `ChEMBL_37` (`2026-05-01`). Querying `target_components__accession=Q86WV6` resolved the exact human single-protein target **`CHEMBL4523377`** (*Stimulator of interferon genes protein*, *Homo sapiens*, 7,489 total bioactivities).
- **Full-Series Curation (Zero Downsampling):** Harvested all **2,422** exact-`=` nanomolar `IC50`/`EC50`/`Ki`/`Kd` records -> standardized and deduplicated to **1,186 unique compounds** spanning **385 Bemis–Murcko scaffolds** (`pActivity` range **2.713–11.395**, median **5.814**; **540 Agonists**, **424 Binders**, **222 Antagonists/Inhibitors**).
- **Predictive QSAR (0% Scaffold Overlap):** On a balanced Bemis–Murcko scaffold split (**949 Train / 307 scaffolds** vs **237 Unseen-Scaffold Test / 78 scaffolds**), **`Morgan Circular FP + RidgeCV`** won Tukey HSD Tier A (`Train CV Q² = 0.632`, `RMSE = 0.808`, **`Unseen-Scaffold Test R² = 0.545`**, `RMSE = 0.752`, Pearson r = **0.753**, Spearman ρ = **0.725**), tied statistically in Tier A with `Morgan FP + SVR (RBF)` (p = 1.000) and `Morgan FP + ElasticNetCV` (p = 0.971).
- **MMPA & Activity Cliffs:** Identified **4,235 Hussain–Rea matched molecular pairs** and **24,131 SALI activity cliffs** (Tanimoto ≥ 0.60, max **SALI = 167.72**, max **|ΔpActivity| = 7.07** / **11.7-million-fold** monomer-to-bivalent-diABZI dimerization jump).
- **Translational Reality:** **32 verified human STING1 clinical trials** (ClinicalTrials.gov APIv2, 0 false positives: 20 Phase 1, 8 Phase 2, 1 Phase 3 SAVI, 1 Early Phase 1, 2 Observational) show **41% termination** (13 terminated, 2 withdrawn, 13 completed, 2 recruiting) driven by intratumoral CDN delivery limits and systemic cytokine/T-cell toxicity. Open Targets v4 (`ENSG00000184584`) maps **1,263 associated diseases** (led by SAVI `0.7430`), **0 safety liabilities**, positive SM `Structure with Ligand` + `High-Quality Ligand` tractability, and **3/4 PROTAC tractability** buckets.
- **Experimental Dimer Structural Biology:** Downloaded and quantified both **`6DXL`** (`2.45 Å`, *Nature* 2018, complete homodimer Chains A+B bound to `HG4` diABZI in the **open-lid** state) and **`6UKM`** (`1.74 Å`, *Science* 2020, oral `MSA-2` `QAD` in the **closed-lid** state with a direct **2.98 Å** `Arg238` salt bridge).

---

## 2. ChEMBL_37 Full-Series Curation & Pareto-Optimal Leads

- **Safety & Med-Chem Filters:** PAINS clean **1,166/1,186 (98.3%)** · Brenk clean **358/1,186 (30.2%)** · NIH clean **648/1,186 (54.6%)** · All 3 clean **338/1,186 (28.5%)**.
- **Pareto Front (max `pActivity`, max `QED`, min `SA_Score`, PAINS-clean):** **54 non-dominated compounds**, spanning the `4.0 pM` bivalent diABZI potency apex (`CHEMBL5187131`, `pActivity = 11.395`, `MW = 916.0`, `QED = 0.053`) to compact, 100% PAINS/Brenk/NIH-clean oral drug-like leads (`QED = 0.58–0.85`):

| Compound ID | Chemotype / Role | Endpoint | pActivity (nM) | QED | SA | cLogP | MW | Filters |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `CHEMBL189963` | Palbociclib (Repurposed Binder) | Kd | 8.221 (6.0 nM) | 0.575 | 2.87 | 2.97 | 447.5 | Clean (3/3) |
| `CHEMBL5402080` | Indolyl-Urea Antagonist | IC50 | 7.939 (11.5 nM) | 0.627 | 1.92 | 4.77 | 299.8 | Clean (3/3) |
| `CHEMBL6199528` | Oral Anthranilic Agonist | EC50 | 6.468 (340.0 nM) | 0.713 | 3.04 | 2.53 | 371.3 | Clean (3/3) |
| `CHEMBL5995763` | Cyclopropyl MSA-2 Agonist | EC50 | 6.153 (703.0 nM) | 0.852 | 3.37 | 3.58 | 355.2 | Clean (3/3) |

---

## 3. Quantitative QSAR Benchmark, Tukey HSD Tiering & 2D Drivers

Evaluated across 100% of all **1,186** curated compounds with zero scaffold leakage (`ml/sting1_scaffold_split.csv`):

| Feature Set | Model | Train CV Q² | Train CV RMSE | Test R² | Test RMSE | Test Spearman ρ |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Morgan Circular FP | RidgeCV | 0.632 | 0.808 | 0.545 | 0.752 | 0.725 |
| Morgan Circular FP | SVR (RBF) | 0.631 | 0.809 | 0.469 | 0.813 | 0.614 |
| Morgan Circular FP | ElasticNetCV | 0.619 | 0.822 | 0.542 | 0.754 | 0.738 |
| 2D Descriptors | SVR (RBF) | 0.521 | 0.922 | 0.359 | 0.893 | 0.671 |
| Morgan Circular FP | Random Forest | 0.444 | 0.993 | 0.228 | 0.980 | 0.578 |
| Morgan Circular FP | Gradient Boosting | 0.433 | 1.002 | 0.205 | 0.994 | 0.614 |
| 2D Descriptors | Random Forest | 0.419 | 1.015 | 0.273 | 0.951 | 0.635 |
| 2D Descriptors | Gradient Boosting | 0.400 | 1.031 | 0.243 | 0.971 | 0.632 |
| 2D Descriptors | RidgeCV | 0.295 | 1.118 | -0.081 | 1.159 | 0.517 |
| 2D Descriptors | ElasticNetCV | 0.258 | 1.147 | -0.202 | 1.223 | 0.458 |

- **Tukey HSD (α = 0.05) Tier A (statistically indistinguishable top tier):** `Morgan Circular FP__RidgeCV` (`MAE = 0.608`), `Morgan Circular FP__SVR (RBF)` (`MAE = 0.610`, p = 1.000), `Morgan Circular FP__ElasticNetCV` (`MAE = 0.624`, p = 0.971).
- **Interpretable Continuous 2D Standardized β Drivers (`2D Descriptors__RidgeCV`):**

| Rank | Descriptor | Standardized β | Effect on STING1 Potency |
| :--- | :--- | :--- | :--- |
| 1 | `cLogP` | +0.5062 | Increases Potency (+) |
| 2 | `TPSA` | +0.4964 | Increases Potency (+) |
| 3 | `HBD` | +0.4943 | Increases Potency (+) |
| 4 | `Max_Ring_Size` | -0.4931 | Decreases Potency (-) |
| 5 | `Num_Rings` | +0.4384 | Increases Potency (+) |
| 6 | `Num_Heavy_Atoms` | -0.3433 | Decreases Potency (-) |
| 7 | `HBA` | +0.2881 | Increases Potency (+) |
| 8 | `MW` | +0.1805 | Increases Potency (+) |
| 9 | `Num_Arom_Rings` | -0.1191 | Decreases Potency (-) |
| 10 | `Fsp3` | +0.0767 | Increases Potency (+) |
| 11 | `RotB` | -0.0499 | Decreases Potency (-) |

---

## 4. Hussain–Rea MMPA & SALI Activity-Cliff Landscape

| Cliff Pair | Medicinal Chemistry Transformation | Tanimoto | |ΔpActivity| | Fold Change | SALI |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CHEMBL5783617 vs CHEMBL5751579` | Sulfamate-Phosphorothioate CDN backbone inversion + 2'-F epimer | 0.986 | 2.30 | 199.5x | 167.72 |
| `CHEMBL5817942 vs CHEMBL4543093` | 2',3'-cGAMP vs 3',3'-cGAMP phosphorothioate linkage isomerism | 0.938 | 4.29 | 19,498.4x | 68.62 |
| `CHEMBL5911979 vs CHEMBL6035148` | 2'-Fluoro ribose epimer flip (arabino vs ribo CDN agonist) | 0.973 | 1.74 | 55.0x | 64.31 |
| `CHEMBL5187131 vs CHEMBL5412376` | Monomer to linked bivalent diABZI dimerization cliff | 0.731 | 7.07 | 11,748,975.5x | 26.25 |

- **Top Recurring MMPA Potency Shifts (N ≥ 5 pairs):**
  - Ribose `2'-OH -> 2'-F` (N = 47 pairs): **+0.601 pActivity** (4.0× median potency boost via ribose pucker preorganization)
  - `Adenine -> Hypoxanthine` nucleobase (N = 24 pairs): **+0.709 pActivity** (5.1× boost)
  - Aryl `Me -> Cl` (N = 21 pairs): **+0.294 pActivity**
  - `4-Fluoroimidazole -> 3-Cyanopyrrole` (N = 10 pairs): **−0.982 pActivity** (9.6× loss)
  - Ribose `2'-OH -> 2'-NH2` (N = 9 pairs): **+0.925 pActivity** (8.4× boost)
  - `Acetate -> (S)-alpha-Methylpropionate` (N = 6 pairs): **+0.326 pActivity** (±0.230, low-variance MSA-2 chiral α-Me boost)

---

## 5. Translational Axis: ClinicalTrials.gov, Open Targets v4 & `6DXL`/`6UKM` Crystals

### ClinicalTrials.gov APIv2 (`N = 32` Verified STING1 Trials; 197 Non-STING1 False Positives Excluded)
- **Highest Phase:** Phase 1 (**20**), Phase 2 (**8**), Phase 3 SAVI (`NCT04517253` Baricitinib, **1**), Early Phase 1 (**1**), Observational/NA (**2**).
- **Status / Attrition:** Completed (**13**), Terminated (**13**), Withdrawn (**2**), Recruiting (**2** — `NCT06022029` ONM-501 & `NCT06601296` IMSA101), Unknown (**2**).

### Open Targets Platform v4 (`ENSG00000184584`, `1,263` Associated Diseases)
- **Tractability:** Small-Molecule (`Structure with Ligand ✓`, `High-Quality Ligand ✓`); PROTAC (`UniProt Ubiquitination ✓`, `Database Ubiquitination ✓`, `Small Molecule Binder ✓`); Other Clinical (`Advanced Clinical ✓`, `ADU-S100` Phase 2); **0 Safety Liabilities**; gnomAD constraint `LoF o/e = 0.601`, `Mis o/e = 0.767`, `Syn o/e = 0.959`.

| Disease ID | Disease Name | Overall Score |
| :--- | :--- | :--- |
| `MONDO_0014405` | STING-associated vasculopathy with onset in infancy | 0.7430 |
| `MONDO_0100096` | COVID-19 | 0.4846 |
| `MONDO_0005502` | dengue disease | 0.4798 |
| `MONDO_0005420` | hypothyroidism | 0.4723 |
| `MONDO_0005091` | severe acute respiratory syndrome | 0.3791 |
| `MONDO_0018827` | familial chilblain lupus | 0.3716 |
| `EFO_1001898` | mucositis | 0.3325 |
| `GO_0009314` | response to radiation | 0.3320 |

### Experimental Human STING1 Crystal Pocket Quantification (`6DXL` vs `6UKM`)
- **`6DXL`** (`2.45 Å`, *Nature* 2018, PMID 30405246): Complete homodimer (Chains A & B) bound to bivalent `diABZI` (`HG4`, 50 heavy atoms, 16 direct contacts ≤ 4.0 Å) in the **open-lid** state (`Arg232`/`Arg238` lid loop remains disordered).
- **`6UKM`** (`1.74 Å`, *Science* 2020, PMID 32820094): Oral `MSA-2` (`QAD`, 20 heavy atoms, 8 direct contacts ≤ 4.0 Å, 3 water bridges) bound in the **closed-lid** state making a direct **2.98 Å** salt bridge with `Arg238`.

| Canonical Residue | `6DXL` (diABZI Open-Lid Ch.A / Ch.B) | `6UKM` (MSA-2 Closed-Lid Ch.A) |
| :--- | :--- | :--- |
| `Ser162` | 2.92 A (OG-N09) / 2.71 A (OG-N60) | 3.00 A (OG-C12) |
| `Tyr167` | 3.51 A (OH-N85) / 3.49 A (OH-N80) | 3.40 A (CD1-C8) |
| `Arg232` | Unresolved (Open-Lid Loop) | 5.05 A (NH2-C13) |
| `Arg238` | Unresolved (Open-Lid Loop) | 2.98 A (NH2-O) |
| `Glu260` | 4.94 A (OE2-N85) / 4.83 A (OE1-N80) | 4.75 A (OE1-C9) |
| `Thr263` | 2.98 A (OG1-O19) / 3.28 A (CB-O51) | 2.71 A (OG1-O1) |
| `Thr267` | 5.45 A (OG1-C11) / 4.75 A (OG1-C01) | 6.40 A (OG1-C12) |

---

## 6. Licenses & Provenance

All external data sources and skill toolchains were accessed strictly via official skill wrapper scripts and logged in `.licenses/`:
- **ChEMBL_37 (EMBL-EBI):** CC BY-SA 3.0 (`https://chembl.gitbook.io/chembl-interface-documentation/about`)
- **RDKit & scikit-learn:** BSD-3-Clause License
- **Open Targets Platform v4:** `https://platform-docs.opentargets.org/licence`
- **ClinicalTrials.gov APIv2:** `https://clinicaltrials.gov/`
- **RCSB Protein Data Bank (`6DXL`, `6UKM`):** `https://www.rcsb.org/pages/usage-policy`
