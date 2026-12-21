r"""NorthStar Math & Science Research Observatory — Interactive Studio v10 Builder
Upgrades Studio v9 (Rule 69 Obsidian + Rainbow-Anodized Titanium Observatory) to Sprint v10:
  - 6-Axis Interactive Target Switchboard (STING1 / KEAP1 / PRMT5·MTA / WRN / KRAS G12D / USP1)
  - 48-Lead Cross-Target Collector Ledger & Live Inspector (all 48 novel 0/0/0 PAINS/Brenk/NIH leads)
  - Complete 28-Plate (Plates I–XXI + XXIII–XXIX) 3600px 2x Retina Observatory Gallery + Lightbox
    (adding Plate XXVI USP1, Plate XXVII KRAS CRO/Retrosynthesis, Plate XXVIII Wave 16 Math &
    Plate XXIX Campaign #5 RSA Cryptanalysis & MPQS Lab)
  - Pure Mathematics Wave 16 + Campaign #5 170/170 Lean 4 Kernel Ledger (90 zero-axiom, 122 lake jobs,
    9 Ramsey/vdW bounds, 5.0B Erdos-Straus 1,631,437/1,631,437, 10.08M Conway 99 conflicts,
    9 RSA cryptanalysis theorems + 5/5 synthetic weak-key breaks + 64->144-bit MPQS, pytest 11/11)
Outputs:
  1. F:\NORTHSTAR_OS\Projects\NSP_MATH_SCIENCE_SPRINT_V2_20261219\NORTHSTAR_MATH_SCIENCE_STUDIO_V10.html
  2. C:\Users\andre\Desktop\NORTHSTAR_COMMAND_CENTER\01_STUDIOS_AND_CONSOLES\NORTHSTAR_MATH_SCIENCE_STUDIO_V10.html
  3. F:\NORTHSTAR_OS\Projects\NSP_MATH_SCIENCE_SPRINT_V2_20261219\SHARE_PACK_V2\NORTHSTAR_MATH_SCIENCE_STUDIO_V10.html
  4. Playwright 2x visual QC screenshot verifying 48 lead rows, 28/28 3600px plates, 0 JS errors.
"""
from __future__ import annotations

import json
import re
import shutil
import sys
from pathlib import Path
import pandas as pd
from playwright.sync_api import sync_playwright

ROOT = Path(r"F:\NORTHSTAR_OS\Projects\NSP_MATH_SCIENCE_SPRINT_V2_20261219")
SHARE = ROOT / "SHARE_PACK_V2"
DESKTOP_STUDIOS = Path(r"C:\Users\andre\Desktop\NORTHSTAR_COMMAND_CENTER\01_STUDIOS_AND_CONSOLES")
QC_SHOT = ROOT / "_editorial_svg_stage" / "studio_v10_qc.png"

sys.path.insert(0, str(ROOT))
import build_studio_v9 as v9


def load_all_48_leads_v10() -> list[dict]:
    leads = v9.load_all_40_leads_v9()
    u_df = pd.read_csv(ROOT / "usp1_discovery" / "data" / "nsp_usp1_prospective_leads.csv")
    for _, r in u_df.iterrows():
        leads.append({
            "id": str(r["lead_id"]),
            "axis": "USP1",
            "series": str(r["series"]),
            "pAct": round(float(r["pred_pActivity"]), 3),
            "ic50_nM": round(float(r["pred_IC50_nM"]), 1),
            "lipE": round(float(r["pred_LipE"]), 2),
            "qed": round(float(r["QED"]), 3),
            "sa": round(float(r["SA_Score"]), 2),
            "mpo": round(float(r["mpo_score"]), 2),
            "mw": round(float(r["MW"]), 1),
            "clogp": round(float(r["cLogP"]), 2),
            "ro5": int(r["Ro5_Violations"]),
            "tan": round(float(r["nn_tanimoto"]), 2),
            "mmgbsa": None,
            "validation": "9DI1/8A9K 0-Ro5 DILI-Safe",
            "smiles": str(r["canonical_smiles"]),
            "rationale": str(r["design_rationale"]),
        })
    assert len(leads) == 48
    return leads


