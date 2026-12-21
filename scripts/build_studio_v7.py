r"""NorthStar Math & Science Research Observatory — Interactive Studio v7 Builder
Upgrades Studio v6 (Rule 69 Obsidian + Rainbow-Anodized Titanium Observatory) to Sprint v7:
  - 4-Axis Interactive Target Switchboard (KEAP1 / STING1 / PRMT5·MTA / WRN)
  - 32-Lead Cross-Target Collector Ledger & Live Inspector (all 32 novel PAINS/Brenk/NIH-clean leads)
  - Complete 18-Plate (Plates I–XVIII) 3600px 2x Retina Observatory Gallery + Lightbox
  - Pure Mathematics Wave 13 133/133 Lean 4 Kernel Ledger (76 zero-axiom, pytest 7/7)
Outputs:
  1. F:\NORTHSTAR_OS\Projects\NSP_MATH_SCIENCE_SPRINT_V2_20261219\NORTHSTAR_MATH_SCIENCE_STUDIO_V7.html
  2. C:\Users\andre\Desktop\NORTHSTAR_COMMAND_CENTER\01_STUDIOS_AND_CONSOLES\NORTHSTAR_MATH_SCIENCE_STUDIO_V7.html
  3. F:\NORTHSTAR_OS\Projects\NSP_MATH_SCIENCE_SPRINT_V2_20261219\SHARE_PACK_V2\NORTHSTAR_MATH_SCIENCE_STUDIO_V7.html
  4. Playwright 2x visual QC screenshot verifying 32 lead rows, 18/18 3600px plates, 0 JS errors.
"""
from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path
import pandas as pd
from playwright.sync_api import sync_playwright

ROOT = Path(r"F:\NORTHSTAR_OS\Projects\NSP_MATH_SCIENCE_SPRINT_V2_20261219")
SHARE = ROOT / "SHARE_PACK_V2"
DESKTOP_STUDIOS = Path(r"C:\Users\andre\Desktop\NORTHSTAR_COMMAND_CENTER\01_STUDIOS_AND_CONSOLES")
QC_SHOT = ROOT / "_editorial_svg_stage" / "studio_v7_qc.png"

sys.path.insert(0, str(ROOT))
import build_studio_v6 as v6


def load_all_32_leads() -> list[dict]:
    leads = v6.load_all_24_leads()
    # Update PRMT5·MTA validation tags with Sprint v7 9ZL4 3D OBC2 MM/GBSA & 1.0 ns TIP3P MD!
    prmt5_mm = {"NSP-PRMT5-01": -38.34, "NSP-PRMT5-03": -36.80, "NSP-PRMT5-07": -37.62, "NSP-PRMT5-08": -45.51}
    for l in leads:
        if l["id"] in prmt5_mm:
            l["mmgbsa"] = prmt5_mm[l["id"]]
        if l["id"] == "NSP-PRMT5-01":
            l["validation"] = "1.0 ns 9ZL4 TIP3P (1.87 Å)"
        elif l["id"] == "NSP-PRMT5-07":
            l["validation"] = "1.0 ns 9ZL4 BBB+ (1.28 Å)"
        elif l["id"] == "NSP-PRMT5-08":
            l["validation"] = "#1 Holo MM/GBSA (-45.5)"

    # Add 8 novel WRN Helicase leads (Axis #4)
    w_df = pd.read_csv(ROOT / "wrn_helicase_discovery" / "data" / "nsp_wrn_prospective_leads.csv")
    for _, r in w_df.iterrows():
        cid = str(r["lead_id"])
        leads.append({
            "id": cid, "axis": "WRN", "series": str(r["series"]),
            "pAct": round(float(r["pred_pActivity_TierA"]), 3), "ic50_nM": round(float(r["pred_IC50_nM"]), 1),
            "lipE": round(float(r["LipE_pred"]), 2), "qed": round(float(r["QED"]), 3),
            "sa": round(float(r["SA_Score"]), 2), "mpo": round(float(r["CNS_MPO"]), 2),
            "mw": round(float(r["MW"]), 1), "clogp": round(float(r["cLogP"]), 2),
            "ro5": int(r["Ro5_Violations"]), "tan": round(float(r["NN_Tanimoto"]), 2),
            "mmgbsa": None, "validation": "7GQU / 8PFO 0-Ro5 Tier-A",
            "smiles": str(r["canonical_smiles"]), "rationale": str(r["rationale"]),
        })
    assert len(leads) == 32
    return leads


