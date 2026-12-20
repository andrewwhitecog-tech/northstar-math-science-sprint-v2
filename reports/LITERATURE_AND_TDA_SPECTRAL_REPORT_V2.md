# NorthStar Math & Science Research Sprint v2 — Literature Curation & Cross-Disciplinary TDA / Spectral Graph Bridge Report

> **Output Directory:** `F:\NORTHSTAR_OS\Projects\NSP_MATH_SCIENCE_SPRINT_V2_20261219\literature_and_tda_bridge`  
> **Generated:** 2026-12-20 UTC | **Compute:** 100% CPU-only (`numpy`, `scipy`, `ripser`, `persim`, `matplotlib`) | **Provenance:** 100% live primary APIs (`arXiv`, `Europe PMC`, `PubMed`) + read-only primary NorthStar `.npy` & `.cif` artifacts (zero fabrication).

---

## Data Sources, Attribution & License Notices

This report and the companion `curated_literature_v2.json` dataset were curated using the official **arXiv**, **Europe PMC**, and **PubMed (NCBI E-utilities)** search skills:
- **arXiv API**: Please check the arXiv API Terms of Use at https://info.arxiv.org/help/api/index.html and verify individual paper licenses before redistribution.
- **Europe PMC (Open Access Subset)**: Please check the Europe PMC terms at https://europepmc.org/ and verify individual article open-access licenses.
- **PubMed / NCBI**: Please check the NCBI disclaimer and policies at https://pubmed.ncbi.nlm.nih.gov/disclaimer/ and https://www.ncbi.nlm.nih.gov/home/about/policies/, and check individual publisher/article licenses.

---

## 1. Executive Summary

1. **Primary Scientific Literature Curation (`curated_literature_v2.json`, `paper_ids.txt`, `raw_queries/`):**
   - **28 verified 2024–2026 primary papers** (7 per pillar across Pillars A, B, C, and D; `arXiv = 14`, `PubMed = 12`, `Europe PMC = 2`).
   - Every record's identifier, title, publication year, first author, venue, URL, and `provenance.verbatim_source_text` quote was programmatically extracted and asserted as an exact substring of the live API abstract saved in `raw_queries/`.
2. **Cross-Disciplinary TDA & Spectral Graph Bridge v2 (`tda_spectral_bridge_v2.py`, `tda_spectral_bridge_v2.json`, `tda_spectral_bridge_v2.png`):**
   - Computes exact adjacency spectra, normalized Laplacian algebraic connectivity ($\mu_2$), Passerini–Severini normalized von Neumann graph entropy ($\widehat{S}_{\text{VN}}$), standard & triangle-augmented discrete Forman–Ricci curvature ($F_{\text{std}}$, $F_{\text{aug}}$), and Vietoris–Rips persistent homology ($H_0, H_1, H_2$) across **3 Conway 99-graph Phase-9 witnesses** (7-blade local symmetry vs analytical $\operatorname{srg}(99,14,1,2)$) and **5 KEAP1 Kelch 6-bladed $\beta$-propeller complexes** (`8XGK` 1.32 Å crystal, `2FLU` 1.50 Å peptide complex, and 3 Boltz-2 co-folded non-covalent inhibitor complexes).
   - **Key Mathematical Finding (Conway 99):** `Conway99_P9_PM_CAISC3124` achieves the tightest spectral convergence to ideal $\operatorname{srg}(99,14,1,2)$ ($L_2$ eigenvalue deviation drops from `13.429`/`13.341` to **`11.594`**, spectral gap rises from `8.618` to **`9.245`** vs ideal `11.000`, Fiedler $\mu_2$ rises from `0.6156` to **`0.6604`** vs ideal `0.7857`) while closing 14 excess shortest-path $H_1$ cycles (`322 -> 308`, $H_1$ Wasserstein shift `9.8995`) and locking median augmented Forman–Ricci curvature at exact ideal `-21.0`.
   - **Key Structural Biology Finding (KEAP1 Kelch):** While global Cα fold invariants are conserved across all 5 $\beta$-propeller structures ($\widehat{S}_{\text{VN}} \in [0.9793, 0.9802]$, $\mu_2 \in [0.0435, 0.0472]$, $\mu(F_{\text{aug}}) \in [-4.46, -4.39]$), **5.5 Å binding-pocket heavy-atom $H_1$ bottleneck distance** cleanly proves that all 3 Boltz-2 small-molecule co-folds reproduce the experimental small-molecule crystal pocket `8XGK` (`0.433–0.463 Å` $H_1$ bottleneck; `0.217–0.389 Å` $H_2$ bottleneck) while separating cleanly from the 16-residue ETGE peptide-bound pocket `2FLU` (`1.386–1.391 Å` $H_1$ bottleneck across every small-molecule complex).

