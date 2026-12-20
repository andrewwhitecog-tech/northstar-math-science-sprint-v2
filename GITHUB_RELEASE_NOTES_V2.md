# NorthStar Math & Science Research Sprint v2 (`2026-12-19`) — Open-Science Release Notes

**Release Tag:** `v2.0.0-sprint-20261219`  
**Archive Target:** GitHub Release & Zenodo DOI Deposit  
**Execution Profile:** 100% CPU-Governed, Deterministic, Zero-Fabrication  
**Preprint PDF:** `NorthStar_Math_Science_Sprint_V2_Preprint_20261219.pdf`  
**Checksum Manifest:** `SHA256SUMS.txt` (SHA-256 verified across all release assets)

---

## Executive Highlights

This open-science release packages the complete verified proofs, curated bioactivity datasets, predictive models, structural analyses, cross-disciplinary topological bridge, live-verified 28-paper bibliography, and six 3600px editorial figures from **NorthStar Math & Science Research Sprint v2**:

1. **Lean 4 (`v4.37.1`) Formal Kernel Audit (`115 / 115` Theorems):**
   - `12 / 12` `lake build` jobs pass with **0 errors and 0 warnings**.
   - **67 strictly zero-axiom theorems**; **0 `sorryAx`**, **0 `Lean.trustCompiler`**, **0 `Lean.ofReduceBool`** across the full axiom audit (`lean4_kernel_audit_wave7_20261219.json`).
2. **Frankl's Union-Closed Sets Conjecture — Universal Doubleton Theorem & Exhaustive `n = 7` Proof:**
   - Kernel-verified `frankl_doubleton_sum_ge_length` and `frankl_doubleton_membership_theorem` eliminate all $\binom{n}{2}$ doubletons from any minimal counterexample.
   - **`n = 7` (`2^{128}` search space): `127 / 127` family cardinalities proved `INFEASIBLE`** in `103.946 s` (`76` instant arithmetic pigeonhole kills + `51` Dual Horn OR-Tools CP-SAT proofs; 0 unknowns), advancing exhaustive `n ≤ 7` coverage to **`243 / 243` sizes**.
   - **`n = 8` (`2^{256}` search space) Frontier:** **`85 / 255` sizes proved `INFEASIBLE`** (`84` pigeonhole + `m = 7` CP-SAT in `17.912 s`).
3. **Erdős–Straus Conjecture (`4/n = 1/x + 1/y + 1/z`) — Mod-360,360 Lean 4 Lift + Exact `10^8` Scan:**
   - Kernel-verified `erdos_straus_reduction_mod360360` (27 infinite Type-I/II progressions + prime `13` via 13-bucket `flatMap`) covers **`359,575 / 360,360 = 99.7822%`** of all integers `n ≥ 2` (`785` surviving classes; **−48.39%** residual density vs. Mod-27,720).
   - Exact `gmpy2` integer scan verified **`64,956 / 64,956`** surviving primes `≤ 100,000,000` (`0` failures in `5.153 s`), certifying every integer `2 ≤ n ≤ 100,000,000`.
4. **Erdős #7 Odd Covering Systems — Phase 12 Exact 128-Bit Boundary:**
   - Exact C11 128-bit directed-rounding boundary mapped at `(a=4, b=4)` (`S_in = 1.002759`, `S_out = 0.516615`; `5 ∉ D` certifies `(5,4)` at `0.538587`), anchored alongside unconditional certified integer floors up to `101,846,745`.
5. **Full-Series KEAP1 QSAR (`N = 437`), Hussain–Rea MMPA, 8 Novel Leads & `CUL3–KEAP1–NRF2` Clinical-Structural Axis:**
   - Zero-downsampling curation of all **437 exact-`=` nM `CHEMBL2069156` KEAP1 inhibitors** under strict Bemis–Murcko scaffold isolation (`350` train / `87` unseen-scaffold test, `0` overlap).
   - **Out-of-scaffold generalization:** `2D Descriptors + SVR (RBF)` leads unseen-scaffold test (**Test `R² = 0.605`, RMSE `0.959`, Pearson `r = 0.791`**), beating hashed Morgan fingerprints (`Test R² = 0.457`) by `+0.148` despite Morgan leading internal CV (`Q² = 0.668`); 4 models tie in Tukey HSD Tier A (`α = 0.05`).
   - **1,030 Hussain–Rea MMPs** & **3,040 SALI cliffs** (max `144.56`), top rule sulfonamide *N*-carboxymethylation (`+1.182`, `N = 11`), plus identical-2D chiral cliffs (`1,429×` / `714×` on `CHEMBL3899754`; `27.3×` on `CHEMBL4644995`).
   - **8 novel, 100% PAINS/Brenk/NIH-clean, 100% `IN_DOMAIN` prospective analogs (`NSP-KEAP-01..08`)** led by **`NSP-KEAP-02`** (`p̂Activity = 7.925`, `11.9 nM`) and **`NSP-KEAP-04`** (MPO `D = 0.435`, `cLogP = 3.93`, `0` Ro5 violations).
   - **Clinical & Structural White Space:** ClinicalTrials.gov APIv2 (`36` KEAP1 + `165` NRF2 trials), Open Targets v4 (`975` KEAP1 diseases, **0 approved non-covalent Kelch PPI drugs**), and PDB **`5NLB.cif`** (`211` BTB–CUL3 contacts `< 4.5 Å`; `Cys151` sits `12.74 Å` from CUL3 — orthogonal to Kelch PPI inhibition).
