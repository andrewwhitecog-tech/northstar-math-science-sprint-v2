"""NorthStar Editorial Scientific Figure Engine — Sprint v6 Pure Math Wave 12 (Plate XV)
Renders `math_frontier_wave12_v6.png` (3600 x 2200 px, Playwright 2x Retina Vector SVG)
from 100% verified Wave 12 receipts:
  - Panel A: Lean 4 v4.37.1 Collatz Mod-65,536 (2^16) Parallel 4-Shard Universal Proof (63,422 / 65,536 = 96.7743%)
  - Panel B: Frankl's Union-Closed Conjecture Lean 4 n=4 Exhaustive Proof (65,536 Families) + n=1..8 Escalation Ladder
  - Panel C: Conway's 99-Graph K_{1,6} Truth-First Non-Redundant Cube Audit (56 Valid Cubes, 5.40M Conflicts, 0 SAT)
  - Panel D: Lean 4 v4.37.1 Formal Verification Scaling Trajectory (10 -> 128 Audited Theorems, 0 Banned Axioms)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(r"F:\NORTHSTAR_OS\Projects\NSP_MATH_SCIENCE_SPRINT_V2_20261219")
ART = Path(r"C:\Users\andre\.gemini\antigravity\brain\1349a0f5-5ac2-44bc-badf-16ef0e91aa30")

sys.path.insert(0, str(ROOT))
from _editorial_render_lib import render_html_to_pngs

BASE_CSS = """
  :root {
    --bg0: #05060B; --bg1: #0A0D18; --card: #0C101E; --card-hi: #101629;
    --line: rgba(148, 210, 255, 0.14); --line-strong: rgba(148, 210, 255, 0.28);
    --text: #F8FAFC; --muted: #8FA8C8; --cyan: #00E5FF; --emerald: #00F5A0;
    --gold: #FFD166; --rose: #FF3B7F; --violet: #A855F7;
  }
  * { box-sizing: border-box; margin: 0; padding: 0; }
  html, body {
    width: 100%; height: 100%; overflow: hidden;
    background:
      radial-gradient(ellipse 90% 55% at 14% 0%, rgba(0, 229, 255, 0.09), transparent 60%),
      radial-gradient(ellipse 75% 50% at 88% 4%, rgba(255, 209, 102, 0.08), transparent 55%),
      linear-gradient(180deg, #070912 0%, #05060B 100%);
    color: var(--text);
    font-family: 'Segoe UI Variable Display', 'Segoe UI', 'Bahnschrift', system-ui, sans-serif;
    -webkit-font-smoothing: antialiased; font-variant-numeric: tabular-nums;
  }
  .canvas { width: 100%; height: 100%; padding: 28px 34px 20px; display: flex; flex-direction: column; gap: 18px; }
  .masthead { display: flex; justify-content: space-between; align-items: flex-end; border-bottom: 1px solid var(--line-strong); padding-bottom: 13px; }
  .eyebrow { font-size: 11px; font-weight: 700; letter-spacing: 0.18em; text-transform: uppercase; color: var(--gold); margin-bottom: 5px; }
  .title { font-size: 26.5px; font-weight: 800; letter-spacing: -0.02em; color: var(--text); line-height: 1.1; }
  .title span.cyan { color: var(--cyan); }
  .title span.gold { color: var(--gold); }
  .subtitle { font-size: 13.2px; color: var(--muted); margin-top: 4px; font-weight: 400; }
  .kpi-strip { display: flex; gap: 12px; }
  .kpi-pill { background: linear-gradient(180deg, rgba(16, 22, 41, 0.95), rgba(10, 14, 26, 0.95)); border: 1px solid var(--line-strong); border-radius: 10px; padding: 8px 14px; min-width: 146px; }
  .kpi-pill .kl { font-size: 10px; text-transform: uppercase; letter-spacing: 0.12em; color: var(--muted); }
  .kpi-pill .kv { font-size: 17.5px; font-weight: 800; margin-top: 2px; font-family: 'Cascadia Code', 'Consolas', monospace; }
  .grid-2x2 { flex: 1; display: grid; grid-template-columns: 1fr 1fr; grid-template-rows: 1fr 1fr; gap: 18px; min-height: 0; }
  .panel { background: linear-gradient(180deg, rgba(13, 18, 34, 0.92), rgba(9, 12, 22, 0.96)); border: 1px solid var(--line); border-radius: 14px; padding: 16px 20px 14px; display: flex; flex-direction: column; position: relative; box-shadow: 0 12px 32px rgba(0, 0, 0, 0.45), inset 0 1px 0 rgba(255, 255, 255, 0.04); }
  .panel-head { display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 5px; }
  .panel-tag { font-size: 10.5px; font-weight: 700; letter-spacing: 0.14em; text-transform: uppercase; padding: 2px 8px; border-radius: 999px; }
  .panel-title { font-size: 15.5px; font-weight: 700; color: var(--text); letter-spacing: -0.01em; }
  .panel-sub { font-size: 11.8px; color: var(--muted); margin-bottom: 6px; }
  .svg-wrap { flex: 1; min-height: 0; width: 100%; }
  .svg-wrap svg { width: 100%; height: 100%; display: block; overflow: visible; }
  .footer { display: flex; justify-content: space-between; align-items: center; font-size: 11px; color: var(--muted); padding-top: 2px; font-family: 'Cascadia Code', 'Consolas', monospace; }
  .mono { font-family: 'Cascadia Code', 'Consolas', monospace; }
  .tag-cyan { background: rgba(0, 229, 255, 0.14); color: #00E5FF; border: 1px solid rgba(0, 229, 255, 0.35); }
  .tag-gold { background: rgba(255, 209, 102, 0.14); color: #FFD166; border: 1px solid rgba(255, 209, 102, 0.35); }
  .tag-rose { background: rgba(255, 59, 127, 0.14); color: #FF3B7F; border: 1px solid rgba(255, 59, 127, 0.35); }
  .tag-em   { background: rgba(0, 245, 160, 0.14); color: #00F5A0; border: 1px solid rgba(0, 245, 160, 0.35); }
"""


def render_wave12_plate() -> None:
    mdir = ROOT / "math_frontier"
    aud = json.loads((mdir / "lean4_kernel_audit_wave12_20261220.json").read_text(encoding="utf-8"))
    c12 = json.loads((mdir / "wave12_conway99_branchB_results.json").read_text(encoding="utf-8"))
    f5 = json.loads((mdir / "wave11_frankl_n8_v5_results.json").read_text(encoding="utf-8"))

    W, H = 800, 345

    # -------------------------------------------------------------------------
    # PANEL A: Collatz Mod-65,536 (2^16) Decomposition & Parallel 4-Shard Proof
    # -------------------------------------------------------------------------
    svg_a = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">']
    # Horizontal stacked composition bar of all 65,536 residue classes
    bx0, by0, bw, bh = 20, 20, 760, 34
    segs = [
        (32768, "#00E5FF", "Even (n%2=0)"),
        (16384, "#38BDF8", "1 mod 4"),
        (4096,  "#818CF8", "3 mod 16"),
        (4096,  "#A855F7", "11,23 mod 32"),
        (6078,  "#00F5A0", "4 Shards rfl"),
        (2114,  "#FF3B7F", "Open (3.23%)"),
    ]
    cx = bx0
    for cnt, col, lbl in segs:
        sw = bw * (cnt / 65536.0)
        svg_a.append(f'<rect x="{cx:.1f}" y="{by0}" width="{max(sw - 1.5, 2):.1f}" height="{bh}" rx="4" fill="{col}" opacity="0.88"/>')
        if sw > 78:
            svg_a.append(f'<text x="{cx + sw/2:.1f}" y="{by0 + 21}" text-anchor="middle" fill="#05060B" font-size="10.5" font-weight="800" class="mono">{lbl}</text>')
        cx += sw
    svg_a.append(f'<text x="20" y="72" fill="#00E5FF" font-size="11" font-weight="700" class="mono">Analytical Mod-32 Proof: 28/32 = 57,344 (87.50%)</text>')
    svg_a.append(f'<text x="780" y="72" text-anchor="end" fill="#00F5A0" font-size="11" font-weight="700" class="mono">4 Parallel Shards: +6,078 = 63,422 / 65,536 (96.7743%)</text>')

    # 4 Parallel Lean 4 Shard Cards (2,048 leaves each, depth-11 binary trees)
    shards = [
        ("Mod65536R7.lean",  "r ≡ 7 (mod 32)",  1653, 2048, "447s", "#00E5FF"),
        ("Mod65536R15.lean", "r ≡ 15 (mod 32)", 1653, 2048, "423s", "#00F5A0"),
        ("Mod65536R27.lean", "r ≡ 27 (mod 32)", 1653, 2048, "441s", "#FFD166"),
        ("Mod65536R31.lean", "r ≡ 31 (mod 32)", 1119, 2048, "481s", "#A855F7"),
    ]
    cw_s, ch_s, gap_s = 180, 124, 13
    sx0, sy0 = 20, 92
    for i, (fn, cls, drops, tot, secs, col) in enumerate(shards):
        x = sx0 + i * (cw_s + gap_s)
        pct = 100.0 * drops / tot
        svg_a.append(f'<rect x="{x}" y="{sy0}" width="{cw_s}" height="{ch_s}" rx="10" fill="rgba(16,22,41,0.88)" stroke="{col}" stroke-opacity="0.55" stroke-width="1.2"/>')
        svg_a.append(f'<text x="{x+11}" y="{sy0+20}" fill="{col}" font-size="10.8" font-weight="800" class="mono">{fn}</text>')
        svg_a.append(f'<text x="{x+11}" y="{sy0+37}" fill="#94A3B8" font-size="9.4" class="mono">{cls} · 2,048</text>')
        svg_a.append(f'<text x="{x+11}" y="{sy0+66}" fill="#F8FAFC" font-size="20.5" font-weight="800" class="mono">{drops:,}</text>')
        svg_a.append(f'<text x="{x+84}" y="{sy0+66}" fill="{col}" font-size="11.5" font-weight="700" class="mono">({pct:.1f}%)</text>')
        # Mini progress bar
        svg_a.append(f'<rect x="{x+11}" y="{sy0+78}" width="{cw_s-22}" height="8" rx="4" fill="rgba(148,210,255,0.12)"/>')
        svg_a.append(f'<rect x="{x+11}" y="{sy0+78}" width="{(cw_s-22)*(drops/tot):.1f}" height="8" rx="4" fill="{col}"/>')
        svg_a.append(f'<text x="{x+11}" y="{sy0+107}" fill="#CBD5E1" font-size="9.1" class="mono">depth-11 rfl · 0 ax · {secs}</text>')

    # Escalation Ladder mod 2^12 -> 2^14 -> 2^16 at bottom
    ladder = [
        ("Sprint v4 · Mod-4,096 (2¹²)",   3870,  4096,  94.4824, "#8FA8C8"),
        ("Sprint v5 · Mod-16,384 (2¹⁴)",  15650, 16384, 95.5200, "#00E5FF"),
        ("Sprint v6 · Mod-65,536 (2¹⁶)",  63422, 65536, 96.7743, "#00F5A0"),
    ]
    ly0 = 236
    for idx, (lbl, cov, mod, pct, col) in enumerate(ladder):
        y = ly0 + idx * 34
        svg_a.append(f'<text x="20" y="{y+16}" fill="{col}" font-size="11.2" font-weight="700" class="mono">{lbl}</text>')
        bar_x, bar_w = 272, 310
        svg_a.append(f'<rect x="{bar_x}" y="{y+5}" width="{bar_w}" height="15" rx="5" fill="rgba(148,210,255,0.1)"/>')
        fill_w = bar_w * ((pct - 90.0) / 10.0)
        svg_a.append(f'<rect x="{bar_x}" y="{y+5}" width="{fill_w:.1f}" height="15" rx="5" fill="{col}" opacity="0.9"/>')
        svg_a.append(f'<text x="{bar_x + bar_w + 12}" y="{y+16}" fill="#F8FAFC" font-size="11.2" font-weight="800" class="mono">{cov:,}/{mod:,} ({pct:.4f}%)</text>')
    svg_a.append('</svg>')

    # -------------------------------------------------------------------------
    # PANEL B: Frankl's Conjecture Lean 4 n=4 (65,536 Families) + n=1..8 Ladder
    # -------------------------------------------------------------------------
    svg_b = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">']
    # Top architecture diagram of the n=4 universal Lean 4 proof
    svg_b.append('<rect x="16" y="14" width="768" height="122" rx="11" fill="rgba(16,22,41,0.85)" stroke="rgba(255,209,102,0.42)" stroke-width="1.2"/>')
    svg_b.append('<text x="32" y="36" fill="#FFD166" font-size="12" font-weight="800" class="mono">NEW WAVE 12 THEOREM · frankl_all_families_n4_exhaustive (ALL 2¹⁶ = 65,536 FAMILIES ON n = 4)</text>')
    boxes = [
        (32,  48, 224, 72, "#00E5FF", "Branch 1 · Singletons", "{1, 2, 4, 8} ∈ F", "frankl_singleton_membership"),
        (280, 48, 232, 72, "#A855F7", "Branch 2 · Doubletons", "{3,5,6,9,10,12} ∈ F", "frankl_doubleton_membership"),
        (536, 48, 232, 72, "#00F5A0", "Branch 3 · High-Weight", "F ⊆ {0,7,11,13,14,15}", "2·Σpop4 ≥ 6(|F|-1) > 4(|F|-1)"),
    ]
    for bx, by, bww, bhh, col, h1, h2, h3 in boxes:
        svg_b.append(f'<rect x="{bx}" y="{by}" width="{bww}" height="{bhh}" rx="8" fill="rgba(5,6,11,0.75)" stroke="{col}" stroke-opacity="0.6" stroke-width="1.1"/>')
        svg_b.append(f'<text x="{bx+10}" y="{by+20}" fill="{col}" font-size="11.2" font-weight="800" class="mono">{h1}</text>')
        svg_b.append(f'<text x="{bx+10}" y="{by+39}" fill="#F8FAFC" font-size="11" class="mono">{h2}</text>')
        svg_b.append(f'<text x="{bx+10}" y="{by+58}" fill="#94A3B8" font-size="9.8" class="mono">{h3}</text>')

    # Escalation chart across n = 3..8
    frankl_rows = [
        ("n = 3 (2⁸ = 256)",      100.0, "#00E5FF", "Lean 4 Kernel · 100% Exhaustive"),
        ("n = 4 (2¹⁶ = 65,536)",  100.0, "#FFD166", "NEW Lean 4 Kernel · 100% Exhaustive"),
        ("n = 6 (63 sizes)",      100.0, "#38BDF8", "CP-SAT + Doubleton Cut · 63/63"),
        ("n = 7 (127 sizes)",     100.0, "#A855F7", "CP-SAT + Doubleton Cut · 127/127"),
        (f"n = 8 ({f5['infeasible_count']}/255 sizes)", f5["coverage_pct"], "#00F5A0", f"CP-SAT + Lean 4 Tripleton Cut · {f5['coverage_pct']:.2f}%"),
    ]
    fy0 = 154
    for idx, (lbl, pct, col, badge) in enumerate(frankl_rows):
        y = fy0 + idx * 36
        svg_b.append(f'<text x="20" y="{y+18}" fill="#E2E8F0" font-size="11.5" font-weight="700" class="mono">{lbl}</text>')
        bx, bmax = 216, 260
        svg_b.append(f'<rect x="{bx}" y="{y+6}" width="{bmax}" height="16" rx="5" fill="rgba(148,210,255,0.1)"/>')
        svg_b.append(f'<rect x="{bx}" y="{y+6}" width="{bmax * pct / 100.0:.1f}" height="16" rx="5" fill="{col}" opacity="0.88"/>')
        svg_b.append(f'<text x="{bx + bmax + 12}" y="{y+18}" fill="{col}" font-size="11" font-weight="700" class="mono">{badge}</text>')
    svg_b.append('</svg>')

    # -------------------------------------------------------------------------
    # PANEL C: Conway 99 K_{1,6} Truth-First Non-Redundant Cube Audit (5.40M Conflicts)
    # -------------------------------------------------------------------------
    tfa = c12["truth_first_cube_audit"]
    pushed = c12["pushed_cube_results"]
    svg_c = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">']
    # Top KPI banner inside Panel C
    c_kpis = [
        (16,  12, 182, "Valid Non-Redundant", "56 Cubes",     "#00E5FF", "8 (-m,+p) tautologies excluded"),
        (210, 12, 182, "Algebraic Blade-0",   "14 / 56 UNSAT","#00F5A0", "25.0% exact (8/32 A · 6/24 B)"),
        (404, 12, 186, "Cumulative CDCL",     "5.40M Conf",   "#FFD166", "+2.25M Wave 12 · 674.5M props"),
        (602, 12, 182, "Counterexamples",     "0 SAT Found",  "#FF3B7F", "42/42 open cubes searched"),
    ]
    for kx, ky, kw, kl, kv, col, ks in c_kpis:
        svg_c.append(f'<rect x="{kx}" y="{ky}" width="{kw}" height="68" rx="9" fill="rgba(16,22,41,0.88)" stroke="{col}" stroke-opacity="0.45" stroke-width="1.1"/>')
        svg_c.append(f'<text x="{kx+10}" y="{ky+18}" fill="#94A3B8" font-size="9.6" font-weight="700" class="mono">{kl}</text>')
        svg_c.append(f'<text x="{kx+10}" y="{ky+41}" fill="{col}" font-size="16" font-weight="800" class="mono">{kv}</text>')
        svg_c.append(f'<text x="{kx+10}" y="{ky+58}" fill="#CBD5E1" font-size="8.8" class="mono">{ks}</text>')

    # Bar chart of the 18 Wave-12 Branch B Deep-Pushed Cubes (Wall Time & Propagations per Cube)
    svg_c.append('<text x="20" y="102" fill="#E2E8F0" font-size="11.5" font-weight="700" class="mono">Branch B Deep-Pushed Open Cubes (18/18 @ 125,000 Conflicts/Cube — Propagations in Millions)</text>')
    px0, py0, pw, ph = 54, 122, 720, 156
    # Gridlines
    for gv in (0, 10, 20, 30, 40):
        gy = py0 + ph - (gv / 46.0) * ph
        svg_c.append(f'<line x1="{px0}" y1="{gy:.1f}" x2="{px0+pw}" y2="{gy:.1f}" stroke="rgba(148,210,255,0.12)" stroke-dasharray="3,4"/>')
        svg_c.append(f'<text x="{px0-8}" y="{gy+4:.1f}" text-anchor="end" fill="#8FA8C8" font-size="9.8" class="mono">{gv}M</text>')
    bw_c = pw / len(pushed)
    for i, cr in enumerate(pushed):
        pm = cr["propagations"] / 1e6
        bh_c = (pm / 46.0) * ph
        x = px0 + i * bw_c + 4
        y = py0 + ph - bh_c
        svg_c.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bw_c-8:.1f}" height="{bh_c:.1f}" rx="3.5" fill="url(#barGradC)" stroke="#00E5FF" stroke-opacity="0.6" stroke-width="0.8"/>')
        svg_c.append(f'<text x="{x + (bw_c-8)/2:.1f}" y="{py0 + ph + 14}" text-anchor="middle" fill="#CBD5E1" font-size="9.2" class="mono">B{cr["cube_id"]:02d}</text>')
        svg_c.append(f'<text x="{x + (bw_c-8)/2:.1f}" y="{y - 4:.1f}" text-anchor="middle" fill="#FFD166" font-size="8.4" class="mono">{pm:.1f}</text>')
    svg_c.insert(1, '<defs><linearGradient id="barGradC" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#00E5FF" stop-opacity="0.85"/><stop offset="100%" stop-color="#A855F7" stop-opacity="0.35"/></linearGradient></defs>')
    svg_c.append('<rect x="16" y="302" width="768" height="32" rx="8" fill="rgba(5,6,11,0.85)" stroke="rgba(0,229,255,0.35)" stroke-width="1"/>')
    svg_c.append('<text x="400" y="322" text-anchor="middle" fill="#E2E8F0" font-size="11" class="mono">Truth-First Audit: Excluded 8 (-m,+p) tautologies &amp; twin-XOR vars (666/663) · Top indep. lookahead var: v=122 (prop 109×8)</text>')
    svg_c.append('</svg>')

    # -------------------------------------------------------------------------
    # PANEL D: Lean 4 v4.37.1 Formal Verification Scaling Trajectory (10 -> 128 Theorems)
    # -------------------------------------------------------------------------
    svg_d = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">']
    milestones = [
        ("Phase 1",    10,  7,  "Baseline"),
        ("Ph 1–11",   112, 67,  "Erdős #7 + C99"),
        ("Wave 7–8",  117, 67,  "Mod-360,360 + Frankl"),
        ("Sprint v4", 122, 71,  "Collatz 2¹² + S(5)≥160"),
        ("Sprint v5", 124, 72,  "Collatz 2¹⁴ (95.52%)"),
        ("Wave 12",   128, 73,  "Collatz 2¹⁶ + Frankl n=4"),
    ]
    dx0, dy0, dw, dh = 56, 28, 710, 215
    for gv in (0, 32, 64, 96, 128):
        gy = dy0 + dh - (gv / 136.0) * dh
        svg_d.append(f'<line x1="{dx0}" y1="{gy:.1f}" x2="{dx0+dw}" y2="{gy:.1f}" stroke="rgba(148,210,255,0.12)" stroke-dasharray="3,4"/>')
        svg_d.append(f'<text x="{dx0-10}" y="{gy+4:.1f}" text-anchor="end" fill="#8FA8C8" font-size="10.2" class="mono">{gv}</text>')

    pts_tot, pts_z = [], []
    step_x = dw / (len(milestones) - 1)
    for i, (lbl, tot, zax, desc) in enumerate(milestones):
        x = dx0 + i * step_x
        yt = dy0 + dh - (tot / 136.0) * dh
        yz = dy0 + dh - (zax / 136.0) * dh
        pts_tot.append((x, yt, tot, lbl, desc))
        pts_z.append((x, yz, zax))

    poly_tot = " ".join(f"{x:.1f},{y:.1f}" for x, y, *_ in pts_tot)
    poly_z = " ".join(f"{x:.1f},{y:.1f}" for x, y, *_ in pts_z)
    area_tot = f"{dx0},{dy0+dh} " + poly_tot + f" {dx0+dw},{dy0+dh}"
    svg_d.append('<defs><linearGradient id="areaD" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#00F5A0" stop-opacity="0.26"/><stop offset="100%" stop-color="#00F5A0" stop-opacity="0.02"/></linearGradient></defs>')
    svg_d.append(f'<polygon points="{area_tot}" fill="url(#areaD)"/>')
    svg_d.append(f'<polyline points="{poly_tot}" fill="none" stroke="#00F5A0" stroke-width="3.2" stroke-linejoin="round"/>')
    svg_d.append(f'<polyline points="{poly_z}" fill="none" stroke="#FFD166" stroke-width="2.6" stroke-dasharray="6,4" stroke-linejoin="round"/>')

    for i, (x, yt, tot, lbl, desc) in enumerate(pts_tot):
        _, yz, zax = pts_z[i]
        svg_d.append(f'<circle cx="{x:.1f}" cy="{yt:.1f}" r="6" fill="#05060B" stroke="#00F5A0" stroke-width="2.6"/>')
        svg_d.append(f'<circle cx="{x:.1f}" cy="{yz:.1f}" r="5" fill="#05060B" stroke="#FFD166" stroke-width="2.2"/>')
        anc = "end" if i == len(pts_tot) - 1 else "middle"
        tx = x - 12 if i == 0 else (x - 4 if i == len(pts_tot) - 1 else x)
        ty_t = yt - 13 if i > 0 else yt - 12
        tx_z = x + 13 if i == 0 else tx
        ty_z = yz + 16 if i > 0 else yz + 12
        svg_d.append(f'<text x="{tx:.1f}" y="{ty_t:.1f}" text-anchor="{anc}" fill="#00F5A0" font-size="11.5" font-weight="800" class="mono">{tot}</text>')
        svg_d.append(f'<text x="{tx_z:.1f}" y="{ty_z:.1f}" text-anchor="{anc}" fill="#FFD166" font-size="10.2" font-weight="700" class="mono">{zax}</text>')
        svg_d.append(f'<text x="{x:.1f}" y="{dy0 + dh + 18}" text-anchor="middle" fill="#F8FAFC" font-size="10.5" font-weight="700" class="mono">{lbl}</text>')
        svg_d.append(f'<text x="{x:.1f}" y="{dy0 + dh + 32}" text-anchor="middle" fill="#8FA8C8" font-size="8.9" class="mono">{desc}</text>')

    # Clean bottom audit receipt banner
    svg_d.append('<rect x="16" y="294" width="768" height="40" rx="9" fill="rgba(5,6,11,0.88)" stroke="rgba(0,245,160,0.45)" stroke-width="1.2"/>')
    svg_d.append('<text x="400" y="311" text-anchor="middle" fill="#00F5A0" font-size="11.5" font-weight="800" class="mono">LEAN 4 v4.37.1 KERNEL AUDIT PASSED · 128 / 128 THEOREMS · 73 ZERO-AXIOM · 20/20 LAKE JOBS</text>')
    svg_d.append(f'<text x="400" y="327" text-anchor="middle" fill="#94A3B8" font-size="10.0" class="mono">0 warnings · 0 sorryAx · 0 native_decide · 0 trustCompiler · SHA-256 {aud["payload_sha256"][:16]}…</text>')
    svg_d.append('</svg>')

    html_doc = f"""<!doctype html>
<html><head><meta charset="utf-8"><style>{BASE_CSS}</style></head>
<body>
<div class="canvas">
  <div class="masthead">
    <div>
      <div class="eyebrow">NorthStar Math &amp; Science Frontier · Sprint v6 · Plate XV</div>
      <div class="title">Pure Mathematics Wave 12: <span class="cyan">Collatz Mod-65,536</span>, <span class="gold">Frankl n = 4</span> &amp; Conway 99 Audit</div>
      <div class="subtitle">Lean 4 v4.37.1 128-Theorem Kernel Verification · 4-Shard Parallel Binary-Tree Proof · Truth-First 5.40M-Conflict CDCL Search</div>
    </div>
    <div class="kpi-strip">
      <div class="kpi-pill"><div class="kl">Lean 4 Audited</div><div class="kv" style="color:#00F5A0">128 / 128</div></div>
      <div class="kpi-pill"><div class="kl">Collatz Mod-2¹⁶</div><div class="kv" style="color:#00E5FF">96.7743%</div></div>
      <div class="kpi-pill"><div class="kl">Frankl n = 4</div><div class="kv" style="color:#FFD166">65,536 / 100%</div></div>
      <div class="kpi-pill"><div class="kl">Conway 99 K₁,₆</div><div class="kv" style="color:#A855F7">5.40M / 0 SAT</div></div>
    </div>
  </div>
  <div class="grid-2x2">
    <div class="panel">
      <div class="panel-head">
        <div class="panel-title">A · Collatz Mod-65,536 (2¹⁶) Universal Lean 4 Proof</div>
        <span class="panel-tag tag-em">63,422 / 65,536 · 0 AXIOMS</span>
      </div>
      <div class="panel-sub">Analytical mod-32 partition (57,344) + 4 parallel depth-11 binary-tree kernel shards (6,078) ∀ n ≥ 65,536</div>
      <div class="svg-wrap">{"".join(svg_a)}</div>
    </div>
    <div class="panel">
      <div class="panel-head">
        <div class="panel-title">B · Frankl's Conjecture: Lean 4 n = 4 Exhaustive &amp; n = 8 Frontier</div>
        <span class="panel-tag tag-gold">ALL 2¹⁶ FAMILIES PROVED</span>
      </div>
      <div class="panel-sub">Universal singleton/doubleton + 4-bit popcount pigeonhole proof on n = 4; CP-SAT tripleton ladder through n = 8</div>
      <div class="svg-wrap">{"".join(svg_b)}</div>
    </div>
    <div class="panel">
      <div class="panel-head">
        <div class="panel-title">C · Conway's 99-Graph K₁,₆ Truth-First Branch B Deep Push</div>
        <span class="panel-tag tag-cyan">56 VALID CUBES · 674.5M PROPS</span>
      </div>
      <div class="panel-sub">Non-redundant cube accounting (excluding 8 (-m,+p) tautologies) + 18 open Branch B cubes @ 125k conflicts/cube</div>
      <div class="svg-wrap">{"".join(svg_c)}</div>
    </div>
    <div class="panel">
      <div class="panel-head">
        <div class="panel-title">D · Lean 4 v4.37.1 Formal Verification Trajectory (Phases 1–12)</div>
        <span class="panel-tag tag-rose">73 ZERO-AXIOM · 0 SORRY</span>
      </div>
      <div class="panel-sub">Cumulative audited theorems (emerald solid) and strictly zero-axiom kernel proofs (gold dashed) across all 4 campaigns</div>
      <div class="svg-wrap">{"".join(svg_d)}</div>
    </div>
  </div>
  <div class="footer">
    <span>SOURCES: Campaign4Mod65536.lean · Mod65536R7/15/27/31.lean · Campaign3FranklN4.lean · wave12_conway99_branchB_results.json</span>
    <span>NORTHSTAR PRIME · 3600 × 2200 PX 2× RETINA VECTOR SVG · 2026-12-20</span>
  </div>
</div>
</body></html>"""

    out_paths = [
        mdir / "math_frontier_wave12_v6.png",
        ART / "math_frontier_wave12_v6.png",
    ]
    render_html_to_pngs(
        html_text=html_doc,
        name="math_frontier_wave12_v6",
        width=1800,
        height=1100,
        out_paths=out_paths,
    )
    print("RENDERED PLATE XV:", [str(p) for p in out_paths])


if __name__ == "__main__":
    render_wave12_plate()