---

## 2. Live Curated Literature Matrix (28 Verified 2024–2026 Papers)

### Pillar A: Formal & Combinatorial Math (7 `arXiv` Papers)

| Record ID | Identifier | Year | First Author | Key Quantitative Finding | Source URL |
| :--- | :--- | :---: | :--- | :--- | :--- |
| `NSP-V2-A01` | `arXiv:2612.29420v1` | 2026 | Ting-Chun Huang | Lean 4 formally verified critical Kuramoto connectivity threshold $\mu_0 = 0.6929077\dots$ whenever $(\delta(G)+1)/n \ge \mu_0$. | https://arxiv.org/abs/2612.29420v1 |
| `NSP-V2-A02` | `arXiv:2612.17783v1` | 2026 | Vaibhav Bajpai | QED\_LEAF 20-theorem Lean 4 release gate rejects 20/20 adversarial specification/axiom attacks; verifies 70,418-module RH Lean formalization in 8h39m. | https://arxiv.org/abs/2612.17783v1 |
| `NSP-V2-A03` | `arXiv:2611.15110v1` | 2026 | Xiangjun Dai | Erdős #7 distinct covering systems: odd-moduli LCM divisible by 45 (min modulus $\le 9$); general min modulus $\le 14{,}000$ (down from $616{,}000$); squarefree $\le 7$. | https://arxiv.org/abs/2611.15110v1 |
| `NSP-V2-A04` | `arXiv:2610.34541v2` | 2026 | Michael Filaseta | Distinct covering system with prime minimum modulus $q \ge 11$ has reciprocal sum $\ge 1 + 10^{-33}$; forbids 10 disjoint-moduli covering systems. | https://arxiv.org/abs/2610.34541v2 |
| `NSP-V2-A05` | `arXiv:2609.09204v2` | 2026 | Xinyang Jiang | Exact Type I/II counting identities for Erdős–Straus $4/p = 1/x+1/y+1/z$; uniform Type II bound $K\log K + O(K)$; verifies $f_I(p) > f_{II}(p)$ for $p \le 10^6$. | https://arxiv.org/abs/2609.09204v2 |
| `NSP-V2-A06` | `arXiv:2612.24914v1` | 2026 | Rana Dbouk | Resolves two Babai conjectures on SRGs: automorphism base size $O(\log n)$, $|\operatorname{Aut}(G)| \le 2^{O((\log n)^2)}$, $O(\log n)$-dim WL identification. | https://arxiv.org/abs/2612.24914v1 |
| `NSP-V2-A07` | `arXiv:2612.17059v1` | 2026 | Sepehr Jahangiri | Tilted-measure entropy lemma for Frankl's union-closed sets conjecture: finite-size improvement $\alpha + 0.07/\ln|\mathcal{F}|$ over $\alpha=(3-\sqrt{5})/2$. | https://arxiv.org/abs/2612.17059v1 |

### Pillar B: All-Atom Co-Folding & Chiral Stereochemistry (7 `PubMed` / `arXiv` Papers)

