"""NorthStar Math & Science Research Frontier (Sprints v2–v9) — Preprint PDF v2.6 Compiler
Extends `build_preprint_v25.py` cleanly to embed ALL 24 verified 3600px 2x Retina Editorial Plates
(Figures 1–24), adding Sprint v9 breakthroughs:
  - Section 16 & Figure 22 (Plate XXIV): Target Axis #5 — Human KRAS G12D / Switch-II Pocket
    (CHEMBL2189121, ENSG00000133703, N=760 non-covalent Switch-II, Combined SVR Test R²=0.642,
    9,037 MMPs / 10,797 SALI cliffs, 121 trials 29,648 pts, 7RPZ/8TXE/8AZR crystals, 8 oral 0-Ro5 leads)
  - Section 17 & Figure 23 (Plate XXIII): 7-Champion Wet-Lab CRO Readiness Dossier
    (33/33 live PubChem building-block vendor audit, deterministic RDKit HRMS/NMR/chiral/ICP-MS
    release specs, 4-target Tier-1/2/3 Go/No-Go assay cascade & 8-week parallel CRO Gantt)
  - Section 18 & Figure 24 (Plate XXV): Pure Mathematics Wave 15 — Lean 4 v4.37.1 151/151 Kernel Audit
    (83 zero-axiom, 114/114 lake jobs, pytest 9/9), Collatz Mod-4,194,304 (2^22 = 97.7774%, 32 shards),
    Erdos-Straus Exact 2.5 Billion (2.5x10^9, 842,793/842,793 primes, 0 fail), & Universal Frankl n=6–8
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
import build_preprint_v25 as v25_pub

PDF_V26_NAME = "NorthStar_Math_Science_Sprint_V9_Preprint_20261221.pdf"
HTML_V26_OUT = EDIR / "preprint_manuscript_v26.html"
PDF_V26_OUT = EDIR / PDF_V26_NAME
PDF_V26_SHARE = SHARE / PDF_V26_NAME


def fig_uri(rel_path: str) -> str:
    p = ROOT / rel_path
    assert p.exists(), f"Missing 3600px figure: {p}"
    return p.as_uri()


def build_v26_html() -> str:
    h = v25_pub.build_v25_html()

    aud9 = json.loads((ROOT / "math_frontier" / "lean4_kernel_audit_wave15_20261221.json").read_text(encoding="utf-8"))
    es25 = json.loads((ROOT / "math_frontier" / "wave15_erdos_straus_2_5B_scan.json").read_text(encoding="utf-8"))
    f15 = json.loads((ROOT / "math_frontier" / "wave15_frankl_n8_results.json").read_text(encoding="utf-8"))
    kras_df = pd.read_csv(ROOT / "kras_g12d_discovery" / "data" / "nsp_kras_prospective_leads.csv")
    cro_df = pd.read_csv(ROOT / "sprint_v9_10ns_md_and_cro" / "cro_packet" / "cro_analytical_release_specs.csv")

    h = h.replace(
        "NorthStar Prime Research Preprint v2.5 · Sprints v2–v8 (2026-12-21) · 21 Plates · 141/141 Lean 4",
        "NorthStar Prime Research Preprint v2.6 · Sprints v2–v9 (2026-12-21) · 24 Plates · 151/151 Lean 4",
    )
    h = re.sub(
        r"RELEASE V2\.[12345]\s*\([^)]+\)",
        "RELEASE V2.6 (SPRINTS V2&ndash;V9 &middot; 24 PLATES &middot; 5 AXES / 40 LEADS &middot; CRO READY &middot; 151/151 LEAN 4)",
        h,
    )
    h = h.replace("Lean 4 v4.37.1 (141/141)", f"Lean 4 v4.37.1 ({aud9['audited_theorems_count']}/{aud9['audited_theorems_count']})")
    h = h.replace("Share Pack: 205+ SHA-256 Checksummed Artifacts", "Share Pack: 255+ SHA-256 Checksummed Artifacts")
    h = h.replace("all <b>141 theorems</b>", f"all <b>{aud9['audited_theorems_count']} theorems</b>")
    h = h.replace("141 / 141", f"{aud9['audited_theorems_count']} / {aud9['audited_theorems_count']}")
    h = h.replace("80 zero-axiom", f"{aud9['zero_axiom_theorems_count']} zero-axiom")
    h = h.replace("<b>80 strictly zero-axiom proofs</b>", f"<b>{aud9['zero_axiom_theorems_count']} strictly zero-axiom proofs</b>")
    h = h.replace("8/8 passed", "9/9 passed")
    h = h.replace("n=8: 192/255", f"n=8: {f15['infeasible_count']}/255")

    # Table 12: All 8 Novel Oral 0-Ro5 KRAS G12D Switch-II Leads
    kras_rows = []
    for _, r in kras_df.iterrows():
        cid = html.escape(str(r["lead_id"]))
        hl = ' class="hl-row"' if cid in ("NSP-KRAS-01", "NSP-KRAS-02", "NSP-KRAS-03", "NSP-KRAS-05") else ""
        kras_rows.append(
            f'<tr{hl}><td class="mono"><b>{cid}</b></td><td>{html.escape(str(r["series"]))}</td>'
            f'<td class="num"><b>{float(r["pred_pActivity_TierA"]):.3f}</b></td>'
            f'<td class="num">{float(r["pred_IC50_nM"]):,.1f}</td>'
            f'<td class="num"><b>{float(r["LipE_pred"]):.2f}</b></td>'
            f'<td class="num">{float(r["MW"]):.1f} ({int(round(float(r["delta_MW_vs_MRTX1133"])))} Da)</td>'
            f'<td class="num">{float(r["QED"]):.3f}</td>'
            f'<td class="num">{float(r["CNS_MPO"]):.2f}</td>'
            f'<td class="num">{float(r["NN_Tanimoto"]):.2f}</td>'
            f'<td class="ctr"><span class="pill-em">0 / Clean</span></td></tr>'
        )

    # Table 13: 7-Champion Wet-Lab CRO Analytical Release Specs
    cro_rows = []
    for _, r in cro_df.iterrows():
        cid = html.escape(str(r["Compound_ID"]))
        hl = ' class="hl-row"' if int(r["Priority_Rank"]) <= 3 else ""
        f19 = f"{int(r['NMR_19F_Total'])} ({int(r['NMR_19F_Unique'])}u)" if int(r["NMR_19F_Total"]) > 0 else "—"
        gate_short = "Achiral QC" if int(r["Chiral_Centers"]) == 0 else f"SFC ee≥98% ({r['CIP_Assignment']})"
        metal = str(r["Residual_Metal_ICPMS_Gate"]).split("(")[0].strip()
        cro_rows.append(
            f'<tr{hl}><td class="ctr"><b>#{int(r["Priority_Rank"])}</b></td><td class="mono"><b>{cid}</b></td>'
            f'<td class="mono">{html.escape(str(r["Formula"]))}</td>'
            f'<td class="num mono"><b>{float(r["HRMS_M_plus_H"]):.4f}</b></td>'
            f'<td class="num mono">{float(r["M_plus_2_Ratio_Pct"]):.1f}%</td>'
            f'<td class="ctr mono">{int(r["NMR_1H_Unique"])}u / {int(r["NMR_13C_Unique"])}u / {f19}</td>'
            f'<td>{html.escape(gate_short)}</td>'
            f'<td>{html.escape(metal)}</td>'
            f'<td class="ctr mono">{int(r["Steps_LLS"])} LLS ({float(r["Est_Overall_Yield_Pct"]):.1f}%)</td></tr>'
        )

    # Note: build_preprint_v25.py already places <div class="page-break"></div> right before Section 16 Bibliography,
    # so we do NOT prepend a second page-break before v9_sections!
    v9_sections = f"""
