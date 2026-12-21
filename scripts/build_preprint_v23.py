"""NorthStar Math & Science Research Frontier (Sprints v2–v6) — Preprint PDF v2.3 Compiler
Extends `build_preprint_v22.py` to embed ALL 15 unified 3600px 2x Retina Editorial Plates
(Figures 1–15), adding Sprint v6 breakthroughs:
  - Section 7 & Figure 13: Full 1.0 ns Unrestrained Explicit TIP3P NPT MD (NSP-STING-02 & NSP-KEAP-03),
    RDKit Atom-Balanced Asymmetric Retrosynthesis (11/11 steps Δ=0), and Head-to-Head ADMET Scorecard
  - Section 8 & Figure 14: Third Drug Discovery Axis — Human PRMT5·MTA Synthetic Lethality
    (CHEMBL1795116, ENSG00000100462, N=1,068, Scaffold Test R²=0.585 / ρ=0.795, 56 trials,
    7S1S + 9ZL4 crystals, and 8 novel PAINS/Brenk/NIH-clean 0-Ro5 leads NSP-PRMT5-01..08)
  - Section 9 & Figure 15: Pure Math Wave 12 — Lean 4 v4.37.1 128/128 Kernel Audit,
    4-Shard Parallel Collatz Mod-65,536 (63,422/65,536 = 96.7743%), Exhaustive Frankl n=4
    (all 65,536 families), and Truth-First Conway 99 K_{1,6} (5.40M conflicts, 0 SAT)

Outputs:
  1. editorial_publish/preprint_manuscript_v23.html
  2. editorial_publish/NorthStar_Math_Science_Sprint_V6_Preprint_20261220.pdf
  3. Mirrors to SHARE_PACK_V2/ & Desktop NORTHSTAR_COMMAND_CENTER/02_RESEARCH_DOSSIERS/
  4. PyMuPDF QC PNGs for Page 1 + all Sprint v6 pages for Rule 65 visual verification.
"""
from __future__ import annotations

import html
import json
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
import build_preprint_v22 as v22_pub

PDF_V23_NAME = "NorthStar_Math_Science_Sprint_V6_Preprint_20261220.pdf"
HTML_V23_OUT = EDIR / "preprint_manuscript_v23.html"
PDF_V23_OUT = EDIR / PDF_V23_NAME
PDF_V23_SHARE = SHARE / PDF_V23_NAME


def fig_uri(rel_path: str) -> str:
    p = ROOT / rel_path
    assert p.exists(), f"Missing 3600px figure: {p}"
    return p.as_uri()