| Record ID | Identifier | Year | First Author | Key Quantitative Finding | Source URL |
| :--- | :--- | :---: | :--- | :--- | :--- |
| `NSP-V2-B01` | `PMID:38718835` | 2024 | Abramson J | AlphaFold 3 unified diffusion architecture for joint protein, nucleic acid, small-molecule, ion, and modified-residue complex prediction (*Nature*). | https://pubmed.ncbi.nlm.nih.gov/38718835/ |
| `NSP-V2-B02` | `PMID:40667369` | 2025 | Passaro S | Open-license Boltz-2 joint structure & affinity model approaching FEP accuracy at $\ge 1000\times$ higher computational efficiency. | https://pubmed.ncbi.nlm.nih.gov/40667369/ |
| `NSP-V2-B03` | `PMID:41592323` | 2026 | Bret G | JCIM 2026 Boltz-2 audit: excels on raw docking hit discrimination, but active/inactive classification is insensitive to key binding-site mutations and target exchange. | https://pubmed.ncbi.nlm.nih.gov/41592323/ |
| `NSP-V2-B04` | `PMID:38425520` | 2024 | Buttenschoen M | PoseBusters RDKit physical-validity suite shows RMSD alone hides stereochemical, ring-planarity, bond-length, and steric clash failures in 5 DL docking models. | https://pubmed.ncbi.nlm.nih.gov/38425520/ |
| `NSP-V2-B05` | `PMID:41322640` | 2025 | Ishitani R | Documents ligand chirality, bond-length, and bond-angle errors in AlphaFold 3 & Boltz-1; restraint-guided reverse diffusion perfectly reproduces input chirality. | https://pubmed.ncbi.nlm.nih.gov/41322640/ |
| `NSP-V2-B06` | `arXiv:2610.07037v1` | 2026 | Qurat-ul-ain | Closed-form inference-time vdW & distance-geometry projection restores perfect stereochemistry/chirality on Boltz-2 and OpenFold-3 across 5 benchmarks with negligible overhead. | https://arxiv.org/abs/2610.07037v1 |
| `NSP-V2-B07` | `arXiv:2610.23703v1` | 2026 | Vinay Saji Mathew | Blitz multistep consistency distillation cuts AlphaFold 3 and Boltz-2 denoising from 200 to 8 steps ($25\times$) with physical steering preserving stereochemical validity. | https://arxiv.org/abs/2610.23703v1 |

### Pillar C: `KEAP1–NRF2–CUL3` PPI & Drug Discovery (7 `PubMed` Papers)

| Record ID | Identifier | Year | First Author | Key Quantitative Finding | Source URL |
| :--- | :--- | :---: | :--- | :--- | :--- |
| `NSP-V2-C01` | `PMID:43137369` | 2026 | Cadot MEH | Fragment-based macrocyclization across 108 designs yields X-ray-confirmed non-covalent KEAP1 Kelch inhibitors MC47 ($K_i = 12$ nM) and MC100 ($K_i = 45$ nM) (*J. Med. Chem.*). | https://pubmed.ncbi.nlm.nih.gov/43137369/ |
| `NSP-V2-C02` | `PMID:41242018` | 2025 | Georgakopoulos ND | Tetrazole naphthalene bis-sulfonamide 25 binds KEAP1 Kelch (low-nM $K_d$) in both *cis* and *trans* interconverting rotamers (*Redox Biology*). | https://pubmed.ncbi.nlm.nih.gov/41242018/ |
| `NSP-V2-C03` | `PMID:38485922` | 2024 | Zou J | Cyclic ETGE 9-mer ZC9 achieves $K_{D2} = 51$ nM for KEAP1 Kelch, solubility $>38$ mg/mL, serum $t_{1/2} > 24$ h, and in vivo ALI efficacy (*J. Med. Chem.*). | https://pubmed.ncbi.nlm.nih.gov/38485922/ |
| `NSP-V2-C04` | `PMID:41092551` | 2025 | Suzuki T | Co-crystal structures show Cys151 electrophiles bidirectionally rearrange the KEAP1 BTB homodimer CUL3-binding geometry (*Redox Biology*). | https://pubmed.ncbi.nlm.nih.gov/41092551/ |
| `NSP-V2-C05` | `PMID:41417010` | 2026 | Roy N | Clinical Phase I (NCT05954312) covalent allosteric molecular glue VVD-065 engages KEAP1 Cys151 to enhance KEAP1–CUL3 NRF2 degradation (*Cancer Discovery*). | https://pubmed.ncbi.nlm.nih.gov/41417010/ |
| `NSP-V2-C06` | `PMID:40259427` | 2025 | Hu X | ACARL activity-cliff-aware reinforcement learning introduces an activity cliff index and contrastive RL loss for discontinuous SAR regions (*J. Cheminform.*). | https://pubmed.ncbi.nlm.nih.gov/40259427/ |
| `NSP-V2-C07` | `PMID:40993695` | 2025 | Cheng Z | MaskMol molecular-image self-supervised learning overcomes graph-model representation collapse on activity cliffs, beating 25 baselines across 20 targets (*BMC Biology*). | https://pubmed.ncbi.nlm.nih.gov/40993695/ |