<h2>16. Fifth Drug Discovery Axis: Human <code>KRAS G12D</code> / Switch-II Pocket (<code>P01116</code> / <code>CHEMBL2189121</code>)</h2>

<p>Expanding our therapeutic portfolio to five human targets, we executed a full live discovery campaign targeting human <b><code>KRAS</code></b> (<code>UniProt P01116</code>, live <code>ChEMBL_37</code> <b><code>CHEMBL2189121</code></b>, Open Targets v4 <b><code>ENSG00000133703</code></b>), focusing on <b>non-covalent <code>KRAS G12D</code> / pan-KRAS Switch-II pocket inhibitors</b>. Paginating all 17,042 raw ChEMBL records (5,135 exact-<code>=</code> nM <code>IC50</code>/<code>Ki</code>/<code>Kd</code>) and strictly excluding 1,705 covalent <code>G12C</code> warheads + 56 G12C-only compounds yielded <b><i>N</i> = 760 curated non-covalent Switch-II inhibitors across 311 Bemis&ndash;Murcko scaffolds</b> (82.6% explicitly assayed on <code>G12D</code>; exposing a severe public bRo5 trap where 84.6% exceed 500 Da, median 560.7 Da, and only 14.2% pass 0 Ro5). On a strict 0%-overlap scaffold split (608 train / 152 unseen test scaffolds), <b><code>Combined__SVR_RBF</code> (Tukey Tier A)</b> achieved <b>Test <i>R</i><sup>2</sup> = 0.6417 (<i>r</i> = 0.8038, &rho; = 0.7307)</b> alongside <b>9,037 Hussain&ndash;Rea MMPs</b> and <b>10,797 SALI cliffs</b> (max <b>SALI = 60.50</b>; 8,147&times; potency jump). Live ClinicalTrials.gov verified <b>121 trials (29,648 planned patients, 17 Phase 3)</b> while first-gen IV <code>MRTX1133</code> (<code>NCT05737706</code>, MW 600.65 Da, Brenk alkyne) was terminated; Open Targets v4 confirmed extreme constraint (<code>LOEUF = 0.2264</code>, <code>pLI = 0.9998</code>, PROTAC 5/5); and experimental crystals <b><code>7RPZ</code></b> (1.30 &Aring; <code>MRTX1133</code>, <code>Asp12 2.70 &Aring;</code>, <code>Asp69 2.63 &Aring;</code>, <code>Gly60 2.79 &Aring;</code>, <code>His95 2.83 &Aring;</code>, <code>Glu62 2.85 &Aring;</code>), <b><code>8TXE</code></b> (1.35 &Aring;), and <b><code>8AZR</code></b> (1.60 &Aring; Ro5 pan-KRAS) guided <b>8 novel, 0/0/0-clean, strict 0-Ro5 oral leads</b> (<code>NSP-KRAS-01..08</code>, MW 473.6&ndash;493.5 Da, cutting <b>&minus;107 to &minus;127 Da vs. <code>MRTX1133</code></b>; Table 12; Figure 22).</p>

