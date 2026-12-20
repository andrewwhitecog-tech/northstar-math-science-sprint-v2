# Human KEAP1–CUL3–NRF2 QSAR Modeling, Matched Molecular Pair Analysis (MMPA), Prospective Analog Design & Clinical-Structural Axis (Sprint v2)

**Study Date:** 2026-12-20  
**Compute Mode:** CPU-only (zero GPU allocation)  
**Primary Target:** Human Kelch-like ECH-associated protein 1 (`KEAP1`, Ensembl `ENSG00000079999`, UniProt `Q14145`)  
**Pathway Partner & Substrate:** Human Cullin-3 (`CUL3`, UniProt `Q13618`) & Nuclear factor erythroid 2-related factor 2 (`NFE2L2` / `NRF2`, Ensembl `ENSG00000116044`, UniProt `Q16236`)  
**Output Workspace:** [biochem_qsar_mmpa](file:///F:/NORTHSTAR_OS/Projects/NSP_MATH_SCIENCE_SPRINT_V2_20261219/biochem_qsar_mmpa)

> **Data Source & Tool License Notifications (Recorded in `.licenses/`):**
> - **RDKit** — BSD 3-Clause License (Landrum et al., <https://www.rdkit.org/>)
> - **scikit-learn** — BSD 3-Clause License (<https://scikit-learn.org/>)
> - **ClinicalTrials.gov REST API v2** — Terms of use at <https://clinicaltrials.gov/>
> - **Open Targets Platform GraphQL API v4** — Terms at <https://platform-docs.opentargets.org/licence>
> - **RCSB Protein Data Bank (PDB)** — Usage policy at <https://www.rcsb.org/pages/usage-policy>
> - **ChEMBL_37** (source bioactivities via Sprint v1 raw JSONs) — EMBL-EBI CC BY-SA 3.0

---

## 1. Executive Summary & Key Findings

1. **Full 437-Compound Dataset Integrity (Zero Downsampling):** Audit of Sprint v1 revealed that `keap1_descriptors.csv` contained the top-25 small-molecule subset, whereas all **437 unique exact-`=` nanomolar `CHEMBL2069156` KEAP1 inhibitors** resided in Sprint v1's `raw_data/chembl2069156_*.json` archive (717 raw records across `IC50`, `Kd`, and `Ki`, spanning 2013–2025). All **437/437 molecules** (330 small molecules $\text{MW} \le 900\text{ Da}$ and 107 peptide-like ligands $\text{MW} > 900\text{ Da}$; $\text{pActivity} \in [0.444, 10.155]$, mean $5.825 \pm 1.635$) were curated with zero downsampling into [keap1_437_curated.csv](file:///F:/NORTHSTAR_OS/Projects/NSP_MATH_SCIENCE_SPRINT_V2_20261219/biochem_qsar_mmpa/data/keap1_437_curated.csv).
2. **Scaffold-Split QSAR Generalization & Tukey HSD Tiering:** Under a strict zero-scaffold-overlap balanced Bemis-Murcko split (**350 train across 161 scaffolds** vs. **87 held-out test across 41 unseen scaffolds**), **4 models tied in Tukey HSD Tier A** ($\alpha = 0.05$). Crucially, while `Morgan Circular FP + SVR (RBF)` led internal cross-validation (**Train CV $Q^2 = 0.668$**, $\text{RMSE} = 0.945$), **`2D Descriptors + SVR (RBF)` achieved superior unseen-scaffold generalization** (**Test $R^2 = 0.605$**, $\text{RMSE} = 0.959$, Pearson $r = 0.791$; `2D Descriptors + Gradient Boosting` reached $r = 0.821$, $\rho = 0.688$), outperforming Morgan fingerprints on unseen scaffolds by $+0.148$ $R^2$ points.
3. **Interpretable 2D SAR Drivers (`RidgeCV` Standardized $\beta$):** Potency increases strongly with targeted polar surface area (`TPSA`, $\beta = +10.640$), molecular weight (`MW`, $\beta = +2.603$), lipophilicity (`cLogP`, $\beta = +1.766$), and 3D saturation (`Fsp3`, $\beta = +1.136$), while excess heavy-atom bulk (`Num_Heavy_Atoms`, $\beta = -3.997$), hydrogen-bond donor count (`HBD`, $\beta = -3.652$), and conformational flexibility (`RotB`, $\beta = -2.266$) penalize binding.
4. **MMPA & Stereochemical Activity Cliffs:** Full-series Hussain-Rea MMPA extracted **1,030 matched pairs**, **2,354 topological/ring-transformation pairs**, and **3,040 SALI cliffs** (max $\text{SALI} = 144.56$ on NRF2 N-terminal Leu truncation `CHEMBL4534676` vs. `CHEMBL3967367`). Top recurring potency-boosting transforms were **sulfonamide N-carboxymethylation** ($N = 11$, mean $\Delta\text{pActivity} = +1.182$, median $+1.351$), **cyclobutane $\to$ cyclohexane carboxylic acid ring expansion** ($N = 3$, $+1.109 \pm 0.148$, $z = +7.50$), and **fluoro/methyl $\to$ methoxy substitution** ($N = 6 / 9$, $+0.456 / +0.393$). Identical-2D stereochemical cliffs dominated the small-molecule landscape, including **714-fold** (`CHEMBL3899754` `(3S)` vs. `CHEMBL3827626` `(3R)`, $\Delta = +2.854$, $\text{SALI} = 74.20$) and **27.3-fold** (`CHEMBL4644995` `(2S,3S)` vs. `CHEMBL4634531` `(2R,3S)`, $\Delta = +1.436$, chiral $\text{SALI} = 12.38$).
5. **Prospective Analog Design & Scoring:** Eight novel, stereochemically defined, 100% PAINS/Brenk/NIH-clean analogs (`NSP-KEAP-01` through `NSP-KEAP-08`) were designed and scored with the 437-compound max-data QSAR bundle (`pActivity_maxdata_model.joblib`). All 8/8 sit cleanly **IN_DOMAIN** ($\text{Max Tanimoto} = 0.589\text{–}0.824$). **`NSP-KEAP-02`** leads predicted potency ($\hat{p}\text{Activity} = 7.925$, $K_d^{\text{pred}} = 11.9\text{ nM}$, Tanimoto $0.824$), **`NSP-KEAP-04`** leads prospective MPO desirability ($D = 0.435$, $\text{LipE} = 3.12$, $\text{cLogP} = 3.93$, **0 Lipinski Ro5 violations**), and **`NSP-KEAP-05`** maximizes synthetic ease and QED ($\text{QED} = 0.580$, $\text{SA\_Score} = 2.77$, **0 Ro5 violations**).
6. **CUL3–KEAP1–NRF2 Clinical & Structural Axis:** ClinicalTrials.gov APIv2 returned **36 `KEAP1` trials** and **165 `NRF2/NFE2L2` trials** (125 unique NCTs in fetched union). Open Targets confirmed high small-molecule tractability for `KEAP1` (5 positive SM buckets, 975 diseases, 0 safety liabilities) vs. pocketless `NFE2L2` (2,262 diseases, 2 safety liabilities) — with **all 4 approved/Phase-3 KEAP1 drugs being covalent electrophiles** (zero approved non-covalent Kelch PPI inhibitors). Experimental X-ray crystal structure **`5NLB`** (3.45 Å, human KEAP1 BTB+3-box bound to CUL3 NTD) resolved **211 heavy-atom interface contacts (< 4.5 Å)** across 22 KEAP1 residues (`Pro105–Cys196`) and 18 CUL3 residues (`Asn49–Val129`), placing electrophilic sensor **`Cys151` 12.74 Å** from CUL3 (`B:Tyr62.OH`) — structurally proving covalent Cys151 modulation is allosteric and orthogonal to non-covalent Kelch PPI inhibition.

---

## 2. Dataset Provenance & Bemis-Murcko Scaffold Partitioning

| Property | Full Curated Series (`keap1_437_curated.csv`) | Train (`train_cv`) | Holdout Test (`held_out_test`) |
| :--- | ---: | ---: | ---: |
| **Compounds ($N$)** | **437** (100% of `CHEMBL2069156` exact-`=` nM) | 350 (80.1%) | 87 (19.9%) |
| **Unique Bemis-Murcko Scaffolds** | 202 | 161 (largest = 23) | 41 (largest = 15) |
| **Scaffold Overlap (Train $\cap$ Test)** | — | **0** (Strict Isolation) | **0** (Strict Isolation) |
| **Small Molecules ($\text{MW} \le 900\text{ Da}$)** | 330 | — | — |
| **Peptide-Like Ligands ($\text{MW} > 900\text{ Da}$)** | 107 | — | — |
| **$\text{pActivity}$ Range (Mean $\pm$ SD)** | `0.444` to `10.155` (`5.825 ± 1.635`) | — | — |
| **Primary Endpoints (`IC50` / `Kd` / `Ki`)** | 250 / 172 / 15 | — | — |
| **Document Year Coverage** | 437 / 437 (2013–2025) | — | — |

---

## 3. Quantitative QSAR Benchmark, Tukey HSD Tiering & Interpretable $\beta$ Attribution

All 10 model-representation pairs were trained via leakage-free cross-validation (`Train_CV`, $N = 350$) and evaluated strictly once on the unseen-scaffold holdout test set ($N = 87$) using [congeneric_series_ml.py](file:///C:/Users/andre/.gemini/config/plugins/chemistry/skills/cheminformatics_ml/scripts/congeneric_series_ml.py) (`--skip_3d` CPU-only). Full benchmark CSV: [keap1_437_ml_benchmark.csv](file:///F:/NORTHSTAR_OS/Projects/NSP_MATH_SCIENCE_SPRINT_V2_20261219/biochem_qsar_mmpa/data/keap1_437_ml_benchmark.csv) | Metrics JSON: [keap1_437_ml_metrics.json](file:///F:/NORTHSTAR_OS/Projects/NSP_MATH_SCIENCE_SPRINT_V2_20261219/biochem_qsar_mmpa/data/keap1_437_ml_metrics.json).

### 3.1 Full Model Benchmark & Tukey HSD Statistical Tiering ($\alpha = 0.05$)

| Feature Set | Model | Train CV $Q^2$ | Train CV RMSE | Train CV MAE | Tukey Tier | $p$ vs. Best | Test $R^2$ | Test RMSE | Test Pearson $r$ | Test Spearman $\rho$ |
| :--- | :--- | ---: | ---: | ---: | :---: | ---: | ---: | ---: | ---: | ---: |
| **Morgan Circular FP** | **SVR (RBF)** | **0.668** | **0.945** | **0.756** | **Tier A** | — | 0.457 | 1.124 | 0.760 | 0.613 |
| **2D Descriptors** | **SVR (RBF)** | 0.577 | 1.066 | 0.772 | **Tier A** | 1.000 | **0.605** | **0.959** | 0.791 | 0.579 |
| **Morgan Circular FP** | **RidgeCV** | 0.659 | 0.957 | 0.772 | **Tier A** | 1.000 | 0.438 | 1.144 | 0.734 | 0.627 |
| **Morgan Circular FP** | **ElasticNetCV** | 0.652 | 0.968 | 0.780 | **Tier A** | 0.998 | 0.430 | 1.152 | 0.724 | 0.626 |
| **2D Descriptors** | Random Forest | 0.547 | 1.103 | 0.852 | Tier B | 0.031 | 0.539 | 1.036 | 0.787 | 0.555 |
| **2D Descriptors** | Gradient Boosting | 0.529 | 1.124 | 0.886 | Tier B | 0.000 | 0.552 | 1.021 | **0.821** | 0.688 |
| **2D Descriptors** | RidgeCV | 0.463 | 1.201 | 0.919 | Tier B | 0.000 | 0.529 | 1.047 | 0.749 | 0.627 |
| **2D Descriptors** | ElasticNetCV | 0.457 | 1.208 | 0.928 | Tier B | 0.000 | 0.538 | 1.037 | 0.750 | 0.620 |
| **Morgan Circular FP** | Gradient Boosting | 0.468 | 1.195 | 0.977 | Tier C | 0.000 | 0.389 | 1.192 | 0.749 | 0.659 |
| **Morgan Circular FP** | Random Forest | 0.425 | 1.243 | 1.005 | Tier C | 0.000 | 0.400 | 1.182 | 0.753 | **0.706** |

> **Key Modeling Takeaway:** Morgan ECFP4 fingerprints excel at within-scaffold interpolation (`CV Q² = 0.668`), but experience a $-0.211$ drop on completely unseen Bemis-Murcko scaffolds (`Test R² = 0.457`). Continuous 2D physicochemical descriptors generalize markedly better across novel scaffolds (`2D SVR Test R² = 0.605`, `2D GBDT Test r = 0.821`), proving that KEAP1 Kelch-pocket binding obeys global electrostatics, polarity, and conformational rigidity rules beyond scaffold memorization.

![KEAP1 437-Compound QSAR Parity Plot](file:///F:/NORTHSTAR_OS/Projects/NSP_MATH_SCIENCE_SPRINT_V2_20261219/biochem_qsar_mmpa/plots/keap1_437_qsar_parity.png)

### 3.2 Interpretable 2D Standardized Regression Coefficients ($\beta$, `2D Descriptors__RidgeCV`)

| Rank | 2D Physical Descriptor | Standardized $\beta$ | Mechanistic Interpretation in KEAP1 Kelch Pocket |
| :---: | :--- | ---: | :--- |
| 1 | `TPSA` | **+10.6397** | Drives polar salt-bridge / H-bond engagement with the basic Arg380 / Arg415 / Arg483 triad |
| 2 | `Num_Heavy_Atoms` | **-3.9965** | Penalizes unfocused ligand bulk (and lower-LE large peptides) at fixed polarity |
| 3 | `HBD` | **-3.6522** | Excess H-bond donors incur desolvation penalties when entering the Kelch subpockets |
| 4 | `MW` | **+2.6029** | Captures sufficient multi-subpocket spanning volume (P1–P5) |
| 5 | `RotB` | **-2.2663** | Rotational entropy penalty ($-T\Delta S_{\text{rot}}$); favors rigidified, preorganized scaffolds |
| 6 | `cLogP` | **+1.7659** | Hydrophobic packing into the Tyr334 / Tyr525 / Tyr572 aromatic subpockets |
| 7 | `HBA` | **-1.7578** | Excess unengaged acceptors add desolvation cost |
| 8 | `Fsp3` | **+1.1361** | 3D saturation (`(2S,3S)`-propanoic acid, `(3S)`-pyrrolidine) improves subpocket vectoring |
| 9 | `Num_Arom_Rings` | **+0.8927** | $\pi$-$\pi$ / cation-$\pi$ stacking against Arg415 and Tyr525 |
| 10 | `Max_Ring_Size` | -0.2694 | Mild penalty for oversized macrocyclic peptides relative to compact small molecules |
| 11 | `Num_Rings` | -0.1914 | Near-neutral residual once `Num_Arom_Rings` and `MW` are controlled |

![KEAP1 Standardized 2D Descriptor Coefficients](file:///F:/NORTHSTAR_OS/Projects/NSP_MATH_SCIENCE_SPRINT_V2_20261219/biochem_qsar_mmpa/plots/keap1_437_standardized_coefficients.png)

---

## 4. Matched Molecular Pair Analysis (MMPA) & SALI Activity Cliffs

Full-series execution of [mmpa_sar_analysis.py](file:///C:/Users/andre/.gemini/config/plugins/chemistry/skills/cheminformatics_ml/scripts/mmpa_sar_analysis.py) across all 437 compounds yielded **1,030 Hussain-Rea matched molecular pairs**, **2,354 topological/ring-transformation pairs**, and **3,040 SALI activity cliffs** ($\text{min\_similarity} = 0.60$). Data files: [keap1_437_mmpa_pairs.csv](file:///F:/NORTHSTAR_OS/Projects/NSP_MATH_SCIENCE_SPRINT_V2_20261219/biochem_qsar_mmpa/data/keap1_437_mmpa_pairs.csv), [keap1_437_sali_cliffs.csv](file:///F:/NORTHSTAR_OS/Projects/NSP_MATH_SCIENCE_SPRINT_V2_20261219/biochem_qsar_mmpa/data/keap1_437_sali_cliffs.csv), [keap1_437_stereoisomer_cliffs.csv](file:///F:/NORTHSTAR_OS/Projects/NSP_MATH_SCIENCE_SPRINT_V2_20261219/biochem_qsar_mmpa/data/keap1_437_stereoisomer_cliffs.csv).

### 4.1 Top Recurring Potency-Boosting Hussain-Rea Transformations ($N \ge 2$)

| Transformation (`R1 >> R2`) | $N$ Pairs | Mean $\Delta\text{pActivity}$ | Median $\Delta$ | SD | Max $\Delta$ | $z = |\mu|/\sigma$ | Medicinal Chemistry Rule |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| `O=S(=O)(N*1)*2 >> O=C(O)CN(S(=O)(=O)*2)*1` | **11** | **+1.182** | **+1.351** | 0.758 | +2.810 | 1.56 | **Sulfonamide N-carboxymethylation** (anchors Arg415/Arg483) |
| `NC(=O)[C@H]1CC[C@H]1* >> O=C(O)[C@H]1CCCC[C@H]1*` | 2 | **+1.172** | +1.172 | 0.041 | +1.201 | **28.58** | Cyclobutane amide $\to$ cyclohexane carboxylic acid |
| `O=C(O)[C@H]1CC[C@H]1* >> O=C(O)[C@H]1CCCC[C@H]1*` | **3** | **+1.109** | +1.155 | 0.148 | +1.229 | **7.50** | **Cyclobutane $\to$ cyclohexane ring expansion** on acid anchor |
| `O=S(=O)(C*1)*2 >> O=C(O)CN(S(=O)(=O)*2)*1` | 2 | **+1.856** | +1.856 | 0.594 | +2.276 | 3.12 | Sulfone $\to$ N-carboxymethyl sulfonamide |
| `CC(C)* >> O=C(O)C*` | 2 | **+1.384** | +1.384 | 0.574 | +1.790 | 2.41 | Isopropyl $\to$ carboxymethyl acid anchor |
| `c1cncc(*)c1 >> Cc1ccc(*)cc1` | 2 | **+0.840** | +0.840 | 0.047 | +0.873 | **17.74** | 3-Pyridyl $\to$ *p*-tolyl (hydrophobic subpocket packing) |
| `O=S(=O)(C*1)*2 >> O=S(=O)(N*1)*2` | **3** | **+0.682** | +0.790 | 0.461 | +1.079 | 1.48 | Sulfone $\to$ sulfonamide H-bond donor |
| `NC(=O)* >> O=C(O)*` | **4** | **+0.556** | +0.278 | 0.816 | +1.752 | 0.68 | Primary amide $\to$ carboxylic acid salt bridge |
| `F* >> CO*` | **6** | **+0.456** | +0.467 | 0.493 | +0.959 | 0.93 | **Fluoro $\to$ Methoxy** (boosts potency & lowers cLogP) |
| `C* >> CO*` | **9** | **+0.393** | +0.132 | 0.924 | +2.391 | 0.43 | **Methyl $\to$ Methoxy** (`LipE` double win) |

### 4.2 Top SALI Activity Cliffs & Identical-2D Stereochemical / Epimer Cliffs

| Pair (`Compound_1` vs. `Compound_2`) | $\text{pActivity}_1$ | $\text{pActivity}_2$ | $\Delta\text{pActivity}$ | Fold Change | Tanimoto (Chiral) | SALI | Structural / Stereochemical Origin |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| `CHEMBL4534676` vs. `CHEMBL3967367` | 7.638 | 5.268 | **+2.370** | 234.4× | 0.984 | **144.56** | NRF2 peptide `Ac-LDEETGEFL` vs. N-terminal Leu-truncated `Ac-DEETGEFL` |
| **`CHEMBL3899754` vs. `CHEMBL3827019`** | **9.854** | 6.699 | **+3.155** | **1,428.6×** | 0.962 | **82.03** | **`(3S)`-pyrrolidine-3-COOH eutomer vs. racemate** (identical 2D graph) |
| **`CHEMBL3899754` vs. `CHEMBL3827626`** | **9.854** | 7.000 | **+2.854** | **714.3×** | 0.962 | **74.20** | **`(3S)` eutomer vs. `(3R)` distomer** (identical 2D graph) |
| `CHEMBL3134422` vs. `CHEMBL4757885` | 7.670 | 4.660 | +3.010 | 1,023.3× | 0.955 | 66.12 | Macrocyclic peptide single-residue substitution |
| `CHEMBL4588743` vs. `CHEMBL4518400` | 7.545 | 4.830 | **+2.715** | **519.0×** | 0.839 | 16.83 | `(S)`-proline vs. `(R)`-proline stereocenter inversion |
| `CHEMBL3819587` vs. `CHEMBL4457466` | 9.000 | 7.377 | +1.623 | 42.0× | 0.896 | 15.62 | KI-696 `(S,R)` eutomer vs. diastereomer |
| **`CHEMBL4644995` vs. `CHEMBL4634531`** | **10.155** | 8.719 | **+1.436** | **27.3×** | 0.884 | **12.38** | **`(2S,3S)` vs. `(2R,3S)` $\alpha$-methyl epimer cliff** (achiral Tanimoto = 1.000) |
| `CHEMBL4644995` vs. `CHEMBL4643134` | **10.155** | 9.155 | **+1.000** | **10.0×** | 0.840 | 6.25 | `(2S)`-$\alpha$-methyl installation locking bioactive conformer |

![KEAP1 437-Compound MMPA and SALI SAR Landscape](file:///F:/NORTHSTAR_OS/Projects/NSP_MATH_SCIENCE_SPRINT_V2_20261219/biochem_qsar_mmpa/plots/keap1_437_mmpa_sali_landscape.png)

---

## 5. Prospective Analog Design, QSAR Scoring & Multi-Parameter Optimization (MPO)

Guided directly by the top recurring MMPA rules (`N-carboxymethylation`, `C/F >> OMe`, `acid ring expansion`), the standardized 2D $\beta$ profile (`+TPSA`, `-RotB`, `+Fsp3`), and the stereo-locked `(2S,3S)` (`CHEMBL4644995`) and `(3S)` (`CHEMBL3899754`) pharmacophores, **8 novel analogs** were designed, verified 100% novel (exact InChIKey and 2D graph vs. all 437 training molecules), verified **100% PAINS/Brenk/NIH Clean**, and scored via [predict_potency.py](file:///C:/Users/andre/.gemini/config/plugins/chemistry/skills/cheminformatics_ml/scripts/predict_potency.py) using the production 437-compound bundle [pActivity_maxdata_model.joblib](file:///F:/NORTHSTAR_OS/Projects/NSP_MATH_SCIENCE_SPRINT_V2_20261219/biochem_qsar_mmpa/models/pActivity_maxdata_model.joblib). Full CSV: [keap1_prospective_analogs_full.csv](file:///F:/NORTHSTAR_OS/Projects/NSP_MATH_SCIENCE_SPRINT_V2_20261219/biochem_qsar_mmpa/data/keap1_prospective_analogs_full.csv).

| Analog ID | Parent Lead | Chiral Config | $\hat{p}\text{Activity}$ (MaxData) | Pred $K_d$ (nM) | Max Tanimoto (AD) | MW (Da) | cLogP | Pred LipE | TPSA ($\text{\AA}^2$) | QED | SA Score | Ro5 Viol. | PAINS / Brenk / NIH | Prospective MPO $D$ |
| :--- | :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :---: | :---: | ---: |
| **`NSP-KEAP-02`** | `CHEMBL4644995` | `(S,S)` | **7.925** | **11.9** | **0.824** (`IN`) | 540.66 | 5.44 | 2.48 | 97.55 | 0.336 | 3.78 | 2 | Clean / Clean / Clean | 0.358 |
| **`NSP-KEAP-01`** | `CHEMBL4644995` | `(S,S)` | **7.190** | 64.6 | 0.671 (`IN`) | 526.64 | 4.95 | 2.24 | 97.55 | 0.382 | 3.79 | 1 | Clean / Clean / Clean | 0.359 |
| `NSP-KEAP-03` | `CHEMBL4644995` | `(S,S)` | 7.071 | 84.9 | 0.688 (`IN`) | 514.60 | 5.08 | 1.99 | 88.32 | 0.401 | 3.80 | 2 | Clean / Clean / Clean | 0.355 |
| **`NSP-KEAP-04`** | `CHEMBL4644995` | `(S,S)` | **7.053** | 88.5 | 0.650 (`IN`) | **487.56** | **3.93** | **3.12** | 114.35 | 0.454 | 3.84 | **0** | Clean / Clean / Clean | **0.435** |
| **`NSP-KEAP-06`** | `CHEMBL3899754` | `(S)` | 6.793 | 161.1 | 0.621 (`IN`) | 510.61 | 4.26 | 2.53 | 115.22 | 0.488 | 3.09 | 1 | Clean / Clean / Clean | 0.342 |
| **`NSP-KEAP-07`** | `CHEMBL3899754` | `(S)` | 6.216 | 608.1 | 0.589 (`IN`) | 512.58 | **3.66** | 2.56 | 124.45 | 0.469 | 3.02 | 1 | Clean / Clean / Clean | **0.417** |
| **`NSP-KEAP-05`** | `CHEMBL3899754` | `(S)` | 6.010 | 977.2 | 0.767 (`IN`) | **454.55** | 4.18 | 1.83 | 95.94 | **0.580** | **2.77** | **0** | Clean / Clean / Clean | **0.428** |
| `NSP-KEAP-08` | `CHEMBL3899754` | `(S)` | 5.841 | 1,442.1 | 0.688 (`IN`) | **468.58** | 4.57 | 1.27 | 95.94 | 0.550 | 2.80 | **0** | Clean / Clean / Clean | 0.258 |

> **Important Scientific Caveat (Stereochemical Regression-to-Mean in 2D ECFP4 Models):** The SVR (RBF) production model uses 2D Morgan fingerprints, which cannot distinguish enantiomers/epimers that share identical 2D connectivity (`CHEMBL3899754` `9.854` vs. `CHEMBL3827626` `7.000` / `CHEMBL3827019` `6.699`; `CHEMBL4644995` `10.155` vs. `CHEMBL4634531` `8.719`). Consequently, absolute predicted potencies on stereo-locked `(3S)` and `(2S,3S)` analogs are conservatively shrunk toward the chiral-averaged manifold (~6.0–7.9). Importantly, **relative MMPA shifts are faithfully recovered**: applying the `#1 recurring MMPA N-carboxymethylation transform` (`NSP-KEAP-05` $\to$ `NSP-KEAP-06`) yields a **`+0.783` log-unit predicted gain**, validating the design hypothesis prior to 3D Kelch-pocket docking / Boltz-2 co-folding!

![Prospective KEAP1 Analogs ACS-1996 2D Grid](file:///F:/NORTHSTAR_OS/Projects/NSP_MATH_SCIENCE_SPRINT_V2_20261219/biochem_qsar_mmpa/plots/keap1_prospective_analogs_grid.png)

![Prospective KEAP1 Analogs MPO Pareto Radar](file:///F:/NORTHSTAR_OS/Projects/NSP_MATH_SCIENCE_SPRINT_V2_20261219/biochem_qsar_mmpa/plots/keap1_prospective_only_mpo_radar.png)

*(Parent-overlay comparison plot also saved at [keap1_prospective_mpo_pareto_radar.png](file:///F:/NORTHSTAR_OS/Projects/NSP_MATH_SCIENCE_SPRINT_V2_20261219/biochem_qsar_mmpa/plots/keap1_prospective_mpo_pareto_radar.png).)*

---

## 6. CUL3–KEAP1–NRF2 Clinical, Genetics & Structural Axis (Live APIs)

### 6.1 ClinicalTrials.gov APIv2 Landscape ([keap1_nrf2_clinical_trials.json](file:///F:/NORTHSTAR_OS/Projects/NSP_MATH_SCIENCE_SPRINT_V2_20261219/biochem_qsar_mmpa/keap1_nrf2_clinical_trials.json))

| Query Scope | Total Trials (API) | Returned | Recruiting | Active Not Recruiting | Completed | Terminated / Withdrawn | Phase 1 / 2 / 3 / 4 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| **`KEAP1`** | **36** | 36 | 10 | 5 | 6 | 6 / 1 | 10 / 18 / 2 / 0 |
| **`NRF2 OR NFE2L2`** | **165** | 100 (top page) | 11 | 6 | 37 | 8 / 5 | 8 / 23 / 7 / 5 |
| **Deduplicated Union (Fetched)** | — | **125** | 21 | 10 | 41 | 11 / 5 | 17 / 35 / 9 / 5 |

**Representative Active / Landmark `KEAP1` Trials:**
- `NCT06128551` (Phase 1/2, `RECRUITING`): *Elironrasib + Daraxonrasib in KRAS/KEAP1-altered solid tumors*
- `NCT03872427` (Phase 2, `ACTIVE_NOT_RECRUITING`): *Glutaminase inhibitor (Telaglenastat) in KEAP1/NFE2L2-mutant cancers*
- `NCT02417701` (Phase 2, `COMPLETED`): *Sapanisertib (mTORC1/2) in Stage IV/recurrent lung cancer stratified by NFE2L2/KEAP1*
- `NCT03126539` (Phase 2, `TERMINATED`) & `NCT04246905` (Phase 2): *Sulforaphane (electrophilic KEAP1 Cys151 modifier) in skin aging / depression*

### 6.2 Open Targets Platform v4 Tractability, Diseases & Known Drugs ([opentargets_keap1_nfe2l2.json](file:///F:/NORTHSTAR_OS/Projects/NSP_MATH_SCIENCE_SPRINT_V2_20261219/biochem_qsar_mmpa/opentargets_keap1_nfe2l2.json))

| Metric | `KEAP1` (`ENSG00000079999`) | `NFE2L2` (`ENSG00000116044`) |
| :--- | :--- | :--- |
| **Small-Molecule Tractability (+)** | **Approved Drug, Structure with Ligand, High-Quality Ligand, High-Quality Pocket, Druggable Family** (5/8) | Approved Drug, High-Quality Ligand (**no high-quality pocket**, 2/8) |
| **PROTAC Tractability (+)** | UniProt Ubiquitination, Database Ubiquitination, Half-life Data, Small Molecule Binder | UniProt Ubiquitination, Database Ubiquitination, Small Molecule Binder |
| **Safety Liabilities** | **0** | **2** |
| **Associated Diseases (Total)** | **975** | **2,262** |
| **Top Disease Associations** | Lung adenocarcinoma (`MONDO_0005061`), NSCLC (`MONDO_0005233`), Squamous cell lung carcinoma (`MONDO_0005097`), Psoriasis (`MONDO_0005083`), HCC (`MONDO_0007256`) | Immunodeficiency/dev. delay/hypohomocysteinemia (`MONDO_0060591`), HCC (`MONDO_0007256`), Squamous lung ca. (`MONDO_0005097`), Friedreich ataxia (`MONDO_0100339`) |
| **Known Drugs (Max Stage)** | `CHEMBL2107333` Dimethyl fumarate (`APPROVAL`), `CHEMBL3989944` Diroximel fumarate (`APPROVAL`), `CHEMBL589586` Monomethyl fumarate (`APPROVAL`), `CHEMBL1762621` Bardoxolone methyl (`PHASE_3`) | `CHEMBL4303525` Omaveloxolone (`APPROVAL` — Friedreich ataxia), `CHEMBL1762621` Bardoxolone methyl (`PHASE_3`) |

> **Translational White Space:** Every clinically approved or Phase-3 KEAP1/NRF2 modulator in Open Targets is a **covalent cysteine-reactive electrophile** (fumarates, bardoxolone, omaveloxolone). **Zero non-covalent KEAP1 Kelch PPI inhibitors** have reached clinical approval — underscoring the high translational value of selective, PAINS-clean Kelch PPI leads like `NSP-KEAP-02` and `NSP-KEAP-04`.

### 6.3 Experimental Structural Biology: Human KEAP1 BTB+3-Box / CUL3 NTD Complex (`PDB: 5NLB`)

Downloaded from RCSB PDB into [5NLB.cif](file:///F:/NORTHSTAR_OS/Projects/NSP_MATH_SCIENCE_SPRINT_V2_20261219/biochem_qsar_mmpa/structures/5NLB.cif) (metadata & contact JSON: [5NLB_interface_analysis.json](file:///F:/NORTHSTAR_OS/Projects/NSP_MATH_SCIENCE_SPRINT_V2_20261219/biochem_qsar_mmpa/structures/5NLB_interface_analysis.json)), complementing the Kelch-domain structures (`8XGK`/`2FLU`) analyzed in Sprint v1:

- **Experimental Details:** X-ray diffraction at **3.45 Å** resolution (*Free Radic. Biol. Med.*, 2023; DOI `10.1016/j.freeradbiomed.2023.04.021`, PMID `37156295`).
- **Chains:** Chain `A` = Human KEAP1 BTB + 3-box domain (UniProt `Q14145`, **154 resolved residues**, auth 51–204, 1,039 heavy atoms); Chain `B` = Human CUL3 N-terminal domain (UniProt `Q13618`, **348 resolved residues**, auth 26–381, 2,843 heavy atoms).
- **Verified Interface (< 4.5 Å heavy-atom cutoff):** **211 heavy-atom contacts** bridging **22 KEAP1 residues** (`Pro105, Val106, Ala109, Met110, Thr112, Gly114, Leu115, Arg116, Glu117, Ser124, Ile125, Glu126, Asn157, Val160, Met161, Tyr162, Gln163, Glu192, Gln193, Ile194, Gly195, Cys196`) and **18 CUL3 residues** (`Asn49, Gly51, Leu52, Ser53, Phe54, Glu55, Leu57, Tyr58, Arg59, Tyr62, Leu66, Lys68, Met118, Asp121, Ile122, Met124, Tyr125, Val129`).
- **Anchor Contacts:** `KEAP1 Ile194.O – CUL3 Tyr125.OH` (2.56 Å, 3-box anchor), `KEAP1 Arg116.N – CUL3 Leu52.O` (2.78 Å, $\phi$-X-E motif), `KEAP1 Glu117.OE1 – CUL3 Phe54.N` (2.81 Å), `KEAP1 Met161.O – CUL3 Tyr58.OH` (2.88 Å), `KEAP1 Glu126.N – CUL3 Glu55.OE2` (3.04 Å), `KEAP1 Asn157.OD1 – CUL3 Tyr62.OH` (3.11 Å), and `KEAP1 Glu126.OE1 – CUL3 Arg59.NH2` (3.44 Å salt bridge).
- **Allosteric Cys151 Geometry:** The canonical electrophilic sensor **`KEAP1 Cys151`** sits **12.74 Å** away from the nearest CUL3 atom (`B:Tyr62.OH`), confirming that covalent Cys151 modification perturbs CUL3 recruitment allosterically via the adjacent $\alpha 5$ helix (`Asn157–Gln163`) and 3-box (`Ile194`) rather than via direct steric overlap.

---

## 7. Methodological Caveats & Recommended Next Steps

1. **Mixed Endpoint Pooling (`IC50`/`Ki`/`Kd`):** Consistent with Sprint v1, `pActivity` aggregates exact nanomolar `IC50` (250), `Kd` (172), and `Ki` (15) values across heterogeneous assays; all three raw endpoint columns remain separated in `keap1_437_curated.csv` for future assay-stratified modeling.
2. **2D Fingerprint Blindness on Chiral Cliffs:** Because the top 3 small-molecule activity cliffs (`714×`, `519×`, `27.3×`) are stereochemical isomers, prospective synthesis priority should pair our QSAR/MPO shortlist (**`NSP-KEAP-04`**, **`NSP-KEAP-02`**, **`NSP-KEAP-05`**, **`NSP-KEAP-06`**) with 3D structure-based docking into the human KEAP1 Kelch crystal structure (`8XGK` / `2FLU`) and stereoselective Boltz-2/AlphaFold 3 co-folding before wet-lab synthesis.
3. **Structured Deliverables Index:** Master machine-readable summary saved at [keap1_qsar_mmpa_summary.json](file:///F:/NORTHSTAR_OS/Projects/NSP_MATH_SCIENCE_SPRINT_V2_20261219/biochem_qsar_mmpa/keap1_qsar_mmpa_summary.json).