def build_v23_html() -> str:
    h = v22_pub.build_v22_html()

    # Load verified Sprint v6 receipts
    aud6 = json.loads((ROOT / "math_frontier" / "lean4_kernel_audit_wave12_20261220.json").read_text(encoding="utf-8"))
    c12 = json.loads((ROOT / "math_frontier" / "wave12_conway99_branchB_results.json").read_text(encoding="utf-8"))
    prmt5 = json.loads((ROOT / "prmt5_mta_discovery" / "prmt5_mta_discovery_summary_v6.json").read_text(encoding="utf-8"))
    prmt5_leads = pd.read_csv(ROOT / "prmt5_mta_discovery" / "data" / "nsp_prmt5_prospective_leads.csv")
    md_v6 = json.loads((ROOT / "sprint_v6_1ns_md_synthesis" / "sprint_v6_1ns_md_and_synthesis_results.json").read_text(encoding="utf-8"))

    # Upgrade masthead, footer, and top-level KPI metadata from v2.2 -> v2.3 (15 plates, 128/128 Lean 4, 3 drug axes)
    h = h.replace(
        "NorthStar Prime Research Preprint v2.2 · Sprints v2–v5 (2026-12-20) · 12 Plates · 124/124 Lean 4",
        "NorthStar Prime Research Preprint v2.3 · Sprints v2–v6 (2026-12-20) · 15 Plates · 128/128 Lean 4",
    )
    h = h.replace(
        "RELEASE V2.2 (SPRINTS V2&ndash;V5 &middot; 12 PLATES &middot; KEAP1 + STING1 + CAMPAIGN #4)",
        "RELEASE V2.3 (SPRINTS V2&ndash;V6 &middot; 15 PLATES &middot; KEAP1 + STING1 + PRMT5&middot;MTA + 128/128 LEAN 4)",
    )
    import re
    h = re.sub(
        r"RELEASE V2\.1\s*\([^)]+\)",
        "RELEASE V2.3 (SPRINTS V2&ndash;V6 &middot; 15 PLATES &middot; KEAP1 + STING1 + PRMT5&middot;MTA + 128/128 LEAN 4)",
        h,
    )
    h = h.replace("Lean 4 v4.37.1 (124/124)", f"Lean 4 v4.37.1 ({aud6['audited_theorems_count']}/{aud6['audited_theorems_count']})")
    h = h.replace("Share Pack: 110+ SHA-256 Checksummed Artifacts", "Share Pack: 140+ SHA-256 Checksummed Artifacts")
    h = h.replace("all <b>124 theorems</b>", f"all <b>{aud6['audited_theorems_count']} theorems</b>")
    h = h.replace("124 / 124", f"{aud6['audited_theorems_count']} / {aud6['audited_theorems_count']}")
    h = h.replace("72 zero-axiom", f"{aud6['zero_axiom_theorems_count']} zero-axiom")
    h = h.replace("<b>72 strictly zero-axiom proofs</b>", f"<b>{aud6['zero_axiom_theorems_count']} strictly zero-axiom proofs</b>")
    h = h.replace("5/5 passed", "6/6 passed")

    # Table 6: Head-to-Head 1.0 ns Explicit TIP3P MD + Retrosynthesis + ADMET Comparison
    admet_rows = [
        ("NSP-STING-02", "2:1 6UKM (STING1)", "0.64 / 0.52", "100% (400/400)", "5 steps (~51.6%)", "328.8", "3.61", "-4.20", "0.871", "5.53", "0v · 4/4 PASS"),
        ("MSA-2 (Ref)", "2:1 6UKM (Ref)", "Ref (-119.7)", "Achiral", "3 steps (Merck)", "294.3", "2.97", "-3.47", "0.829", "5.83", "0v · 4/4 PASS"),
        ("NSP-KEAP-03", "KEAP1 Kelch", "1.06 ± 0.29", "100% (200/200)", "6 steps (~46.6%)", "514.6", "5.08", "-6.31", "0.401", "3.69", "2v · Egan PASS"),
        ("CHEMBL4644995", "KEAP1 (Ref)", "Ref (-57.4)", "(2S,3S)", "6 steps (GSK)", "538.7", "6.04", "-6.98", "0.323", "3.21", "2v · Egan FAIL"),
    ]
    admet_html = []
    for cid, tgt, rmsd, cip, syn, mw, clogp, esol, qed, mpo, rules in admet_rows:
        hl = ' class="hl-row"' if cid.startswith("NSP-") else ""
        pill_cls = "pill-em" if "FAIL" not in rules else "pill-amber"
        admet_html.append(
            f'<tr{hl}><td class="mono"><b>{html.escape(cid)}</b></td><td>{html.escape(tgt)}</td>'
            f'<td class="num mono">{html.escape(rmsd)}</td><td class="ctr mono">{html.escape(cip)}</td>'
            f'<td>{html.escape(syn)}</td><td class="num">{mw}</td><td class="num">{clogp}</td>'
            f'<td class="num">{esol}</td><td class="num"><b>{qed}</b></td><td class="num">{mpo}</td>'
            f'<td class="ctr"><span class="{pill_cls}">{html.escape(rules)}</span></td></tr>'
        )

    # Table 7: All 8 Novel Prospective PRMT5·MTA Cooperative Leads (NSP-PRMT5-01..08)
    prmt5_rows = []
    for _, r in prmt5_leads.iterrows():
        cid = html.escape(str(r["Lead_ID"]))
        hl = ' class="hl-row"' if cid in ("NSP-PRMT5-01", "NSP-PRMT5-03", "NSP-PRMT5-07") else ""
        prmt5_rows.append(
            f'<tr{hl}><td class="mono"><b>{cid}</b></td><td>{html.escape(str(r["Series"]))}</td>'
            f'<td class="num"><b>{float(r["Predicted_pActivity"]):.3f}</b></td>'
            f'<td class="num">{float(r["Pred_IC50_nM"]):,.2f}</td>'
            f'<td class="num"><b>{float(r["Pred_LipE"]):.2f}</b></td>'
            f'<td class="num">{float(r["QED"]):.3f}</td>'
            f'<td class="num">{float(r["SA_Score"]):.2f}</td>'
            f'<td class="num">{float(r["CNS_MPO"]):.2f}</td>'
            f'<td class="num">{float(r["Max_Tanimoto_to_Train"]):.2f}</td>'
            f'<td class="ctr"><span class="pill-em">0 / Clean</span></td></tr>'
        )

    tfa = c12["truth_first_cube_audit"]
    v6_sections = f"""
<div class="page-break"></div>

<h2>7. Sprint v6 Thermodynamic Stress-Test: Full 1.0 ns Unrestrained Explicit TIP3P NPT MD &amp; Validated Asymmetric Retrosynthesis</h2>

<p>To stress-test our top thermodynamic champions from Sprints v4&ndash;v5 across a 4&times; longer explicit-solvent window and bridge directly to bench chemistry, we propagated <b>full 1.0 ns (1,000 ps, 250,000 steps, 200 frames @ 5.0 ps stride) of 100% unrestrained explicit TIP3P + 150 mM NaCl NPT MD</b> on both <b><code>NSP-STING-02</code></b> (2:1 in closed-lid <code>6UKM</code> retaining all 14 conserved buried 1.74 &Aring; crystallographic waters; 57,571 atoms; GPU 1 OpenCL <b>71.7 ns/day</b>) and <b><code>NSP-KEAP-03</code></b> (KEAP1 Kelch; 36,587 atoms; GPU 1 OpenCL <b>151.3 ns/day</b>; OpenMM 8.6.1, <code>amber14/ff14SB</code> + OpenFF Sage 2.2.0 with disclosed RDKit MMFF94 partial charges and Hydrogen Mass Repartitioning <code>HMR = 3.0 amu / dt = 4.0 fs</code>; GPU 0 strictly untouched). We paired both 1.0 ns trajectories with <b>11/11 RDKit atom-balanced (&Delta;Atom = 0), precedent-grounded asymmetric total synthesis routes</b> and full ADMET/ESOL/CYP/hERG profiling (Table 6; Figure 13).</p>

<div class="two-col">
  <div>
    <p><b><code>NSP-STING-02</code> (2:1 Closed-Lid <code>6UKM</code>, 1.0 ns):</b> Both non-covalent copies locked sub-&Aring;ngstr&ouml;m for the entire nanosecond (<b>LigA 0.636 &plusmn; 0.201 &Aring;</b>, <b>LigB 0.517 &plusmn; 0.131 &Aring;</b>, pocket C&alpha; <b>0.567 &plusmn; 0.064 &Aring;</b>, <b>100% (1<i>S</i>,2<i>R</i>) CIP 400/400</b>), sustaining <b>100.0% closed-lid <code>Arg238(A/B)</code> salt bridges</b> (2.77/2.79 &Aring;), 94&ndash;96% <code>Thr263</code>, <b>100.0% <code>Tyr167</code> &amp; LigA&ndash;LigB head-to-tail &pi;-stacking</b> (3.73 &Aring;), and 99&ndash;100% conserved buried water bridges (<code>Gly166</code>, <code>Arg232</code>, <code>Tyr240</code>, <code>Arg238</code>). Its 5-step asymmetric synthesis (Beck cyclization + Bolm/Chen quinine desymmetrization &gt;98% ee + Knochel cuprate acylation + Nicolaou <code>Me<sub>3</sub>SnOH</code> hydrolysis) achieves ~51.6% overall yield with <b>4/4 oral rules PASS</b> (QED 0.871, CNS MPO 5.53, LOW hERG).</p>
  </div>
  <div>
    <p><b><code>NSP-KEAP-03</code> (KEAP1 Kelch, 1.0 ns):</b> Maintained tight binding across 1,000 ps (<b>ligand heavy RMSD 1.058 &plusmn; 0.292 &Aring;</b>, 17-residue pocket C&alpha; <b>0.542 &plusmn; 0.068 &Aring;</b>, <b>100% (2<i>S</i>,3<i>S</i>) CIP 200/200</b>) with <b>100.0% direct occupancy</b> at <code>Arg415</code> (2.80 &Aring;), <code>Ser508</code> (2.63 &Aring;), and <code>Gln530</code> (2.97 &Aring;) plus <b>99.5% at <code>Ser602</code></b> (2.82 &Aring;), while revealing persistent explicit water bridges at <code>Arg415</code> (<b>58.0%</b>, 2.96 &Aring;) and solvated <code>Arg483</code> (<b>25.0%</b>, 2.79 &Aring;). Its 6-step GSK/Astex Hayashi&ndash;Miyaura <code>[Rh]/(R)-BINAP</code> route (~46.6% yield) cuts cLogP by &minus;0.96 vs. <code>CHEMBL4644995</code> (6.04 &rarr; 5.08), boosts intrinsic ESOL solubility 4.7&times;, raises QED +24%, installs a para-<code>4-F</code> CYP block, and rescues <b>Egan oral bioavailability from FAIL &rarr; PASS</b>.</p>
  </div>
</div>

<table>
  <thead>
    <tr><th>Compound</th><th>Target / Mode</th><th class="num">1.0 ns RMSD (&Aring;)</th><th class="ctr">3D CIP</th><th>Asym. Route</th><th class="num">MW</th><th class="num">cLogP</th><th class="num">ESOL</th><th class="num">QED</th><th class="num">MPO</th><th class="ctr">Oral Rules</th></tr>
  </thead>
  <tbody>
    {"".join(admet_html)}
  </tbody>
</table>

<div class="fig-card">
  <img src="{fig_uri('sprint_v6_1ns_md_synthesis/sprint_v6_1ns_md_and_retrosynthesis.png')}" alt="Figure 13: 1.0 ns Explicit TIP3P NPT MD Stress-Test and Asymmetric Retrosynthesis">
  <div class="fig-cap"><b>Figure 13 | Thermodynamic Champions 1.0 ns Unrestrained Explicit TIP3P NPT MD, Asymmetric Retrosynthesis &amp; ADMET Scorecard.</b> <b>A,</b> 1,000 ps explicit TIP3P NPT trajectory of 2:1 <code>NSP-STING-02</code> in closed-lid <code>6UKM</code> (57,571 atoms, 14 conserved crystal waters, 71.7 ns/day) showing sub-&Aring;ngstr&ouml;m LigA/B lock (0.64/0.52 &Aring;) and 100% <code>Arg238</code>/<code>Gly166</code>/<code>Arg232</code>/<code>Tyr240</code> bridges. <b>B,</b> 1,000 ps explicit TIP3P NPT trajectory of <code>NSP-KEAP-03</code> in KEAP1 Kelch (36,587 atoms, 151.3 ns/day) showing 1.06 &Aring; RMSD, 100% <code>Arg415/Ser508/Gln530</code> anchors, and 58%/25% water bridges. <b>C,</b> 11/11 RDKit atom-balanced (&Delta;=0) chiral reaction schemes for both champions. <b>D,</b> Head-to-head ADMET, ESOL solubility, and Egan oral-rescue scorecard.</div>
</div>

<div class="page-break"></div>

<h2>8. Third Drug Discovery Axis: Human <code>PRMT5&middot;MTA</code> Synthetic Lethality (<code>O14744</code> / <code>CHEMBL1795116</code>)</h2>

<p>Extending our discovery engine to a third high-value precision-oncology axis, we executed a full-series campaign targeting <b>MTA-cooperative inhibition of human <code>PRMT5</code></b> (<code>UniProt O14744</code>, live <code>ChEMBL_37</code> target <b><code>CHEMBL1795116</code></b>) for <i>MTAP</i>-deleted (9p21 co-deleted) solid tumors. Live Open Targets Platform v4 verification caught that <code>ENSG00000100461</code> maps to neighboring chr14q11.2 gene <i>RBM23</i>, whereas true human <i>PRMT5</i> is <b><code>ENSG00000100462</code></b> (430 diseases; extreme gnomAD LoF constraint <b><code>o/e = 0.179</code>, <code>LOEUF = 0.275</code>, <code>pLI = 1.00</code></b> explaining Gen-1 hematologic dose-limiting toxicity). Complete <code>ChEMBL_37</code> pagination (zero downsampling) curated <b><i>N</i> = 1,068 unique compounds</b> across 565 Bemis&ndash;Murcko scaffolds (885 all-3-clean; 31 PAINS-clean Pareto front). On a 0%-overlap scaffold split (855 train / 213 test), Tukey HSD Tier A champion <b><code>Morgan FP + SVR (RBF)</code></b> achieved <b>Nested CV <i>Q</i><sup>2</sup> = 0.652 and unseen-scaffold Test <i>R</i><sup>2</sup> = 0.585 (<i>r</i> = 0.778, Spearman &rho; = 0.795)</b>, tied with <code>Morgan FP + RidgeCV</code> (<i>p</i> = 0.600). Full Hussain&ndash;Rea MMPA resolved <b>5,773 matched pairs</b> and <b>7,885 SALI cliffs</b> (max <b>SALI = 108.5</b>; #1 MTA-cooperative cliff <b>1,600&times; / &Delta; = +3.20</b> on <code>2-NH<sub>2</sub></code> warhead installation anchoring <code>Glu444</code>). Live ClinicalTrials.gov APIv2 verified <b>56 PRMT5 trials</b> (<b>44/56 = 78.6% Gen-2 MTA-cooperative</b>, including 2 Phase 3 trials for Navlimetostat / <code>BMS-986504</code> / <code>MRTX1719</code>), anchored by experimental cooperative crystals <b><code>7S1S</code></b> (2.62 &Aring;, <code>MRTX1719 + MTA</code>, <code>Lig&middot;&middot;&middot;MTA = 3.64 &Aring;</code>) and 2026 ultra-high-resolution <b><code>9ZL4</code></b> (1.95 &Aring;, <code>TNG456 + MTA</code>, <b><code>Lig&middot;&middot;&middot;MTA = 3.52 &Aring;</code></b>, <code>Glu444</code> 2.65 &Aring;, <code>Lys333</code> 2.85 &Aring;, <code>Glu435</code> 2.93 &Aring;). Applying our verified MMPA transforms yielded <b>8 novel, 100% PAINS/Brenk/NIH-clean, 0-Ro5 leads</b> (<code>NSP-PRMT5-01..08</code>, Table 7; Figure 14).</p>

<table>
  <thead>
    <tr><th>Lead ID</th><th>Series / Chemotype</th><th class="num">Pred pAct</th><th class="num">IC<sub>50</sub> (nM)</th><th class="num">LipE</th><th class="num">QED</th><th class="num">SA</th><th class="num">CNS MPO</th><th class="num">Max Tan</th><th class="ctr">Ro5 / Alerts</th></tr>
  </thead>
  <tbody>
    {"".join(prmt5_rows)}
  </tbody>
</table>

<div class="fig-card">
  <img src="{fig_uri('prmt5_mta_discovery/figures/prmt5_mta_discovery_v6.png')}" alt="Figure 14: Human PRMT5-MTA Synthetic Lethality QSAR, Cliffs, 8 Novel Leads and Cooperative Crystals">
  <div class="fig-cap"><b>Figure 14 | Human <code>PRMT5&middot;MTA</code> Synthetic Lethality (<code>CHEMBL1795116</code>, <code>ENSG00000100462</code>, <i>N</i> = 1,068) Discovery Dossier.</b> <b>A,</b> 0%-overlap scaffold-split QSAR benchmark (Tukey HSD Tier A: <code>Morgan SVR</code> Test <i>R</i><sup>2</sup> = 0.585, &rho; = 0.795) and continuous 2D RidgeCV &beta; drivers. <b>B,</b> 7,885-cliff SALI landscape &amp; 5,773 MMPs highlighting the 1,600&times; <code>2-NH<sub>2</sub></code> MTA-cooperative warhead cliff and recurring MMPA table. <b>C,</b> RDKit CoordGen dark-mode vector depictions of novel 0-Ro5 leads <code>NSP-PRMT5-01..08</code> (led by 1.65 nM <code>-01</code>, LipE 5.30 <code>-03</code>, and brain-penetrant CNS MPO 5.21 <code>-07</code>). <b>D,</b> Live ClinicalTrials.gov pipeline (56 trials, 79% Gen-2 MTA-coop), Open Targets v4 LoF constraint, and <code>7S1S</code> vs. <code>9ZL4</code> direct <code>Lig&middot;&middot;&middot;MTA</code> lock geometry.</div>
</div>

<div class="page-break"></div>

<h2>9. Pure Mathematics Wave 12: Lean 4 128/128 Kernel Audit, Collatz Mod-65,536, Frankl <i>n</i> = 4 &amp; Conway 99 Truth-First Audit</h2>

<p>In Wave 12 we advanced our formal mathematics kernel to <b>{aud6['audited_theorems_count']} / {aud6['audited_theorems_count']} Lean 4 (<code>v4.37.1</code>) audited theorems</b> (<b>{aud6['zero_axiom_theorems_count']} strictly zero-axiom</b>, 20/20 <code>lake</code> build jobs, 0 warnings, 0 <code>sorryAx</code> / <code>trustCompiler</code> / <code>ofReduceBool</code>; <code>pytest</code> <b>6/6 passed in 0.52 s</b>; Figure 15):</p>

<div class="two-col">
  <div>
    <p><b>Collatz Mod-65,536 (2<sup>16</sup>) Universal Lean 4 Proof (<code>96.7743%</code>):</b> Using an exact analytical mod-32 partition (proving 28/32 = <b>57,344</b> residues drop in &le; 5 steps via <code>n%2=0</code>, <code>n%4=1</code>, <code>n%16=3</code>, <code>n%32 &isin; {{11,23}}</code>) paired with <b>4 parallel Lean 4 depth-11 binary-tree leaf shards</b> (<code>Mod65536R7/R15/R27/R31.lean</code>, 2,048 leaves each &rarr; 1,653 + 1,653 + 1,653 + 1,119 = <b>6,078</b> drops, zero axioms via <code>rfl</code>), <code>Campaign4Mod65536.lean</code> formally proves <b>63,422 / 65,536 (96.7743%)</b> of all natural numbers <i>n</i> &ge; 65,536 drop strictly below <i>n</i> within &le; 16 compressed steps (<code>collatz_mod65536_drop_count_verified</code> &amp; <code>collatz_mod65536_universal_drop</code>).</p>
  </div>
  <div>
    <p><b>Frankl <i>n</i> = 4 Exhaustive Lean 4 Proof (All 2<sup>16</sup> = 65,536 Families) &amp; Conway 99 Truth-First Audit:</b> <code>Campaign3FranklN4.lean</code> proves <code>frankl_all_families_n4_exhaustive</code> universally for all 65,536 subset families on <i>n</i> = 4 by uniting our Lean 4 singleton/doubleton theorems with an exact 4-bit popcount pigeonhole bound (<code>2&Sigma;pop4 &ge; 6(|F|&minus;1) &gt; 4(|F|&minus;1)</code>) on <code>{{0,7,11,13,14,15}}</code>. On Conway&rsquo;s 99-graph lone <i>t</i><sub>2</sub> = 6 survivor <i>K</i><sub>1,6</sub>, a truth-first audit explicitly excluded 8 structural (<code>&minus;m, +p</code>) cube tautologies and twin-XOR lookahead pairs (<code>v=666/663</code>), establishing <b>{tfa['combined_valid_unsat']} / {tfa['combined_valid_cubes']} (25.0%) genuine algebraic blade-0 refutations</b> and pushing all 18 genuinely open Branch B cubes at 125,000 conflicts/cube (<b>+2,250,020 fresh conflicts, 674.5M propagations &rarr; {c12['cumulative_conflicts_wave11_plus_12']:,} cumulative conflicts, 0 SAT</b>).</p>
  </div>
</div>

<div class="fig-card">
  <img src="{fig_uri('math_frontier/math_frontier_wave12_v6.png')}" alt="Figure 15: Pure Mathematics Wave 12 Collatz Mod-65536, Frankl n=4 and Conway 99 Audit">
  <div class="fig-cap"><b>Figure 15 | Pure Mathematics Wave 12 &mdash; Collatz Mod-65,536 Lean 4, Frankl <i>n</i> = 4 Exhaustive &amp; Conway 99 Truth-First Audit.</b> <b>A,</b> Exact composition of all 65,536 Mod-2<sup>16</sup> Collatz classes (57,344 analytical mod-32 + 4 parallel depth-11 zero-axiom <code>rfl</code> shards = 63,422 / 65,536 = 96.7743%). <b>B,</b> Universal Lean 4 proof architecture for all 65,536 families on Frankl <i>n</i> = 4 and escalation ladder through <i>n</i> = 8 (183/255). <b>C,</b> Conway 99 <i>K</i><sub>1,6</sub> truth-first non-redundant cube accounting (56 valid cubes, 5.40M cumulative conflicts, 674.5M new propagations, 0 SAT). <b>D,</b> Lean 4 <code>v4.37.1</code> formal verification trajectory from 10 to 128 audited theorems (73 zero-axiom, 0 banned axioms).</div>
</div>
"""

    # Inject Sections 7–9 cleanly right before Bibliography (now Section 10) & Reproducibility (Section 11)
    h = h.replace(
        "<h2>7. Live Curated Primary Bibliography (28 Verified 2024&ndash;2026 Papers)</h2>",
        v6_sections + "\n<div class=\"page-break\"></div>\n<h2>10. Live Curated Primary Bibliography (28 Verified 2024&ndash;2026 Papers)</h2>",
    )
    h = h.replace(
        "<h2>8. Reproducibility, Verification Receipts &amp; Open-Data License Notices</h2>",
        "<h2>11. Reproducibility, Verification Receipts &amp; Open-Data License Notices</h2>",
    )
    h = h.replace(
        "(<code>5NLB</code>, <code>8XGK</code>, <code>2FLU</code>, <code>6DXL</code>, <code>6UKM</code> usage policy)",
        "(<code>5NLB</code>, <code>8XGK</code>, <code>2FLU</code>, <code>6DXL</code>, <code>6UKM</code>, <code>7S1S</code>, <code>9ZL4</code> usage policy)",
    )
    return h


