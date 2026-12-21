# Human PRMT5·MTA Synthetic Lethality — Full-Series QSAR, Cliffs, 8 Novel Leads & Cooperative Crystal Dossier (Sprint v6)

**Target:** Human Protein Arginine N-Methyltransferase 5 (`PRMT5`, UniProt `O14744`, ChEMBL Single Protein `CHEMBL1795116`, Ensembl `ENSG00000100462`)  
**Truth-First Ensembl Audit:** Live Open Targets Platform v4 verification confirmed that `ENSG00000100461` maps to neighboring chr14q11.2 gene `RBM23`, whereas true human `PRMT5` (`O14744`) is **`ENSG00000100462`**. All translational metrics below reflect verified `ENSG00000100462`.  
**Generated:** 2026-12-21T02:18:56.312079+00:00 | **Compute Governance:** 100% CPU-Only (`n_jobs <= 4`, zero GPU touch)

![Human PRMT5·MTA Editorial Discovery Plate](figures/prmt5_mta_discovery_v6.png)

---

## 1. Live `ChEMBL_37` Full-Series Curation (Zero Downsampling)

- **Target Resolution:** `CHEMBL1795116` (`SINGLE PROTEIN`, *Homo sapiens*, `ChEMBL_37` `2026-05-01`).
- **Complete Pagination:** **1,194** raw exact-`=` nM records (`IC50`: 1,164; `Ki`: 12; `Kd`: 18; 1 out-of-range skipped) → **`N = 1,068` unique standardized parent compounds** across **565 Bemis–Murcko scaffolds**.
- **Potency Dynamic Range:** `pActivity` **`3.235` to `10.699`** (median `6.674`, ~7.5 log units).
- **Mechanism Breakdown:** `SAM/Substrate-Mode` (630), `PRMT5 Inhibitor` (240), `MTA-Cooperative` (180), `Direct Binder` (18).
- **Medicinal Chemistry Cleanliness:** PAINS-clean **1,033/1,068 (96.7%)**, Brenk-clean **908/1,068 (85.0%)**, NIH-clean **976/1,068 (91.4%)**, All-3-Clean **885/1,068 (82.9%)**.
- **PAINS-Clean Pareto Front:** **31 non-dominated leads** maximizing `pActivity` and `QED` while minimizing `SA_Score` (saved in `data/prmt5_curated.csv`).

---

## 2. 0%-Overlap Scaffold-Split QSAR Benchmark & Tukey HSD Tiering (`α = 0.05`)

Balanced Bemis–Murcko scaffold partitioning yielded **0% scaffold overlap**: **855 Train (451 scaffolds)** → **213 Unseen-Scaffold Test (114 scaffolds)**.

| Feature Set | Model | Nested CV $Q^2$ | CV RMSE | Unseen Test $R^2$ | Test RMSE | Pearson $r$ | Spearman $\rho$ | Tukey Tier | $p$ vs Best |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Morgan Circular FP | SVR (RBF) | 0.652 | 0.703 | 0.585 | 0.756 | 0.778 | 0.795 | **Tier A** | — |
| Morgan Circular FP | RidgeCV | 0.622 | 0.733 | 0.537 | 0.798 | 0.744 | 0.741 | **Tier A** | 0.600 |
| Morgan Circular FP | ElasticNetCV | 0.591 | 0.762 | 0.503 | 0.826 | 0.728 | 0.730 | **Tier B** | 0.005 |
| 2D Descriptors | SVR (RBF) | 0.547 | 0.802 | 0.512 | 0.819 | 0.718 | 0.701 | **Tier B** | 0.000 |
| Morgan Circular FP | Random Forest | 0.488 | 0.853 | 0.343 | 0.951 | 0.605 | 0.622 | **Tier C** | 0.000 |
| Morgan Circular FP | Gradient Boosting | 0.460 | 0.876 | 0.321 | 0.966 | 0.601 | 0.610 | **Tier C** | 0.000 |
| 2D Descriptors | Random Forest | 0.436 | 0.895 | 0.429 | 0.886 | 0.667 | 0.676 | **Tier C** | 0.000 |
| 2D Descriptors | RidgeCV | 0.377 | 0.940 | 0.412 | 0.899 | 0.647 | 0.684 | **Tier D** | 0.000 |
| 2D Descriptors | Gradient Boosting | 0.373 | 0.944 | 0.372 | 0.929 | 0.670 | 0.699 | **Tier D** | 0.000 |
| 2D Descriptors | ElasticNetCV | 0.361 | 0.953 | 0.399 | 0.909 | 0.646 | 0.680 | **Tier D** | 0.000 |

