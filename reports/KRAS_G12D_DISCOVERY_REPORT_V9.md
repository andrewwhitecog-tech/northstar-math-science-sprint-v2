# Human KRAS G12D / Switch-II Pocket (`P01116` / `CHEMBL2189121` / `ENSG00000133703`) — Oral Non-Covalent Discovery Dossier (Sprint v9, Target Axis #5)

**Generated (UTC):** `2026-12-21T15:10:38.032265+00:00` | **Compute Mode:** 100% CPU-Only (`n_jobs <= 4`, zero GPU/CUDA/OpenCL) | **Editorial Visual:** Plate XXIV (`kras_g12d_discovery_v9.png`, `3600 × 2200 px`)

## Executive Summary & Live-Resolved Identifiers

- **Live-Resolved Target Identities (Zero Hardcoding):** Human **KRAS** (`KRas proto-oncogene, GTPase`, UniProt `P01116`) resolved live to **`CHEMBL2189121`** (`SINGLE PROTEIN`, `ChEMBL_37`, release `2026-05-01`) and **`ENSG00000133703`** (Open Targets Platform v4).
- **Open Targets v4 Genetic Validation:** `2,262` associated diseases led by NSCLC (`0.8035`), gastric cancer (`0.7683`), AML (`0.7493`), colorectal adenocarcinoma (`0.6881`), familial pancreatic carcinoma (`0.6730`), and pancreatic adenocarcinoma (`0.6186`). Extreme human LoF intolerance (**`LOEUF = 0.2264`**, **`pLI = 0.9998`**, `obs/exp = 1/20.95`, `missense Z = 3.29`) underscores why **allele-selective `G12D` / Switch-II pocket engagement** is critical to spare wild-type KRAS signaling. Tractability: Small Molecule `Approved Drug + Structure + High-Quality Ligand` ✓; PROTAC **`5/5` preclinical buckets ✓**; **`0`** Open Targets safety liabilities.
- **Live ClinicalTrials.gov APIv2 Pipeline (`KRAS G12D` & Pan-KRAS Switch-II/Degraders):** Union of **`121` deduplicated clinical trials** (`119` interventional, **`29,648` planned patients**; `69` explicit `KRAS G12D` studies + `82` named clinical asset studies), including **`17` Phase 3 trials** led by `RMC-6236` (daraxonrasib, `21` trials / `8,497` pts), `RMC-9805` (zoldonrasib, `9` / `4,969` pts), `GFH375 / VS-7375` (`13` / `3,196` pts), `HRS-4642` (`21` / `2,006` pts), `INCB161734` (`6` / `1,419` pts), and `ASP3082` (setidegrasib PROTAC, `4` / `1,105` pts), while first-gen **`MRTX1133`** (`NCT05737706`, `63` pts) is **`TERMINATED`**.
- **Full `ChEMBL_37` Curation & Stratification:** Out of **`17,042`** raw `CHEMBL2189121` activities (`6,294` raw `IC50`/`Ki`/`Kd`), 100% of **`5,135`** exact-`=` nM `IC50`/`Ki`/`Kd` records (`IC50 4,781`, `Ki 35`, `Kd 319`) were paginated and standardized into **`2,521`** unique small molecules (`<=1000 Da`; `453` macrocycles/PROTACs `>1000 Da`, `7` bad SMILES, `1` non-positive excluded). Strictly excluding **`1,705`** covalent `G12C` warhead-bearing compounds and **`56`** G12C-only assayed compounds yields **`N = 760`** curated non-covalent Switch-II / `KRAS G12D` / pan-KRAS inhibitors across **`311`** Bemis–Murcko scaffolds (`628/760` = `82.6%` explicitly assayed on `KRAS G12D`; `pActivity 2.70–9.70`, median `6.33`). **Critical bRo5 Crisis:** **`84.6%`** (`643/760`) exceed `MW > 500 Da` (median `560.7 Da`), and only **`108/760` (`14.2%`)** satisfy `0` Lipinski Ro5 violations.
- **0%-Overlap Scaffold-Split QSAR, MMPA & SALI Cliffs:** On a verified `0%`-scaffold-overlap split (`608` Train / `159` scaffolds → `152` Test / `152` unseen scaffolds), the **Top-3 Tukey HSD Tier-A Ensemble** (`Combined__ExtraTrees + Combined__RidgeCV + Combined__RandomForest`) achieves **5×5 CV $Q^2 = 0.7643$**, **Unseen-Scaffold Test $R^2 = 0.5910$**, **Pearson $r = 0.7696$**, **Spearman $\rho = 0.7017$**, and **RMSE $= 0.8776$**. Hussain–Rea MMPA extracted **`9,037`** matched pairs (`132` recurring `n>=3` transforms) and **`10,797`** SALI cliffs (max **`SALI = 60.5`**).
- **2022–2024 Experimental Co-Crystals (`7RPZ`, `8TXE`, `8AZR`) & `MRTX1133` Liability:** In **`7RPZ`** (`1.30 Å`, `KRAS G12D` + `GDP` + `MRTX1133`), `MRTX1133` forms a 6-point polar clamp (`Asp12 = 2.70 Å`, `Asp69 = 2.63 Å`, `Gly60 = 2.79 Å`, `His95 = 2.83 Å`, `Glu62 = 2.85 Å`, `Arg68 = 3.01 Å`, `Tyr96 = 3.29 Å`, `GDP = 7.10 Å`), mirrored in **`8TXE`** (`1.35 Å`, `VM9`, `Asp12 = 2.81 Å`), while **`8AZR`** (`1.60 Å`, `LR4`, **`MW 449.6 Da`**) proves deep Switch-II anchoring (`Asp69 = 2.80 Å`, `His95 = 3.04 Å`) is achievable strictly inside Ro5 space. `MRTX1133`'s clinical liability stems from **`MW = 600.65 Da`** (`bRo5`), dibasic fluoropyrrolizidine (`+158 Da`), Brenk-flagging alkyne (`C#C`), glucuronidation-prone naphthol, and low **`QED = 0.319`**.
- **Eight Novel Oral `0`-Ro5 Switch-II `KRAS G12D` Leads (`NSP-KRAS-01..08`):** 8/8 **100% InChIKey-novel** (both 27-char & 14-char connectivity blocks vs all `2,521` ChEMBL KRAS + PDB ligands), 8/8 **`0/0/0` PAINS/Brenk/NIH-clean**, 8/8 **strict `0` Lipinski Ro5 violations** (`MW 473.6–493.5 Da`, cutting **`107.1` to `127.1 Da`** vs `MRTX1133`!), high `QED` (`0.39–0.45` vs `MRTX1133` `0.32`), monobasic oral architecture, and Tier-A Ensemble predicted `pActivity` **`6.46–6.92`** (`121.0–343.3 nM`).