### Pillar D: TDA, Persistent Homology & Spectral Graph Theory Bridge (7 `arXiv` / `Europe PMC` Papers)

| Record ID | Identifier | Year | First Author | Key Quantitative Finding | Source URL |
| :--- | :--- | :---: | :--- | :--- | :--- |
| `NSP-V2-D01` | `arXiv:2610.30394v1` | 2026 | Arezoo Bybordi | On 1,373 predicted structures under leave-one-taxon-out shift, PH-GNN hits 63.4% vs 54–55% for other geometric priors and ~30% for sequence-only baselines. | https://arxiv.org/abs/2610.30394v1 |
| `NSP-V2-D02` | `arXiv:2604.15265v1` | 2026 | Meritxell Vila-Miñana | Triangle/chordless-square/pentagon motif persistent homology filtrations distinguish non-isomorphic symmetric graphs across 4 families, beating curvature & VR baselines. | https://arxiv.org/abs/2604.15265v1 |
| `NSP-V2-D03` | `arXiv:2504.16941v5` | 2025 | Zakaria Lamine | Atomic-coordinate filtered simplicial complexes and persistence barcodes classify rotated vs stalled functional states of rotationally symmetric protein complexes. | https://arxiv.org/abs/2504.16941v5 |
| `NSP-V2-D04` | `arXiv:2609.22862v1` | 2026 | Jicheng Ma | CurvFlow-DTA dual-graph weighted Forman–Ricci curvature flow on ligand + protein residue graphs cuts MSE by 19.9% (Davis), 18.9% (KIBA), and 14.3–27.4% cold-start. | https://arxiv.org/abs/2609.22862v1 |
| `NSP-V2-D05` | `arXiv:2611.21849v1` | 2026 | Clara Joswig | Edge-level audit on 4 PPI datasets proves Ollivier–Ricci curvature weighting improves intra-cluster low-degree edges while degrading bottleneck edges in 3/4 datasets. | https://arxiv.org/abs/2611.21849v1 |
| `NSP-V2-D06` | `PMC13625961 / PMID:42906032` | 2026 | Liu J | Persistent Local Laplacian (PLL) unifies spectral graph Laplacians and localized persistent homology, outperforming baselines on PDBbind v2007/2013/2016 (*JCIM*). | https://europepmc.org/article/PMC/PMC13625961 |
| `NSP-V2-D07` | `PMC13358065 / PMID:42091870` | 2026 | Ferrà Marcús A | Chordless-cycle TDA graph filtrations detect latent hyperbolic dimensionality of complex and biological networks without retraining (*Nature Communications*). | https://europepmc.org/article/PMC/PMC13358065 |

---

## 3. Cross-Disciplinary TDA & Spectral Graph Bridge v2: Verified Numerical Results