def main() -> None:
    html_text = build_v23_html()
    HTML_V23_OUT.write_text(html_text, encoding="utf-8")
    print(f"WROTE HTML v2.3: {HTML_V23_OUT} ({HTML_V23_OUT.stat().st_size:,} bytes)", flush=True)

    chrome_exe = Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe")
    with sync_playwright() as p:
        launch_kwargs = {"headless": True}
        if chrome_exe.exists():
            launch_kwargs["executable_path"] = str(chrome_exe)
        browser = p.chromium.launch(**launch_kwargs)
        try:
            ctx = browser.new_context(viewport={"width": 1280, "height": 1656}, device_scale_factor=2)
            page = ctx.new_page()
            page.goto(HTML_V23_OUT.as_uri(), wait_until="load")
            page.wait_for_timeout(600)
            img_check = page.evaluate(
                "() => Array.from(document.images).map(i => ({alt: i.alt.slice(0,48), ok: i.complete && i.naturalWidth > 0, w: i.naturalWidth, h: i.naturalHeight}))"
            )
            for item in img_check:
                print(f"IMG_CHECK: {item}", flush=True)
                assert item["ok"] and item["w"] == 3600, f"Image check failed: {item}"
            assert len(img_check) == 15, f"Expected 15 embedded 3600px figures, found {len(img_check)}"

            page.pdf(
                path=str(PDF_V23_OUT),
                format="Letter",
                print_background=True,
                display_header_footer=False,
                prefer_css_page_size=True,
            )
        finally:
            browser.close()

    assert PDF_V23_OUT.exists() and PDF_V23_OUT.stat().st_size > 1_000_000
    print(f"RENDERED PDF v2.3: {PDF_V23_OUT} ({PDF_V23_OUT.stat().st_size:,} bytes)", flush=True)

    shutil.copy2(PDF_V23_OUT, PDF_V23_SHARE)
    print(f"MIRRORED PDF v2.3 -> {PDF_V23_SHARE}", flush=True)
    if DESKTOP_DOSSIERS.exists() and DESKTOP_DOSSIERS.is_dir():
        dst_desk = DESKTOP_DOSSIERS / PDF_V23_NAME
        shutil.copy2(PDF_V23_OUT, dst_desk)
        print(f"MIRRORED PDF v2.3 -> {dst_desk}", flush=True)

    for old in EDIR.glob("preprint_v23_page_*.png"):
        old.unlink()
    doc = fitz.open(str(PDF_V23_OUT))
    n_pages = len(doc)
    print(f"PDF_V23_PAGE_COUNT: {n_pages}", flush=True)
    for pno in range(n_pages):
        pix = doc[pno].get_pixmap(dpi=150)
        pix.save(str(EDIR / f"preprint_v23_page_{pno + 1:02d}.png"))
    doc.close()
    print(f"RENDERED {n_pages} PDF v2.3 QC PNGs -> {EDIR}", flush=True)


if __name__ == "__main__":
    main()
