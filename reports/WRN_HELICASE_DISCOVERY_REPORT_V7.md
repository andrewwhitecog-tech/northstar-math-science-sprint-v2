# Human WRN Helicase (`Q14191` / `CHEMBL2146312` / `ENSG00000165392`) — MSI-H Synthetic Lethality Discovery Dossier (Sprint v7, Target Axis #4)

**Generated (UTC):** `2026-12-21T06:12:02.091064+00:00` | **Compute Mode:** 100% CPU-Only (`n_jobs <= 4`, zero GPU/CUDA/OpenCL) | **Editorial Visual:** Plate XVII (`wrn_helicase_discovery_v7.png`, `3600 × 2200 px`)

## Executive Summary & Live-Resolved Identifiers

- **Live-Resolved Target Identities (Zero Hardcoding):** Human **WRN** (`Bifunctional 3'-5' exonuclease/ATP-dependent helicase WRN`, UniProt `Q14191`) resolved live to **`CHEMBL2146312`** (`SINGLE PROTEIN`, `ChEMBL_37`, release `2026-05-01`) and **`ENSG00000165392`** (Open Targets Platform v4).
- **Full-Series ChEMBL_37 Curation (Zero Downsampling):** Paginated 100% of **`9,075`** raw `CHEMBL2146312` activities (`8,812` non-exact PubChem qHTS `Potency` rows with `relation=None` cleanly excluded with provenance); retained 100% of **`198`** exact-`=` nM `IC50`/`Kd` records -> **`N = 149`** unique standardized parent compounds across **`79`** Bemis–Murcko scaffolds (`pActivity 3.82–9.64`, median `6.57`, apex `CHEMBL6191148` = `0.228 nM`).
- **Critical bRo5 Drug-Likeness Bottleneck:** Only **`15/149` (`10.1%`)** of curated WRN inhibitors satisfy Lipinski's Rule of 5 (`Ro5 = 0`), because clinical-class allosteric `HRO761` / benzimidazolone-piperidine inhibitors average `MW 648–788 Da` (`QED 0.19–0.32`).
- **0%-Overlap Scaffold-Split QSAR & Tukey HSD (`α = 0.05`):** On a balanced 0%-overlap Bemis–Murcko split (`120` Train / `62` scaffolds -> `29` Test / `16` disjoint scaffolds), **`Morgan Circular FP | RidgeCV`** leads single models (**Train CV $Q^2 = 0.646$**, **Test $R^2 = 0.577$**, $r = 0.771$), with **6 models statistically tied in Tukey Tier A**. The **Top-3 Tier A Ensemble** (`FP_RidgeCV + 2D_SVR_RBF + FP_SVR_RBF`) achieves **Test $R^2 = 0.5821$** ($\text{RMSE} = 0.9004$, $r = 0.7741$, $\rho = 0.7202$).
- **MMPA & SALI Activity Cliffs:** **`1,061`** Hussain–Rea matched pairs (`1,027` unique transforms) and **`2,008`** SALI cliffs (`Tc >= 0.60`), led by **`SALI = 42.46`** (`CHEMBL6189789` vs `CHEMBL6190495`, `Tc = 0.943`, single-methylene C2→C3 linker insertion causing a `259×` potency cliff) and **`1,540×`** (`+3.19 log10`) para-`CF3` tail gains.
- **Translational & Structural Axis:** Live ClinicalTrials.gov APIv2 confirms **`7` active/recruiting WRN helicase oncology trials** (`983` planned patients, **100% MSI-H/dMMR-targeted**) spanning 6 clinical candidates (`HRO761`, `VVD-133214` [Phase 1 & Phase 2], `GSK4418959`, `NDI-219216`, `MOMA-341`, `EIK1005`). Open Targets v4 reveals **`LOEUF = 0.9446`**, **`pLI ≈ 0.00`** (`2.83e-41`, confirming heterozygous human LoF tolerance / therapeutic window), `4/4` PROTAC tractability, and `0` safety liabilities. Experimental co-crystals **`7GQU` (`1.54 Å`, covalent `VVD-133214` + `ADP`)** and **`8PFO` (`1.90 Å`, non-covalent `HRO761`)** reveal a shared 5-residue D1–D2 allosteric pocket anchored at **`Cys727`** (`1.82 Å` covalent `SG–C7` bond in `7GQU`; `3.15 Å` `O` / `3.45 Å` `SG` non-covalent contact in `8PFO`).
- **Eight Novel Oral Ro5 Leads (`NSP-WRN-01..08`):** 8/8 **100% InChIKey-novel** (both 27-char & 14-char connectivity blocks vs ChEMBL + PDB), 8/8 **PAINS/Brenk/NIH-clean**, 8/8 **`0` Ro5 violations (`MW 406.4–498.9 Da`)**, 8/8 **strictly inside Applicability Domain (`NN Tc 0.508–0.857`)**, led by **`NSP-WRN-01`** (`pred pActivity = 6.64`, `228 nM`, `MW 472.4`, `SA 2.45`) and **`NSP-WRN-02`** (`pred pActivity = 6.64`, `231 nM`, `LipE 3.38`, `QED 0.53`).

