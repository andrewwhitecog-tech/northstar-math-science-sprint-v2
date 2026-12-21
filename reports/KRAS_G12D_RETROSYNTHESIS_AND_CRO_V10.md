# KRAS G12D Convergent Asymmetric Retrosynthesis, Live PubChem Sourcing & Oral-CRO Readiness Dossier (Sprint v10)

> **Hardware Mode:** 100% CPU-ONLY (Zero GPU/CUDA/OpenCL touched).  
> **Scope:** Top 4 Differentiated Oral `0`-Ro5 `KRAS G12D` Switch-II Champions (`NSP-KRAS-01`, `NSP-KRAS-03`, `NSP-KRAS-05`, `NSP-KRAS-08`) benchmarked head-to-head against terminated IV clinical reference **`MRTX1133`** (`CHEMBL5081048`).  
> **Verification Status:** `17/17` RDKit strict-hydrogen atom-balanced (`ΔAtom = 0`) steps (`16` core LLS steps + `1` optional convergent backup step); `4/4` bit-exact final product `InChIKey` matches vs `nsp_kras_prospective_leads.csv`; `11/11` live NCBI PubChem PUG-REST/PUG-View building blocks audited with Mod-10 verified CAS numbers; zero fabricated dollar prices (`QUOTE REQUIRED`).

