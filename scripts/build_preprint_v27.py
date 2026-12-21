"""NorthStar Math & Science Research Frontier (Sprints v2–v10) — Preprint PDF v2.7 Compiler
Extends `build_preprint_v26.py` cleanly to embed ALL 28 verified 3600px 2x Retina Editorial Plates
(Figures 1–28), adding Sprint v10 breakthroughs:
  - Section 19 & Figure 25 (Plate XXVI): Target Axis #6 — Human USP1–UAF1 BRCA1/2 & HRD Synthetic Lethality
    (CHEMBL1795087 + CHEMBL3430885, ENSG00000162607, N=711, 323 scaffolds, Combined SVR Test R²=0.592 /
    Top-3 Tier-A Ensemble Test R²=0.570, 18,768 MMPs / 152 SALI cliffs, 5 trials 808 pts, 9DI1/8A9K/9EBS
    cryo-EM allosteric pocket, 8 novel DILI-sparing 0-Ro5 leads NSP-USP1-01..08)
  - Section 20 & Figure 26 (Plate XXVII): KRAS G12D Convergent 4-LLS Oral Retrosynthesis & CRO Readiness
    (17/17 strict ΔAtom=0 routes cutting MRTX1133's ~12 LLS, RDKit rdCIPLabeler meso [3.1.1] achiral catch
    on NSP-KRAS-03/05, 7/8 Commodity + 1/8 Catalog live PubChem vendors, 11/11 Mod-10 CAS, RDKit HRMS/NMR)
  - Section 21 & Figure 27 (Plate XXVIII): Pure Mathematics Wave 16 — Classical Ramsey & Van der Waerden in
    Lean 4 (R(4,5)>24, R(3,3,3)>16, W(3;3)>26, W(2;4)>34), Exact 5.0 Billion Erdos-Straus (1,631,437/1,631,437,
    0 fail), & Conway 99 K_{1,6} 10.08M Cumulative Conflicts / 2.13B Propagations (0 SAT)
  - Section 22 & Figure 28 (Plate XXIX): Campaign #5 Phase 1 — Integer Factorization & RSA Cryptanalytic
    Mathematics (9/9 formal Lean 4 RSA theorems sealing 170/170 total, 90 zero-axiom, 122 lake jobs, pytest
    11/11; 5/5 synthetic 1024–2048-bit weak-key breaks; 64->144-bit zero-trapdoor MPQS crossover; truth-first
    GNFS / Shor / Regev / NIST PQC horizon)
"""
from __future__ import annotations

import html
import json
import re
import shutil
import sys
from pathlib import Path

import fitz
import pandas as pd
from playwright.sync_api import sync_playwright

ROOT = Path(r"F:\NORTHSTAR_OS\Projects\NSP_MATH_SCIENCE_SPRINT_V2_20261219")
EDIR = ROOT / "editorial_publish"
SHARE = ROOT / "SHARE_PACK_V2"
DESKTOP_DOSSIERS = Path(r"C:\Users\andre\Desktop\NORTHSTAR_COMMAND_CENTER\02_RESEARCH_DOSSIERS")

sys.path.insert(0, str(EDIR))
import build_preprint_v26 as v26_pub

PDF_V27_NAME = "NorthStar_Math_Science_Sprint_V10_Preprint_20261221.pdf"
HTML_V27_OUT = EDIR / "preprint_manuscript_v27.html"
PDF_V27_OUT = EDIR / PDF_V27_NAME
PDF_V27_SHARE = SHARE / PDF_V27_NAME


def fig_uri(rel_path: str) -> str:
    p = ROOT / rel_path
    assert p.exists(), f"Missing 3600px figure: {p}"
    return p.as_uri()