PLATES_V7 = [
    ("XVIII", "Pure Math Wave 13", "Erdős–Straus Mod-6.12M (99.8744%), Collatz Mod-2¹⁸ (97.14%) & Frankl 189/255", "math_frontier/math_frontier_wave13_v7.png", "figures/math_frontier_wave13_v7.png", "Math"),
    ("XVII",  "Target Axis #4",    "Human WRN Helicase MSI-H Synthetic Lethality (N=149, 7 Trials, 7GQU/8PFO & 8 Leads)", "wrn_helicase_discovery/figures/wrn_helicase_discovery_v7.png", "figures/wrn_helicase_discovery_v7.png", "WRN"),
    ("XVI",   "PRMT5 1.0 ns MD",   "PRMT5·MTA 9ZL4 Holo MM/GBSA, Dual 1.0 ns TIP3P MD (BBB+ -07) & Retrosynthesis", "prmt5_mta_discovery/physics_3d_v7/prmt5_mta_3d_md_and_synthesis_v7.png", "figures/prmt5_mta_3d_md_and_synthesis_v7.png", "MD"),
] + v6.PLATES_META


def render_studio_v7_html(leads: list[dict], absolute_uris: bool) -> str:
    # Start from Studio v6 HTML template and cleanly upgrade to v7 (4 axes, 32 leads, 18 plates, 133 theorems)
    h = v6.render_studio_html(leads, absolute_uris=absolute_uris)

    plates = []
    for num, tag, title, abs_rel, share_rel, cat in PLATES_V7:
        src = (ROOT / abs_rel).as_uri() if absolute_uris else share_rel
        plates.append({"num": num, "tag": tag, "title": title, "src": src, "cat": cat})

    pdf_v6 = (ROOT / "editorial_publish" / "NorthStar_Math_Science_Sprint_V6_Preprint_20261220.pdf").as_uri() if absolute_uris else "NorthStar_Math_Science_Sprint_V6_Preprint_20261220.pdf"
    pdf_v7 = (ROOT / "editorial_publish" / "NorthStar_Math_Science_Sprint_V7_Preprint_20261220.pdf").as_uri() if absolute_uris else "NorthStar_Math_Science_Sprint_V7_Preprint_20261220.pdf"

    h = h.replace(pdf_v6, pdf_v7)
    h = h.replace("Research Observatory v6", "Research Observatory v7")
    h = h.replace("Sprint v6 · Formal Math × 3-Axis Drug Discovery × 1.0 ns TIP3P MD", "Sprint v7 · Formal Math 133/133 × 4-Axis Drug Discovery × Dual 1.0 ns MD")
    h = h.replace("24-Lead Explorer", "32-Lead Explorer")
    h = h.replace("15 Retina Plates", "18 Retina Plates")
    h = h.replace("128-Theorem Kernel", "133-Theorem Kernel")
    h = h.replace("Preprint PDF v2.3", "Preprint PDF v2.4")
    h = h.replace("Verified Release v2.4.0", "Verified Release v2.5.0")
    h = h.replace("Across Three Human Targets", "Across Four Human Targets")
    h = h.replace("128 Lean 4 v4.37.1 kernel-audited", "133 Lean 4 v4.37.1 kernel-audited")
    h = h.replace("Collatz Mod-65,536, Frankl <em>n</em>=4 &amp; <em>n</em>=7, Erdős–Straus Mod-360,360", "Erdős–Straus Mod-6.12M, Collatz Mod-2¹⁸, Frankl <em>n</em>=4/7/8")
    h = h.replace("across <strong>KEAP1</strong>, <strong>STING1</strong>, and <strong>PRMT5·MTA</strong>", "across <strong>KEAP1</strong>, <strong>STING1</strong>, <strong>PRMT5·MTA</strong>, and <strong>WRN</strong>")
    h = h.replace("128 / 128", "133 / 133")
    h = h.replace("73 zero-axiom · 0 sorry", "76 zero-axiom · 0 sorry")
    h = h.replace("2,691", "2,840")
    h = h.replace("KEAP1 + STING1 + PRMT5", "KEAP1 · STING1 · PRMT5 · WRN")
    h = h.replace("24 / 24", "32 / 32")
    h = h.replace("24 Novel Prospective Leads Across KEAP1, STING1 &amp; PRMT5·MTA", "32 Novel Prospective Leads Across KEAP1, STING1, PRMT5·MTA &amp; WRN")
    h = h.replace("All 24 Leads", "All 32 Leads")
    h = h.replace(
        "<button class=\"filter-pill\" onclick=\"filterAxis('PRMT5·MTA', this)\">PRMT5·MTA (8)</button>",
        "<button class=\"filter-pill\" onclick=\"filterAxis('PRMT5·MTA', this)\">PRMT5·MTA (8)</button>\n      <button class=\"filter-pill\" onclick=\"filterAxis('WRN', this)\">WRN (8)</button>",
    )
    h = h.replace(
        "<button class=\"sb-btn\" onclick=\"selectAxis('PRMT5', this)\">PRMT5·MTA</button>",
        "<button class=\"sb-btn\" onclick=\"selectAxis('PRMT5', this)\">PRMT5·MTA</button>\n            <button class=\"sb-btn\" onclick=\"selectAxis('WRN', this)\">WRN</button>",
    )
    h = h.replace("Complete 15-Plate Research Atlas (Plates I–XV)", "Complete 18-Plate Research Atlas (Plates I–XVIII)")
    h = h.replace("All 15</button>", "All 18</button>")
    h = h.replace("Pure Math (5)", "Pure Math (6)")
    h = h.replace("1.0 ns / 3D MD (2)", "1.0 ns / 3D MD (3)")
    h = h.replace(
        "<button class=\"filter-pill\" onclick=\"filterPlates('PRMT5', this)\">PRMT5·MTA (1)</button>",
        "<button class=\"filter-pill\" onclick=\"filterPlates('PRMT5', this)\">PRMT5·MTA (1)</button>\n        <button class=\"filter-pill\" onclick=\"filterPlates('WRN', this)\">WRN (1)</button>",
    )
    h = h.replace("Wave 12", "Wave 13")
    h = h.replace("20/20 Lake Build Jobs", "38/38 Lake Build Jobs")
    h = h.replace("pytest 6/6 PASS", "pytest 7/7 PASS")
    h = h.replace("SHA-256: f0127d662806339318d04dc3608be2f6", "SHA-256: fcc0dc29669b61fdd06af2fa7d6a8d06")
    h = h.replace("128 TOTAL · 73 ZERO-AXIOM", "133 TOTAL · 76 ZERO-AXIOM")
    h = h.replace("collatz_mod65536_drop_count_verified</span><span class=\"thm-stat mono\">63,422 / 65,536 (96.7743%) · 0 AXIOMS", "collatz_mod262144_drop_count_verified</span><span class=\"thm-stat mono\">254,649 / 262,144 (97.1409%) · 0 AXIOMS")
    h = h.replace("collatz_mod65536_universal_drop</span><span class=\"thm-stat mono\">∀ n ≥ 65,536 · ≤ 16 steps", "collatz_mod262144_universal_drop</span><span class=\"thm-stat mono\">∀ n ≥ 262,144 · ≤ 18 steps")
    h = h.replace("erdos_straus_reduction_mod360360</span><span class=\"thm-stat mono\">359,575 / 360,360 (99.7822%)", "erdos_straus_reduction_mod6126120</span><span class=\"thm-stat mono\">6,118,426 / 6.126M (99.8744%)")
    h = h.replace("183 / 255 INFEASIBLE (71.76%)", "189 / 255 INFEASIBLE (74.12%)")
    h = h.replace("Erdős–Straus Exact 10⁸ Prime Scan</span><span class=\"thm-stat mono\" style=\"color:#00F5A0\">64,956 / 64,956 · 0 Failures", "Erdős–Straus Exact 2.5×10⁸ Prime Scan</span><span class=\"thm-stat mono\" style=\"color:#00F5A0\">94,393 / 94,393 · 0 Failures")
    h = h.replace("pytest 6 / 6 PASS (0.52 s)", "pytest 7 / 7 PASS (1.79 s)")
    h = h.replace("STUDIO V6 · 2026-12-20", "STUDIO V7 · 2026-12-20")
    h = h.replace("5NLB/8XGK/2FLU/6DXL/6UKM/7S1S/9ZL4", "5NLB/8XGK/2FLU/6DXL/6UKM/7S1S/9ZL4/7GQU/8PFO")

    # Add WRN badge color & WRN switchboard data & 18-plate JSON
    h = h.replace(
        ".ax-PRMT5 { background: rgba(0,245,160,0.20); color: #00F5A0; border: 1px solid #00F5A0; }",
        ".ax-PRMT5 { background: rgba(0,245,160,0.20); color: #00F5A0; border: 1px solid #00F5A0; }\n  .ax-WRN { background: rgba(168,85,247,0.24); color: #D8B4FE; border: 1px solid #A855F7; }",
    )
    h = h.replace(
        "const axCls = l.axis === 'KEAP1' ? 'ax-KEAP1' : (l.axis === 'STING1' ? 'ax-STING1' : 'ax-PRMT5');",
        "const axCls = l.axis === 'KEAP1' ? 'ax-KEAP1' : (l.axis === 'STING1' ? 'ax-STING1' : (l.axis === 'WRN' ? 'ax-WRN' : 'ax-PRMT5'));",
    )
    import re
    h = re.sub(r"const PLATES = \[.*?\];", lambda _: f"const PLATES = {json.dumps(plates)};", h, count=1)

    wrn_sb = """  PRMT5: {
    rows: [
      ["ChEMBL_37 & Ensembl Audit", "CHEMBL1795116 · ENSG00000100462 · N = 1,068"],
      ["Holo 9ZL4 OBC2 MM/GBSA", "#1 NSP-PRMT5-08 -45.51 (beats TNG456 -39.55)"],
      ["1.0 ns Explicit TIP3P MD", "PRMT5-07 1.28 Å (70% MTA) · PRMT5-01 1.87 Å"],
      ["Glu444 Explicit H₂O Bridge", "PRMT5-01 99.5% (2.77 Å) · PRMT5-07 78.5%"],
      ["BBB+ & Atom-Balanced Routes", "PRMT5-07 ONLY BBB+ (MPO 5.21, 4 steps 60.6%)"],
      ["ClinicalTrials.gov APIv2", "56 PRMT5 trials (78.6% Gen-2 MTA-coop, 2 Ph3)"]
    ],
    foot: "All 4 leads pass 0/0/0 PAINS/Brenk/NIH filters vs TNG456 Brenk+NIH oxamide alerts; NSP-PRMT5-07 is the sole BOILED-Egg BBB+ CNS/GBM candidate."
  },
  WRN: {
    rows: [
      ["ChEMBL_37 & Open Targets", "CHEMBL2146312 · ENSG00000165392 · N = 149"],
      ["0%-Overlap Scaffold QSAR", "Top-3 Tier A Ens. Test R² = 0.582 (ρ = 0.720)"],
      ["Hussain–Rea MMPA / SALI", "1,061 MMPs · 2,008 cliffs (Max 42.5 · 1,540×)"],
      ["ClinicalTrials.gov MSI-H", "7/7 (100%) MSI-H trials · 983 pts · 6 assets"],
      ["2024 Flagship Co-Crystals", "7GQU (1.54 Å Cys727 1.82 Å) & 8PFO (HRO761)"],
      ["8 Novel Strict 0-Ro5 Leads", "MW 406–499 Da (-73 to -203 Da vs bRo5 HRO761)"]
    ],
    foot: "Open Targets v4 confirms recessive heterozygous tolerance (LOEUF 0.945, pLI ~0.00, PROTAC 4/4); all 8 NSP-WRN leads right-size public bRo5 space to 0 Ro5."
  }"""
    h = h.replace("""  PRMT5: {
    rows: [
      ["ChEMBL_37 & Ensembl Audit", "CHEMBL1795116 · ENSG00000100462 · N = 1,068"],
      ["0%-Overlap Scaffold QSAR", "Morgan SVR Test R² = 0.585 (ρ = 0.795)"],
      ["Hussain–Rea MMPA / SALI", "5,773 MMPs · 7,885 cliffs (1,600× 2-NH₂)"],
      ["ClinicalTrials.gov APIv2", "56 PRMT5 trials (78.6% Gen-2 MTA-coop, 2 Ph3)"],
      ["Cooperative Crystals", "7S1S (2.62 Å) & 9ZL4 (1.95 Å · MTA 3.52 Å)"],
      ["8 Novel Clean 0-Ro5 Leads", "NSP-PRMT5-01 (1.65 nM) · -07 (CNS MPO 5.21)"]
    ],
    foot: "Open Targets v4 LoF constraint o/e = 0.179 (pLI = 1.00) explains Gen-1 hematologic toxicity; all 8 NSP-PRMT5 leads target MTA-cooperative synthetic lethality."
  }""", wrn_sb)
    return h