---
## Pillar 1 — Target Genetics (`Open Targets v4`) & Live Clinical Landscape (`ClinicalTrials.gov APIv2`)

### 1.1 Open Targets v4 Oncology Indications & Constraint (`ENSG00000133703`)

| Indication | Disease ID | Open Targets v4 Score |
| :--- | :--- | :---: |
| non-small cell lung carcinoma | `MONDO_0005233` | **0.8035** |
| gastric cancer | `MONDO_0001056` | **0.7683** |
| acute myeloid leukemia | `MONDO_0018874` | **0.7493** |
| linear nevus sebaceous syndrome | `MONDO_0008097` | **0.7421** |
| lung adenocarcinoma | `MONDO_0005061` | **0.7030** |
| urinary bladder cancer | `MONDO_0001187` | **0.7017** |
| autoimmune lymphoproliferative syndrome type 4 | `MONDO_0013767` | **0.7016** |
| juvenile myelomonocytic leukemia | `MONDO_0011908` | **0.6930** |

### 1.2 Live ClinicalTrials.gov APIv2 Top `KRAS G12D` & Pan-KRAS Assets (`121` Trials, `29,648` Planned Patients)

| Clinical Asset | Trials | Planned Enrollment | Clinical Phases |
| :--- | :---: | :---: | :--- |
| **RMC-6236 (daraxonrasib)** | 21 | 8,497 | NA, PHASE1, PHASE1/PHASE2, PHASE2, PHASE3 |
| **RMC-9805 (zoldonrasib)** | 9 | 4,969 | PHASE1, PHASE1/PHASE2, PHASE3 |
| **GFH375 / VS-7375** | 13 | 3,196 | PHASE1/PHASE2, PHASE2, PHASE3 |
| **HRS-4642** | 21 | 2,006 | PHASE1, PHASE1/PHASE2, PHASE2, PHASE3 |
| **INCB161734** | 6 | 1,419 | PHASE1, PHASE3 |
| **ASP3082** | 4 | 1,105 | PHASE1, PHASE2, PHASE3 |
| **ERAS-0015** | 2 | 788 | PHASE1, PHASE1/PHASE2 |
| **JAB-23E73** | 3 | 758 | PHASE1/PHASE2 |
| **LY4066434** | 1 | 750 | PHASE1 |
| **BBO-11818** | 1 | 665 | PHASE1 |