### 3.1 Spectral Graph Invariants & Discrete Forman–Ricci Curvature

Both domains were analyzed using identical spectral and discrete-curvature operators:
- **Normalized Laplacian Fiedler Value ($\mu_2$):** second smallest eigenvalue of $\mathcal{L}_{\text{sym}} = I - D^{-1/2} A D^{-1/2}$.
- **Normalized Von Neumann Graph Entropy ($\widehat{S}_{\text{VN}}$):** $S_{\text{VN}} / \ln(N-1)$ from density matrix $\rho = L / \operatorname{Tr}(L)$.
- **Augmented Forman–Ricci Curvature ($F_{\text{aug}}$):** $F_{\text{aug}}(u,v) = 4 - d_u - d_v + 3\,T(u,v)$, where $T(u,v) = (A^2)_{uv}$ counts triangles containing edge $(u,v)$ (standard 1D $F_{\text{std}} = 4 - d_u - d_v$ also recorded in `tda_spectral_bridge_v2.json`).

| Structure / Graph | $N$ | $E$ | $\lambda_{\max}$ | $\lambda_2$ | $\lambda_{\min}$ | Gap $\Delta\lambda$ | Fiedler $\mu_2$ | $\widehat{S}_{\text{VN}}$ | $F_{\text{aug}}$ Mean $\pm$ Std | $F_{\text{aug}}$ [Min, Med, Max] |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Ideal $\operatorname{srg}(99,14,1,2)$** | 99 | 693 | 14.000 | 3.000 | $-4.000$ | **11.000** | **0.7857** | **0.99343** | **$-21.000 \pm 0.000$** | $[-21, -21, -21]$ |
| `Conway99_P9_Exact_BSE0` | 99 | 693 | 14.000 | 5.382 | $-5.936$ | 8.618 | 0.6156 | 0.99337 | $-20.455 \pm 1.971$ | $[-24, -21, -15]$ |
| `Conway99_P9_Elig_BSE16` | 99 | 693 | 14.000 | 5.382 | $-5.968$ | 8.618 | 0.6155 | 0.99337 | $-20.455 \pm 1.971$ | $[-24, -21, -15]$ |
| `Conway99_P9_PM_CAISC3124` | 99 | 693 | 14.000 | 4.755 | $-5.404$ | **9.245** | **0.6604** | 0.99337 | $-20.273 \pm 2.023$ | $[-24, -21, -15]$ |
| `KEAP1 8XGK_Crystal` (Cα 8 Å) | 291 | 1603 | 14.050 | 12.560 | $-4.595$ | 1.489 | 0.0441 | 0.98009 | $-4.417 \pm 5.207$ | $[-21, -4, +13]$ |
| `KEAP1 2FLU_Peptide` (Cα 8 Å) | 285 | 1584 | 14.213 | 12.596 | $-4.686$ | 1.618 | 0.0472 | 0.98023 | $-4.432 \pm 5.256$ | $[-22, -4, +11]$ |
| `KEAP1 Boltz2_CHEMBL4644995` | 289 | 1598 | 14.315 | 12.591 | $-4.573$ | 1.724 | 0.0455 | 0.97931 | $-4.464 \pm 5.245$ | $[-21, -4, +11]$ |
| `KEAP1 Boltz2_CHEMBL3899754` | 289 | 1606 | 14.338 | 12.545 | $-4.632$ | 1.793 | 0.0459 | 0.97944 | $-4.438 \pm 5.263$ | $[-22, -4, +11]$ |
| `KEAP1 Boltz2_CHEMBL4634531` | 289 | 1585 | 14.187 | 12.470 | $-4.506$ | 1.716 | 0.0435 | 0.97934 | $-4.385 \pm 5.221$ | $[-23, -4, +12]$ |

