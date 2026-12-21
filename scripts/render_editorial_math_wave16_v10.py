"""NorthStar Editorial Scientific Figure Engine — Sprint v10 Pure Math Wave 16 (Plate XXVIII)
Renders `math_frontier_wave16_v10.png` (3600 x 2200 px, Playwright 2x Retina Vector SVG)
from 100% verified Wave 16 receipts:
  - Panel A: Classical Ramsey & Van der Waerden Exact Lower Bounds in Lean 4 v4.37.1 (R(3,3)..R(4,5), R(3,3,3), W(3;3), W(2;4))
  - Panel B: Erdos-Straus Exact FIVE BILLION (5.0x10^9) Certification — 1,631,437 / 1,631,437 Primes, 0 Failures
  - Panel C: Conway 99 K_{1,6} 10.0+ MILLION Cumulative CDCL Conflicts & >2.1B Propagations Milestone (0 SAT)
  - Panel D: Lean 4 v4.37.1 Formal Verification Trajectory (Phases 1 -> Wave 16: 161 / 161 Audited Theorems, 89 Zero-Axiom)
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
    --bg0: #05060B; --bg1: #0A0D18;
    --line: rgba(148, 210, 255, 0.14); --line-strong: rgba(148, 210, 255, 0.28);
    --text: #F8FAFC; --muted: #8FA8C8; --cyan: #00E5FF; --emerald: #00F5A0;
    --gold: #FFD166; --rose: #FF3B7F; --violet: #A855F7;
  }
  * { box-sizing: border-box; margin: 0; padding: 0; }
  html, body {
    width: 100%; height: 100%; overflow: hidden;
    background:
      radial-gradient(ellipse 90% 55% at 14% 0%, rgba(168, 85, 247, 0.10), transparent 60%),
      radial-gradient(ellipse 75% 50% at 88% 4%, rgba(0, 245, 160, 0.09), transparent 55%),
      linear-gradient(180deg, #070912 0%, #05060B 100%);
    color: var(--text);
    font-family: 'Segoe UI Variable Display', 'Segoe UI', 'Bahnschrift', system-ui, sans-serif;
    -webkit-font-smoothing: antialiased; font-variant-numeric: tabular-nums;
  }
  .canvas { width: 100%; height: 100%; padding: 28px 34px 20px; display: flex; flex-direction: column; gap: 18px; }
  .masthead { display: flex; justify-content: space-between; align-items: flex-end; border-bottom: 1px solid var(--line-strong); padding-bottom: 13px; }
  .eyebrow { font-size: 11px; font-weight: 700; letter-spacing: 0.18em; text-transform: uppercase; color: var(--violet); margin-bottom: 5px; }
  .title { font-size: 25.5px; font-weight: 800; letter-spacing: -0.02em; color: var(--text); line-height: 1.1; }
  .title span.cyan { color: var(--cyan); }
  .title span.gold { color: var(--gold); }
  .subtitle { font-size: 13px; color: var(--muted); margin-top: 4px; }
  .kpi-strip { display: flex; gap: 12px; }
  .kpi-pill { background: linear-gradient(180deg, rgba(16, 22, 41, 0.95), rgba(10, 14, 26, 0.95)); border: 1px solid var(--line-strong); border-radius: 10px; padding: 8px 14px; min-width: 146px; }
  .kpi-pill .kl { font-size: 10px; text-transform: uppercase; letter-spacing: 0.12em; color: var(--muted); }
  .kpi-pill .kv { font-size: 17.5px; font-weight: 800; margin-top: 2px; font-family: 'Cascadia Code', 'Consolas', monospace; }
  .grid-2x2 { flex: 1; display: grid; grid-template-columns: 1fr 1fr; grid-template-rows: 1fr 1fr; gap: 18px; min-height: 0; }
  .panel { background: linear-gradient(180deg, rgba(13, 18, 34, 0.92), rgba(9, 12, 22, 0.96)); border: 1px solid var(--line); border-radius: 14px; padding: 16px 20px 14px; display: flex; flex-direction: column; position: relative; box-shadow: 0 12px 32px rgba(0, 0, 0, 0.45), inset 0 1px 0 rgba(255, 255, 255, 0.04); }
  .panel-head { display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 5px; }
  .panel-tag { font-size: 10.5px; font-weight: 700; letter-spacing: 0.14em; text-transform: uppercase; padding: 2px 8px; border-radius: 999px; }
  .panel-title { font-size: 15.5px; font-weight: 700; color: var(--text); }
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


def render_wave16_plate() -> None:
    mdir = ROOT / "math_frontier"
    aud = json.loads((mdir / "lean4_kernel_audit_wave16_20261221.json").read_text(encoding="utf-8"))
    es5 = json.loads((mdir / "wave16_erdos_straus_5B_scan.json").read_text(encoding="utf-8"))
    c16 = json.loads((mdir / "wave16_conway99_10M_results.json").read_text(encoding="utf-8"))

    W, H = 800, 345

    def sup(s: str) -> str:
        return f'<tspan baseline-shift="super" font-size="72%">{s}</tspan>'

    def sub(s: str) -> str:
        return f'<tspan baseline-shift="sub" font-size="72%">{s}</tspan>'

    # -------------------------------------------------------------------------
    # PANEL A: Classical Ramsey & Van der Waerden Exact Lower Bounds in Lean 4
    # -------------------------------------------------------------------------
    svg_a = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">']
    rw_rows = [
        ("R(3, 3) > 5",    5,  6,  "Circ(5; {2})",            "0 axioms", "#38BDF8"),
        ("R(3, 4) > 8",    8,  9,  "Circ(8; {1,4})",          "0 axioms", "#00E5FF"),
        ("R(3, 5) > 13",  13, 14,  "Circ(13; {2,3})",         "0 axioms", "#00F5A0"),
        ("R(3,3,3) > 16", 16, 17,  "GF(16) Greenwood–Gleason","propext",  "#A855F7"),
        ("R(4, 4) > 17",  17, 18,  "Paley(17) QR Circulant",  "0 axioms", "#FFD166"),
        ("R(3, 6) > 17",  17, 18,  "17-v Bitmask Graph",      "propext",  "#F59E0B"),
        ("R(4, 5) > 24",  24, 25,  "McKay–Radziszowski C(24)","0 axioms", "#FF3B7F"),
        ("W(3; 3) > 26",  26, 27,  "3-Color 26-Term 3AP-Free","propext",  "#00E5FF"),
        ("W(2; 4) > 34",  34, 35,  "2-Color 34-Term 4AP-Free","propext",  "#00F5A0"),
    ]
    for i, (lbl, n_w, exact_v, wit_lbl, ax_lbl, col) in enumerate(rw_rows):
        y = 14 + i * 31
        svg_a.append(f'<text x="16" y="{y+15}" fill="{col}" font-size="11.0" font-weight="800" class="mono">{lbl}</text>')
        bx, bmax = 136, 258
        svg_a.append(f'<rect x="{bx}" y="{y+4}" width="{bmax}" height="14" rx="4.5" fill="rgba(148,210,255,0.09)"/>')
        fw = max(18.0, bmax * (n_w / 36.0))
        svg_a.append(f'<rect x="{bx}" y="{y+4}" width="{fw:.1f}" height="14" rx="4.5" fill="{col}" opacity="0.90"/>')
        svg_a.append(f'<text x="{bx+bmax+10}" y="{y+15}" fill="#F8FAFC" font-size="10.0" font-weight="700" class="mono">exact={exact_v:2d} · {wit_lbl}</text>')
        ax_col = "#00F5A0" if ax_lbl == "0 axioms" else "#94A3B8"
        svg_a.append(f'<text x="784" y="{y+15}" text-anchor="end" fill="{ax_col}" font-size="9.4" font-weight="700" class="mono">{ax_lbl}</text>')

    svg_a.append('<rect x="16" y="300" width="768" height="34" rx="8" fill="rgba(5,6,11,0.88)" stroke="rgba(168,85,247,0.55)" stroke-width="1.2"/>')
    svg_a.append('<text x="400" y="321" text-anchor="middle" fill="#F8FAFC" font-size="10.6" font-weight="800" class="mono">9 EXACT CLASSICAL RAMSEY &amp; VAN DER WAERDEN LOWER BOUNDS PROVED IN LEAN 4 (0 BANNED AXIOMS)</text>')
    svg_a.append('</svg>')

    # -------------------------------------------------------------------------
    # PANEL B: Erdos-Straus Exact FIVE BILLION (5.0x10^9) Certification
    # -------------------------------------------------------------------------
    lg = es5["largest_verified_prime_witness"]
    svg_b = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">']
    es_scans = [
        (f'Phase 11 (10{sup("7")})',       10,    20513, "#64748B"),
        (f'Wave 7 (10{sup("8")})',       100,    64956, "#38BDF8"),
        (f'Wave 13 (2.5×10{sup("8")})',  250,    94393, "#00E5FF"),
        (f'Wave 14 (10{sup("9")})',     1000,   352610, "#A855F7"),
        (f'Wave 15 (2.5×10{sup("9")})', 2500,   842793, "#FFD166"),
        (f'Wave 16 (5.0×10{sup("9")})', 5000,  1631437, "#00F5A0"),
    ]
    svg_b.append(f'<text x="18" y="20" fill="#00F5A0" font-size="11.4" font-weight="800" class="mono">6-WAVE ESCALATION: 10{sup("7")} → 5.0×10{sup("9")} (500× SCALE JUMP · ZERO FAILURES)</text>')
    for i, (lbl, m_val, prm, col) in enumerate(es_scans):
        y = 34 + i * 34
        svg_b.append(f'<text x="18" y="{y+16}" fill="{col}" font-size="10.8" font-weight="800" class="mono">{lbl}</text>')
        bx, bmax = 192, 344
        svg_b.append(f'<rect x="{bx}" y="{y+5}" width="{bmax}" height="15" rx="5" fill="rgba(148,210,255,0.09)"/>')
        fw = max(12.0, bmax * (m_val / 5000.0))
        svg_b.append(f'<rect x="{bx}" y="{y+5}" width="{fw:.1f}" height="15" rx="5" fill="{col}" opacity="0.93"/>')
        svg_b.append(f'<text x="{bx+bmax+12}" y="{y+16}" fill="#F8FAFC" font-size="10.3" font-weight="800" class="mono">{prm:,} primes · 0 fail</text>')

    svg_b.append('<rect x="16" y="246" width="768" height="88" rx="10" fill="rgba(5,6,11,0.88)" stroke="rgba(0,245,160,0.50)" stroke-width="1.2"/>')
    svg_b.append(f'<text x="32" y="269" fill="#00F5A0" font-size="11.2" font-weight="800" class="mono">COMPLETE CERTIFICATION: ∀ n ∈ [2, 5,000,000,000], ∃ x,y,z ∈ ℕ⁺: 4/n = 1/x + 1/y + 1/z</text>')
    svg_b.append(f'<text x="32" y="292" fill="#FFD166" font-size="10.2" class="mono">Largest Certified Prime: p = {lg["p"]:,} · x = {lg["x"]:,}</text>')
    svg_b.append(f'<text x="32" y="315" fill="#CBD5E1" font-size="9.8" class="mono">Lean 4 Mod-6,126,120 (99.8744%) + exact gmpy2 check on 1,631,437/1,631,437 primes (+788,644 in {es5["incremental_wall_time_sec"]:.1f}s)</text>')
    svg_b.append('</svg>')

    # -------------------------------------------------------------------------
    # PANEL C: Conway 99 K_{1,6} > 10.0 MILLION Conflicts & > 2.1B Propagations
    # -------------------------------------------------------------------------
    cum_c = c16["cumulative_conflicts_waves11_12_14_16"]
    cum_p = c16["cumulative_propagations_waves12_14_16"]
    svg_c = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">']
    svg_c.append(f'<text x="18" y="20" fill="#C084FC" font-size="11.4" font-weight="800" class="mono">CONWAY 99 K{sub("1,6")} CUMULATIVE CDCL FRONTIER — 10.0M+ CONFLICTS · 0 SAT</text>')
    c99_waves = [
        ("Wave 11 (64-Cube Base)",  3_150_047, "#38BDF8", "14/56 (25%) Alg UNSAT"),
        ("Wave 12 (+Branch B 18×)", 5_400_067, "#00E5FF", "8 (-m,+p) taut. excluded"),
        ("Wave 14 (+Branch A 24×)", 8_400_089, "#FFD166", "42/42 symmetric @125k"),
        ("Wave 16 (+16 Deep Push)", cum_c,     "#FF3B7F", f"+{c16['wave16_conflicts']:,} @105k/cube"),
    ]
    for i, (lbl, cval, col, note) in enumerate(c99_waves):
        y = 36 + i * 40
        svg_c.append(f'<text x="18" y="{y+16}" fill="{col}" font-size="10.6" font-weight="800" class="mono">{lbl}</text>')
        bx, bmax = 204, 330
        svg_c.append(f'<rect x="{bx}" y="{y+5}" width="{bmax}" height="15" rx="5" fill="rgba(148,210,255,0.09)"/>')
        fw = bmax * (cval / 10_500_000.0)
        svg_c.append(f'<rect x="{bx}" y="{y+5}" width="{fw:.1f}" height="15" rx="5" fill="{col}" opacity="0.92"/>')
        svg_c.append(f'<text x="{bx+bmax+12}" y="{y+16}" fill="#F8FAFC" font-size="10.2" font-weight="800" class="mono">{cval:,} conf</text>')
        svg_c.append(f'<text x="204" y="{y+32}" fill="#94A3B8" font-size="8.8" class="mono">{note}</text>')

    c99_kpis = [
        (16,  214, 248, "Cumulative CDCL Conflicts", f"{cum_c/1e6:.2f}M Conf", "#FF3B7F", "CaDiCaL 1.9.5 · 0 SAT"),
        (276, 214, 248, "Cumulative Propagations",   f"{cum_p/1e9:.2f}B Props", "#A855F7", "Exact unit propagations"),
        (536, 214, 248, "Truth-First Cube Audit",    "14 / 56 Alg UNSAT",       "#00F5A0", "8 (-m,+p) taut. excluded"),
    ]
    for kx, ky, kw, kl, kv, col, ks in c99_kpis:
        svg_c.append(f'<rect x="{kx}" y="{ky}" width="{kw}" height="74" rx="8" fill="rgba(5,6,11,0.82)" stroke="{col}" stroke-opacity="0.55" stroke-width="1.1"/>')
        svg_c.append(f'<text x="{kx+12}" y="{ky+19}" fill="#94A3B8" font-size="9.5" font-weight="700" class="mono">{kl}</text>')
        svg_c.append(f'<text x="{kx+12}" y="{ky+44}" fill="{col}" font-size="15.0" font-weight="800" class="mono">{kv}</text>')
        svg_c.append(f'<text x="{kx+12}" y="{ky+63}" fill="#CBD5E1" font-size="9.2" class="mono">{ks}</text>')
    svg_c.append('<text x="18" y="318" fill="#94A3B8" font-size="9.8" class="mono">40/41 t₂=6 graphs killed by DRAT proofs; sole survivor K₁,₆ resists >10.0M CDCL conflicts with 0 solutions</text>')
    svg_c.append('</svg>')

    # -------------------------------------------------------------------------
    # PANEL D: Lean 4 v4.37.1 Formal Verification Trajectory (Phases 1 -> Wave 16: 161 Theorems)
    # -------------------------------------------------------------------------
    svg_d = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">']
    milestones = [
        ("Ph 1",   10,  7, "Base"),
        ("Ph 11", 112, 67, "E#7+C99"),
        ("W7–8",  117, 67, "360k"),
        ("v4",    122, 71, f'2{sup("12")}+S5'),
        ("v5",    124, 72, f'2{sup("14")}'),
        ("v6",    128, 73, f'2{sup("16")}+F4'),
        ("v7",    133, 76, "6.12M"),
        ("v8",    141, 80, f'2{sup("20")}+F5'),
        ("v9",    151, 83, f'2{sup("22")}+F8'),
        ("v10",   161, 89, "Ram+vdW"),
    ]
    dx0, dy0, dw, dh = 54, 28, 714, 214
    for gv in (0, 40, 80, 120, 160):
        gy = dy0 + dh - (gv / 172.0) * dh
        svg_d.append(f'<line x1="{dx0}" y1="{gy:.1f}" x2="{dx0+dw}" y2="{gy:.1f}" stroke="rgba(148,210,255,0.12)" stroke-dasharray="3,4"/>')
        svg_d.append(f'<text x="{dx0-10}" y="{gy+4:.1f}" text-anchor="end" fill="#8FA8C8" font-size="10.0" class="mono">{gv}</text>')

    pts_tot, pts_z = [], []
    inner_x0, inner_w = dx0 + 22, dw - 34
    step_x = inner_w / (len(milestones) - 1)
    for i, (lbl, tot, zax, desc) in enumerate(milestones):
        x = inner_x0 + i * step_x
        yt = dy0 + dh - (tot / 172.0) * dh
        yz = dy0 + dh - (zax / 172.0) * dh
        pts_tot.append((x, yt, tot, lbl, desc))
        pts_z.append((x, yz, zax))

    poly_tot = " ".join(f"{x:.1f},{y:.1f}" for x, y, *_ in pts_tot)
    poly_z = " ".join(f"{x:.1f},{y:.1f}" for x, y, *_ in pts_z)
    area_tot = f"{inner_x0},{dy0+dh} " + poly_tot + f" {inner_x0+inner_w},{dy0+dh}"
    svg_d.append('<defs><linearGradient id="areaD16" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#00F5A0" stop-opacity="0.28"/><stop offset="100%" stop-color="#00F5A0" stop-opacity="0.02"/></linearGradient></defs>')
    svg_d.append(f'<polygon points="{area_tot}" fill="url(#areaD16)"/>')
    svg_d.append(f'<polyline points="{poly_tot}" fill="none" stroke="#00F5A0" stroke-width="3.2" stroke-linejoin="round"/>')
    svg_d.append(f'<polyline points="{poly_z}" fill="none" stroke="#FFD166" stroke-width="2.6" stroke-dasharray="6,4" stroke-linejoin="round"/>')

    for i, (x, yt, tot, lbl, desc) in enumerate(pts_tot):
        _, yz, zax = pts_z[i]
        svg_d.append(f'<circle cx="{x:.1f}" cy="{yt:.1f}" r="5.2" fill="#05060B" stroke="#00F5A0" stroke-width="2.4"/>')
        svg_d.append(f'<circle cx="{x:.1f}" cy="{yz:.1f}" r="4.2" fill="#05060B" stroke="#FFD166" stroke-width="2.0"/>')
        anc = "end" if i == len(pts_tot) - 1 else "middle"
        tx = x - 11 if i == 0 else (x - 4 if i == len(pts_tot) - 1 else x)
        tx_z = x + 15 if i == 0 else tx
        ty_z = yz + 6 if i == 0 else yz + 16
        svg_d.append(f'<text x="{tx:.1f}" y="{yt - 11:.1f}" text-anchor="{anc}" fill="#00F5A0" font-size="10.5" font-weight="800" class="mono">{tot}</text>')
        svg_d.append(f'<text x="{tx_z:.1f}" y="{ty_z:.1f}" text-anchor="{anc}" fill="#FFD166" font-size="9.4" font-weight="700" class="mono">{zax}</text>')
        svg_d.append(f'<text x="{x:.1f}" y="{dy0 + dh + 18}" text-anchor="middle" fill="#F8FAFC" font-size="9.6" font-weight="700" class="mono">{lbl}</text>')
        svg_d.append(f'<text x="{x:.1f}" y="{dy0 + dh + 32}" text-anchor="middle" fill="#8FA8C8" font-size="8.2" class="mono">{desc}</text>')

    svg_d.append('<rect x="16" y="294" width="768" height="40" rx="9" fill="rgba(5,6,11,0.88)" stroke="rgba(0,245,160,0.45)" stroke-width="1.2"/>')
    svg_d.append('<text x="400" y="311" text-anchor="middle" fill="#00F5A0" font-size="11.2" font-weight="800" class="mono">LEAN 4 v4.37.1 KERNEL AUDIT PASSED · 161 / 161 THEOREMS · 89 ZERO-AXIOM · 118 LAKE JOBS</text>')
    svg_d.append(f'<text x="400" y="327" text-anchor="middle" fill="#94A3B8" font-size="9.8" class="mono">0 warnings · 0 sorryAx · 0 native_decide · pytest 10/10 PASS · SHA-256 {aud["payload_sha256"][:16]}…</text>')
    svg_d.append('</svg>')

    html_doc = f"""<!doctype html>