![KRAS G12D Retrosynthesis & Oral-CRO Plate XXVII](file:///F:/NORTHSTAR_OS/Projects/NSP_MATH_SCIENCE_SPRINT_V2_20261219/kras_g12d_discovery/retrosynthesis_cro_v10/kras_g12d_retrosynthesis_and_cro_v10.png)

---

## 1. Executive Summary & Critical Topological Stereochemistry Audit

1. **4-Step Convergent Synthesis Eliminating `MRTX1133`'s Two Biggest Synthetic Bottlenecks:**  
   All four leads are assembled in **4 longest linear steps (LLS)** (`52.0–56.3%` estimated overall yield vs `~12 LLS / ~8.5%` for `MRTX1133`) from a single commercial core — **2,4,7-trichloro-8-fluoropyrido[4,3-d]pyrimidine** (`BB-01`, `CID 154644243`, CAS `2454396-80-4`, **45 live PubChem vendors**) — following the well-precedented Mirati/Novartis/BMS sequential **`C4-SNAr → C2-SNAr → C7-Suzuki → One-Pot Boc/MOM Deprotection`** protocol (*J. Med. Chem.* 2022, 65, 3123–3133; `WO2021/041671`). Our designs completely eliminate:
   - `MRTX1133`'s 6–7 step asymmetric **2-fluoropyrrolizidine** C2 side chain (replaced by commodity chiral-pool `N-Boc-(S)-prolinol` `69v`, `3-methoxyazetidine HCl` `68v`, or `1-methylazetidin-3-ol` `58v`).
   - `MRTX1133`'s 5-step **TIPS-protected C8'-ethynyl Sonogashira + TBAF desilylation** sequence (eliminating the `Brenk` terminal alkyne alert, cutting `108–114 Da` of MW, and removing the locked `C8-F / C8'-alkyne` atropisomer separation).

2. **Programmatic RDKit Topological Nomenclature & Chirality Correction (Truth-First Audit):**  
   Programmatic inspection via RDKit (`rdCIPLabeler` + mirror-image inversion) and live PubChem IUPAC resolution revealed that the bridged C4 diamine SMILES `N4C[C@H]5C[C@@H](C4)N5` in `NSP-KRAS-01`, `NSP-KRAS-03`, and `NSP-KRAS-05` is **`(1R,5S)-3,6-diazabicyclo[3.1.1]heptane`** — a **meso** 1-carbon-contracted homolog of `MRTX1133`'s `(1R,5S)-3,8-diazabicyclo[3.2.1]octane` (rather than chiral `2,5-diazabicyclo[2.2.1]heptane`, as informally abbreviated in the v9 CSV alias).
   - **High-Impact CRO Consequence:** **`NSP-KRAS-03`** and **`NSP-KRAS-05`** are **meso achiral (`0` optical enantiomers)** and require **zero late-stage chiral SFC resolution**! **`NSP-KRAS-01`** and **`NSP-KRAS-08`** carry a single optical `(2S)` stereocenter derived 100% intact from commercial chiral-pool **`N-Boc-(S)-prolinol`** (`CID 643448`, 69 vendors, from L-proline).
   - Furthermore, three leads (`NSP-KRAS-01`, `03`, `05`) share the exact same Step 1 intermediate **`KRAS-Int1A`**, enabling a single gram-scale C4-SNAr batch to feed 3 of the 4 leads in parallel during Week 1.

3. **Oral Bioavailability Rescue vs Terminated IV `MRTX1133`:**  
   `MRTX1133` failed clinical oral dosing (`F < 5%`, forced IV administration and Phase 1 termination) due to its beyond-Rule-of-5 MW (`600.65 Da`), high lipophilicity (`cLogP 4.71`), terminal alkyne liability, and **dibasic (`+2` dicationic)** ionization driving severe Caco-2 / P-gp efflux. Our four leads slash MW by **`−108.1` to `−114.1 Da`** into strict `0`-Ro5 space (`486.55–492.53 Da`, `0/0/0` PAINS/Brenk/NIH alerts, `cLogP 3.07–3.37`), led by **`NSP-KRAS-03`** (`#1 LipE 3.59`), which converts the C2 group to non-basic `3-methoxyazetidine` (`pKa < 3`), yielding a **true MONOBASIC (`+1` @ pH 7.4)** chemotype specifically engineered to pass `Caco-2 A→B` and `Mouse PO F% ≥ 20%`.

---

## 2. 100% RDKit Atom-Balanced (`ΔAtom = 0`, Strict-H) Convergent Retrosynthesis

Every single transformation below was validated programmatically using `cheminformatics_reactions/scripts/verify_atom_conservation.py` with `strict_hydrogen=True` (**`ΔC = ΔH = ΔN = ΔO = ΔF = ΔCl = ΔB = 0`**) and verified to reproduce the exact target `InChIKey` from `nsp_kras_prospective_leads.csv`.

### Route 1: `NSP-KRAS-01` (`#1 Potency 121 nM` · `LipE 3.55` · `4 LLS` · `52.0% Est. Yield`)
- **Target InChIKey:** `MESLYENBQBVTDC-OKZBNKHCSA-N` (`C27H27FN6O2`, `MW 486.55 Da`, `(1R,5S)-meso, (2S)`)

| Step | Reaction & Literature Precedent | Precursor Formulae → Product Formula + Byproducts | Conditions | Est. Yield | ΔAtom (Strict-H) |
| :--- | :--- | :--- | :--- | :---: | :---: |
| **1** | **C4-SNAr Amination** (*JMC* 2022 / `WO2021/041671`) | `C7HCl3FN3` (`BB-01`) + `C10H18N2O2` (`BB-02`) → `C17H18Cl2FN5O2` (`KRAS-Int1A`) + `HCl` | DIPEA (2.5 eq), DCM, −40 → 0 °C, 1.5 h | 90% | **`Δ = 0` PASS** |
| **2** | **C2-SNAr O-Arylation** (Chiral-Pool `(S)`-Prolinol) | `C17H18Cl2FN5O2` + `C10H19NO3` (`BB-04`) → `C27H36ClFN6O5` (`KRAS01-Int2`) + `HCl` | NaH (1.5 eq) or LiHMDS, THF, 0 → 25 °C, 2 h | 82% | **`Δ = 0` PASS** |
| **3** | **C7 Suzuki–Miyaura** (Alkyne-Free 3-MOM-Naphthyl) | `C27H36ClFN6O5` + `C18H23BO4` (`BB-07`) + `H2O` → `C39H47FN6O7` + `HCl` + `C6H13BO3` | Pd(dppf)Cl2 (5 mol%), K3PO4, dioxane/H2O (4:1), 95 °C, 4 h | 80% | **`Δ = 0` PASS** |
| **4** | **One-Pot Global Deprotection** (2× Boc + 1× MOM) | `C39H47FN6O7` + `H2O` → `C27H27FN6O2` (`NSP-KRAS-01`) + `2 CO2` + `2 i-C4H8` + `MeOH` + `HCHO` | 4 M HCl/dioxane-MeOH, 0 → 25 °C, 2 h; NaHCO3 + SiliaMetS Thiol | 88% | **`Δ = 0` PASS** |

### Route 2: `NSP-KRAS-03` (`#1 LipE 3.59` · `MONOBASIC Oral Champion` · `4 LLS` · `55.7% Est. Yield`)
- **Target InChIKey:** `HQTTVQWVUBYCOY-IYBDPMFKSA-N` (`C26H24F2N6O2`, `MW 490.51 Da`, `(1R,5S)-meso achiral`)

| Step | Reaction & Literature Precedent | Precursor Formulae → Product Formula + Byproducts | Conditions | Est. Yield | ΔAtom (Strict-H) |
| :--- | :--- | :--- | :--- | :---: | :---: |
| **1** | **C4-SNAr Amination** (Shared `KRAS-Int1A`) | `C7HCl3FN3` (`BB-01`) + `C10H18N2O2` (`BB-02`) → `C17H18Cl2FN5O2` (`KRAS-Int1A`) + `HCl` | DIPEA (2.5 eq), DCM, −40 → 0 °C, 1.5 h | 90% | **`Δ = 0` PASS** |
| **2** | **C2-SNAr N-Arylation** (Monobasic 3-MeO-Azetidine) | `C17H18Cl2FN5O2` + `C4H9NO` (`BB-05` free base) → `C21H26ClFN6O3` + `HCl` | DIPEA (3 eq), KF (0.2 eq), DMSO/DMF, 80 °C, 3 h | 87% | **`Δ = 0` PASS** |
| **3** | **C7 Suzuki–Miyaura** (7-F-3-MOM-Naphthyl Bpin) | `C21H26ClFN6O3` + `C18H22BFO4` (`BB-08`) + `H2O` → `C33H36F2N6O5` + `HCl` + `C6H13BO3` | cataCXium A Pd G3 / Pd(dppf)Cl2, K3PO4, dioxane/H2O, 95 °C, 4 h | 79% | **`Δ = 0` PASS** |
| **4** | **One-Pot Global Deprotection** (1× Boc + 1× MOM) | `C33H36F2N6O5` + `H2O` → `C26H24F2N6O2` (`NSP-KRAS-03`) + `CO2` + `i-C4H8` + `MeOH` + `HCHO` | 4 M HCl/dioxane-MeOH, 0 → 25 °C, 2 h; NaHCO3 + SiliaMetS Thiol | 90% | **`Δ = 0` PASS** |

### Route 3: `NSP-KRAS-05` (`#1 QED 0.452` · `#1 CNS MPO 3.78` · `4 LLS` · `52.5% Est. Yield`)
- **Target InChIKey:** `WWWIPXMGMCDLGC-IYBDPMFKSA-N` (`C26H24F2N6O2`, `MW 490.51 Da`, `(1R,5S)-meso achiral`)

| Step | Reaction & Literature Precedent | Precursor Formulae → Product Formula + Byproducts | Conditions | Est. Yield | ΔAtom (Strict-H) |
| :--- | :--- | :--- | :--- | :---: | :---: |
| **1** | **C4-SNAr Amination** (Shared `KRAS-Int1A`) | `C7HCl3FN3` (`BB-01`) + `C10H18N2O2` (`BB-02`) → `C17H18Cl2FN5O2` (`KRAS-Int1A`) + `HCl` | DIPEA (2.5 eq), DCM, −40 → 0 °C, 1.5 h | 90% | **`Δ = 0` PASS** |
| **2** | **C2-SNAr O-Arylation** (`1-Methylazetidin-3-ol`) | `C17H18Cl2FN5O2` + `C4H9NO` (`BB-06`) → `C21H26ClFN6O3` + `HCl` | NaH (1.5 eq) or KOtBu, THF, 0 → 25 °C, 2 h | 83% | **`Δ = 0` PASS** |
| **3** | **C7 Suzuki–Miyaura** (7-F-3-MOM-Naphthyl Bpin) | `C21H26ClFN6O3` + `C18H22BFO4` (`BB-08`) + `H2O` → `C33H36F2N6O5` + `HCl` + `C6H13BO3` | cataCXium A Pd G3 / Pd(dppf)Cl2, K3PO4, dioxane/H2O, 95 °C, 4 h | 79% | **`Δ = 0` PASS** |
| **4** | **One-Pot Global Deprotection** (1× Boc + 1× MOM) | `C33H36F2N6O5` + `H2O` → `C26H24F2N6O2` (`NSP-KRAS-05`) + `CO2` + `i-C4H8` + `MeOH` + `HCHO` | 4 M HCl/dioxane-MeOH, 0 → 25 °C, 2 h; NaHCO3 + SiliaMetS Thiol | 89% | **`Δ = 0` PASS** |

### Route 4: `NSP-KRAS-08` (`Lowest SA 3.67` · `Fastest Wave-1 Route` · `4 LLS` · `56.3% Est. Yield`)
- **Target InChIKey:** `XLPAJLYYMFQENA-KRWDZBQOSA-N` (`C26H26F2N6O2`, `MW 492.53 Da`, `(2S)` chiral pool)

| Step | Reaction & Literature Precedent | Precursor Formulae → Product Formula + Byproducts | Conditions | Est. Yield | ΔAtom (Strict-H) |
| :--- | :--- | :--- | :--- | :---: | :---: |
| **1** | **C4-SNAr Amination** (90v `1-Boc-Piperazine`) | `C7HCl3FN3` (`BB-01`) + `C9H18N2O2` (`BB-03`) → `C16H18Cl2FN5O2` + `HCl` | DIPEA (2.5 eq), DCM, −40 → 0 °C, 1 h | 93% | **`Δ = 0` PASS** |
| **2** | **C2-SNAr O-Arylation** (Chiral-Pool `(S)`-Prolinol) | `C16H18Cl2FN5O2` + `C10H19NO3` (`BB-04`) → `C26H36ClFN6O5` + `HCl` | NaH (1.5 eq) or LiHMDS, THF, 0 → 25 °C, 2 h | 84% | **`Δ = 0` PASS** |
| **3** | **C7 Suzuki–Miyaura** (7-F-3-MOM-Naphthyl Bpin) | `C26H36ClFN6O5` + `C18H22BFO4` (`BB-08`) + `H2O` → `C38H46F2N6O7` + `HCl` + `C6H13BO3` | cataCXium A Pd G3 / Pd(dppf)Cl2, K3PO4, dioxane/H2O, 95 °C, 4 h | 81% | **`Δ = 0` PASS** |
| **4** | **One-Pot Global Deprotection** (2× Boc + 1× MOM) | `C38H46F2N6O7` + `H2O` → `C26H26F2N6O2` (`NSP-KRAS-08`) + `2 CO2` + `2 i-C4H8` + `MeOH` + `HCHO` | 4 M HCl/dioxane-MeOH, 0 → 25 °C, 2 h; NaHCO3 + SiliaMetS Thiol | 89% | **`Δ = 0` PASS** |

- **Optional Convergent Backup Step `B1` (`Δ = 0` PASS, 92% est.):** If direct 5-vendor `BB-08` has a lead-time bottleneck, `O`-MOM protection of `6-fluoro-4-Bpin-2-naphthol` (`BB-09`, 8 vendors) with `MOMCl` (`BB-10`, 27 vendors) + DIPEA in DCM (`0 → 25 °C`, 2 h) yields `BB-08` + `HCl` off the critical path (`C16H18BFO3 + C2H5ClO → C18H22BFO4 + HCl`, `ΔAtom = 0`).

---

## 3. Live NCBI PubChem Building-Block Sourcing Audit (Zero Fabricated Prices)

All CIDs, Mod-10 checksum-validated CAS numbers, and live `Chemical Vendors` counts were queried live from NCBI PubChem PUG-REST & PUG-View on `2026-12-21`. **Zero dead-ends**: `7/8` primary blocks are `COMMODITY (≥20v)` and `1/8` is `CATALOG (5v)` with an `8v` backup precursor.

| BB ID | Building Block | Used In | PubChem CID | Mod-10 CAS | Live Vendors | Availability Tier | 100 mg Batch Tier |
| :---: | :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| **BB-01** | `2,4,7-Trichloro-8-fluoropyrido[4,3-d]pyrimidine` | All 4 Leads | `154644243` | `2454396-80-4` | **45** | `COMMODITY (>=20v)` | `TIER-1 — QUOTE REQUIRED` |
| **BB-02** | `tert-Butyl (1R,5S)-3,6-diazabicyclo[3.1.1]heptane-6-carboxylate` | KRAS-01/03/05 | `55282293` *(meso `66676870`)* | `869494-16-6` | **66*** *(8v stereo)* | `COMMODITY (>=20v)` | `TIER-1 — QUOTE REQUIRED` |
| **BB-03** | `1-Boc-piperazine` | KRAS-08 | `143452` | `57260-71-6` | **90** | `COMMODITY (>=20v)` | `TIER-1 — QUOTE REQUIRED` |
| **BB-04** | `N-Boc-(S)-prolinol` (chiral pool) | KRAS-01/08 | `643448` | `69610-40-8` | **69** | `COMMODITY (>=20v)` | `TIER-1 — QUOTE REQUIRED` |
| **BB-05** | `3-Methoxyazetidine hydrochloride` *(free base `13401996`, 50v)* | KRAS-03 | `22242858` | `148644-09-1` | **68** | `COMMODITY (>=20v)` | `TIER-1 — QUOTE REQUIRED` |
| **BB-06** | `1-Methylazetidin-3-ol` | KRAS-05 | `13813927` | `111043-48-2` | **58** | `COMMODITY (>=20v)` | `TIER-1 — QUOTE REQUIRED` |
| **BB-07** | `2-[3-(Methoxymethoxy)naphthalen-1-yl]-Bpin` | KRAS-01 | `152862361` | `2378262-52-1` | **27** | `COMMODITY (>=20v)` | `TIER-1 — QUOTE REQUIRED` |
| **BB-08** | `2-[7-Fluoro-3-(methoxymethoxy)naphthalen-1-yl]-Bpin` | KRAS-03/05/08 | `167497691` | `2766628-93-5` | **5** | `CATALOG (5-19v)` | `TIER-2 — QUOTE REQUIRED` |
| **BB-09** | `6-Fluoro-4-(Bpin)naphthalen-2-ol` *(Backup / Free-OH alt.)* | KRAS-03/05/08 | `161048656` | `2667057-65-8` | **8** | `CATALOG (5-19v)` | `TIER-2 — QUOTE REQUIRED` |
| **BB-10** | `Chloromethyl methyl ether (MOMCl)` *(Backup Step B1)* | KRAS-03/05/08 | `7864` | `107-30-2` | **27** | `COMMODITY (>=20v)` | `TIER-1 — QUOTE REQUIRED` |
| **BB-11** | `4-(Bpin)naphthalen-2-ol` *(Unprotected alt. KRAS-01)* | KRAS-01 | `118989913` | `2043962-01-0` | **46** | `COMMODITY (>=20v)` | `TIER-1 — QUOTE REQUIRED` |

*\*Note on `BB-02`: Because `trans`-bridged `[3.1.1]` heptane is geometrically impossible, stereo-explicit `CID 55282293` (8 vendors) and flat meso-canonical `CID 66676870` (66 vendors) represent the exact same single `cis-(1R,5S)` meso commercial substance.*

---

## 4. Deterministic RDKit Analytical Release Specs & Oral Rescue vs `MRTX1133`

| Compound | Formula | MW (`Δ` vs MRTX) | Basic N (pH 7.4) | Ro5 / Alerts | QED / LipE / MPO | `[M+H]+` / `[M+Na]+` / `[M-H]-` (Da) | M+2 (%) | `¹H` (tot/topo/stereo) · `¹³C` · `¹⁹F` | Stereochemical & ICH Q3D Gate |
| :--- | :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **`NSP-KRAS-01`** | `C27H27FN6O2` | **486.55** (`−114.1`) | 2N (β-O atten.) | `0` / `0/0/0` | `0.395` / `3.55` / `3.15` | `487.2252` / `509.2072` / `485.2107` | `4.50%` | `27 (20t/27s)` · `27 (27t)` · `1 (1u)` | `(1R,5S)-meso, (2S)` SFC `ee≥98%`; `Pd <10 ppm` |
| **`NSP-KRAS-03`** | `C26H24F2N6O2` | **490.51** (`−110.1`) | **1N MONOBASIC** | `0` / `0/0/0` | `0.451` / **`3.59`** / `3.71` | `491.2002` / `513.1821` / `489.1856` | `4.20%` | `24 (16t/17s)` · `26 (25t)` · `2 (2u)` | **Meso achiral** (0 SFC prep); VT-`¹⁹F`; `Pd <10 ppm` |
| **`NSP-KRAS-05`** | `C26H24F2N6O2` | **490.51** (`−110.1`) | 2N (β-O azet.) | `0` / `0/0/0` | **`0.452`** / `3.58` / **`3.78`** | `491.2002` / `513.1821` / `489.1856` | `4.20%` | `24 (16t/17s)` · `26 (25t)` · `2 (2u)` | **Meso achiral** (0 SFC prep); VT-`¹⁹F`; `Pd <10 ppm` |
| **`NSP-KRAS-08`** | `C26H26F2N6O2` | **492.53** (`−108.1`) | 2N (β-O atten.) | `0` / `0/0/0` | `0.390` / `3.10` / `3.10` | `493.2158` / `515.1977` / `491.2013` | `4.20%` | `26 (16t/22s)` · `26 (24t)` · `2 (2u)` | `(2S)` chiral pool SFC `ee≥98%`; `Pd <10 ppm` |
| **`MRTX1133`** *(Ref)* | `C33H31F3N6O2` | 600.65 *(Ref)* | 2N (**Dibasic +2**) | `1v bRo5` / **`1 Brenk`** | `0.319` / `4.29` / `1.95` | `601.2533` / `623.2353` / `599.2388` | `6.57%` | `31 (21t/31s)` · `33 (33t)` · `3 (3u)` | 4 chiral + locked atropisomer SFC; `Pd <10 ppm` |

- **Mandatory Batch Release Standards (100 mg batches):** UPLC-UV (254 & 220 nm) + ELSD `≥ 95.0%` area (single peak); HRMS ESI+ `Δm/z ≤ 5.0 ppm`; full `¹H`, `¹³C`, and `¹⁹F` NMR (`1` peak for `KRAS-01`, `2` distinct peaks for `KRAS-03/05/08`); **ICH Q3D `ICP-MS Pd < 10 ppm`** (mandatory `SiliaMetS Thiol` / `QuadraPure TU` scavenging after Step 3 C7-Suzuki); variable-temperature `¹⁹F` NMR & analytical chiral SFC check confirming rapid `C7–C1'` biaryl rotation without locked atropisomer contamination.

---

## 5. `KRAS G12D` Tier-1 / Tier-2 / Tier-3 Wet-Lab Assay Cascade & Go/No-Go Matrix

| Tier | Assay Suite & Positive/Negative Controls | Quantitative Go / No-Go Gate |
| :---: | :--- | :--- |
| **Tier 1**<br>*Biochemical & Biophysical* | • `SOS1`-catalyzed **`KRAS G12D·GDP`** HTRF nucleotide-exchange / Raf-RBD disruption (`MRTX1133` ref.)<br>• Parallel **`KRAS WT·GDP`** HTRF counterscreen (explicit Asp12 salt-bridge selectivity)<br>• Biacore **SPR** (`KRAS G12D` & `WT`) confirming rapid reversible `k_on`/`k_off` & zero covalent adduct | **`KRAS G12D` HTRF `IC50 ≤ 150 nM`** (or SPR `Kd ≤ 150 nM`) **AND `≥ 10× G12D / KRAS WT` selectivity** |
| **Tier 2**<br>*Isogenic PDAC Cellular* | • **`AsPC-1`, `GP2d`, `Panc 04.03` (`KRAS G12D`)** — 2 h `pERK1/2` (T202/Y204) HTRF target engagement<br>• 5-day ultra-low-attachment **3D spheroid `CellTiter-Glo 3D`** viability (captures true KRAS dependency)<br>• **`BxPC-3` (`KRAS WT`)** negative control in both `pERK` and 3D spheroid assays | **`AsPC-1/GP2d` `pERK IC50 ≤ 300 nM`**, **3D `GI50 ≤ 500 nM`**, **`≥ 15×` selectivity vs `BxPC-3` (`KRAS WT`)** |
| **Tier 3**<br>*Oral ADME-Tox & Mouse PK* | • Bidirectional **`Caco-2` `A→B` & Efflux Ratio (`ER`)** (± P-gp/BCRP inhibitor zosuquidar)<br>• **`FaSSIF`** & pH 6.5/7.4 kinetic solubility + HLM/MLM hepatocyte `CL_int`<br>• **`hERG` QPatch** (critical for basic pyrido[4,3-d]pyrimidines) + CYP3A4/2D6/2C9 TDI<br>• **CD-1 Mouse IV (1 mg/kg) / PO (10 mg/kg)** cassette PK (`AUC`, `t1/2`, exact **`F%`**) | **`Caco-2 Papp ≥ 2.0×10⁻⁶ cm/s` & `ER ≤ 5`**, **`FaSSIF ≥ 50 µM`**, **`hERG > 30 µM`**, **Mouse PO `F% ≥ 20%`** *(≥4× `MRTX1133` IV baseline!)* |

---

## 6. Artifact & License Manifest

- **Retrosynthesis & CRO JSON:** [kras_retrosynthesis_cro_v10.json](file:///F:/NORTHSTAR_OS/Projects/NSP_MATH_SCIENCE_SPRINT_V2_20261219/kras_g12d_discovery/retrosynthesis_cro_v10/kras_retrosynthesis_cro_v10.json)
- **Live PubChem Building Blocks CSV:** [kras_building_blocks_verified.csv](file:///F:/NORTHSTAR_OS/Projects/NSP_MATH_SCIENCE_SPRINT_V2_20261219/kras_g12d_discovery/retrosynthesis_cro_v10/kras_building_blocks_verified.csv)
- **RDKit Analytical Release Specs CSV:** [kras_analytical_release_specs.csv](file:///F:/NORTHSTAR_OS/Projects/NSP_MATH_SCIENCE_SPRINT_V2_20261219/kras_g12d_discovery/retrosynthesis_cro_v10/kras_analytical_release_specs.csv)
- **Editorial Plate XXVII (3600×2200 px):** [kras_g12d_retrosynthesis_and_cro_v10.png](file:///F:/NORTHSTAR_OS/Projects/NSP_MATH_SCIENCE_SPRINT_V2_20261219/kras_g12d_discovery/retrosynthesis_cro_v10/kras_g12d_retrosynthesis_and_cro_v10.png) *(mirrored to brain root & `SHARE_PACK_V2/figures/`)*
- **Archived Licenses (`.licenses/`):** `cheminformatics_reactions_LICENSE.txt`, `cheminformatics_core_LICENSE.txt`, `pubchem_database_LICENSE.txt`, `rdkit_general_LICENSE.txt` (RDKit BSD-3-Clause, NCBI PubChem PUG-REST/PUG-View, ChEMBL CC BY-SA 3.0, ORD CC BY-SA 4.0, OPSIN Apache 2.0).