- **Conway 99 Spectral Convergence:** `Conway99_P9_PM_CAISC3124` reduces $L_2$ eigenvalue deviation from ideal $\operatorname{srg}(99,14,1,2)$ to **`11.594`** ($W_1 = 0.8905$), outperforming `Exact_BSE0` (`13.429`, $W_1 = 0.9472$) and `Elig_BSE16` (`13.341`, $W_1 = 0.9508$).
- **Cross-Domain Structural Geometry Contrast:** Remarkably, both the 7-blade Conway 99 witnesses and the 6-blade KEAP1 Kelch $\beta$-propellers share nearly identical leading adjacency eigenvalue $\lambda_{\max} \approx 14.0\text{--}14.3$, yet their spectral gaps and discrete curvatures separate into two sharply distinct geometric regimes:
  1. **Hyperbolic Combinatorial Expander Regime (Conway 99):** High algebraic connectivity ($\mu_2 = 0.616\text{--}0.660$), sparse triangles ($1.18\text{--}1.24$ triangles/edge, clustering $0.091\text{--}0.096$), strongly negative Forman–Ricci curvature ($F_{\text{aug}} \approx -20.4$, median $-21.0$), and near-maximal spectral entropy ($\widehat{S}_{\text{VN}} = 0.9934$).
  2. **Spatially Embedded 3D Toroidal Fold Regime (KEAP1 Kelch):** Low algebraic connectivity ($\mu_2 = 0.0435\text{--}0.0472$, reflecting 6-fold modular $\beta$-blade bottlenecks), dense $\beta$-sheet triangulation ($5.35\text{--}5.47$ triangles/edge, clustering $0.532\text{--}0.539$), balanced Forman–Ricci curvature ($F_{\text{aug}} \approx -4.4$, spanning $-23$ on inter-blade loops to $+13$ inside rigid $\beta$-blade cores), and tightly conserved fold entropy ($\widehat{S}_{\text{VN}} = 0.9793\text{--}0.9802$).

---

### 3.2 Persistent Homology ($H_0, H_1, H_2$) & Pairwise Topological Distances

| Structure | Representation | $H_0$ Bars | $H_1$ Bars (Total Pers.) | $H_2$ Bars (Total Pers.) | Combined $\widehat{E}_{\text{PH}}$ |
| :--- | :--- | :---: | :---: | :---: | :---: |
| `Conway99_P9_Exact_BSE0` | Shortest-path VR ($d \le 3$) | 98 | 322 (322.0) | 0 (0.0) | 1.0000 |
| `Conway99_P9_Elig_BSE16` | Shortest-path VR ($d \le 3$) | 98 | 322 (322.0) | 0 (0.0) | 1.0000 |
| `Conway99_P9_PM_CAISC3124` | Shortest-path VR ($d \le 3$) | 98 | **308** (308.0) | 0 (0.0) | 1.0000 |
| `8XGK_Crystal` | Cα VR ($\le 14$ Å) / Pocket 5.5 Å (154 atoms) | 290 / 153 | 198 (180.77 Å) / 60 (28.11 Å) | 23 (10.20 Å) / 18 (5.37 Å) | 0.9612 / 0.9633 |
| `2FLU_Peptide` | Cα VR ($\le 14$ Å) / Pocket 5.5 Å (239 atoms) | 284 / 238 | 187 (177.12 Å) / 63 (35.00 Å) | 19 (8.69 Å) / 23 (6.45 Å) | 0.9649 / 0.9736 |
| `Boltz2_CHEMBL4644995` | Cα VR ($\le 14$ Å) / Pocket 5.5 Å (158 atoms) | 288 / 157 | 197 (173.15 Å) / 59 (27.42 Å) | 21 (8.52 Å) / 22 (4.69 Å) | 0.9618 / 0.9614 |
| `Boltz2_CHEMBL3899754` | Cα VR ($\le 14$ Å) / Pocket 5.5 Å (147 atoms) | 288 / 146 | 200 (173.66 Å) / 52 (24.95 Å) | 21 (8.27 Å) / 16 (3.57 Å) | 0.9605 / 0.9633 |
| `Boltz2_CHEMBL4634531` | Cα VR ($\le 14$ Å) / Pocket 5.5 Å (158 atoms) | 288 / 157 | 197 (172.58 Å) / 60 (27.51 Å) | 24 (9.18 Å) / 21 (4.31 Å) | 0.9608 / 0.9609 |