<table>
  <thead>
    <tr><th>Lead ID</th><th>Series / Chemotype</th><th class="num">Pred pAct</th><th class="num">IC<sub>50</sub> (nM)</th><th class="num">LipE</th><th class="num">MW (&Delta; vs MRTX)</th><th class="num">QED</th><th class="num">MPO</th><th class="num">NN Tc</th><th class="ctr">Ro5 / Alerts</th></tr>
  </thead>
  <tbody>
    {"".join(kras_rows)}
  </tbody>
</table>

<div class="fig-card">
  <img src="{fig_uri('kras_g12d_discovery/figures/kras_g12d_discovery_v9.png')}" alt="Figure 22: Human KRAS G12D Switch-II Pocket QSAR, Cliffs, 8 Oral 0-Ro5 Leads and 7RPZ Geometry">
  <div class="fig-cap"><b>Figure 22 | Target Axis #5 &mdash; Human <code>KRAS G12D</code> / Switch-II Pocket (<code>CHEMBL2189121</code>, <i>N</i> = 760, Plate XXIV).</b> <b>A,</b> 0%-overlap scaffold-split QSAR benchmark (<code>Combined__SVR_RBF</code> Test <i>R</i><sup>2</sup> = 0.642, <i>r</i> = 0.804; Top-3 Tier A CV <i>Q</i><sup>2</sup> = 0.764) &amp; continuous 2D RidgeCV &beta; drivers. <b>B,</b> 10,797 SALI cliffs &amp; 9,037 MMPs (max SALI 60.5; 8,147&times; apex jump; <code>Cl-naphthyl &rarr; 3-OH-naphthyl</code> +1.07 log<sub>10</sub> / &minus;18 Da). <b>C,</b> Dark-mode RDKit 2D depictions of all 8 novel alkyne-free strict 0-Ro5 oral leads (<code>NSP-KRAS-01..08</code>, &minus;107 to &minus;127 Da vs. <code>MRTX1133</code>). <b>D,</b> Live ClinicalTrials.gov 121-trial pipeline (29,648 pts), Open Targets v4 genetics (<code>LOEUF 0.226</code>, <code>pLI 0.9998</code>), and <code>7RPZ</code>/<code>8TXE</code>/<code>8AZR</code> sub-3 &Aring; Switch-II anchor network.</div>
</div>

<div class="page-break"></div>