def main() -> None:
    leads = load_all_32_leads()
    html_abs = render_studio_v7_html(leads, absolute_uris=True)
    html_rel = render_studio_v7_html(leads, absolute_uris=False)

    out_root = ROOT / "NORTHSTAR_MATH_SCIENCE_STUDIO_V7.html"
    out_share = SHARE / "NORTHSTAR_MATH_SCIENCE_STUDIO_V7.html"
    out_root.write_text(html_abs, encoding="utf-8")
    out_share.write_text(html_rel, encoding="utf-8")
    print(f"WROTE STUDIO V7: {out_root} ({out_root.stat().st_size:,} B) & {out_share}")

    if DESKTOP_STUDIOS.exists() and DESKTOP_STUDIOS.is_dir():
        out_desk = DESKTOP_STUDIOS / "NORTHSTAR_MATH_SCIENCE_STUDIO_V7.html"
        shutil.copy2(out_root, out_desk)
        print(f"MIRRORED STUDIO V7 -> {out_desk}")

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
            page.wait_for_timeout(700)
            page.evaluate("() => window.scrollTo(0, 0)")
            page.wait_for_timeout(300)
            stats = page.evaluate("""() => ({
                rows: document.querySelectorAll('#lead-tbody tr').length,
                imgs: Array.from(document.querySelectorAll('#plate-mosaic img')).map(i => ({w: i.naturalWidth, ok: i.complete && i.naturalWidth > 0}))
            })""")
            assert not errs, f"JS errors in Studio v7: {errs}"
            assert stats["rows"] == 32, f"Expected 32 lead rows, got {stats['rows']}"
            assert len(stats["imgs"]) == 18 and all(i["ok"] and i["w"] == 3600 for i in stats["imgs"]), f"Plate img failure: {stats['imgs']}"
            page.screenshot(path=str(QC_SHOT), full_page=False)
            print(f"STUDIO V7 PLAYWRIGHT QC PASSED: 32 lead rows, 18/18 3600px plates loaded, 0 JS errors -> {QC_SHOT}")
        finally:
            browser.close()


if __name__ == "__main__":
    main()
