"""Wave 11b (Sprint v5 Booster) — Push Frankl n = 8 from 179/255 (70.2%) past 75% (>= 192/255)!
Runs on clean CPU (6 workers, 45s/size) with Lean 4 tripleton cut + exact union-closure Horn clauses
targeting the highest-yield unproved low-m (11..32) and upper-mid (78..64, 99..91) sizes.
"""
from __future__ import annotations

import hashlib
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(r"F:\NORTHSTAR_OS\Projects\INNOVATIVE_MATH_PROOFS\experiments")))
from wave11_frankl_n8_sprint_v5 import OUT_PATH, MIRROR_PATH, solve_n8_with_tripleton_cut, save_state


def main() -> None:
    t0 = time.perf_counter()
    data = json.loads(OUT_PATH.read_text(encoding="utf-8"))
    by_m = {int(r["m"]): r for r in data["results"]}
    base_elapsed = float(data.get("wall_time_sec", 0.0))

    # Target the highest-yield unproved sizes:
    # 1) Low EVEN sizes (x[0]=0 + tripleton cut!): 18, 20, 22, 24, 26, 28, 30, 32, 34, 36
    # 2) Upper EVEN sizes just below 80: 78, 76, 74, 72, 70, 68
    # 3) Low ODD sizes that timed out during presolve (conf=0): 11, 13, 15, 17, 19, 21
    # 4) Upper ODD sizes just below 100: 99, 97, 95
    batches = [
        ("low_even_boost", [18, 20, 22, 24, 26, 28, 30, 32, 34, 36], 45.0, 3),
        ("high_even_boost", [78, 76, 74, 72, 70, 68], 45.0, 3),
        ("low_odd_boost", [11, 13, 15, 17, 19, 21], 45.0, 3),
        ("high_odd_boost", [99, 97, 95], 45.0, 2),
    ]

    for bname, ms, tlim, max_unk in batches:
        unk_streak = 0
        for m in ms:
            if m in by_m and by_m[m]["status"] == "INFEASIBLE":
                continue
            rec = solve_n8_with_tripleton_cut(m, time_limit_s=tlim, workers=6)
            by_m[m] = rec
            inf_now = sum(1 for r in by_m.values() if r["status"] == "INFEASIBLE")
            print(f"[{bname:15s}] m={m:3d}: {rec['status']:10s} ({rec['wall_time_sec']:6.2f}s, conf={rec['conflicts']:6d}) | TOTAL={inf_now}/255 ({100*inf_now/255:.1f}%)", flush=True)
            save_state(data, by_m, base_elapsed + (time.perf_counter() - t0))
            if rec["status"] == "INFEASIBLE":
                unk_streak = 0
            else:
                unk_streak += 1
                if unk_streak >= max_unk:
                    print(f"  -> stopping {bname} after {max_unk} consecutive UNKNOWNs", flush=True)
                    break

    final = json.loads(OUT_PATH.read_text(encoding="utf-8"))
    print(f"WAVE 11b FRANKL n=8 BOOST DONE: {final['infeasible_count']}/255 ({final['coverage_pct']}%) INFEASIBLE", flush=True)


if __name__ == "__main__":
    main()