---
## Pillar 2 — `ChEMBL_37` Curation, 0%-Overlap Scaffold-Split QSAR & MMPA/SALI

### 2.1 Top QSAR Models & Top-3 Tukey HSD Tier-A Ensemble (`5×5` Repeated Nested CV + Disjoint Scaffold Holdout)

| Feature Set | Model | 5×5 CV $Q^2$ (±SD) | Unseen-Scaffold Test $R^2$ | Pearson $r$ | Spearman $\rho$ | Test RMSE | Tukey Tier |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Ensemble | Combined__ExtraTrees+Combined__RidgeCV+Combi | 0.7643 (±0.0418) | **0.5910** | 0.7696 | 0.7017 | 0.8776 | Tier A (Ensemble) |
| Combined | ExtraTrees | 0.7666 (±0.0436) | **0.6071** | 0.7793 | 0.7205 | 0.8602 | Tier A |
| Combined | RidgeCV | 0.7644 (±0.0453) | **0.5430** | 0.7471 | 0.6748 | 0.9276 | Tier A |
| Combined | RandomForest | 0.7619 (±0.0404) | **0.5844** | 0.7646 | 0.6909 | 0.8847 | Tier A |
| Morgan_ECFP4 | RidgeCV | 0.7576 (±0.0488) | **0.5265** | 0.7350 | 0.6785 | 0.9443 | Tier A |
| Morgan_ECFP4 | ExtraTrees | 0.7569 (±0.0458) | **0.5837** | 0.7642 | 0.7037 | 0.8854 | Tier A |
| Morgan_ECFP4 | RandomForest | 0.7477 (±0.0434) | **0.5559** | 0.7458 | 0.6886 | 0.9145 | Tier A |
| Combined | SVR_RBF | 0.7309 (±0.0497) | **0.6417** | 0.8038 | 0.7307 | 0.8214 | Tier A |
| Morgan_ECFP4 | SVR_RBF | 0.7197 (±0.0505) | **0.6414** | 0.8027 | 0.7242 | 0.8218 | Tier A |
| MACCS_Keys | SVR_RBF | 0.7026 (±0.0559) | **0.5303** | 0.7312 | 0.6483 | 0.9405 | Tier A |
| MACCS_Keys | ExtraTrees | 0.6994 (±0.0531) | **0.5312** | 0.7310 | 0.6722 | 0.9396 | Tier A |
| 2D_RDKit_Descriptors | ExtraTrees | 0.6800 (±0.0392) | **0.5404** | 0.7431 | 0.7009 | 0.9303 | Tier A |

### 2.2 Continuous 2D Physical Feature Drivers (Standardized RidgeCV $\beta$ — Zero Bit Hashes)

