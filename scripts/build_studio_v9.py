r"""NorthStar Math & Science Research Observatory — Interactive Studio v9 Builder
Upgrades Studio v8 (Rule 69 Obsidian + Rainbow-Anodized Titanium Observatory) to Sprint v9:
  - 5-Axis Interactive Target Switchboard (STING1 / KEAP1 / PRMT5·MTA / WRN / KRAS G12D)
  - 40-Lead Cross-Target Collector Ledger & Live Inspector (all 40 novel 0/0/0 PAINS/Brenk/NIH leads)
  - Complete 24-Plate (Plates I–XXI + XXIII–XXV) 3600px 2x Retina Observatory Gallery + Lightbox
    (including 7-Champion Wet-Lab CRO Dossier Plate XXIII, KRAS G12D Plate XXIV & Wave 15 Math Plate XXV)
  - Pure Mathematics Wave 15 151/151 Lean 4 Kernel Ledger (83 zero-axiom, 114/114 lake jobs,
    Collatz Mod-2^22 97.7774%, 2.5B Erdos-Straus 842,793/842,793, Frankl n=8 193/255, pytest 9/9)
Outputs:
  1. F:\NORTHSTAR_OS\Projects\NSP_MATH_SCIENCE_SPRINT_V2_20261219\NORTHSTAR_MATH_SCIENCE_STUDIO_V9.html
  2. C:\Users\andre\Desktop\NORTHSTAR_COMMAND_CENTER\01_STUDIOS_AND_CONSOLES\NORTHSTAR_MATH_SCIENCE_STUDIO_V9.html
  3. F:\NORTHSTAR_OS\Projects\NSP_MATH_SCIENCE_SPRINT_V2_20261219\SHARE_PACK_V2\NORTHSTAR_MATH_SCIENCE_STUDIO_V9.html
  4. Playwright 2x visual QC screenshot verifying 40 lead rows, 24/24 3600px plates, 0 JS errors.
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
QC_SHOT = ROOT / "_editorial_svg_stage" / "studio_v9_qc.png"

sys.path.insert(0, str(ROOT))
import build_studio_v8 as v8


def load_all_40_leads_v9() -> list[dict]:
    leads = v8.load_all_32_leads_v8()
    k_df = pd.read_csv(ROOT / "kras_g12d_discovery" / "data" / "nsp_kras_prospective_leads.csv")
    for _, r in k_df.iterrows():
        leads.append({
            "id": str(r["lead_id"]),
            "axis": "KRAS",
            "series": str(r["series"]),
            "pAct": round(float(r["pred_pActivity_TierA"]), 3),
            "ic50_nM": round(float(r["pred_IC50_nM"]), 1),
            "lipE": round(float(r["LipE_pred"]), 2),
            "qed": round(float(r["QED"]), 3),
            "sa": round(float(r["SA_Score"]), 2),
            "mpo": round(float(r["CNS_MPO"]), 2),
            "mw": round(float(r["MW"]), 1),
            "clogp": round(float(r["cLogP"]), 2),
            "ro5": int(r["Lipinski_Violations"]),
            "tan": round(float(r["NN_Tanimoto"]), 2),
            "mmgbsa": None,
            "validation": f"7RPZ 0-Ro5 ({int(round(float(r['delta_MW_vs_MRTX1133'])))} Da)",
            "smiles": str(r["canonical_smiles"]),
            "rationale": str(r["rationale"]),
        })
    assert len(leads) == 40
    return leads


PLATES_V9 = [
    ("XXV",   "Pure Math Wave 15", "Collatz Mod-4,194,304 (2²² = 97.78%), 151/151 Lean 4, 2.5B Erdős–Straus & Frankl n=6–8", "math_frontier/math_frontier_wave15_v9.png", "figures/math_frontier_wave15_v9.png", "Math"),
    ("XXIV",  "Target Axis #5",    "Human KRAS G12D / Switch-II Pocket (N=760, 121 Trials, 7RPZ/8TXE/8AZR & 8 Oral 0-Ro5 Leads)", "kras_g12d_discovery/figures/kras_g12d_discovery_v9.png", "figures/kras_g12d_discovery_v9.png", "KRAS"),
    ("XXIII", "Wet-Lab CRO Ready", "7-Champion Wet-Lab CRO Dossier: 33/33 Live PubChem Sourcing, RDKit HRMS/NMR & Assay Cascade", "sprint_v9_10ns_md_and_cro/wetlab_cro_readiness_dossier_v9.png", "figures/wetlab_cro_readiness_dossier_v9.png", "MD"),
] + v8.PLATES_V8


def render_studio_v9_html(leads: list[dict], absolute_uris: bool) -> str:
    h = v8.render_studio_v8_html(leads, absolute_uris=absolute_uris)

    plates = []
    for num, tag, title, abs_rel, share_rel, cat in PLATES_V9:
        src = (ROOT / abs_rel).as_uri() if absolute_uris else share_rel
        plates.append({"num": num, "tag": tag, "title": title, "src": src, "cat": cat})

    pdf_v8 = (ROOT / "editorial_publish" / "NorthStar_Math_Science_Sprint_V8_Preprint_20261220.pdf").as_uri() if absolute_uris else "NorthStar_Math_Science_Sprint_V8_Preprint_20261220.pdf"
    pdf_v9 = (ROOT / "editorial_publish" / "NorthStar_Math_Science_Sprint_V9_Preprint_20261221.pdf").as_uri() if absolute_uris else "NorthStar_Math_Science_Sprint_V9_Preprint_20261221.pdf"

    h = h.replace(pdf_v8, pdf_v9)
    h = h.replace("Research Observatory v8", "Research Observatory v9")
    h = h.replace(
        "Sprint v8 · Formal Math 141/141 × 4-Axis Drug Discovery × 7-Champion 7.0 ns MD",
        "Sprint v9 · Formal Math 151/151 × 5-Axis Drug Discovery (40 Leads) × CRO Wet-Lab Ready",
    )
    h = h.replace("32-Lead Explorer", "40-Lead Explorer")
    h = h.replace("21 Retina Plates", "24 Retina Plates")
    h = h.replace("141-Theorem Kernel", "151-Theorem Kernel")
    h = h.replace("Preprint PDF v2.5", "Preprint PDF v2.6")
    h = h.replace("Verified Release v2.6.0", "Verified Release v2.7.0")
    h = h.replace("Across Four Human Targets", "Across Five Human Targets")
    h = h.replace("141 Lean 4 v4.37.1 kernel-audited", "151 Lean 4 v4.37.1 kernel-audited")
    h = h.replace(
        "Collatz Mod-2²⁰ (1.048M), Frankl <em>n</em>=8 &gt;75%, 10⁹ Erdős–Straus",
        "Collatz Mod-2²² (4.194M), 2.5B Erdős–Straus, Frankl <em>n</em>=6–8",
    )
    h = h.replace(
        "across <strong>KEAP1</strong>, <strong>STING1</strong>, <strong>PRMT5·MTA</strong>, and <strong>WRN</strong>",
        "across <strong>KEAP1</strong>, <strong>STING1</strong>, <strong>PRMT5·MTA</strong>, <strong>WRN</strong>, and <strong>KRAS G12D</strong>",
    )
    h = h.replace("141 / 141", "151 / 151")
    h = h.replace("80 zero-axiom · 0 sorry", "83 zero-axiom · 114 jobs")
    h = h.replace("2,840", "3,600")
    h = h.replace("KEAP1 · STING1 · PRMT5 · WRN", "KEAP1 · STING1 · PRMT5 · WRN · KRAS")
    h = h.replace("32 / 32", "40 / 40")
    h = h.replace("32 Novel Prospective Leads Across KEAP1, STING1, PRMT5·MTA &amp; WRN", "40 Novel Prospective Leads Across KEAP1, STING1, PRMT5·MTA, WRN &amp; KRAS G12D")
    h = h.replace("All 32 Leads", "All 40 Leads")
    h = h.replace(
        "<button class=\"filter-pill\" onclick=\"filterAxis('WRN', this)\">WRN (8)</button>",
        "<button class=\"filter-pill\" onclick=\"filterAxis('WRN', this)\">WRN (8)</button>\n      <button class=\"filter-pill\" onclick=\"filterAxis('KRAS', this)\">KRAS G12D (8)</button>",
    )
    h = h.replace(
        "<button class=\"sb-btn\" onclick=\"selectAxis('WRN', this)\">WRN</button>",
        "<button class=\"sb-btn\" onclick=\"selectAxis('WRN', this)\">WRN</button>\n            <button class=\"sb-btn\" onclick=\"selectAxis('KRAS', this)\">KRAS G12D</button>",
    )
    h = h.replace("Complete 21-Plate Research Atlas (Plates I–XXI)", "Complete 24-Plate Research Atlas (Plates I–XXI &amp; XXIII–XXV)")
    h = h.replace("All 21</button>", "All 24</button>")
    h = h.replace("Pure Math (7)", "Pure Math (8)")
    h = h.replace("1.0 ns / 3D MD (4)", "MD &amp; CRO (5)")
    h = h.replace(
        "<button class=\"filter-pill\" onclick=\"filterPlates('WRN', this)\">WRN (2)</button>",
        "<button class=\"filter-pill\" onclick=\"filterPlates('WRN', this)\">WRN (2)</button>\n        <button class=\"filter-pill\" onclick=\"filterPlates('KRAS', this)\">KRAS (1)</button>",
    )

    h = h.replace("Wave 14", "Wave 15")
    h = h.replace("54/54 Lake Build Jobs", "114/114 Lake Build Jobs")
    h = h.replace("pytest 8/8 PASS", "pytest 9/9 PASS")
    h = h.replace("SHA-256: e53a9c320ec635994afbe0ad2f1296bc", "SHA-256: 21b5f25a8c820be1")
    h = h.replace("141 TOTAL · 80 ZERO-AXIOM", "151 TOTAL · 83 ZERO-AXIOM")
    h = h.replace(
        "collatz_mod1048576_drop_count_verified</span><span class=\"thm-stat mono\">1,021,248 / 1,048,576 (97.3938%) · 0 AXIOMS",
        "collatz_mod4194304_drop_count_verified</span><span class=\"thm-stat mono\">4,101,082 / 4,194,304 (97.7774%) · 0 AXIOMS",
    )
    h = h.replace(
        "collatz_mod1048576_universal_drop</span><span class=\"thm-stat mono\">∀ n ≥ 1,048,576 · ≤ 20 steps (10 shards)",
        "collatz_mod4194304_universal_drop</span><span class=\"thm-stat mono\">∀ n ≥ 4,194,304 · ≤ 22 steps (32 shards)",
    )
    h = h.replace("192 / 255 INFEASIBLE (75.29% · Solid 86..256)", "193 / 255 INFEASIBLE (75.69% · 2..12 &amp; 86..256)")
    h = h.replace(
        "Erdős–Straus Exact 10⁹ (ONE BILLION) Scan</span><span class=\"thm-stat mono\" style=\"color:#00F5A0\">352,610 / 352,610 · 0 Failures",
        "Erdős–Straus Exact 2.5×10⁹ (2.5 BILLION) Scan</span><span class=\"thm-stat mono\" style=\"color:#00F5A0\">842,793 / 842,793 · 0 Failures",
    )
    h = h.replace("pytest 8 / 8 PASS (0.74 s)", "pytest 9 / 9 PASS (9.93 s)")
    h = h.replace("STUDIO V8 · 2026-12-21", "STUDIO V9 · 2026-12-21")
    h = h.replace("7GQU/8PFO", "7GQU/8PFO/7RPZ/8TXE/8AZR")

    # Add KRAS badge color & KRAS switchboard data & 24-plate JSON
    h = h.replace(
        ".ax-WRN { background: rgba(168,85,247,0.24); color: #D8B4FE; border: 1px solid #A855F7; }",
        ".ax-WRN { background: rgba(168,85,247,0.24); color: #D8B4FE; border: 1px solid #A855F7; }\n  .ax-KRAS { background: rgba(255,59,127,0.22); color: #FF7AA8; border: 1px solid #FF3B7F; }",
    )
    h = h.replace(
        "const axCls = l.axis === 'KEAP1' ? 'ax-KEAP1' : (l.axis === 'STING1' ? 'ax-STING1' : (l.axis === 'WRN' ? 'ax-WRN' : 'ax-PRMT5'));",
        "const axCls = l.axis === 'KEAP1' ? 'ax-KEAP1' : (l.axis === 'STING1' ? 'ax-STING1' : (l.axis === 'WRN' ? 'ax-WRN' : (l.axis === 'KRAS' ? 'ax-KRAS' : 'ax-PRMT5')));",
    )
    h = re.sub(r"const PLATES = \[.*?\];", lambda _: f"const PLATES = {json.dumps(plates)};", h, count=1)

    kras_sb = """  WRN: {
    rows: [
      ["ChEMBL_37 & Open Targets", "CHEMBL2146312 · ENSG00000165392 · N = 149"],
      ["0%-Overlap Scaffold QSAR", "Top-3 Tier A Ens. Test R² = 0.582 (ρ = 0.720)"],
      ["Hussain–Rea MMPA / SALI", "1,061 MMPs · 2,008 cliffs (Max 42.5 · 1,540×)"],
      ["ClinicalTrials.gov MSI-H", "7/7 (100%) MSI-H trials · 983 pts · 6 assets"],
      ["2024 Flagship Co-Crystals", "7GQU (1.54 Å Cys727 1.82 Å) & 8PFO (HRO761)"],
      ["8PFO 1.0 ns MD & MM/GBSA", "WRN-06 0.85 Å (-54.7 · 95% Arg854 H₂O) · -02 1.89 Å"]
    ],
    foot: "NSP-WRN-06 beats clinical HRO761 in LE (-1.608 vs -1.603 kcal/mol/HA), cuts -203 Da (702→499), boosts ESOL 24.5×, locks 0.85 Å in 1.0 ns TIP3P MD & synthesizes in 3 LLS (61.3%)."
  },
  KRAS: {
    rows: [
      ["ChEMBL_37 & Open Targets", "CHEMBL2189121 · ENSG00000133703 · N = 760 (83% G12D)"],
      ["0%-Overlap Scaffold QSAR", "Comb SVR Test R² = 0.642 (r = 0.804) · Ens CV Q² = 0.764"],
      ["Hussain–Rea MMPA / SALI", "9,037 MMPs · 10,797 cliffs (Max 60.5 · 8,147× jump)"],
      ["ClinicalTrials.gov Pipeline", "121 trials · 29,648 pts · 17 Ph3 (MRTX1133 IV Term.)"],
      ["Switch-II Co-Crystals", "7RPZ (1.30 Å Asp12 2.70 Å), 8TXE (1.35 Å), 8AZR (1.60 Å)"],
      ["8 Oral 0-Ro5 Leads (0/0/0)", "MW 473.6–493.5 Da (-107 to -127 Da vs MRTX1133 600.6)"]
    ],
    foot: "gnomAD LOEUF 0.226 (pLI 0.9998) motivates allele-selective G12D targeting; all 8 NSP-KRAS leads remove MRTX1133's Brenk alkyne & cut >107 Da into strict 0-Ro5 oral space."
  }"""
    h = h.replace("""  WRN: {
    rows: [
      ["ChEMBL_37 & Open Targets", "CHEMBL2146312 · ENSG00000165392 · N = 149"],
      ["0%-Overlap Scaffold QSAR", "Top-3 Tier A Ens. Test R² = 0.582 (ρ = 0.720)"],
      ["Hussain–Rea MMPA / SALI", "1,061 MMPs · 2,008 cliffs (Max 42.5 · 1,540×)"],
      ["ClinicalTrials.gov MSI-H", "7/7 (100%) MSI-H trials · 983 pts · 6 assets"],
      ["2024 Flagship Co-Crystals", "7GQU (1.54 Å Cys727 1.82 Å) & 8PFO (HRO761)"],
      ["8PFO 1.0 ns MD & MM/GBSA", "WRN-06 0.85 Å (-54.7 · 95% Arg854 H₂O) · -02 1.89 Å"]
    ],
    foot: "NSP-WRN-06 beats clinical HRO761 in LE (-1.608 vs -1.603 kcal/mol/HA), cuts -203 Da (702→499), boosts ESOL 24.5×, locks 0.85 Å in 1.0 ns TIP3P MD & synthesizes in 3 LLS (61.3%)."
  }""", kras_sb)
    return h


def main() -> None:
    leads = load_all_40_leads_v9()
    html_abs = render_studio_v9_html(leads, absolute_uris=True)
    html_rel = render_studio_v9_html(leads, absolute_uris=False)

    out_root = ROOT / "NORTHSTAR_MATH_SCIENCE_STUDIO_V9.html"
    out_share = SHARE / "NORTHSTAR_MATH_SCIENCE_STUDIO_V9.html"
    out_root.write_text(html_abs, encoding="utf-8")
    out_share.write_text(html_rel, encoding="utf-8")
    print(f"WROTE STUDIO V9: {out_root} ({out_root.stat().st_size:,} B) & {out_share}")

    if DESKTOP_STUDIOS.exists() and DESKTOP_STUDIOS.is_dir():
        out_desk = DESKTOP_STUDIOS / "NORTHSTAR_MATH_SCIENCE_STUDIO_V9.html"
        shutil.copy2(out_root, out_desk)
        print(f"MIRRORED STUDIO V9 -> {out_desk}")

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
            page.wait_for_timeout(800)
            page.evaluate("() => window.scrollTo(0, 0)")
            page.wait_for_timeout(300)
            stats = page.evaluate("""() => ({
                rows: document.querySelectorAll('#lead-tbody tr').length,
                imgs: Array.from(document.querySelectorAll('#plate-mosaic img')).map(i => ({w: i.naturalWidth, ok: i.complete && i.naturalWidth > 0}))
            })""")
            assert not errs, f"JS errors in Studio v9: {errs}"
            assert stats["rows"] == 40, f"Expected 40 lead rows, got {stats['rows']}"
            assert len(stats["imgs"]) == 24 and all(i["ok"] and i["w"] == 3600 for i in stats["imgs"]), f"Plate img failure: {stats['imgs']}"
            page.screenshot(path=str(QC_SHOT), full_page=False)
            print(f"STUDIO V9 PLAYWRIGHT QC PASSED: 40 lead rows, 24/24 3600px plates loaded, 0 JS errors -> {QC_SHOT}")
        finally:
            browser.close()


if __name__ == "__main__":
    main()