<h2>17. Seven-Champion Wet-Lab CRO Readiness Dossier: Live PubChem Sourcing, HRMS/NMR QC &amp; Assay Cascade</h2>

<p>To bridge computational discovery directly into wet-lab execution without unverified assumptions, we audited all <b>33 distinct starting building blocks</b> across all 37/37 RDKit atom-balanced (&Delta;Atom = 0) synthesis routes for our 7 explicit-water-validated champions via live <b>NCBI PubChem PUG-REST &amp; PUG-View Chemical Vendors</b> queries: <b>32/33 blocks are directly commercial</b> (<b>28/33 Commodity &ge; 20 vendors</b>, up to 78 vendors; 3 Catalog 5&ndash;19v; 1 Specialty 4v; plus 1 custom nitro-benzaldehyde accessible in 1 nitration step from a 23-vendor commodity precursor <code>CID 84038507</code>; <b>0 dead ends</b>, 31/33 Mod-10 verified CAS numbers, and 3 verified commercial shortcut fragments of 17&ndash;84 vendors). Deterministic RDKit analytical release specifications (monoisotopic <code>[M+H]<sup>+</sup></code> &le; 5 ppm gate, diagnostic <sup>35</sup>Cl/<sup>37</sup>Cl <code>M+2</code> isotope ratios, topological <sup>1</sup>H/<sup>13</sup>C/<sup>19</sup>F symmetry-unique peak counts, chiral SFC <code>ee &ge; 98%</code> / <code>dr &ge; 98:2</code> for the 3 chiral leads, and ICP-MS residual metal gates) are paired with a 4-target Tier-1 biochemical / Tier-2 isogenic cellular (<code>MSI-H/MSS &ge; 30&times;</code>, <code>MTAP<sup>&minus;/&minus;</sup>/MTAP<sup>+/+</sup> &ge; 20&times;</code>, <code>STING-KO</code>) / Tier-3 ADME-Tox cascade and an 8-week parallel 100 mg CRO execution Gantt (Table 13; Figure 23; extended 2 &times; 10.0 ns GPU-1 production MD on <code>NSP-WRN-06</code> &amp; <code>NSP-PRMT5-08</code> running concurrently for supplemental release <code>v2.7.1</code>).</p>

<table>
  <thead>
    <tr><th class="ctr">Pri</th><th>Champion</th><th>Formula</th><th class="num">[M+H]<sup>+</sup> Da</th><th class="num">M+2</th><th class="ctr"><sup>1</sup>H / <sup>13</sup>C / <sup>19</sup>F</th><th>Stereo Gate</th><th>ICP-MS Gate</th><th class="ctr">Route (Yield)</th></tr>
  </thead>
  <tbody>
    {"".join(cro_rows)}
  </tbody>
</table>

<div class="fig-card">
  <img src="{fig_uri('sprint_v9_10ns_md_and_cro/wetlab_cro_readiness_dossier_v9.png')}" alt="Figure 23: 7-Champion Wet-Lab CRO Readiness Dossier, Live PubChem Sourcing, HRMS/NMR QC and Assay Cascade">
  <div class="fig-cap"><b>Figure 23 | Seven-Champion Wet-Lab CRO Readiness Dossier (Plate XXIII).</b> <b>A,</b> Live PubChem PUG-View vendor census across all 33 distinct starting blocks (28 Commodity &ge; 20v, 3 Catalog, 1 Specialty, 1 one-step commodity precursor, 0 dead ends, zero fabricated catalog dollar prices). <b>B,</b> Deterministic RDKit analytical release &amp; identity matrix (exact monoisotopic <code>[M+H]<sup>+</sup></code>, Cl/S <code>M+2</code> ratios, symmetry-unique NMR counts, chiral SFC &amp; ICP-MS metal gates). <b>C,</b> 4-target Tier-1/2/3 biochemical, isogenic cellular &amp; ADME-Tox assay cascade with quantitative Go/No-Go thresholds. <b>D,</b> 8-week parallel 100 mg CRO execution roadmap (Wave-1 fast track Weeks 1&ndash;4: metal-free <code>NSP-WRN-06</code>, BBB+ <code>NSP-PRMT5-07</code>, and <code>NSP-WRN-02</code>).</div>
</div>

<div class="page-break"></div>

<h2>18. Pure Mathematics Wave 15: Collatz Mod-4,194,304 (2<sup>22</sup>), 151/151 Lean 4 &amp; 2.5 Billion Erd&odblac;s&ndash;Straus</h2>

