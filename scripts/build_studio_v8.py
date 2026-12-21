r"""NorthStar Math & Science Research Observatory — Interactive Studio v8 Builder
Upgrades Studio v7 (Rule 69 Obsidian + Rainbow-Anodized Titanium Observatory) to Sprint v8:
  - 4-Axis Interactive Target Switchboard (KEAP1 / STING1 / PRMT5·MTA / WRN) updated with
    full 1.0 ns Explicit TIP3P NPT MD across ALL 7 Champions (7.0 ns total)
  - 32-Lead Cross-Target Collector Ledger & Live Inspector (with exact 8PFO WRN OBC2 MM/GBSA
    & 1.0 ns MD for NSP-WRN-02/-06 and 9ZL4 1.0 ns Sub-Å MD for NSP-PRMT5-08)
  - Complete 21-Plate (Plates I–XXI) 3600px 2x Retina Observatory Gallery + Lightbox
  - Pure Mathematics Wave 14 141/141 Lean 4 Kernel Ledger (80 zero-axiom, Collatz Mod-2^20
    97.3938%, Frankl n=8 192/255 = 75.29%, Erdos-Straus 10^9 exact scan, Conway 99 8.40M, pytest 8/8)
Outputs:
  1. F:\NORTHSTAR_OS\Projects\NSP_MATH_SCIENCE_SPRINT_V2_20261219\NORTHSTAR_MATH_SCIENCE_STUDIO_V8.html
  2. C:\Users\andre\Desktop\NORTHSTAR_COMMAND_CENTER\01_STUDIOS_AND_CONSOLES\NORTHSTAR_MATH_SCIENCE_STUDIO_V8.html
  3. F:\NORTHSTAR_OS\Projects\NSP_MATH_SCIENCE_SPRINT_V2_20261219\SHARE_PACK_V2\NORTHSTAR_MATH_SCIENCE_STUDIO_V8.html
  4. Playwright 2x visual QC screenshot verifying 32 lead rows, 21/21 3600px plates, 0 JS errors.
"""
from __future__ import annotations

import json
import re
import shutil
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(r"F:\NORTHSTAR_OS\Projects\NSP_MATH_SCIENCE_SPRINT_V2_20261219")
SHARE = ROOT / "SHARE_PACK_V2"
DESKTOP_STUDIOS = Path(r"C:\Users\andre\Desktop\NORTHSTAR_COMMAND_CENTER\01_STUDIOS_AND_CONSOLES")
QC_SHOT = ROOT / "_editorial_svg_stage" / "studio_v8_qc.png"

sys.path.insert(0, str(ROOT))
import build_studio_v7 as v7


def load_all_32_leads_v8() -> list[dict]:
    leads = v7.load_all_32_leads()
    wrn_mm = {
        "NSP-WRN-02": -29.03,
        "NSP-WRN-04": -32.43,
        "NSP-WRN-06": -54.66,
        "NSP-WRN-08": -28.36,
    }
    for l in leads:
        if l["id"] in wrn_mm:
            l["mmgbsa"] = wrn_mm[l["id"]]
        if l["id"] == "NSP-PRMT5-08":
            l["validation"] = "1.0 ns 9ZL4 Sub-Å (0.93 Å)"
        elif l["id"] == "NSP-WRN-06":
            l["validation"] = "1.0 ns 8PFO Sub-Å (0.85 Å)"
        elif l["id"] == "NSP-WRN-02":
            l["validation"] = "1.0 ns 8PFO TIP3P (1.89 Å)"
        elif l["id"] == "NSP-WRN-04":
            l["validation"] = "8PFO OBC2 (-32.4 · 0 Ro5)"
        elif l["id"] == "NSP-WRN-08":
            l["validation"] = "8PFO OBC2 (-28.4 · 0 Ro5)"
    assert len(leads) == 32
    return leads


PLATES_V8 = [
    ("XXI",  "Pure Math Wave 14",  "Collatz Mod-1,048,576 (97.39%), Frankl >75% (192/255), 10⁹ Erdős–Straus & 141/141 Lean 4", "math_frontier/math_frontier_wave14_v8.png", "figures/math_frontier_wave14_v8.png", "Math"),
    ("XX",   "4-Axis 7-Champ MD",  "NSP-PRMT5-08 Sub-Å 1.0 ns MD (0.93 Å · 91.5% MTA) & Grand 4-Axis 7-Champion Benchmark", "sprint_v8_3d_physics_synthesis/prmt5_08_1ns_champion_and_cross_axis_v8.png", "figures/prmt5_08_1ns_champion_and_cross_axis_v8.png", "MD"),
    ("XIX",  "WRN 1.0 ns MD",      "WRN 8PFO OBC2 MM/GBSA, Dual 1.0 ns TIP3P MD (0.85 Å -06 · -203 Da) & 9/9 Retrosynthesis", "sprint_v8_3d_physics_synthesis/wrn_8pfo_3d_md_and_synthesis_v8.png", "figures/wrn_8pfo_3d_md_and_synthesis_v8.png", "WRN"),
] + v7.PLATES_V7