---

## Pillar 1 — Live `ChEMBL_37` Full-Series Curation (`CHEMBL2146312`)

| Metric | Verified Value |
| :--- | :--- |
| ChEMBL Release / Target ID | `ChEMBL_37` (`2026-05-01`) · `CHEMBL2146312` (`Homo sapiens` `SINGLE PROTEIN`) |
| Total Raw Activities Paginated | `9,075` (100% pagination; 12 ChEMBL documents) |
| Excluded Non-Exact HTS / Non-Potency Rows | `8,812` PubChem qHTS `Potency` (`relation=None`) + `65` censored (`>`) / biophysical (`Tm`, `K`, `%Inh`) |
| Exact-`=` nM `IC50`/`Kd` Records Retained | `198` (`196` `IC50` + `2` `Kd`) |
| Unique Standardized Parent Compounds (`N`) | **`149`** across **`79`** Bemis–Murcko scaffolds |
| `pActivity` Distribution (`nM`) | `3.82` – `9.64` (median `6.57`, best `0.228 nM`) |
| Structural Alerts & Drug-Likeness | PAINS-clean `148/149` · All-3-clean `134/149` · `Ro5 = 0`: `15/149` · Pareto Front: `18` |

---

## Pillar 2 — 0%-Overlap Scaffold-Split QSAR, Tukey HSD (`α = 0.05`), MMPA & SALI Cliffs

### 2.1 Balanced Bemis–Murcko Scaffold Split Benchmark (`120` Train / `29` Test, 0% Scaffold Overlap)

| Feature Set | Model | Train CV $Q^2$ | Train CV RMSE | Holdout Test $R^2$ | Test RMSE | Test Spearman $\rho$ | Tukey HSD Tier |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Morgan Circular FP | RidgeCV | 0.646 | 0.781 | 0.577 | 0.906 | 0.654 | **Tier A** |
| Morgan Circular FP | ElasticNetCV | 0.610 | 0.820 | 0.517 | 0.968 | 0.629 | **Tier A** |
| Morgan Circular FP | SVR (RBF) | 0.610 | 0.820 | 0.556 | 0.928 | 0.667 | **Tier A** |
| 2D Descriptors | SVR (RBF) | 0.575 | 0.855 | 0.566 | 0.917 | 0.716 | **Tier A** |
| Morgan Circular FP | Gradient Boosting | 0.574 | 0.856 | 0.525 | 0.960 | 0.616 | **Tier B** |
| 2D Descriptors | Random Forest | 0.569 | 0.861 | 0.410 | 1.070 | 0.690 | **Tier A** |
| Morgan Circular FP | Random Forest | 0.554 | 0.877 | 0.536 | 0.949 | 0.631 | **Tier A** |
| 2D Descriptors | Gradient Boosting | 0.537 | 0.893 | 0.312 | 1.155 | 0.671 | **Tier B** |
| 2D Descriptors | ElasticNetCV | 0.494 | 0.934 | 0.448 | 1.035 | 0.520 | **Tier B** |
| 2D Descriptors | RidgeCV | 0.477 | 0.949 | 0.463 | 1.020 | 0.578 | **Tier B** |
| **Tier A Ensemble (Top-3)** | **FP RidgeCV + 2D SVR + FP SVR** | — | — | **0.582** | **0.900** | **0.720** | **Tier A Ens** |
| **Tier A Ensemble (All-6)** | **All 6 Tukey Tier A Models** | — | — | **0.562** | **0.922** | **0.685** | **Tier A Ens** |

