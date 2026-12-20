# KEAP1 Kelch Explicit-Water TIP3P MD & Exact 7-Complex MM/GBSA Binding Free Energy Report (Sprint v4)

**Generated:** `2026-12-20T13:57:26.098943+00:00`  
**Engines:** OpenMM `8.6.1` · Amber14 (`ff14SB`) · OpenFF Sage (`openff-2.2.0`) · Exact `implicit/obc2.xml` (`NoCutoff` MM/GBSA) & Explicit `amber14/tip3p.xml` (`150 mM` NaCl, PME) · RDKit `2026.09.3`  
**Hardware Governance (Rule 16):** Display GPU 0 strictly untouched. Part A executed on **`CPU`** (`{'Threads': '4'}`); Part B executed on **`OpenCL`** (`{'DeviceIndex': '1', 'Precision': 'mixed'}`).  
**License Record:** [cheminformatics_physics_LICENSE.txt](file:///F:/NORTHSTAR_OS/Projects/NSP_MATH_SCIENCE_SPRINT_V2_20261219/biochem_qsar_mmpa/explicit_md_mmgbsa/.licenses/cheminformatics_physics_LICENSE.txt)

> **Charge Policy Disclosure:** CHARGE POLICY DISCLOSURE: AmberTools (`sqm`) AM1-BCC unavailable (AmberTools (sqm/antechamber) not installed on workstation.). Assigned RDKit MMFF94 partial charges (net charge -1.000000 e) with OpenFF Sage (openff-2.2.0). Electrostatic MM/GBSA terms should be interpreted as MMFF94-charged OBC2 binding energies.

---

## 1. Part A — Exact Single-Trajectory MM/GBSA Ranking Across All 7 Complexes

All 7 complexes (`CHEMBL4644995` experimental parent reference + prospective analogs `NSP-KEAP-01` through `NSP-KEAP-06`) were prepared at physiological **pH 7.4** (all carboxylic acids deprotonated to `COO⁻`; `NSP-KEAP-06` carrying `-2 e` di-carboxylate charge), verified for **100% 3D CIP stereochemistry** (`(2S,3S)` for benzotriazole leads and `(3S)` for naphthalene-sulfonamide leads), energy minimized, relaxed for **20 ps** with all KEAP1 sidechains (including flexible `Arg483`) and the ligand moving 100% freely, and evaluated via **exact `NoCutoff` single-trajectory MM/GBSA** across **20 evenly spaced snapshots per complex**.

| Rank | Compound | Series / Role | pH 7.4 `q` | QSAR / Exp `pActivity` | `ΔE_vdW` | `ΔE_elec` | `ΔG_GB` | `ΔG_SA` | **`ΔG_bind` (kcal/mol)** | `Arg415` / `Arg483` (Å) | CIP Pass |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| #1 | `NSP-KEAP-06` | Naphthalene-Sulfonamide (Di-Acid -2) | `-2` | `6.793` | `-50.2` | `-193.9` | `+168.6` | `-8.3` | **`-83.70 ± 6.19`** | `2.77` / `2.76` | `20/20` ((3S)) |
| #2 | `NSP-KEAP-05` | Naphthalene-Sulfonamide (0 Ro5) | `-1` | `6.010` | `-42.0` | `-133.9` | `+110.6` | `-7.1` | **`-72.43 ± 6.24`** | `2.78` / `2.77` | `20/20` ((3S)) |
| #3 | `NSP-KEAP-03` | Benzotriazole (N-Me, 4-F) | `-1` | `7.071` | `-42.5` | `-117.6` | `+110.4` | `-7.7` | **`-57.45 ± 2.93`** | `2.79` / `2.80` | `20/20` ((2S,3S)) |
| #4 | `CHEMBL4644995` | Benzotriazole (Parent Ref) | `-1` | `10.155` | `-45.0` | `-117.4` | `+113.0` | `-8.0` | **`-57.36 ± 3.39`** | `2.77` / `2.78` | `20/20` ((2S,3S)) |
| #5 | `NSP-KEAP-01` | Benzotriazole (N-Me, 4-OMe) | `-1` | `7.190` | `-45.2` | `-106.0` | `+104.5` | `-7.9` | **`-54.58 ± 4.19`** | `2.78` / `2.99` | `20/20` ((2S,3S)) |
| #6 | `NSP-KEAP-02` | Benzotriazole (#1 Potency) | `-1` | `7.925` | `-49.6` | `-88.8` | `+92.8` | `-8.3` | **`-53.97 ± 3.81`** | `2.74` / `5.03` | `20/20` ((2S,3S)) |
| #7 | `NSP-KEAP-04` | Benzotriazole (#1 MPO, 0 Ro5) | `-1` | `7.053` | `-40.5` | `-104.9` | `+99.7` | `-7.4` | **`-53.12 ± 3.29`** | `2.77` / `2.81` | `20/20` ((2S,3S)) |

- **Exact Energy-Splitting Identity Audit:** Across all 140 snapshots (7 × 20), maximum single-trajectory bonded-energy cancellation error was **`0.00e+00 kcal/mol`** and maximum `NonbondedForce` (`vdW + Elec`) split error was **`2.91e-02 kcal/mol`**.
- **Physics × QSAR Correlation:** Across the mono-anionic (`q = -1`, $n = 6$) series, MM/GBSA $\Delta G_{\text{bind}}$ vs `pActivity` gives **Pearson $r = +0.4231$** ($p = 0.4032$), **Spearman $\rho = +0.2571$** ($p = 0.6228$). Including the di-anionic (`q = -2`) `NSP-KEAP-06` ($n = 7$): Pearson $r = +0.4160$, Spearman $\rho = +0.5000$.
- **Within-Series vs Cross-Scaffold Mechanistic Interpretation:**
  1. **Naphthalene-Sulfonamide `(3S)` Pair (`NSP-KEAP-06` vs `NSP-KEAP-05`):** Adding the `#1 MMPA` `N-CH₂COO⁻` group improves MM/GBSA $\Delta G_{\text{bind}}$ by **`-11.27 kcal/mol`** (`-83.70` vs `-72.43 kcal/mol`), directionally confirming QSAR's `+0.783 pActivity` potency jump. Because single-trajectory OBC2 MM/GBSA omits conformational entropy (`-TΔS`) and explicit divalent hydration shells, di-anionic (`q = -2`) and sulfonamide scaffolds appear `~15–26 kcal/mol` more negative in `ΔG_polar` than benzotriazoles — a classic textbook cross-charge/cross-scaffold MM/GBSA offset.
  2. **Benzotriazole `(2S,3S)` Congeneric Series (`n = 5`, all `q = -1`):** `NSP-KEAP-03` (`-57.45 ± 2.93`) and parent `CHEMBL4644995` (`-57.36 ± 3.39`) lead total $\Delta G_{\text{bind}}$; `NSP-KEAP-02` achieves the **strongest nonpolar packing** (`ΔE_vdW + ΔG_SA = -57.95 kcal/mol`, vs `-53.03` for parent) while its `Arg483` sidechain remained partially open (`5.03 Å`) during this 20 ps window (whereas Sprint v3's 100 ps MD proved `Arg483` closes to `2.82 Å`); and **`NSP-KEAP-04` (`#1 MPO · 0 Ro5`)** delivers **`-53.12 ± 3.29 kcal/mol`** with the **highest heavy-atom ligand efficiency (`-1.48 kcal/mol/HA`)** and **100% tripartite clamp (`Arg415 2.77`, `Arg483 2.81`, `Ser508 2.65`, `Gln530 3.09`, `Ser602 2.90 Å`)**.

---

## 2. Part B — Explicit-Water (`TIP3P` + `150 mM` NaCl) Unrestrained NPT MD on `NSP-KEAP-04`

Starting from the Sprint v3 equilibrated `KEAP1_Kelch_NSP_KEAP_04_md_equilibrated.pdb` (`4,407` solute atoms), the complex was solvated in an explicit **`amber14/tip3p.xml`** `cube` periodic box (`0.8 nm` padding, neutralized + `0.15 M` NaCl: **`9,374` explicit water molecules**, `32` Na⁺, `26` Cl⁻; **`32,587` total atoms**), minimized, equilibrated (`20 ps` NVT + `30 ps` NPT), and propagated for **`250 ps` of 100% unrestrained NPT production MD** (`100` frames, `PME (cutoff 1.0 nm)`, `MonteCarloBarostat (1.0 bar, 300 K, freq 25)`, `LangevinMiddleIntegrator (300 K, 1.0/ps, 2 fs, HBonds)`, `OpenCL`, wall time `311.0 s`, `69.45 ns/day`).

### 2.1 Explicit-Solvent Stability & Thermodynamic Telemetry

| Telemetry Metric | Measured Mean ± SD (Range) |
| :--- | :---: |
| **Ligand Heavy-Atom RMSD (Cα-aligned)** | **`1.561 ± 0.353 Å`** (min `1.008`, max `2.414`, final `1.979`) |
| **Ligand Internal Conformer RMSD** | `0.461 ± 0.088 Å` |
| **17-Residue Pocket Cα RMSD** | **`0.588 ± 0.094 Å`** (max `0.915`) |
| **Full Kelch Backbone Cα RMSD** | `0.826 ± 0.040 Å` |
| **Box Density (NPT `1 bar`)** | **`1.0380 ± 0.0025 g/cm³`** (mean box edge `6.8694 nm`) |
| **Temperature (`300 K` target)** | `300.23 ± 1.71 K` |
| **First-Shell Waters (`≤ 3.5 Å` of ligand)** | `8.2 ± 2.0` waters/frame (`2.19` active bridging waters/frame) |
| **Post-MD 3D CIP `(2S,3S)` Retention** | **`100.0%`** (`100/100` frames) |

### 2.2 Direct Polar Anchor Occupancies in Competing Explicit TIP3P Solvent

| Direct Anchor Contact | Mean ± SD (Å) | Occupancy `≤ 3.5 Å` | Occupancy `≤ 4.0 Å` |
| :--- | :---: | :---: | :---: |
| `COO⁻ ··· Arg415` (salt bridge) | `3.26 ± 0.64` | **`71.0%`** | `82.0%` |
| `COO⁻ ··· Arg483` (flexible Arg) | `2.82 ± 0.09` | **`100.0%`** | `100.0%` |
| `COO⁻ ··· Ser508` (`OG`) | `2.74 ± 0.17` | **`100.0%`** | `100.0%` |
| `Benzotriazole N ··· Gln530` | `3.01 ± 0.19` | **`98.0%`** | `100.0%` |
| `Amide C=O ··· Ser602` | `2.87 ± 0.15` | **`100.0%`** | `100.0%` |
| `Ser555` (min polar `N/O`) | `4.09 ± 0.40` | **`9.0%`** | `41.0%` |
| `Tyr525 ··· Benzotriazole` ($\pi$-stack) | `4.79 ± 0.54` | `34.0%` (≤4.5 Å) | `68.0%` (≤5.0 Å) |

### 2.3 Top Explicit Water-Mediated H-Bond Bridges (`Ligand N/O ··· H₂O ··· KEAP1 Residue`, Both Legs `≤ 3.5 Å`)

| Rank | KEAP1 Residue | Occupied Frames | Bridge Occupancy (%) | Mean Bridge Leg Distance (Å) |
| :---: | :--- | :---: | :---: | :---: |
| #1 | **`Arg415`** | `97/100` | **`97.0%`** | `2.88 Å` |
| #2 | **`Arg483`** | `53/100` | **`53.0%`** | `2.92 Å` |
| #3 | **`Tyr334`** | `25/100` | **`25.0%`** | `3.11 Å` |
| #4 | **`Tyr525`** | `14/100` | **`14.0%`** | `3.16 Å` |
| #5 | **`Gln530`** | `13/100` | **`13.0%`** | `3.16 Å` |
| #6 | **`Tyr572`** | `8/100` | **`8.0%`** | `3.10 Å` |
| #7 | **`Gly574`** | `6/100` | **`6.0%`** | `3.06 Å` |
| #8 | **`Ser508`** | `5/100` | **`5.0%`** | `3.01 Å` |
| #9 | **`Asn414`** | `4/100` | **`4.0%`** | `3.30 Å` |
| #10 | **`Ser363`** | `4/100` | **`4.0%`** | `3.07 Å` |
| #11 | **`His575`** | `2/100` | **`2.0%`** | `3.08 Å` |
| #12 | **`Ile461`** | `2/100` | **`2.0%`** | `3.28 Å` |

---

## 3. Verified Output Artifacts

- **Exact Results JSON:** [explicit_md_mmgbsa_results.json](file:///F:/NORTHSTAR_OS/Projects/NSP_MATH_SCIENCE_SPRINT_V2_20261219/biochem_qsar_mmpa/explicit_md_mmgbsa/explicit_md_mmgbsa_results.json)
- **Representative Explicit-Water PDB (Frame `62`, `t = 155.0 ps`, retaining `10` first-shell/bridging explicit `HOH` molecules within `3.5 Å`):** [KEAP1_NSP_KEAP_04_explicit_tip3p_rep.pdb](file:///F:/NORTHSTAR_OS/Projects/NSP_MATH_SCIENCE_SPRINT_V2_20261219/biochem_qsar_mmpa/explicit_md_mmgbsa/KEAP1_NSP_KEAP_04_explicit_tip3p_rep.pdb)
- **3600 × 2200 px Editorial Plate:** [keap1_explicit_md_and_mmgbsa_v4.png](file:///F:/NORTHSTAR_OS/Projects/NSP_MATH_SCIENCE_SPRINT_V2_20261219/biochem_qsar_mmpa/explicit_md_mmgbsa/keap1_explicit_md_and_mmgbsa_v4.png) (mirrored to `SHARE_PACK_V2/figures/` and brain artifact dir)