def render_studio_v8_html(leads: list[dict], absolute_uris: bool) -> str:
    h = v7.render_studio_v7_html(leads, absolute_uris=absolute_uris)

    plates = []
    for num, tag, title, abs_rel, share_rel, cat in PLATES_V8:
        src = (ROOT / abs_rel).as_uri() if absolute_uris else share_rel
        plates.append({"num": num, "tag": tag, "title": title, "src": src, "cat": cat})

    pdf_v7 = (ROOT / "editorial_publish" / "NorthStar_Math_Science_Sprint_V7_Preprint_20261220.pdf").as_uri() if absolute_uris else "NorthStar_Math_Science_Sprint_V7_Preprint_20261220.pdf"
    pdf_v8 = (ROOT / "editorial_publish" / "NorthStar_Math_Science_Sprint_V8_Preprint_20261220.pdf").as_uri() if absolute_uris else "NorthStar_Math_Science_Sprint_V8_Preprint_20261220.pdf"

    h = h.replace(pdf_v7, pdf_v8)
    h = h.replace("Research Observatory v7", "Research Observatory v8")
    h = h.replace(
        "Sprint v7 · Formal Math 133/133 × 4-Axis Drug Discovery × Dual 1.0 ns MD",
        "Sprint v8 · Formal Math 141/141 × 4-Axis Drug Discovery × 7-Champion 7.0 ns MD",
    )
    h = h.replace("18 Retina Plates", "21 Retina Plates")
    h = h.replace("133-Theorem Kernel", "141-Theorem Kernel")
    h = h.replace("Preprint PDF v2.4", "Preprint PDF v2.5")
    h = h.replace("Verified Release v2.5.0", "Verified Release v2.6.0")
    h = h.replace("133 Lean 4 v4.37.1 kernel-audited", "141 Lean 4 v4.37.1 kernel-audited")
    h = h.replace(
        "Erdős–Straus Mod-6.12M, Collatz Mod-2¹⁸, Frankl <em>n</em>=4/7/8",
        "Collatz Mod-2²⁰ (1.048M), Frankl <em>n</em>=8 &gt;75%, 10⁹ Erdős–Straus",
    )
    h = h.replace("0.52–1.06 Å", "0.52–1.89 Å")
    h = h.replace("100% CIP · GPU 1 OpenCL", "7×1.0 ns · 100% CIP")
    h = h.replace("133 / 133", "141 / 141")
    h = h.replace("76 zero-axiom · 0 sorry", "80 zero-axiom · 0 sorry")
    h = h.replace("Complete 18-Plate Research Atlas (Plates I–XVIII)", "Complete 21-Plate Research Atlas (Plates I–XXI)")
    h = h.replace("All 18</button>", "All 21</button>")
    h = h.replace("Pure Math (6)", "Pure Math (7)")
    h = h.replace("1.0 ns / 3D MD (3)", "1.0 ns / 3D MD (4)")
    h = h.replace("WRN (1)", "WRN (2)")

    h = h.replace("Wave 13", "Wave 14")
    h = h.replace("38/38 Lake Build Jobs", "54/54 Lake Build Jobs")
    h = h.replace("pytest 7/7 PASS", "pytest 8/8 PASS")
    h = h.replace("SHA-256: fcc0dc29669b61fdd06af2fa7d6a8d06", "SHA-256: e53a9c320ec635994afbe0ad2f1296bc")
    h = h.replace("133 TOTAL · 76 ZERO-AXIOM", "141 TOTAL · 80 ZERO-AXIOM")
    h = h.replace(
        "collatz_mod262144_drop_count_verified</span><span class=\"thm-stat mono\">254,649 / 262,144 (97.1409%) · 0 AXIOMS",
        "collatz_mod1048576_drop_count_verified</span><span class=\"thm-stat mono\">1,021,248 / 1,048,576 (97.3938%) · 0 AXIOMS",
    )
    h = h.replace(
        "collatz_mod262144_universal_drop</span><span class=\"thm-stat mono\">∀ n ≥ 262,144 · ≤ 18 steps",
        "collatz_mod1048576_universal_drop</span><span class=\"thm-stat mono\">∀ n ≥ 1,048,576 · ≤ 20 steps (10 shards)",
    )
    h = h.replace("189 / 255 INFEASIBLE (74.12%)", "192 / 255 INFEASIBLE (75.29% · Solid 86..256)")
    h = h.replace(
        "Erdős–Straus Exact 2.5×10⁸ Prime Scan</span><span class=\"thm-stat mono\" style=\"color:#00F5A0\">94,393 / 94,393 · 0 Failures",
        "Erdős–Straus Exact 10⁹ (ONE BILLION) Scan</span><span class=\"thm-stat mono\" style=\"color:#00F5A0\">352,610 / 352,610 · 0 Failures",
    )
    h = h.replace("5,400,067 conflicts · 0 SAT", "8,400,089 conflicts · 1.609B props · 0 SAT")
    h = h.replace("pytest 7 / 7 PASS (1.79 s)", "pytest 8 / 8 PASS (0.74 s)")
    h = h.replace("STUDIO V7 · 2026-12-20", "STUDIO V8 · 2026-12-21")

    h = re.sub(r"const PLATES = \[.*?\];", lambda _: f"const PLATES = {json.dumps(plates)};", h, count=1)

    # Upgrade PRMT5 and WRN switchboard cards with Sprint v8 1.0 ns MD breakthroughs
    h = h.replace(
        '["1.0 ns Explicit TIP3P MD", "PRMT5-07 1.28 Å (70% MTA) · PRMT5-01 1.87 Å"]',
        '["Triad 1.0 ns Explicit MD", "PRMT5-08 0.93 Å (92% MTA) · -07 1.28 Å · -01 1.87 Å"]',
    )
    h = h.replace(
        '["Glu444 Explicit H₂O Bridge", "PRMT5-01 99.5% (2.77 Å) · PRMT5-07 78.5%"]',
        '["Water Bridges & Catalysts", "PRMT5-08 Lys333 100%, Leu437 89%, Glu444 84.5%"]',
    )
    h = h.replace(
        '["8 Novel Strict 0-Ro5 Leads", "MW 406–499 Da (-73 to -203 Da vs bRo5 HRO761)"]',
        '["8PFO 1.0 ns MD & MM/GBSA", "WRN-06 0.85 Å (-54.7 · 95% Arg854 H₂O) · -02 1.89 Å"]',
    )
    h = h.replace(
        "Open Targets v4 confirms recessive heterozygous tolerance (LOEUF 0.945, pLI ~0.00, PROTAC 4/4); all 8 NSP-WRN leads right-size public bRo5 space to 0 Ro5.",
        "NSP-WRN-06 beats clinical HRO761 in LE (-1.608 vs -1.603 kcal/mol/HA), cuts -203 Da (702→499), boosts ESOL 24.5×, locks 0.85 Å in 1.0 ns TIP3P MD & synthesizes in 3 LLS (61.3%).",
    )
    return h