### 2.2 Continuous 2D Standardized $\beta$ Drivers (RidgeCV — Zero FP Bit Hashes)

| Rank | 2D Descriptor | Standardized $\beta$ | SAR Interpretation |
| :---: | :--- | :---: | :--- |
| 1 | `cLogP` | `-0.3639` | Decreases Potency (-) |
| 2 | `TPSA` | `+0.2923` | Increases Potency (+) |
| 3 | `Num_Rings` | `+0.1839` | Increases Potency (+) |
| 4 | `MW` | `+0.1769` | Increases Potency (+) |
| 5 | `Num_Heavy_Atoms` | `+0.1591` | Increases Potency (+) |
| 6 | `HBA` | `-0.1582` | Decreases Potency (-) |
| 7 | `HBD` | `+0.1263` | Increases Potency (+) |
| 8 | `Fsp3` | `+0.0277` | Increases Potency (+) |

### 2.3 Top SALI Activity Cliffs (`Tc >= 0.60`, `N = 2,008` Pairs) & Recurring MMPA Transforms (`N = 1,061` Pairs)

| Compound 1 | Compound 2 | ECFP4 Tanimoto | $|\Delta \text{pActivity}|$ | SALI | Structural Driver |
| :--- | :--- | :---: | :---: | :---: | :--- |
| `CHEMBL6189789` | `CHEMBL6190495` | 0.943 | 2.41 | **42.46** | C2→C3 benzimidazolone linker insertion (259× cliff) |
| `CHEMBL6190364` | `CHEMBL6190495` | 0.857 | 2.97 | **20.80** | C2→C3 linker + benzimidazolone Me shift (938× cliff) |
| `CHEMBL6190738` | `CHEMBL6192852` | 0.846 | 3.19 | **20.72** | 2-F-Ph → 2-F-4-CF3-Ph tail substitution (1,540× cliff) |
| `CHEMBL6191148` | `CHEMBL6190495` | 0.781 | 4.52 | **20.65** | 0.23 nM apex vs C3 linker homolog (32,900× cliff) |
| `CHEMBL6189870` | `CHEMBL6192852` | 0.865 | 2.71 | **20.10** | 2-F-Ph → 2-F-4-Cl-Ph tail substitution (513× cliff) |

| Recurring MMPA Transformation | Count (`n`) | Mean $\Delta \text{pActivity}$ | SD |
| :--- | :---: | :---: | :---: |
| `CO[*:1] >> FC(F)(F)[*:1]` | 4 | `+1.114` | 0.824 |
| `C[*:1] >> Cl[*:1]` | 5 | `+0.080` | 0.781 |
| `Cl[*:1] >> F[*:1]` | 4 | `+0.065` | 0.323 |
| `Br[*:1] >> Cl[*:1]` | 6 | `+0.055` | 0.153 |
| `Cl[*:1] >> FC(F)(F)[*:1]` | 3 | `-0.030` | 0.591 |
| `C[*:1] >> CO[*:1]` | 3 | `-0.429` | 0.945 |
| `Cl[*:1] >> CO[*:1]` | 3 | `-1.295` | 0.902 |

---

## Pillar 3 — Live Translational Axis & Experimental WRN Crystal Pocket Geometry

### 3.1 Live ClinicalTrials.gov APIv2 WRN Helicase Oncology Pipeline (`N = 7` Trials, `983` Planned Patients)