- **Tukey HSD Tier A (2 Tied Champions):** `Morgan Circular FP · SVR (RBF)` (**Test $R^2 = 0.585$, $r = 0.778$, $\rho = 0.795$**) and `Morgan Circular FP · RidgeCV` (**Test $R^2 = 0.537$, $p = 0.600$ vs Best**). Their equal-weighted Tier A Ensemble achieves **Test $R^2 = 0.580$, RMSE $= 0.760$, $r = 0.776$, $\rho = 0.779$** on unseen scaffolds.
- **Continuous 2D Standardized $\beta$ Drivers (`2D Descriptors · RidgeCV`, zero FP bit hashes):** `RotB` (**−0.536**, rigidification is the #1 continuous potency driver), `TPSA` (**+0.466**), `Num_Heavy_Atoms` (**+0.399**), `Fsp3` (**+0.248**), `Num_Rings` (**+0.227**), `MW` (**−0.226**), `HBD` (**−0.216**), `HBA` (**+0.142**).

---

## 3. Hussain–Rea MMPA & SALI Activity-Cliff Landscape (`Tanimoto ≥ 0.60`)

- **5,773 Hussain–Rea matched molecular pairs** (conserved core $\ge 12$ heavy atoms) and **7,885 SALI activity cliffs**.
- **Max SALI Cliff (`108.5`):** `CHEMBL5186617 / CHEMBL5170047` (`Sim = 0.988`, `|ΔpAct| = 1.36`, 23×) — bisubstrate `C7` vs `C4` spacer length.
- **#1 MTA-Cooperative Cliff (`1,600×`):** `CHEMBL5589904 / CHEMBL5591780` (`Sim = 0.704`, `Δ = +3.20`, `SALI = 10.8`) — installing the `2-NH2` warhead to anchor catalytic `Glu444` lifts potency from `5.19` to `8.40`; conversely, `N`-methylating the indole `NH` HBD (`CHEMBL5589904 → CHEMBL5593058`) drops potency **1,200× (`−3.08`)**.
- **Top Recurring MMPA Drivers ($N \ge 5$):**
  - **Isoindoline → Tetrahydroisoquinoline (`N = 6`):** **`+1.122`** (`13.2×` gain)
  - **Imidazopyrimidine → 6-Azaindole (`N = 7`):** **`+1.046`** (`11.1×` gain, `sd = 0.391`)
  - **Aryl `H` → Ethoxy (`–OEt`, `N = 5`):** **`+0.438`** (`2.7×` gain, `sd = 0.203`)
  - **Chiral β-OH `(S) → (R)` Inversion (`N = 22`):** **`+0.397`** (`2.5×` gain)
  - **2-Amino-4-Me-Pyridine → Nicotinamide (`N = 10`):** **`−0.603`** (`4.0×` loss — confirms `2-aminopyridine` `Glu444` warhead necessity)
  - **Phenol `–OH` → Methoxy `–OMe` (`N = 5`):** **`−1.324`** (`21×` loss)

---

## 4. Live Translational Axis & Experimental `PRMT5·MTA` Cooperative Crystals

### ClinicalTrials.gov APIv2 (`N = 56` Verified PRMT5 Trials)
- **Generation Shift:** **44/56 (78.6%) Gen-2 MTA-Cooperative (`MTAP`-deleted)** vs **8/56 (14.3%) Gen-1 Non-Cooperative** and **4/56 Other/Biomarker** (`JBI-778` + observational).
- **Phase Breakdown:** Phase 1 (**26**), Phase 2 (**23**), **Phase 3 (2 — Navlimetostat / `BMS-986504` / `MRTX1719`, `NCT07063745` & `NCT07076121`)**, Early Phase 1 (**2 — GBM `BMS-986504` & `BGB-58067`**), Observational/NA (**3**).
- **Status:** Recruiting (**32**), Completed (**8**), Not Yet Recruiting (**6**), Active Not Recruiting (**5**), Terminated (**3**), Enrolling by Invitation (**2**).

### Open Targets Platform v4 (`ENSG00000100462`)
- **430 associated diseases** (breast cancer `0.140`, neoplasm `0.119`, HCC `0.117`, colorectal carcinoma `0.116`, lung carcinoma `0.116`, neurodegenerative disease `0.207`).
- **Genetic Constraint (gnomAD):** **LoF `o/e = 0.179` (`LOEUF = 0.275`, `pLI = 1.00`)**, Missense `o/e = 0.601`, Synonymous `o/e = 0.944`. Extreme LoF intolerance directly explains why Gen-1 non-cooperative inhibitors cause dose-limiting hematologic toxicity and validates why **Gen-2 MTA-cooperative synthetic lethality** is essential to spare `MTAP`-wildtype bone marrow.
- **Tractability & Safety:** Small-molecule **Advanced Clinical + Structure with Ligand + High-Quality Ligand**; PROTAC **3/4** (`Database Ubiquitination`, `Half-life Data`, `Small Molecule Binder`); **0 curated safety liabilities**; Open Targets clinical drug: `PEMRAMETOSTAT` (`PHASE_2`).

### Experimental `PRMT5·MTA` Cooperative Crystal Contacts (`7S1S` vs `9ZL4`)
Both experimental `.cif` structures were fetched live from RCSB PDB and mirrored to `structures/`:
- **`7S1S` (`2.62 Å`)**: Human `PRMT5:MEP50` + **`MTA`** + **`MRTX1719` (`85K` / `BMS-986504`)** — 18 protein residues ≤ 4.0 Å.
- **`9ZL4` (`1.95 Å`, 2026 ultra-high-res)**: Human `PRMT5:MEP50` + **`MTA`** + **`TNG456` (`A1C4I`)** — 16 protein residues ≤ 4.0 Å, 2 ordered polar water bridges.

| Pocket Element | `7S1S` (`MRTX1719`, 2.62 Å) | `9ZL4` (`TNG456`, 1.95 Å) | Mechanistic Role |
| :--- | :--- | :--- | :--- |
| **MTA (5'-Methylthioadenosine)** | **3.64 Å** (`N12(Lig)-S5'(MTA)`) | **3.52 Å** (`N4(Lig)-S5'(MTA)`) | Direct cooperative N···S5'(MTA) lock |
| **Glu444** | 2.65 Å (`OE1-N12`) | 2.65 Å (`OE2-N3`) | Catalytic carboxylate H-bond / salt bridge to 2-NH₂ warhead |
| **Lys333** | 2.62 Å (`NZ-O`) | 2.85 Å (`NZ-N5`) | Cationic H-bond anchor to carbonyl / heterocycle acceptor |
| **Glu435** | 2.75 Å (`OE2-N14`) | 2.93 Å (`O-N4`) | Catalytic glutamate H-bond to NH / backbone dipole |
| **Phe327** | 3.22 Å (`CE1-C1A`) | 3.50 Å (`CE1-C11`) | Aromatic π-stack clamp locking planar warhead |
| **Trp579** | 3.50 Å (`CZ2-N14`) | 3.39 Å (`NE1-C6`) | Hydrophobic / indole wall framing substrate channel |
| **Leu436** | 3.49 Å (`C-N12`) | 4.28 Å (`C-N4`) | Backbone carbonyl & hydrophobic floor |

---

## 5. Eight Novel Prospective `PRMT5·MTA` Cooperative Leads (`NSP-PRMT5-01..08`)

All 8 leads were designed by applying verified `PRMT5` MMPA transforms to clean Pareto `MTA`-cooperative scaffolds, scored with the retrained 100%-data (`N = 1,068`) Tukey Tier A Ensemble (`SVR (RBF)` + `RidgeCV`), and verified **100% Novel** (`is_novel_exact == True` & connectivity-novel vs all 1,068 ChEMBL InChIKeys), **100% PAINS/Brenk/NIH-Clean**, **`0` Ro5 Violations**, and **100% Inside Applicability Domain**.

| Lead ID | MTA-Cooperative Series | Pred `pActivity` ± SD | Pred `IC50` | `LipE` | `QED` | `SA` | `CNS MPO` | Max Tanimoto (Nearest) | Audit |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **NSP-PRMT5-01** | 2-Aminoquinoline Indazole | 8.78 ± 0.17 | 1.65 nM | 4.95 | 0.50 | 3.48 | 2.61 | 0.77 (CHEMBL4872234) | 0 Ro5 · Clean |
| **NSP-PRMT5-02** | 2-Aminoquinoline Indazole | 8.76 ± 0.01 | 1.75 nM | 4.39 | 0.45 | 3.41 | 2.46 | 0.77 (CHEMBL4872234) | 0 Ro5 · Clean |
| **NSP-PRMT5-03** | 2-Aminoquinoline Oxazolone | 8.38 ± 0.09 | 4.19 nM | 5.30 | 0.55 | 2.96 | 3.94 | 0.80 (CHEMBL5172637) | 0 Ro5 · Clean |
| **NSP-PRMT5-04** | 2-Aminoquinoline Oxazolone | 8.37 ± 0.24 | 4.25 nM | 4.77 | 0.50 | 2.86 | 3.76 | 0.77 (CHEMBL5172637) | 0 Ro5 · Clean |
| **NSP-PRMT5-05** | 2-Aminoquinoline Imidazolone | 7.61 ± 0.09 | 24.60 nM | 4.33 | 0.51 | 3.02 | 4.13 | 0.67 (CHEMBL5192334) | 0 Ro5 · Clean |
| **NSP-PRMT5-06** | Phthalazinone-Pyrazole (7S1S) | 7.57 ± 0.15 | 26.96 nM | 3.78 | 0.45 | 3.23 | 2.65 | 0.68 (CHEMBL5076766) | 0 Ro5 · Clean |
| **NSP-PRMT5-07** | Quinazolin-2-one (High-QED) | 7.44 ± 0.03 | 36.66 nM | 4.15 | 0.70 | 2.72 | 5.21 | 0.64 (CHEMBL5085027) | 0 Ro5 · Clean |
| **NSP-PRMT5-08** | Dihydrofuro-Aminoquinoline | 7.41 ± 0.44 | 39.19 nM | 5.08 | 0.54 | 3.23 | 4.38 | 0.55 (CHEMBL5172637) | 0 Ro5 · Clean |

---

## 6. Data Provenance & Licenses
- **ChEMBL_37** (EMBL-EBI): CC BY-SA 3.0 (`.licenses/chembl_database_LICENSE.txt`)
- **RDKit & scikit-learn**: BSD 3-Clause (`.licenses/cheminformatics_core_LICENSE.txt`, `.licenses/cheminformatics_ml_LICENSE.txt`, `.licenses/rdkit_general_LICENSE.txt`)
- **Open Targets Platform v4**: Apache 2.0 / CC0 (`.licenses/opentargets_database_LICENSE.txt`)
- **ClinicalTrials.gov APIv2** (NLM): Public Domain (`.licenses/clinical_trials_database_LICENSE.txt`)
- **RCSB PDB (`7S1S`, `9ZL4`)**: CC0 1.0 Public Domain (`.licenses/pdb_database_LICENSE.txt`)