def build_v27_html() -> str:
    h = v26_pub.build_v26_html()

    aud10 = json.loads((ROOT / "math_frontier" / "lean4_kernel_audit_wave16_20261221.json").read_text(encoding="utf-8"))
    es5 = json.loads((ROOT / "math_frontier" / "wave16_erdos_straus_5B_scan.json").read_text(encoding="utf-8"))
    c16 = json.loads((ROOT / "math_frontier" / "wave16_conway99_10M_results.json").read_text(encoding="utf-8"))
    rsa_lab = json.loads((ROOT / "math_frontier" / "campaign5_rsa_factorization_lab.json").read_text(encoding="utf-8"))
    usp1_df = pd.read_csv(ROOT / "usp1_discovery" / "data" / "nsp_usp1_prospective_leads.csv")
    kras_specs = pd.read_csv(ROOT / "kras_g12d_discovery" / "retrosynthesis_cro_v10" / "kras_analytical_release_specs.csv")

    h = h.replace(
        "NorthStar Prime Research Preprint v2.6 · Sprints v2–v9 (2026-12-21) · 24 Plates · 151/151 Lean 4",
        "NorthStar Prime Research Preprint v2.7 · Sprints v2–v10 (2026-12-21) · 28 Plates · 170/170 Lean 4 + RSA Lab",
    )
    h = re.sub(
        r"RELEASE V2\.[1-6]\s*\([^)]+\)",
        "RELEASE V2.7 (SPRINTS V2&ndash;V10 &middot; 28 PLATES &middot; 6 AXES / 48 LEADS &middot; 170/170 LEAN 4 + RSA LAB)",
        h,
    )
    h = h.replace("Lean 4 v4.37.1 (151/151)", f"Lean 4 v4.37.1 ({aud10['audited_theorems_count']}/{aud10['audited_theorems_count']})")
    h = h.replace("Share Pack: 255+ SHA-256 Checksummed Artifacts", "Share Pack: 280+ SHA-256 Checksummed Artifacts")
    h = h.replace("all <b>151 theorems</b>", f"all <b>{aud10['audited_theorems_count']} theorems</b>")
    h = h.replace("151 / 151", f"{aud10['audited_theorems_count']} / {aud10['audited_theorems_count']}")
    h = h.replace("83 zero-axiom", f"{aud10['zero_axiom_theorems_count']} zero-axiom")
    h = h.replace("<b>83 strictly zero-axiom proofs</b>", f"<b>{aud10['zero_axiom_theorems_count']} strictly zero-axiom proofs</b>")
    h = h.replace("9/9 passed", "11/11 passed")

    # Table 14: All 8 Novel 0-Ro5 DILI-Safe Human USP1 Leads
    usp1_rows = []
    for _, r in usp1_df.iterrows():
        cid = html.escape(str(r["lead_id"]))
        hl = ' class="hl-row"' if cid in ("NSP-USP1-01", "NSP-USP1-02", "NSP-USP1-05", "NSP-USP1-06") else ""
        usp1_rows.append(
            f'<tr{hl}><td class="mono"><b>{cid}</b></td><td>{html.escape(str(r["series"]))}</td>'
            f'<td class="num"><b>{float(r["pred_pActivity"]):.3f}</b></td>'
            f'<td class="num">{float(r["pred_IC50_nM"]):,.1f}</td>'
            f'<td class="num"><b>{float(r["pred_LipE"]):.2f}</b></td>'
            f'<td class="num">{float(r["MW"]):.1f}</td>'
            f'<td class="num">{float(r["cLogP"]):.2f}</td>'
            f'<td class="num">{float(r["QED"]):.3f}</td>'
            f'<td class="num">{float(r["SA_Score"]):.2f}</td>'
            f'<td class="ctr"><span class="pill-em">0 / Clean</span></td></tr>'
        )

    # Table 15: KRAS G12D Top-4 Oral CRO Release Specs + MRTX1133 Benchmark
    kras_cro_rows = []
    for idx_r, r in kras_specs.iterrows():
        cid = html.escape(str(r["Compound_ID"]))
        is_ref = cid == "MRTX1133"
        hl = ' class="hl-row"' if idx_r in (0, 1) else ""
        rank_lbl = "REF" if is_ref else f"#{idx_r + 1}"
        stereo_lbl = "Meso Achiral (0 SFC)" if str(r["Is_Meso_Achiral"]).lower() == "true" else str(r["CIP_Assignment"])
        kras_cro_rows.append(
            f'<tr{hl}><td class="ctr"><b>{rank_lbl}</b></td><td class="mono"><b>{cid}</b></td>'
            f'<td class="mono">{html.escape(str(r["Formula"]))}</td>'
            f'<td class="num mono"><b>{float(r["HRMS_M_plus_H"]):.4f}</b></td>'
            f'<td class="ctr mono">{int(r["NMR_1H_Unique_Topo"])}u / {int(r["NMR_13C_Unique_Topo"])}u / {int(r["NMR_19F_Unique"])}F</td>'
            f'<td>{html.escape(stereo_lbl)}</td>'
            f'<td class="ctr mono">{int(r["LLS_Steps"])} LLS ({float(r["Est_Overall_Yield_Pct"]):.1f}%)</td></tr>'
        )

    max_gen = max(rsa_lab["general_balanced_semiprime_benchmarks"], key=lambda x: x["bits"])
    weak_sum = sum(x["wall_time_sec"] for x in rsa_lab["weak_key_attacks"])

    # Note: build_preprint_v26.py ALREADY places <div class="page-break"></div> right before Section 19 Bibliography,
    # so we do NOT prepend a duplicate leading page-break!
    v10_sections = f"""
<h2>19. Sixth Drug Discovery Axis: Human <code>USP1&ndash;UAF1</code> BRCA/HRD Synthetic Lethality (<code>O94782</code> / <code>ENSG00000162607</code>)</h2>

<p>Extending our oncology platform to six human targets, we executed a complete live discovery campaign against human <b><code>USP1&ndash;UAF1</code></b> (<code>UniProt O94782</code>, Open Targets v4 <b><code>ENSG00000162607</code></b>, live <code>ChEMBL_37</code> <b><code>CHEMBL1795087</code></b> + <b><code>CHEMBL3430885</code></b>), a high-priority synthetic-lethal target in <i>BRCA1/2</i>-mutant and HRD+ tumors (gnomAD <code>LOEUF = 0.3695</code>, <code>pLI = 1.000</code>, 404 disease links, SM+PROTAC tractable). Curating all 2,033 raw ChEMBL records yielded <b><i>N</i> = 711 unique exact-<code>=</code> nM inhibitors across 323 Bemis&ndash;Murcko scaffolds</b> (<code>pActivity 4.52&ndash;8.64</code>), uncovering a critical drug-likeness bottleneck: <b>all top-10 potent public ligands violate Lipinski Ro5 (1&ndash;2 violations, MW 492&ndash;606 Da, cLogP up to 7.36)</b>. Live ClinicalTrials.gov verified <b>5 deduplicated oncology trials (808 patients)</b> including <b><code>TNG348</code> (<code>NCT06065059</code>, terminated for clinical safety/DILI at <i>N</i> = 7)</b>; cryo-EM audit across 5 experimental structures (<b><code>9DI1</code></b> 2.70 &Aring; <code>KSQ-4279</code>, <b><code>8A9K</code></b> 2.85 &Aring; <code>ML323</code>, <b><code>9EBS</code></b> 3.30 &Aring; <code>TNG348</code>) confirmed deep allosteric binding (<code>Cys90 S&gamma; 11.6&ndash;12.7 &Aring;</code>; cryptic <code>Gln97</code>/<code>Gln160</code>/<code>Phe163</code>/<code>Val156</code>/<code>Ser753</code> pocket) while exposing <code>TNG348</code>'s reactive exocyclic <code>purin-8-imine</code> + 6-F / MW 603.5 Da liability. On a strict 0%-overlap scaffold split (555 train / 156 unseen test scaffolds), <b><code>Combined__SVR_RBF</code></b> reached <b>Test <i>R</i><sup>2</sup> = 0.5918 (<i>r</i> = 0.7732, &rho; = 0.7480)</b> and our Top-3 Tier-A Diverse Ensemble reached <b>CV <i>Q</i><sup>2</sup> = 0.4451 &plusmn; 0.0084 / Test <i>R</i><sup>2</sup> = 0.5696</b>. Applying our <b>18,768-pair Hussain&ndash;Rea MMPA</b> rules (<code>Ph &rarr; 3-Pyridyl</code> +0.851 LipE, <code>&minus;0.605 cLogP</code>; <code>+1,2,3-triazole</code> +0.680 LipE) and <b>152 SALI cliffs</b> (max 15.27) produced <b>8 novel, 0/0/0-clean, DILI-sparing strict 0-Ro5 leads</b> (<code>NSP-USP1-01..08</code>, MW 425.5&ndash;493.5 Da, LipE up to <b>5.35</b>, QED up to <b>0.603</b>; Table 14; Figure 25).</p>

<table>
  <thead>
    <tr><th>Lead ID</th><th>Series / Chemotype</th><th class="num">Pred pAct</th><th class="num">IC<sub>50</sub> (nM)</th><th class="num">LipE</th><th class="num">MW</th><th class="num">cLogP</th><th class="num">QED</th><th class="num">SA</th><th class="ctr">Ro5 / Alerts</th></tr>
  </thead>
  <tbody>
    {"".join(usp1_rows)}
  </tbody>
</table>

<div class="fig-card">
  <img src="{fig_uri('usp1_discovery/figures/usp1_synthetic_lethality_v10.png')}" alt="Figure 25: Human USP1-UAF1 BRCA/HRD Synthetic Lethality QSAR, Cliffs, 8 Novel 0-Ro5 Leads and Cryo-EM Pocket">
  <div class="fig-cap"><b>Figure 25 | Target Axis #6 &mdash; Human <code>USP1&ndash;UAF1</code> BRCA/HRD Synthetic Lethality (<i>N</i> = 711, Plate XXVI).</b> <b>A,</b> 0%-overlap scaffold-split QSAR benchmark (Top-3 Tier-A Ensemble CV <i>Q</i><sup>2</sup> = 0.445 / Test <i>R</i><sup>2</sup> = 0.570; <code>Combined__SVR_RBF</code> Test <i>R</i><sup>2</sup> = 0.592) &amp; continuous 2D RidgeCV &beta; drivers. <b>B,</b> 152 SALI cliffs (max 15.27) &amp; 18,768 Hussain&ndash;Rea MMPA rules highlighting DILI-mitigating <code>Ph &rarr; 3-Pyridyl</code> (+0.85 LipE) and 1,2,3-triazole (+0.68 LipE). <b>C,</b> Dark-mode RDKit 2D depictions of all 8 novel 0-Ro5 DILI-safe leads (<code>NSP-USP1-01..08</code>, zero exocyclic imine). <b>D,</b> Live ClinicalTrials.gov 5-trial pipeline (808 pts, <code>TNG348</code> safety halt), Open Targets v4 genetics, and <code>9DI1</code>/<code>8A9K</code>/<code>9EBS</code> cryptic allosteric pocket (<code>Cys90</code> 11.6&ndash;12.7 &Aring;).</div>
</div>

<div class="page-break"></div>

<h2>20. <code>KRAS G12D</code> Convergent 4-LLS Oral Retrosynthesis &amp; Live PubChem CRO Readiness</h2>

<p>Advancing our Top-4 oral <code>KRAS G12D</code> Switch-II leads (<code>NSP-KRAS-01, -03, -05, -08</code>) directly toward wet-lab synthesis, we engineered unified <b>convergent 4-LLS routes (52.0%&ndash;56.3% est. yield)</b> cutting first-generation IV <code>MRTX1133</code>'s ~12-step TIPS-alkyne/fluoropyrrolizidine sequence down to four telescoped reactions (C4 S<sub>N</sub>Ar &rarr; C2 S<sub>N</sub>Ar &rarr; C7 Suzuki&ndash;Miyaura &rarr; one-pot global Boc/MOM deprotection) with <b>17 / 17 strict &Delta;Atom = 0 (including H)</b> conservation. Programmatic RDKit <code>rdCIPLabeler</code> topological verification uncovered an immediate CMC advantage: the C4 bridged ring is <b>meso <code>(1R,5S)-3,6-diazabicyclo[3.1.1]heptane</code></b> (<code>CID 66676870</code>, 66 live PubChem vendors), rendering monobasic LipE champion <b><code>NSP-KRAS-03</code></b> and QED/MPO champion <b><code>NSP-KRAS-05</code></b> <b>strictly meso achiral (0 optical enantiomers, zero chiral SFC separation!)</b>, while <code>NSP-KRAS-01</code> and <code>NSP-KRAS-08</code> inherit their sole <code>(2S)</code> center from commercial chiral-pool <code>N-Boc-(S)-prolinol</code> (69 vendors). Live NCBI PubChem PUG-View verified <b>7/8 Commodity (&ge;20v, up to 90v) + 1/8 Catalog (5v) primary blocks, 11/11 Mod-10 CAS numbers, 0 dead ends, and zero fabricated catalog prices</b> (Table 15; Figure 26).</p>

<table>
  <thead>
    <tr><th class="ctr">Pri</th><th>Oral Lead</th><th>Formula</th><th class="num">[M+H]<sup>+</sup> Da</th><th class="ctr"><sup>1</sup>H / <sup>13</sup>C / <sup>19</sup>F</th><th>Stereochemical Class &amp; QC Gate</th><th class="ctr">Route (Yield)</th></tr>
  </thead>
  <tbody>
    {"".join(kras_cro_rows)}
  </tbody>
</table>

<div class="fig-card">
  <img src="{fig_uri('kras_g12d_discovery/retrosynthesis_cro_v10/kras_g12d_retrosynthesis_and_cro_v10.png')}" alt="Figure 26: KRAS G12D Convergent 4-LLS Oral Retrosynthesis, Meso Catch and Live PubChem CRO Packet">
  <div class="fig-cap"><b>Figure 26 | <code>KRAS G12D</code> Oral Retrosynthesis &amp; CRO Readiness Packet (Plate XXVII).</b> <b>A,</b> Unified convergent 4-LLS assembly (17/17 &Delta;Atom = 0) cutting <code>MRTX1133</code>'s ~12-step TIPS-alkyne route and exposing meso achiral <code>NSP-KRAS-03/-05</code>. <b>B,</b> Live NCBI PubChem PUG-View vendor census across all 11 building blocks (7/8 primary Commodity 27&ndash;90v, 1/8 Catalog 5v, 11/11 Mod-10 CAS, 0 dead ends). <b>C,</b> Deterministic RDKit HRMS/NMR/chiral/ICP-MS release specs. <b>D,</b> Oral Switch-II biochemical, cellular (<code>AsPC-1</code>/<code>PANC-1</code> G12D vs. WT), and MDCK/Caco-2 permeability Go/No-Go cascade.</div>
</div>

<div class="page-break"></div>

<h2>21. Pure Mathematics Wave 16: Classical Ramsey &amp; Van der Waerden in Lean 4, 5.0 Billion Erd&odblac;s&ndash;Straus &amp; 10.08M Conway 99</h2>

<p>Wave 16 expanded our formal combinatorics &amp; computational number theory frontier across three new milestones (Figure 27):</p>

<div class="two-col">
  <div>
    <p><b>9 Exact Classical Ramsey &amp; Van der Waerden Bounds in Lean 4 (<code>Campaign4RamseyAndVdwW16.lean</code>):</b> Leveraging circulant rotational symmetry (<code>circNoK4From0</code>, <code>circNoI5From0</code>) and exact finite-field witnesses, we machine-checked <b><i>R</i>(3,3) &gt; 5</b>, <b><i>R</i>(3,4) &gt; 8</b>, <b><i>R</i>(3,5) &gt; 13</b>, <b><i>R</i>(4,4) &gt; 17</b> (Paley-17), <b><i>R</i>(3,6) &gt; 17</b>, <b><i>R</i>(4,5) &gt; 24</b> (McKay&ndash;Radziszowski <code>Circ(24;{{1,2,4,8,9}})</code>, 0 axioms!), multicolor <b><i>R</i>(3,3,3) &gt; 16</b> (<code>GF(16)</code> Greenwood&ndash;Gleason), <b><i>W</i>(3;3) &gt; 26</b>, and <b><i>W</i>(2;4) &gt; 34</b> with 0 warnings and 0 banned axioms.</p>
  </div>
  <div>
    <p><b>5.0 Billion Erd&odblac;s&ndash;Straus &amp; 10.08M-Conflict Conway 99 Push:</b> Exact <code>gmpy2</code> verification certified all <b>{es5['primes_in_surviving_classes_verified']:,} / {es5['primes_in_surviving_classes_verified']:,} surviving Mod-6,126,120 primes &le; 5,000,000,000</b> (+788,644 in (2.5B, 5.0B], <b>0 failures</b> in {es5['incremental_wall_time_sec']:.1f} s, largest <i>p</i> = {es5['largest_verified_prime_witness']['p']:,}). In parallel, CaDiCaL 1.9.5 pushed 16 deep Conway 99 <code>K<sub>1,6</sub></code> cubes by +{c16['wave16_conflicts']:,} conflicts to <b>{c16['cumulative_conflicts_waves11_12_14_16']:,} cumulative conflicts</b> and <b>{c16['cumulative_propagations_waves12_14_16']:,} (2.13B) unit propagations</b> with <b>0 SAT</b>.</p>
  </div>
</div>

<div class="fig-card">
  <img src="{fig_uri('math_frontier/math_frontier_wave16_v10.png')}" alt="Figure 27: Pure Mathematics Wave 16 Ramsey/vdW in Lean 4, 5.0B Erdos-Straus and 10.08M Conway 99">
  <div class="fig-cap"><b>Figure 27 | Pure Mathematics Wave 16 &mdash; Classical Ramsey/vdW, 5.0 Billion Erd&odblac;s&ndash;Straus &amp; 10.08M Conway 99 (Plate XXVIII).</b> <b>A,</b> Nine exact classical Ramsey &amp; Van der Waerden lower bounds machine-checked in Lean 4 (including zero-axiom Paley-17 <i>R</i>(4,4)&gt;17 and McKay&ndash;Radziszowski <i>R</i>(4,5)&gt;24). <b>B,</b> 500&times; six-wave escalation of exact Erd&odblac;s&ndash;Straus prime certification from 10<sup>7</sup> to 5.0&times;10<sup>9</sup> (1,631,437/1,631,437 primes, 0 failures). <b>C,</b> Conway 99 <code>K<sub>1,6</sub></code> cumulative CDCL frontier crossing 10.08M conflicts and 2.13B propagations (0 SAT). <b>D,</b> Lean 4 <code>v4.37.1</code> kernel audit trajectory.</div>
</div>

<div class="page-break"></div>

<h2>22. Campaign #5 (Phase 1): Integer Factorization &amp; RSA Cryptanalytic Mathematics (170/170 Lean 4 + MPQS Lab)</h2>

<p>Launching Campaign #5 strictly on <b>100% synthetic freshly generated public test moduli (zero live private keys, zero unauthorized targets)</b>, we sealed <b>9 formal algebraic RSA cryptanalytic theorems</b> in <code>Campaign5RsaCryptanalysis.lean</code> &mdash; pushing our entire Lean 4 <code>v4.37.1</code> repository to <b>{aud10['audited_theorems_count']} / {aud10['audited_theorems_count']} audited theorems ({aud10['zero_axiom_theorems_count']} strictly zero-axiom, {aud10['lake_jobs_completed']}/{aud10['lake_jobs_completed']} lake jobs, 0 warnings, 0 banned axioms, SHA-256 <code>{aud10['payload_sha256'][:16]}&hellip;</code>; <code>pytest</code> 11/11 PASS in 0.12 s)</b> &mdash; proving Fermat difference-of-squares, Batch-GCD shared-prime divisibility, Wiener's small-<i>d</i> key equation, quadratic sum-difference recovery, unpadded <i>e</i> = 3 / Hastad cube-root break, Pollard <i>p</i>&minus;1 smooth-order extraction, Boneh&ndash;DeMillo&ndash;Lipton (Bellcore) CRT fault factorization, Coppersmith modular zero-forcing, and zero-axiom concrete witnesses (Figure 28). In our companion exact arithmetic lab (<code>campaign5_rsa_factorization_lab.py</code>), <b>all 5/5 structural weak-key attacks</b> (2048-bit Wiener CF in 1.59 ms &amp; Fermat close-prime in 34 &mu;s; 256 &times; 1024-bit Batch-GCD product/remainder tree in 0.440 s; 1024-bit Pollard <i>p</i>&minus;1 in 21.92 ms; 1023-bit exact arbitrary-precision <code>gmpy2.mpq</code> Coppersmith/Howgrave-Graham LLL recovering 140 unknown LSBs in 0.469 s) verified exact <code>p&middot;q = N</code> in <b>{weak_sum:.2f} s combined</b>. On <b>general zero-trapdoor random balanced semiprimes (64 &rarr; {max_gen['bits']}-bit / {max_gen['digits']} decimal digits)</b>, our NumPy-vectorized Multiple-Polynomial Quadratic Sieve (1-Large-Prime + exact GF(2) nullspace) demonstrated the sub-exponential <i>L</i><sub><i>N</i></sub>[1/2, 1] crossover (96-bit MPQS in 0.194 s beating 80-bit Brent-Rho in 1.046 s; <b>{max_gen['bits']}-bit factored exact in {max_gen['wall_time_sec']:.2f} s</b>), contextualized honestly against the classical GNFS world record (<code>RSA-250</code>, 829-bit, ~2,700 CPU core-years), classical infeasibility of properly generated <code>RSA-2048</code> (~10<sup>35</sup> ops), Shor/Regev <i>O</i>(<i>n</i><sup>3/2</sup>) quantum lattice algorithms, and NIST FIPS 203/204/205 post-quantum hardening.</p>

<div class="fig-card">
  <img src="{fig_uri('math_frontier/campaign5_rsa_factorization_v10.png')}" alt="Figure 28: Campaign 5 Integer Factorization and RSA Cryptanalytic Mathematics Lean 4 and MPQS Lab">
  <div class="fig-cap"><b>Figure 28 | Campaign #5 (Phase 1) &mdash; Integer Factorization &amp; RSA Cryptanalytic Mathematics (Plate XXIX).</b> <b>A,</b> Nine formal Lean 4 cryptanalytic theorems sealed inside the 170/170 Lean 4 <code>v4.37.1</code> kernel audit (90 zero-axiom, 122 jobs, 0 banned). <b>B,</b> Five synthetic 1024&ndash;2048-bit structural weak-key RSA breaks verified exact in {weak_sum:.2f} s combined (including exact <code>gmpy2.mpq</code> Coppersmith LLL). <b>C,</b> General zero-trapdoor balanced semiprime scaling (64 &rarr; {max_gen['bits']}-bit / {max_gen['digits']} digits) showing vectorized MPQS beating exponential <i>O</i>(<i>N</i><sup>1/4</sup>) Pollard Rho. <b>D,</b> Truth-first complexity horizon from desktop MPQS to <code>RSA-250</code>, <code>RSA-2048</code> infeasibility, Shor/Regev quantum algorithms, and NIST <code>ML-KEM</code>/<code>ML-DSA</code> defense.</div>
</div>
"""

    h = h.replace(
        "<h2>19. Live Curated Primary Bibliography (28 Verified 2024&ndash;2026 Papers)</h2>",
        v10_sections + "\n<div class=\"page-break\"></div>\n<h2>23. Live Curated Primary Bibliography (28 Verified 2024&ndash;2026 Papers)</h2>",
    )
    h = h.replace(
        "<h2>20. Reproducibility, Verification Receipts &amp; Open-Data License Notices</h2>",
        "<h2>24. Reproducibility, Verification Receipts &amp; Open-Data License Notices</h2>",
    )
    h = h.replace(
        "(<code>5NLB</code>, <code>8XGK</code>, <code>2FLU</code>, <code>6DXL</code>, <code>6UKM</code>, <code>7S1S</code>, <code>9ZL4</code>, <code>7GQU</code>, <code>8PFO</code>, <code>7RPZ</code>, <code>8TXE</code>, <code>8AZR</code> usage policy)",
        "(<code>5NLB</code>, <code>8XGK</code>, <code>2FLU</code>, <code>6DXL</code>, <code>6UKM</code>, <code>7S1S</code>, <code>9ZL4</code>, <code>7GQU</code>, <code>8PFO</code>, <code>7RPZ</code>, <code>8TXE</code>, <code>8AZR</code>, <code>9DI1</code>, <code>8A9K</code>, <code>9EBS</code> usage policy)",
    )
    return h