| NCT ID | Asset / Intervention | Sponsor | Phase | Status | Enrollment | MSI-H/dMMR |
| :--- | :--- | :--- | :---: | :--- | :---: | :---: |
| `NCT05838768` | HRO761, pembrolizumab, irinotecan | Novartis Pharmaceuticals | PHASE1 | ACTIVE_NOT_RECRUITING | 123 | Yes |
| `NCT06004245` | VVD-133214, Pembrolizumab, Bevacizumab | Vividion Therapeutics, Inc. | PHASE1 | RECRUITING | 280 | Yes |
| `NCT06710847` | GSK4418959, PD-1 inhibitor | GlaxoSmithKline | PHASE1/PHASE2 | ACTIVE_NOT_RECRUITING | 14 | Yes |
| `NCT06898450` | NDI-219216 | Nimbus Wadjet, Inc. | PHASE1/PHASE2 | RECRUITING | 134 | Yes |
| `NCT06974110` | MOMA-341, Irinotecan, Immunotherapy | MOMA Therapeutics | PHASE1 | ACTIVE_NOT_RECRUITING | 132 | Yes |
| `NCT07262619` | EIK1005, pembrolizumab (KEYTRUDA® ) | Eikon Therapeutics | PHASE1/PHASE2 | RECRUITING | 160 | Yes |
| `NCT07811193` | VVD-133214, Pembrolizumab | Vividion Therapeutics, Inc. | PHASE2 | RECRUITING | 140 | Yes |

### 3.2 Open Targets Platform v4 (`ENSG00000165392`) Genetic Constraint & Tractability

- **Associated Diseases:** `905` total (`MONDO_0010196` Werner syndrome `0.829`, `MONDO_0004992` cancer `0.555`, melanoma `0.444`, thyroid carcinoma `0.440`, gastric carcinoma `0.438`, ovarian cancer `0.384`).
- **gnomAD v4 LoF Constraint:** `o/e = 0.8245` (`95% CI 0.7218–0.9446`), **`LOEUF = 0.9446`**, **`pLI = 2.83e-41`** (recessive Werner syndrome tolerance in heterozygous carriers -> wide therapeutic index for selective WRN inhibition in MSI-H tumors vs normal MSS tissues).
- **Tractability & Safety:** Small-molecule `Structure with Ligand` + `High-Quality Ligand` ✓; PROTAC **4/4 ✓** (`UniProt/DB Ubiquitination`, `Half-life`, `SM Binder`); **`0` safety liabilities**. Note: Open Targets v4 currently indexes `0` clinical WRN drugs despite `7` live ClinicalTrials.gov trials — underscoring the necessity of live multi-API cross-verification.

### 3.3 Experimental Human WRN Co-Crystal Pocket Geometry (`7GQU` vs `8PFO`, `<= 4.0 Å` Heavy-Atom Contacts)

RCSB PDB live query for `Q14191` returned **`55`** experimental human WRN structures. We downloaded and analyzed the two flagship clinical-mechanism co-crystals:

| Feature | `7GQU` (`1.54 Å`, 2024) | `8PFO` (`1.90 Å`, 2024) |
| :--- | :--- | :--- |
| Bound Clinical Ligand | `X1L` (`VVD-133214` / `RO7589831`, 30 heavy atoms) + `ADP` | `YHC` (`HRO761`, 49 heavy atoms) |
| Inhibition Mechanism | Covalent allosteric D1–D2 hinge lock (ATP/ADP-cooperative) | Non-covalent allosteric D1–D2 cleft clamp |
| `Cys727` Geometry | **Covalent `SG–C7` bond = `1.82 Å`** (`1.807 Å` chain B) | Non-covalent **`O` = `3.15 Å`**, `SG` = `3.45 Å` |
| Residues `<= 4.0 Å` (D1 / D2) | `16` total (`7` D1 / `9` D2) | `22` total (`6` D1 / `16` D2) |
| Nucleotide Distance (`ADP`) | **`10.43 Å`** (true non-competitive allostery) | Apo nucleotide site |
| Shared `<= 4.0 Å` Core Residues (5) | `Cys727`, `Tyr849` (`3.49 Å`), `Glu918` (`3.81 Å`), `Arg711` (`3.80 Å`), `Ala706` (`3.67 Å`) | `Cys727`, `Tyr849` (`3.16 Å`), `Glu918` (`3.27 Å`), `Arg711` (`3.52 Å`), `Ala706` (`3.55 Å`) |
| Signature Mode-Specific Contacts | `Ala704` (`3.26 Å`), `Val570` (`3.32 Å`), `Met845` (`3.32 Å`), `Lys898` (`3.35 Å`) | `Arg910` (`2.87 Å`), `Arg854` (`2.88 Å`), `Arg732` (`2.91 Å`), `Gly827` (`2.92 Å`) |