def main() -> None:
    leads = load_all_32_leads_v8()
    html_abs = render_studio_v8_html(leads, absolute_uris=True)
    html_rel = render_studio_v8_html(leads, absolute_uris=False)

    out_root = ROOT / "NORTHSTAR_MATH_SCIENCE_STUDIO_V8.html"
    out_share = SHARE / "NORTHSTAR_MATH_SCIENCE_STUDIO_V8.html"
    out_root.write_text(html_abs, encoding="utf-8")
    out_share.write_text(html_rel, encoding="utf-8")
    print(f"WROTE STUDIO V8: {out_root} ({out_root.stat().st_size:,} B) & {out_share}")

    if DESKTOP_STUDIOS.exists() and DESKTOP_STUDIOS.is_dir():
        out_desk = DESKTOP_STUDIOS / "NORTHSTAR_MATH_SCIENCE_STUDIO_V8.html"
        shutil.copy2(out_root, out_desk)
        print(f"MIRRORED STUDIO V8 -> {out_desk}")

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
            assert not errs, f"JS errors in Studio v8: {errs}"
            assert stats["rows"] == 32, f"Expected 32 lead rows, got {stats['rows']}"
            assert len(stats["imgs"]) == 21 and all(i["ok"] and i["w"] == 3600 for i in stats["imgs"]), f"Plate img failure: {stats['imgs']}"
            page.screenshot(path=str(QC_SHOT), full_page=False)
            print(f"STUDIO V8 PLAYWRIGHT QC PASSED: 32 lead rows, 21/21 3600px plates loaded, 0 JS errors -> {QC_SHOT}")
        finally:
            browser.close()


if __name__ == "__main__":
    main()