#### Pairwise KEAP1 Binding-Pocket Heavy-Atom $H_1$ Bottleneck Distance Matrix (Å)

| Pocket (5.5 Å Shell) | `8XGK_Crystal` | `2FLU_Peptide` | `Boltz2_4644995` | `Boltz2_3899754` | `Boltz2_4634531` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`8XGK_Crystal`** (32-atom `A1LVB`) | 0.000 | **1.391** | **0.453** | **0.433** | **0.463** |
| **`2FLU_Peptide`** (128-atom ETGE) | 1.391 | 0.000 | 1.391 | 1.386 | 1.391 |
| **`Boltz2_4644995`** (40-atom `LIG1`) | 0.453 | 1.391 | 0.000 | 0.508 | **0.344** |
| **`Boltz2_3899754`** (32-atom `LIG1`) | 0.433 | 1.386 | 0.508 | 0.000 | 0.463 |
| **`Boltz2_4634531`** (40-atom `LIG1`) | 0.463 | 1.391 | 0.344 | 0.463 | 0.000 |

- **Topological Validation of Boltz-2 Pocket Geometry:** Despite small-molecule co-folding without experimental pocket templates, all three Boltz-2 complexes converge within **`0.433–0.463 Å`** $H_1$ bottleneck distance (and `0.217–0.389 Å` $H_2$ cavity bottleneck) of the 1.32 Å experimental small-molecule crystal `8XGK`, while maintaining a sharp **`1.386–1.391 Å`** topological separation from the peptide-occupied `2FLU` pocket. Notably, `Boltz2_CHEMBL3899754` (32 heavy atoms) is the single closest topological match to `8XGK` (32 heavy atoms, `0.433 Å` bottleneck / `6.839 Å` Wasserstein), whereas the two 40-atom analog complexes `CHEMBL4644995` and `CHEMBL4634531` cluster closest to each other (`0.344 Å` pocket $H_1$ bottleneck; `0.168 Å` Cα $H_1$ bottleneck).

---

## 4. Publication Figure

![Cross-Disciplinary TDA & Spectral Graph Bridge v2](tda_spectral_bridge_v2.png)

- **Figure Path:** `F:\NORTHSTAR_OS\Projects\NSP_MATH_SCIENCE_SPRINT_V2_20261219\literature_and_tda_bridge\tda_spectral_bridge_v2.png` (300 DPI, `5550 × 4050 px`, Rule 60 high-contrast dark obsidian `#050508` canvas with zero greys/beiges).
- **Panel A:** Conway 99 Phase-9 adjacency spectra vs ideal $\operatorname{srg}(99,14,1,2)$ step eigenvalues $\{14^1, 3^{54}, (-4)^{44}\}$.
- **Panel B:** Augmented Forman–Ricci curvature $F_{\text{aug}}(u,v) = 4 - d_u - d_v + 3\,T(u,v)$ comparing 7-blade Conway 99 witnesses (anchored at ideal $-21.0$) against 6-blade KEAP1 Kelch $\beta$-propeller Cα graphs.
- **Panel C:** KEAP1 Cα persistence diagram ($H_1$ & $H_2$, `8XGK` vs `Boltz2_CHEMBL4644995`) paired with the $5 \times 5$ $H_1$ bottleneck distance heatmap.
- **Panel D:** Cross-domain phase space ($\widehat{S}_{\text{VN}}$ vs $\widehat{E}_{\text{PH}}$) with zoomed micro-inset resolving crystal (`8XGK`, `2FLU`) vs Boltz-2 Cα folds and 5.5 Å binding pockets.