PLATES_V10 = [
    ("XXIX",  "Campaign #5 RSA",  "Integer Factorization & RSA Cryptanalysis: 9 Lean 4 Theorems (170/170), 5/5 Weak-Key & 64→144b MPQS", "math_frontier/campaign5_rsa_factorization_v10.png", "figures/campaign5_rsa_factorization_v10.png", "Math"),
    ("XXVIII","Pure Math Wave 16","Classical Ramsey/vdW in Lean 4 (R(4,5)>24, W(2;4)>34), 5.0B Erdős–Straus & 10.08M Conway 99", "math_frontier/math_frontier_wave16_v10.png", "figures/math_frontier_wave16_v10.png", "Math"),
    ("XXVII", "KRAS Oral CRO",    "KRAS G12D Convergent 4-LLS Retrosynthesis (17/17 ΔAtom=0, Meso [3.1.1]) & Live PubChem CRO Specs", "kras_g12d_discovery/retrosynthesis_cro_v10/kras_g12d_retrosynthesis_and_cro_v10.png", "figures/kras_g12d_retrosynthesis_and_cro_v10.png", "KRAS"),
    ("XXVI",  "Target Axis #6",   "Human USP1–UAF1 BRCA/HRD Synthetic Lethality (N=711, 5 Trials, 9DI1/8A9K/9EBS & 8 0-Ro5 Leads)", "usp1_discovery/figures/usp1_synthetic_lethality_v10.png", "figures/usp1_synthetic_lethality_v10.png", "USP1"),
] + v9.PLATES_V9