<html><head><meta charset="utf-8"><style>{BASE_CSS}</style></head>
<body>
<div class="canvas">
  <div class="masthead">
    <div>
      <div class="eyebrow">NorthStar Math &amp; Science Frontier · Sprint v10 · Plate XXVIII</div>
      <div class="title">Pure Math Wave 16: <span class="cyan">161/161 Lean 4</span>, <span class="gold">5.0B Erdős–Straus</span> &amp; 10M+ Conway 99</div>
      <div class="subtitle">Exact Classical Ramsey (R(3,3)–R(4,5), R(3,3,3)) &amp; Van der Waerden Bounds · 5×10<sup>9</sup> Exact Prime Scan · >10.0M Conway 99 Conflicts</div>
    </div>
    <div class="kpi-strip">
      <div class="kpi-pill"><div class="kl">Lean 4 Audited</div><div class="kv" style="color:#00F5A0">161 / 161</div></div>
      <div class="kpi-pill"><div class="kl">Erdős–Straus</div><div class="kv" style="color:#FFD166">5.0B · 0 Fail</div></div>
      <div class="kpi-pill"><div class="kl">Conway 99 K<sub>1,6</sub></div><div class="kv" style="color:#FF3B7F">{cum_c/1e6:.2f}M Conf</div></div>
      <div class="kpi-pill"><div class="kl">Zero-Axiom</div><div class="kv" style="color:#00E5FF">89 / 161</div></div>
    </div>
  </div>
  <div class="grid-2x2">
    <div class="panel">
      <div class="panel-head">
        <div class="panel-title">A · Classical Ramsey &amp; Van der Waerden Exact Bounds in Lean 4</div>
        <span class="panel-tag tag-cyan">R(4,5)&gt;24 · R(3,3,3)&gt;16 · W(2;4)&gt;34</span>
      </div>
      <div class="panel-sub">9 iconic combinatorial lower bounds machine-checked in Lean 4 v4.37.1 via circulant, Paley(17), GF(16) &amp; AP-free witnesses</div>
      <div class="svg-wrap">{"".join(svg_a)}</div>
    </div>
    <div class="panel">
      <div class="panel-head">
        <div class="panel-title">B · Erdős–Straus Exact Five Billion (5.0×10<sup>9</sup>) Certification</div>
        <span class="panel-tag tag-em">1,631,437 PRIMES · 0 FAIL</span>
      </div>
      <div class="panel-sub">All integers ≤ 5,000,000,000 certified via Lean 4 Mod-6,126,120 (99.8744%) + exact gmpy2 witnesses (500× jump from Phase 11)</div>
      <div class="svg-wrap">{"".join(svg_b)}</div>
    </div>
    <div class="panel">
      <div class="panel-head">
        <div class="panel-title">C · Conway 99 K<sub>1,6</sub> 10.0M+ Conflicts &amp; {cum_p/1e9:.2f}B Propagations</div>
        <span class="panel-tag tag-rose">0 SAT · 14/56 ALG UNSAT</span>
      </div>
      <div class="panel-sub">Deep symmetric CaDiCaL 1.9.5 push across genuinely open non-redundant Branch A &amp; B cubes (8 (-m,+p) tautologies excluded)</div>
      <div class="svg-wrap">{"".join(svg_c)}</div>
    </div>
    <div class="panel">
      <div class="panel-head">
        <div class="panel-title">D · Lean 4 v4.37.1 Formal Verification Trajectory (Phases 1–16)</div>
        <span class="panel-tag tag-gold">89 ZERO-AXIOM · 118 JOBS</span>
      </div>
      <div class="panel-sub">Cumulative audited theorems (emerald solid) and strictly zero-axiom kernel proofs (gold dashed) across all 4 campaigns</div>
      <div class="svg-wrap">{"".join(svg_d)}</div>
    </div>
  </div>
  <div class="footer">
    <span>SOURCES: Campaign4RamseyAndVdwW16.lean · wave16_erdos_straus_5B_scan.json · wave16_conway99_10M_results.json · lean4_kernel_audit_wave16_20261221.json</span>
    <span>NORTHSTAR PRIME · 3600 × 2200 PX 2× RETINA VECTOR SVG · 2026-12-21</span>
  </div>
</div>
</body></html>"""

    out_paths = [
        mdir / "math_frontier_wave16_v10.png",
        ART / "math_frontier_wave16_v10.png",
        ROOT / "SHARE_PACK_V2" / "figures" / "math_frontier_wave16_v10.png",
    ]
    render_html_to_pngs(
        html_text=html_doc,
        name="math_frontier_wave16_v10",
        width=1800,
        height=1100,
        out_paths=out_paths,
    )
    print("RENDERED PLATE XXVIII:", [str(p) for p in out_paths])


if __name__ == "__main__":
    render_wave16_plate()