6. **Cross-Disciplinary TDA & Spectral Graph Bridge + 28-Paper Live Primary Bibliography:**
   - Unified spectral, Forman–Ricci curvature (`F_aug`), and persistent homology (`H_0, H_1, H_2`) comparison across 7-blade **Conway 99** Phase-9 witnesses (`PM_CAISC3124` cuts `L2_dev` to `11.594`, closes `14` excess `H_1` cycles `322 -> 308`) and 6-bladed **KEAP1 Kelch β-propellers** (blind Boltz-2 small-molecule co-folds match crystal `8XGK` within `0.433–0.463 Å` pocket `H_1` bottleneck — a **`3.1×` separation** from peptide-bound `2FLU` at `1.386–1.391 Å`).
   - **28 live-verified 2024–2026 papers** (`arXiv`, `PubMed`, `Europe PMC`) with 100% verbatim abstract provenance (`curated_literature_v2.json`).

---

## Included Release Assets (`SHARE_PACK_V2/`)

| Category | Key Files |
| :--- | :--- |
| **Preprint & Synthesis** | `NorthStar_Math_Science_Sprint_V2_Preprint_20261219.pdf`, `MASTER_SPRINT_V2_SYNTHESIS_20261219.md`, `GITHUB_RELEASE_NOTES_V2.md`, `README.md` |
| **Editorial 3600px Figures (`figures/`)** | `math_frontier_v2.png`, `keap1_437_qsar_parity.png`, `keap1_437_mmpa_sali_landscape.png`, `keap1_prospective_analogs_grid.png`, `keap1_prospective_only_mpo_radar.png`, `tda_spectral_bridge_v2.png` |
| **Pure Math Receipts (`math_frontier/`)** | `lean4_kernel_audit_wave7_20261219.json`, `wave7_frankl_n7_doubleton_results.json`, `wave7_frankl_n8_frontier.json`, `erdos_straus_mod360360_discovery.json`, `wave7_erdos_straus_100m_scan.json`, `phase12_erdos7_pareto_tower.json` |
| **BioChem Data (`biochem_qsar_mmpa/`)** | `BIOCHEM_QSAR_MMPA_REPORT_V2.md`, `keap1_437_curated.csv`, `keap1_437_ml_benchmark.csv`, `keap1_437_tukey_hsd.csv`, `keap1_437_predictions.csv`, `keap1_437_ml_benchmark_coefficients.csv`, `keap1_prospective_analogs_full.csv`, `keap1_prospective_only_mpo_pareto.csv`, `keap1_qsar_mmpa_summary.json` |
| **TDA & Literature (`literature_and_tda_bridge/`)** | `LITERATURE_AND_TDA_SPECTRAL_REPORT_V2.md`, `curated_literature_v2.json`, `tda_spectral_bridge_v2.json` |
| **Verification & Integrity** | `SPRINT_V2_MASTER_VERIFICATION_RECEIPT.json`, `SHA256SUMS.txt` |

---

## Verification & Citation

Verify file integrity locally:

```bash
sha256sum -c SHA256SUMS.txt
```

**Suggested Citation (Zenodo / BibTeX):**
```bibtex
@misc{northstar_sprint_v2_2026,
  author       = {{NorthStar Prime Research Team}},
  title        = {Formal Combinatorial Proofs, Unseen-Scaffold KEAP1--NRF2--CUL3 QSAR \& Activity-Cliff Discovery, and Cross-Domain Persistent Homology Across Strongly Regular Graphs and $\beta$-Propeller Proteins (Sprint v2)},
  year         = {2026},
  month        = dec,
  version      = {2.0.0},
  note         = {Open-Science Verified Release Pack (Lean 4 v4.37.1, ChEMBL\_37 N=437, PDB 5NLB/8XGK/2FLU, 28 Live-Verified Papers)}
}
```

## Open-Data & Software License Attributions
- **Code & Manuscript:** MIT / CC-BY-4.0 (NorthStar Prime Research Team)
- **Upstream Datasets & Toolkits:** RDKit (BSD 3-Clause), scikit-learn (BSD 3-Clause), ChEMBL_37 (EMBL-EBI CC BY-SA 3.0), RCSB PDB (`5NLB`, `8XGK`, `2FLU`), Open Targets Platform v4, ClinicalTrials.gov REST API v2, arXiv, PubMed/NCBI, and Europe PMC.