def render_studio_v10_html(leads: list[dict], absolute_uris: bool) -> str:
    h = v9.render_studio_v9_html(leads, absolute_uris=absolute_uris)

    plates = []
    for num, tag, title, abs_rel, share_rel, cat in PLATES_V10:
        src = (ROOT / abs_rel).as_uri() if absolute_uris else share_rel
        plates.append({"num": num, "tag": tag, "title": title, "src": src, "cat": cat})

    pdf_v9 = (ROOT / "editorial_publish" / "NorthStar_Math_Science_Sprint_V9_Preprint_20261221.pdf").as_uri() if absolute_uris else "NorthStar_Math_Science_Sprint_V9_Preprint_20261221.pdf"
    pdf_v10 = (ROOT / "editorial_publish" / "NorthStar_Math_Science_Sprint_V10_Preprint_20261221.pdf").as_uri() if absolute_uris else "NorthStar_Math_Science_Sprint_V10_Preprint_20261221.pdf"

    h = h.replace(pdf_v9, pdf_v10)
    h = h.replace("Research Observatory v9", "Research Observatory v10")
    h = h.replace(
        "Sprint v9 · Formal Math 151/151 × 5-Axis Drug Discovery (40 Leads) × CRO Wet-Lab Ready",
        "Sprint v10 · Formal Math 170/170 + RSA Lab × 6-Axis Drug Discovery (48 Leads) × Oral CRO",
    )
    h = h.replace("40-Lead Explorer", "48-Lead Explorer")
    h = h.replace("24 Retina Plates", "28 Retina Plates")
    h = h.replace("151-Theorem Kernel", "170-Theorem Kernel")
    h = h.replace("Preprint PDF v2.6", "Preprint PDF v2.7")
    h = h.replace("Verified Release v2.7.0", "Verified Release v2.8.0")
    h = h.replace("Across Five Human Targets", "Across Six Human Targets")
    h = h.replace("151 Lean 4 v4.37.1 kernel-audited", "170 Lean 4 v4.37.1 kernel-audited")
    h = h.replace(
        "Collatz Mod-2²² (4.194M), 2.5B Erdős–Straus, Frankl <em>n</em>=6–8",
        "Ramsey/vdW, 5.0B Erdős–Straus, 10.08M Conway 99 &amp; RSA Cryptanalysis",
    )
    h = h.replace(
        "across <strong>KEAP1</strong>, <strong>STING1</strong>, <strong>PRMT5·MTA</strong>, <strong>WRN</strong>, and <strong>KRAS G12D</strong>",
        "across <strong>KEAP1</strong>, <strong>STING1</strong>, <strong>PRMT5·MTA</strong>, <strong>WRN</strong>, <strong>KRAS G12D</strong>, and <strong>USP1</strong>",
    )
    h = h.replace("151 / 151", "170 / 170")
    h = h.replace("83 zero-axiom · 114 jobs", "90 zero-axiom · 122 jobs")
    h = h.replace("3,600", "4,311")
    h = h.replace("KEAP1 · STING1 · PRMT5 · WRN · KRAS", "KEAP1 · STING1 · PRMT5 · WRN · KRAS · USP1")
    h = h.replace("40 / 40", "48 / 48")
    h = h.replace("40 Novel Prospective Leads Across KEAP1, STING1, PRMT5·MTA, WRN &amp; KRAS G12D", "48 Novel Prospective Leads Across KEAP1, STING1, PRMT5·MTA, WRN, KRAS G12D &amp; USP1")
    h = h.replace("All 40 Leads", "All 48 Leads")
    h = h.replace(
        "<button class=\"filter-pill\" onclick=\"filterAxis('KRAS', this)\">KRAS G12D (8)</button>",
        "<button class=\"filter-pill\" onclick=\"filterAxis('KRAS', this)\">KRAS G12D (8)</button>\n      <button class=\"filter-pill\" onclick=\"filterAxis('USP1', this)\">USP1 (8)</button>",
    )
    h = h.replace(
        "<button class=\"sb-btn\" onclick=\"selectAxis('KRAS', this)\">KRAS G12D</button>",
        "<button class=\"sb-btn\" onclick=\"selectAxis('KRAS', this)\">KRAS G12D</button>\n            <button class=\"sb-btn\" onclick=\"selectAxis('USP1', this)\">USP1</button>",
    )
    h = h.replace("Complete 24-Plate Research Atlas (Plates I–XXI &amp; XXIII–XXV)", "Complete 28-Plate Research Atlas (Plates I–XXI &amp; XXIII–XXIX)")
    h = h.replace("All 24</button>", "All 28</button>")
    h = h.replace("Pure Math (8)", "Pure Math (10)")
    h = h.replace("KRAS (1)", "KRAS (2)")
    h = h.replace(
        "<button class=\"filter-pill\" onclick=\"filterPlates('KRAS', this)\">KRAS (2)</button>",
        "<button class=\"filter-pill\" onclick=\"filterPlates('KRAS', this)\">KRAS (2)</button>\n        <button class=\"filter-pill\" onclick=\"filterPlates('USP1', this)\">USP1 (1)</button>",
    )

    h = h.replace("Wave 15", "Wave 16 + Campaign #5")
    h = h.replace("114/114 Lake Build Jobs", "122/122 Lake Build Jobs")
    h = h.replace("pytest 9/9 PASS", "pytest 11/11 PASS")
    h = h.replace("SHA-256: 21b5f25a8c820be1", "SHA-256: 512036f84345f7f0")
    h = h.replace("151 TOTAL · 83 ZERO-AXIOM", "170 TOTAL · 90 ZERO-AXIOM")
    h = h.replace(
        "Erdős–Straus Exact 2.5×10⁹ (2.5 BILLION) Scan</span><span class=\"thm-stat mono\" style=\"color:#00F5A0\">842,793 / 842,793 · 0 Failures",
        "Erdős–Straus Exact 5.0×10⁹ (5.0 BILLION) Scan</span><span class=\"thm-stat mono\" style=\"color:#00F5A0\">1,631,437 / 1,631,437 · 0 Failures",
    )
    h = h.replace("pytest 9 / 9 PASS (9.93 s)", "pytest 11 / 11 PASS (0.12 s · +RSA Lab)")
    h = h.replace("STUDIO V9 · 2026-12-21", "STUDIO V10 · 2026-12-21")
    h = h.replace("7GQU/8PFO/7RPZ/8TXE/8AZR", "7GQU/8PFO/7RPZ/8TXE/8AZR/9DI1/8A9K/9EBS")

    # Add USP1 badge color & USP1 switchboard data & 28-plate JSON
    h = h.replace(
        ".ax-KRAS { background: rgba(255,59,127,0.22); color: #FF7AA8; border: 1px solid #FF3B7F; }",
        ".ax-KRAS { background: rgba(255,59,127,0.22); color: #FF7AA8; border: 1px solid #FF3B7F; }\n  .ax-USP1 { background: rgba(56,189,248,0.22); color: #7DD3FC; border: 1px solid #38BDF8; }",
    )
    h = h.replace(
        "const axCls = l.axis === 'KEAP1' ? 'ax-KEAP1' : (l.axis === 'STING1' ? 'ax-STING1' : (l.axis === 'WRN' ? 'ax-WRN' : (l.axis === 'KRAS' ? 'ax-KRAS' : 'ax-PRMT5')));",
        "const axCls = l.axis === 'KEAP1' ? 'ax-KEAP1' : (l.axis === 'STING1' ? 'ax-STING1' : (l.axis === 'WRN' ? 'ax-WRN' : (l.axis === 'KRAS' ? 'ax-KRAS' : (l.axis === 'USP1' ? 'ax-USP1' : 'ax-PRMT5'))));",
    )
    h = re.sub(r"const PLATES = \[.*?\];", lambda _: f"const PLATES = {json.dumps(plates)};", h, count=1)

    usp1_sb = """  KRAS: {
    rows: [
      ["ChEMBL_37 & Open Targets", "CHEMBL2189121 · ENSG00000133703 · N = 760 (83% G12D)"],
      ["0%-Overlap Scaffold QSAR", "Comb SVR Test R² = 0.642 (r = 0.804) · Ens CV Q² = 0.764"],
      ["Hussain–Rea MMPA / SALI", "9,037 MMPs · 10,797 cliffs (Max 60.5 · 8,147× jump)"],
      ["ClinicalTrials.gov Pipeline", "121 trials · 29,648 pts · 17 Ph3 (MRTX1133 IV Term.)"],
      ["Switch-II Co-Crystals", "7RPZ (1.30 Å Asp12 2.70 Å), 8TXE (1.35 Å), 8AZR (1.60 Å)"],
      ["4-LLS Oral CRO & Meso Catch", "17/17 ΔAtom=0 (52–56% yld) · KRAS-03/05 meso achiral · 7/8 Comm."]
    ],
    foot: "RDKit rdCIPLabeler proved KRAS-03/05 are meso achiral (0 chiral SFC!); all 4 top oral leads assemble in 4 LLS from 7/8 commodity PubChem blocks (0 dead ends)."
  },
  USP1: {
    rows: [
      ["ChEMBL_37 & Open Targets", "CHEMBL1795087+3430885 · ENSG00000162607 · N = 711 (323 scaf)"],
      ["0%-Overlap Scaffold QSAR", "Comb SVR Test R² = 0.592 · Top-3 Ens Test R² = 0.570 (r = 0.764)"],
      ["Hussain–Rea MMPA / SALI", "18,768 MMPs · 152 cliffs (Max 15.27) · Ph→3-Pyr +0.85 LipE"],
      ["ClinicalTrials.gov BRCA/HRD", "5 trials · 808 pts (XL309 429; TNG348 Term. Safety/DILI N=7)"],
      ["Cryo-EM Allosteric Pocket", "9DI1 (2.70 Å KSQ-4279), 8A9K (ML323), 9EBS (Cys90 11.6–12.7 Å)"],
      ["8 Novel 0-Ro5 DILI-Safe Leads", "MW 425–493 Da · LipE up to 5.35 · QED 0.60 · 0 imine/CF3CH2"]
    ],
    foot: "All top-10 ChEMBL_37 USP1 inhibitors violate Ro5 (1–2 viol); NSP-USP1-01..08 drop into strict 0-Ro5 space with MMPA 3-pyridyl/triazole swaps eliminating TNG348's purin-8-imine DILI risk."
  }"""
    h = h.replace("""  KRAS: {
    rows: [
      ["ChEMBL_37 & Open Targets", "CHEMBL2189121 · ENSG00000133703 · N = 760 (83% G12D)"],
      ["0%-Overlap Scaffold QSAR", "Comb SVR Test R² = 0.642 (r = 0.804) · Ens CV Q² = 0.764"],
      ["Hussain–Rea MMPA / SALI", "9,037 MMPs · 10,797 cliffs (Max 60.5 · 8,147× jump)"],
      ["ClinicalTrials.gov Pipeline", "121 trials · 29,648 pts · 17 Ph3 (MRTX1133 IV Term.)"],
      ["Switch-II Co-Crystals", "7RPZ (1.30 Å Asp12 2.70 Å), 8TXE (1.35 Å), 8AZR (1.60 Å)"],
      ["8 Oral 0-Ro5 Leads (0/0/0)", "MW 473.6–493.5 Da (-107 to -127 Da vs MRTX1133 600.6)"]
    ],
    foot: "gnomAD LOEUF 0.226 (pLI 0.9998) motivates allele-selective G12D targeting; all 8 NSP-KRAS leads remove MRTX1133's Brenk alkyne & cut >107 Da into strict 0-Ro5 oral space."
  }""", usp1_sb)
    return h