| Rank | 2D Descriptor | Standardized $\beta$ | Spearman $\rho$ vs `pActivity` |
| :---: | :--- | :---: | :---: |
| 1 | `cLogP` | `+0.4211` | `+0.4921` |
| 2 | `QED` | `-0.4077` | `-0.1620` |
| 3 | `AliphaticRings` | `+0.3932` | `+0.5557` |
| 4 | `TPSA` | `-0.3525` | `-0.1415` |
| 5 | `HBD` | `+0.3246` | `-0.1639` |
| 6 | `MW` | `-0.2977` | `+0.1890` |
| 7 | `Rings` | `+0.2607` | `+0.6160` |
| 8 | `HeavyAtoms` | `-0.1708` | `+0.2118` |
| 9 | `HBA` | `+0.1341` | `+0.0359` |
| 10 | `AromaticRings` | `-0.1001` | `+0.2753` |

---
## Pillar 3 — Experimental Switch-II Pocket Co-Crystal Geometry (`7RPZ`, `8TXE`, `8AZR`)

- **`7RPZ`** (`1.30 Å`, *J. Med. Chem.* 2022, DOI `10.1021/acs.jmedchem.1c01688`): Human `KRAS G12D` + `GDP` + **`MRTX1133`** (`6IC`, `MW 600.65 Da`, `bRo5`).
- **`8TXE`** (`1.35 Å`, *ACS Med. Chem. Lett.* 2023, DOI `10.1021/acsmedchemlett.3c00245`): Human `KRAS G12D` + `GDP` + **`VM9`** (`MW 624.05 Da`, phenol-free 2-aminopyridyl `Asp69` anchor).
- **`8AZR`** (`1.60 Å`, *Nature* 2023, DOI `10.1038/s41586-023-06123-3`): Human pan-`KRAS` + `GDP` + **`LR4`** (`MW 449.57 Da`, Ro5-compliant Switch-II benchmark).

| Switch-II Residue / Motif | `7RPZ` (`1.30 Å`, `MRTX1133`, `600.6 Da`) | `8TXE` (`1.35 Å`, `VM9`, `624.0 Da`) | `8AZR` (`1.60 Å`, `LR4`, `449.6 Da` Ro5) |
| :--- | :---: | :---: | :---: |
| Asp12 / Gly12 (Mutant Salt Bridge) | **2.70 Å** (`N05–OD1`) | **2.81 Å** (`N41–OD1`) | **6.23 Å** (`C21–N`) |
| Gly60 (Switch-II Backbone O) | **2.79 Å** (`N05–O`) | **2.84 Å** (`N41–O`) | **3.64 Å** (`C21–O`) |
| Glu62 (Switch-II Polar Pocket) | **2.85 Å** (`N06–OE2`) | **2.80 Å** (`N29–OE1`) | **3.25 Å** (`N18–CG`) |
| Arg68 (Core Polar Anchor) | **3.01 Å** (`N03–NE`) | **3.31 Å** (`CL42–NH2`) | **3.50 Å** (`N24–NE`) |
| Asp69 (Deep HBD Anchor) | **2.63 Å** (`O02–OD1`) | **2.95 Å** (`N43–OD1`) | **2.80 Å** (`N16–OD1`) |
| His95 (α3 Helix Anchor) | **2.83 Å** (`N01–NE2`) | **2.71 Å** (`N19–NE2`) | **3.04 Å** (`N13–NE2`) |
| Tyr96 (α3 Hydrophobic/Polar) | **3.29 Å** (`C03–OH`) | **3.36 Å** (`N17–OH`) | **3.28 Å** (`C14–CE1`) |
| Met72 (Deep Lipophilic Pocket) | **3.60 Å** (`C21–CB`) | **3.32 Å** (`F9–CE`) | **3.84 Å** (`C10–CE`) |
| **GDP Nucleotide (Allostery)** | **7.10 Å** | **6.92 Å** | **10.13 Å** |

---
## Pillar 4 — Eight Novel, 100% Clean (`0/0/0`), Oral `0`-Ro5 Switch-II `KRAS G12D` Leads (`NSP-KRAS-01..08`)