<p>In Wave 15 our Lean 4 (<code>v4.37.1</code>) formal verification library crossed the <b>150-theorem milestone</b>, sealing <b>{aud9['audited_theorems_count']} / {aud9['audited_theorems_count']} kernel-audited theorems</b> (<b>{aud9['zero_axiom_theorems_count']} strictly zero-axiom</b>, <b>114/114 <code>lake</code> build jobs</b>, 0 warnings, 0 banned axioms, SHA-256 <code>{aud9['payload_sha256'][:16]}&hellip;</code>; <code>pytest</code> <b>9/9 passed in 9.93 s</b>; Figure 24):</p>

<div class="two-col">
  <div>
    <p><b>Collatz Mod-4,194,304 (2<sup>22</sup> &mdash; FOUR MILLION CLASSES) Universal Lean 4 Proof:</b> Lifting directly from our Wave 14 Mod-2<sup>20</sup> theorem (4,084,992 inherited classes) via a new 7&times;-faster witness-only single-pass kernel reduction across <b>32 strictly interval-disjoint zero-axiom shards</b> (<code>Mod4194304S0..S31.lean</code>, certifying +16,090 newly dropping classes), <code>Campaign4Mod4194304.lean</code> formally proves <b>4,101,082 / 4,194,304 (97.7774%)</b> of all natural numbers <i>n</i> &ge; 4,194,304 drop strictly below <i>n</i> within &le; 22 compressed steps with <b>0 axioms</b> on both exact count and pairwise disjointness.</p>
  </div>
  <div>
    <p><b>Exact 2.5 Billion (2.5&times;10<sup>9</sup>) Erd&odblac;s&ndash;Straus &amp; Universal Frankl <i>n</i> = 6&ndash;8 Lean 4 Proofs:</b> Combining our Mod-6,126,120 (99.8744%) Lean 4 sieve with exact <code>gmpy2</code> verification certified all <b>{es25['primes_in_surviving_classes_verified']:,} / {es25['primes_in_surviving_classes_verified']:,} surviving primes &le; 2,500,000,000</b> (+490,183 in (1B, 2.5B], <b>0 failures</b>, max <i>p</i> = {es25['largest_verified_prime_witness']['p']:,}). In <code>Campaign3FranklW15.lean</code>, we proved the general bitmask subset injection (|<i>F</i><sub>0</sub>| &le; |<i>F</i><sub>1</sub>| &forall; <i>q</i> &isin; <i>F</i>), the universal quintupleton cut, and universal high-weight exhaustiveness for <i>n</i> = 6, 7, 8 (2<sup>64</sup>&ndash;2<sup>256</sup>); our Exact Excess-Weight Cut cracked <i>m</i> = 11, lifting <i>n</i> = 8 to <b>{f15['infeasible_count']} / 255 ({f15['coverage_pct']:.2f}%)</b> (closing solid bands <i>m</i> = 2..12 &amp; 86..256).</p>
  </div>
</div>

<div class="fig-card">
  <img src="{fig_uri('math_frontier/math_frontier_wave15_v9.png')}" alt="Figure 24: Pure Mathematics Wave 15 Collatz Mod-4.19M, 151/151 Lean 4 and 2.5B Erdos-Straus">
  <div class="fig-cap"><b>Figure 24 | Pure Mathematics Wave 15 &mdash; Collatz Mod-4,194,304 (2<sup>22</sup>), 151/151 Lean 4 &amp; 2.5 Billion Erd&odblac;s&ndash;Straus (Plate XXV).</b> <b>A,</b> 32 range-disjoint witness-only zero-axiom Lean 4 shards (+16,090 drops) and 6-sprint Collatz escalation from Mod-2<sup>12</sup> (94.48%) to Mod-2<sup>22</sup> (4,101,082 / 4,194,304 = 97.7774%). <b>B,</b> Complete 255-size Frankl <i>n</i> = 8 matrix (193 / 255 = 75.69%, solid bands <i>m</i> = 2..12 &amp; 86..256) + Lean 4 general injection, quintupleton &amp; universal <i>n</i> = 6, 7, 8 high-weight proofs. <b>C,</b> Exact 2.5 Billion (2.5&times;10<sup>9</sup>) Erd&odblac;s&ndash;Straus prime scan (842,793/842,793, 0 failures) &amp; +10 new Wave 15 Lean 4 theorems. <b>D,</b> Lean 4 <code>v4.37.1</code> trajectory reaching 151 / 151 audited theorems (83 zero-axiom, 114/114 lake jobs, pytest 9/9 PASS).</div>