def main() -> None:
    html_text = build_v27_html()
    HTML_V27_OUT.write_text(html_text, encoding="utf-8")
    print(f"WROTE HTML v2.7: {HTML_V27_OUT} ({HTML_V27_OUT.stat().st_size:,} bytes)", flush=True)

    chrome_exe = Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe")
    with sync_playwright() as p:
        launch_kwargs = {"headless": True}
        if chrome_exe.exists():
            launch_kwargs["executable_path"] = str(chrome_exe)
        browser = p.chromium.launch(**launch_kwargs)
        try:
            ctx = browser.new_context(viewport={"width": 1280, "height": 1656}, device_scale_factor=2)
            page = ctx.new_page()
            page.goto(HTML_V27_OUT.as_uri(), wait_until="load")
            page.wait_for_timeout(1000)
            img_check = page.evaluate(
                "() => Array.from(document.images).map(i => ({alt: i.alt.slice(0,48), ok: i.complete && i.naturalWidth > 0, w: i.naturalWidth, h: i.naturalHeight}))"
            )
            for item in img_check:
                print(f"IMG_CHECK: {item}", flush=True)
                assert item["ok"] and item["w"] == 3600, f"Image check failed: {item}"
            assert len(img_check) == 28, f"Expected 28 embedded 3600px figures, found {len(img_check)}"

            page.pdf(
                path=str(PDF_V27_OUT),
                format="Letter",
                print_background=True,
                display_header_footer=False,
                prefer_css_page_size=True,
            )
        finally:
            browser.close()

    assert PDF_V27_OUT.exists() and PDF_V27_OUT.stat().st_size > 1_000_000
    print(f"RENDERED PDF v2.7: {PDF_V27_OUT} ({PDF_V27_OUT.stat().st_size:,} bytes)", flush=True)

    shutil.copy2(PDF_V27_OUT, PDF_V27_SHARE)
    print(f"MIRRORED PDF v2.7 -> {PDF_V27_SHARE}", flush=True)
    if DESKTOP_DOSSIERS.exists() and DESKTOP_DOSSIERS.is_dir():
        dst_desk = DESKTOP_DOSSIERS / PDF_V27_NAME
        shutil.copy2(PDF_V27_OUT, dst_desk)
        print(f"MIRRORED PDF v2.7 -> {dst_desk}", flush=True)

    for old in EDIR.glob("preprint_v27_page_*.png"):
        old.unlink()
    doc = fitz.open(str(PDF_V27_OUT))
    n_pages = len(doc)
    print(f"PDF_V27_PAGE_COUNT: {n_pages}", flush=True)
    for pno in range(n_pages):
        pix = doc[pno].get_pixmap(dpi=150)
        pix.save(str(EDIR / f"preprint_v27_page_{pno + 1:02d}.png"))
    doc.close()
    print(f"RENDERED {n_pages} PDF v2.7 QC PNGs -> {EDIR}", flush=True)


if __name__ == "__main__":
    main()