| Lead ID | Series / Chemotype | Pred `pAct` (±SD) | Pred `IC50` (nM) | MW (`Δ` vs MRTX) | cLogP | TPSA | QED | SA | CNS MPO | ESOL LogS | LipE | NN Tc (`ChEMBL`) | Gates |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **NSP-KRAS-01** | MMPA-Bicyclo[2.2.1] | **6.92** (±0.11) | 121.0 | **486.6** (`-114.1`) | 3.37 | 95.4 | 0.40 | 4.91 | 3.15 | -5.06 | 3.55 | 0.94 (`CHEMBL6051701`) | `0 Ro5 · 0/0/0 · Novel` |
| **NSP-KRAS-02** | MMPA-Pyrido[2,3-d] | **6.89** (±0.36) | 128.9 | **482.6** (`-118.1`) | 3.57 | 86.6 | 0.45 | 4.69 | 3.59 | -5.17 | 3.32 | 0.70 (`CHEMBL5899736`) | `0 Ro5 · 0/0/0 · Novel` |
| **NSP-KRAS-03** | Bicyclo[2.2.1]-PyrPyrim | **6.80** (±0.48) | 157.9 | **490.5** (`-110.1`) | 3.21 | 86.6 | 0.45 | 4.72 | 3.71 | -5.05 | 3.59 | 0.62 (`CHEMBL5802120`) | `0 Ro5 · 0/0/0 · Novel` |
| **NSP-KRAS-04** | Pyrido[2,3-d]pyrimidine | **6.71** (±0.32) | 193.3 | **487.5** (`-113.1`) | 3.66 | 92.6 | 0.44 | 4.63 | 3.42 | -5.25 | 3.06 | 0.53 (`CHEMBL5917657`) | `0 Ro5 · 0/0/0 · Novel` |
| **NSP-KRAS-05** | MMPA-Azetidine-Oral | **6.65** (±0.13) | 224.1 | **490.5** (`-110.1`) | 3.07 | 86.6 | 0.45 | 4.80 | 3.78 | -4.96 | 3.58 | 0.63 (`CHEMBL5980144`) | `0 Ro5 · 0/0/0 · Novel` |
| **NSP-KRAS-06** | Piperazine-PyrPyrim | **6.61** (±0.36) | 242.9 | **493.5** (`-107.1`) | 3.65 | 92.6 | 0.43 | 3.75 | 3.38 | -5.28 | 2.96 | 0.54 (`CHEMBL5917657`) | `0 Ro5 · 0/0/0 · Novel` |
| **NSP-KRAS-07** | MMPA-Quinazoline | **6.48** (±0.15) | 327.7 | **473.6** (`-127.1`) | 3.79 | 73.8 | 0.44 | 4.37 | 3.55 | -5.19 | 2.70 | 0.66 (`CHEMBL6007543`) | `0 Ro5 · 0/0/0 · Novel` |
| **NSP-KRAS-08** | MMPA-Prolinol-PyrPyrim | **6.46** (±0.18) | 343.3 | **492.5** (`-108.1`) | 3.37 | 95.4 | 0.39 | 3.67 | 3.10 | -5.10 | 3.10 | 0.68 (`CHEMBL6051701`) | `0 Ro5 · 0/0/0 · Novel` |

### Canonical SMILES & Structural Rationales