def main() -> None:
    leads = load_all_48_leads_v10()
    html_abs = render_studio_v10_html(leads, absolute_uris=True)
    html_rel = render_studio_v10_html(leads, absolute_uris=False)

    out_root = ROOT / "NORTHSTAR_MATH_SCIENCE_STUDIO_V10.html"
    out_share = SHARE / "NORTHSTAR_MATH_SCIENCE_STUDIO_V10.html"
    out_root.write_text(html_abs, encoding="utf-8")
    out_share.write_text(html_rel, encoding="utf-8")
    print(f"WROTE STUDIO V10: {out_root} ({out_root.stat().st_size:,} B) & {out_share}", flush=True)

    if DESKTOP_STUDIOS.exists() and DESKTOP_STUDIOS.is_dir():
        out_desk = DESKTOP_STUDIOS / "NORTHSTAR_MATH_SCIENCE_STUDIO_V10.html"
        shutil.copy2(out_root, out_desk)
        print(f"MIRRORED STUDIO V10 -> {out_desk}", flush=True)

    chrome_exe = Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe")
    with sync_playwright() as p:
        launch_kwargs = {"headless": True}
        if chrome_exe.exists():
            launch_kwargs["executable_path"] = str(chrome_exe)
        browser = p.chromium.launch(**launch_kwargs)
        try:
            ctx = browser.new_context(viewport={"width": 1600, "height": 1000}, device_scale_factor=2)
            page = ctx.new_page()
            errs = []
            page.on("pageerror", lambda e: errs.append(str(e)))
            page.goto(out_root.as_uri(), wait_until="load")
            page.wait_for_timeout(500)
            page.evaluate("() => window.scrollTo(0, document.body.scrollHeight)")
            page.wait_for_timeout(900)
            page.evaluate("() => window.scrollTo(0, 0)")
            page.wait_for_timeout(300)
            stats = page.evaluate("""() => ({
                rows: document.querySelectorAll('#lead-tbody tr').length,
                imgs: Array.from(document.querySelectorAll('#plate-mosaic img')).map(i => ({w: i.naturalWidth, ok: i.complete && i.naturalWidth > 0}))
            })""")
            assert not errs, f"JS errors in Studio v10: {errs}"
            assert stats["rows"] == 48, f"Expected 48 lead rows, got {stats['rows']}"
            assert len(stats["imgs"]) == 28 and all(i["ok"] and i["w"] == 3600 for i in stats["imgs"]), f"Plate img failure: {stats['imgs']}"
            page.screenshot(path=str(QC_SHOT), full_page=False)
            print(f"STUDIO V10 PLAYWRIGHT QC PASSED: 48 lead rows, 28/28 3600px plates loaded, 0 JS errors -> {QC_SHOT}", flush=True)
        finally:
            browser.close()


if __name__ == "__main__":
    main()