</div>
"""

    h = h.replace(
        "<h2>16. Live Curated Primary Bibliography (28 Verified 2024&ndash;2026 Papers)</h2>",
        v9_sections + "\n<div class=\"page-break\"></div>\n<h2>19. Live Curated Primary Bibliography (28 Verified 2024&ndash;2026 Papers)</h2>",
    )
    h = h.replace(
        "<h2>17. Reproducibility, Verification Receipts &amp; Open-Data License Notices</h2>",
        "<h2>20. Reproducibility, Verification Receipts &amp; Open-Data License Notices</h2>",
    )
    h = h.replace(
        "(<code>5NLB</code>, <code>8XGK</code>, <code>2FLU</code>, <code>6DXL</code>, <code>6UKM</code>, <code>7S1S</code>, <code>9ZL4</code>, <code>7GQU</code>, <code>8PFO</code> usage policy)",
        "(<code>5NLB</code>, <code>8XGK</code>, <code>2FLU</code>, <code>6DXL</code>, <code>6UKM</code>, <code>7S1S</code>, <code>9ZL4</code>, <code>7GQU</code>, <code>8PFO</code>, <code>7RPZ</code>, <code>8TXE</code>, <code>8AZR</code> usage policy)",
    )
    return h


def main() -> None:
    html_text = build_v26_html()
    HTML_V26_OUT.write_text(html_text, encoding="utf-8")
    print(f"WROTE HTML v2.6: {HTML_V26_OUT} ({HTML_V26_OUT.stat().st_size:,} bytes)", flush=True)

    chrome_exe = Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe")
    with sync_playwright() as p:
        launch_kwargs = {"headless": True}
        if chrome_exe.exists():
            launch_kwargs["executable_path"] = str(chrome_exe)
        browser = p.chromium.launch(**launch_kwargs)
        try:
            ctx = browser.new_context(viewport={"width": 1280, "height": 1656}, device_scale_factor=2)
            page = ctx.new_page()
            page.goto(HTML_V26_OUT.as_uri(), wait_until="load")
            page.wait_for_timeout(900)
            img_check = page.evaluate(
                "() => Array.from(document.images).map(i => ({alt: i.alt.slice(0,48), ok: i.complete && i.naturalWidth > 0, w: i.naturalWidth, h: i.naturalHeight}))"
            )
            for item in img_check:
                print(f"IMG_CHECK: {item}", flush=True)
                assert item["ok"] and item["w"] == 3600, f"Image check failed: {item}"
            assert len(img_check) == 24, f"Expected 24 embedded 3600px figures, found {len(img_check)}"

            page.pdf(
                path=str(PDF_V26_OUT),
                format="Letter",
                print_background=True,
                display_header_footer=False,
                prefer_css_page_size=True,
            )
        finally:
            browser.close()

    assert PDF_V26_OUT.exists() and PDF_V26_OUT.stat().st_size > 1_000_000
    print(f"RENDERED PDF v2.6: {PDF_V26_OUT} ({PDF_V26_OUT.stat().st_size:,} bytes)", flush=True)

    shutil.copy2(PDF_V26_OUT, PDF_V26_SHARE)
    print(f"MIRRORED PDF v2.6 -> {PDF_V26_SHARE}", flush=True)
    if DESKTOP_DOSSIERS.exists() and DESKTOP_DOSSIERS.is_dir():
        dst_desk = DESKTOP_DOSSIERS / PDF_V26_NAME
        shutil.copy2(PDF_V26_OUT, dst_desk)
        print(f"MIRRORED PDF v2.6 -> {dst_desk}", flush=True)

    for old in EDIR.glob("preprint_v26_page_*.png"):
        old.unlink()
    doc = fitz.open(str(PDF_V26_OUT))
    n_pages = len(doc)
    print(f"PDF_V26_PAGE_COUNT: {n_pages}", flush=True)
    for pno in range(n_pages):
        pix = doc[pno].get_pixmap(dpi=150)
        pix.save(str(EDIR / f"preprint_v26_page_{pno + 1:02d}.png"))
    doc.close()
    print(f"RENDERED {n_pages} PDF v2.6 QC PNGs -> {EDIR}", flush=True)


if __name__ == "__main__":
    main()