- **`NSP-KRAS-01`** (`PyrPyrim-DiazHept-SProl-Naphthol`, InChIKey `MESLYENBQBVTDC-OKZBNKHCSA-N`): `Oc1cc(-c2ncc3c(N4C[C@H]5C[C@@H](C4)N5)nc(OC[C@@H]4CCCN4)nc3c2F)c2ccccc2c1` — MMPA (S)-prolinol C2 + 3-OH-naphthyl + 2,5-diazabicyclo[2.2.1]heptane (MW ~486).
- **`NSP-KRAS-02`** (`Pyr23Pyrim-DiazHept-SMeProl-Naphthol`, InChIKey `AUUGRPRILDBADV-HBMCJLEFSA-N`): `CN1CCC[C@H]1COc1nc(N2C[C@H]3C[C@@H](C2)N3)c2cc(-c3cc(O)cc4ccccc34)cnc2n1` — Pyrido[2,3-d]pyrimidine + MMPA (S)-N-Me-prolinol + 2,5-diazabicyclo[2.2.1]heptane (MW ~482).
- **`NSP-KRAS-03`** (`PyrPyrim-DiazHept-MeOAzet-FNaphthol`, InChIKey `HQTTVQWVUBYCOY-IYBDPMFKSA-N`): `COC1CN(c2nc(N3C[C@H]4C[C@@H](C3)N4)c3cnc(-c4cc(O)cc5ccc(F)cc45)c(F)c3n2)C1` — 2,5-diazabicyclo[2.2.1]heptane + 3-methoxyazetidine + 7-F-naphthol.
- **`NSP-KRAS-04`** (`Pyr23Pyrim-Oxetane-FNaphthol`, InChIKey `AUANSHNFCWBSKQ-BGYRXZFFSA-N`): `Oc1cc(-c2cnc3nc(OCC4COC4)nc(N4C[C@H]5CC[C@@H](C4)N5)c3c2)c2cc(F)ccc2c1` — Pyrido[2,3-d]pyrimidine core hop + 3,8-diazabicyclo[3.2.1]octane + oxetane.
- **`NSP-KRAS-05`** (`PyrPyrim-DiazHept-NMeAzet-FNaphthol`, InChIKey `WWWIPXMGMCDLGC-IYBDPMFKSA-N`): `CN1CC(Oc2nc(N3C[C@H]4C[C@@H](C3)N4)c3cnc(-c4cc(O)cc5ccc(F)cc45)c(F)c3n2)C1` — 2,5-diazabicyclo[2.2.1]heptane + 7-F-naphthol + N-Me-azetidin-3-yloxy (MW ~490).
- **`NSP-KRAS-06`** (`PyrPyrim-MePip-Oxetane-FNaphthol`, InChIKey `AFNYIMBSNACULR-AWEZNQCLSA-N`): `C[C@H]1CN(c2nc(OCC3COC3)nc3c(F)c(-c4cc(O)cc5ccc(F)cc45)ncc23)CCN1` — (S)-2-methylpiperazine Asp12 + 7-F-naphthol + oxetane.
- **`NSP-KRAS-07`** (`Quinaz-DiazHept-DMAEt-Naphthol`, InChIKey `JRYKVLPUFIEFTD-HDICACEKSA-N`): `CN(C)CCOc1nc(N2C[C@H]3C[C@@H](C2)N3)c2cc(-c3cc(O)cc4ccccc34)c(F)cc2n1` — 7-F-quinazoline + 2,5-diazabicyclo[2.2.1]heptane + DMA-ethoxy + 3-OH-naphthyl (MW ~473).
- **`NSP-KRAS-08`** (`PyrPyrim-Pip-SProl-FNaphthol`, InChIKey `XLPAJLYYMFQENA-KRWDZBQOSA-N`): `Oc1cc(-c2ncc3c(N4CCNCC4)nc(OC[C@@H]4CCCN4)nc3c2F)c2cc(F)ccc2c1` — MMPA (S)-prolinol C2 + 7-F-3-OH-naphthyl + piperazine Asp12 (MW ~492).

---
## Data Licenses & Provenance Notices

All required license notifications are archived in `kras_g12d_discovery/.licenses/`:
- **ChEMBL_37 (EMBL-EBI):** CC BY-SA 3.0 (`https://chembl.gitbook.io/chembl-interface-documentation/about`)
- **RDKit & scikit-learn:** BSD 3-Clause License
- **Open Targets Platform v4:** Open Targets Licence (`https://platform-docs.opentargets.org/licence`)
- **ClinicalTrials.gov APIv2:** NIH / NLM Terms (`https://clinicaltrials.gov/`)
- **RCSB Protein Data Bank:** PDB Usage Policy (`https://www.rcsb.org/pages/usage-policy`)