---

## Pillar 4 — Eight Novel Oral Ro5 Prospective WRN Leads (`NSP-WRN-01..08`)

All 8 leads are **100% InChIKey-novel** (both 27-char and 14-char connectivity blocks verified absent from all 149 ChEMBL_37 compounds and PDB ligands `X1L`/`YHC`), **100% PAINS/Brenk/NIH-clean**, **`0` Lipinski Ro5 violations (`MW 406.4–498.9 Da`)**, and **inside Applicability Domain (`NN_Tanimoto = 0.508–0.857`)**, scored by the 100%-data retrained 6-model Tukey HSD Tier A ensemble:

| Lead ID | Chemotype Series | Pred `pAct` (±SD) | Pred `IC50` (nM) | MW | cLogP | TPSA | QED | SA | LipE | NN Tc (`ChEMBL`) | Ro5 / Clean |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **NSP-WRN-01** | Pyrimidine-Sulfonamide | **6.64** (±0.67) | 228 | 472.4 | 3.36 | 101.0 | 0.42 | 2.45 | 3.29 | 0.70 (`CHEMBL6143539`) | 0 / ✓ |
| **NSP-WRN-02** | Pyrimidine-Sulfonamide | **6.64** (±0.63) | 231 | 475.4 | 3.26 | 124.8 | 0.53 | 2.55 | 3.38 | 0.64 (`CHEMBL6143539`) | 0 / ✓ |
| **NSP-WRN-03** | Pyrimidine-Sulfonamide | **6.62** (±0.65) | 237 | 468.4 | 3.53 | 101.0 | 0.43 | 2.44 | 3.10 | 0.68 (`CHEMBL6143539`) | 0 / ✓ |
| **NSP-WRN-04** | Cys727-Pocket Pyrimidine | **6.49** (±0.26) | 325 | 461.4 | 3.37 | 98.2 | 0.61 | 3.19 | 3.12 | 0.86 (`CHEMBL6166922`) | 0 / ✓ |
| **NSP-WRN-05** | Cys727-Pocket Pyrimidine | **6.45** (±0.31) | 355 | 479.4 | 3.51 | 98.2 | 0.58 | 3.30 | 2.94 | 0.74 (`CHEMBL6166922`) | 0 / ✓ |
| **NSP-WRN-06** | Right-Sized HRO761 Core | **6.14** (±0.41) | 717 | 498.9 | 2.91 | 93.8 | 0.58 | 2.94 | 3.23 | 0.61 (`CHEMBL6068555`) | 0 / ✓ |
| **NSP-WRN-07** | Right-Sized HRO761 Core | **6.11** (±0.43) | 781 | 485.5 | 2.95 | 108.3 | 0.58 | 3.18 | 3.16 | 0.53 (`CHEMBL6120646`) | 0 / ✓ |
| **NSP-WRN-08** | Thiadiazole-Pyridyl Urea | **6.08** (±0.38) | 829 | 406.4 | 3.11 | 142.5 | 0.61 | 2.71 | 2.97 | 0.51 (`CHEMBL2426169`) | 0 / ✓ |

---

## Data Licenses & Provenance Notices

All required license notifications are archived in `wrn_helicase_discovery/.licenses/`:
- **ChEMBL_37 (EMBL-EBI):** CC BY-SA 3.0 (`https://chembl.gitbook.io/chembl-interface-documentation/about`)
- **RDKit & scikit-learn:** BSD 3-Clause License
- **Open Targets Platform v4:** Open Targets Licence (`https://platform-docs.opentargets.org/licence`)
- **ClinicalTrials.gov APIv2:** NIH / NLM Terms (`https://clinicaltrials.gov/`)
- **RCSB Protein Data Bank:** PDB Usage Policy (`https://www.rcsb.org/pages/usage-policy`)
