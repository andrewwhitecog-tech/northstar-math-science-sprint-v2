"""Wave 11 (Sprint v5) — Frankl Union-Closed Conjecture n = 8 Push Past 75% (>= 192 / 255)!
Upgrades Wave 8 CP-SAT with our Lean 4 Kernel-Verified `frankl_tripleton_frequency_sum_ge_length` cut:
  For every 3-element set T = {a, b, c}: x[T] == 1 ==> c_a + c_b + c_c >= m!
Targets the highest-yield unproved even sizes (88 down to 48), odd upper gap (121..113, 99..75),
and low frontier (9..24), saving incrementally to both Sprint v2/v5 math_frontier and receipts/.
"""
from __future__ import annotations

import hashlib
import json
import time
from pathlib import Path
from ortools.sat.python import cp_model

BASE_PATH = Path(r"F:\NORTHSTAR_OS\Projects\NSP_MATH_SCIENCE_SPRINT_V2_20261219\math_frontier\wave8_frankl_n8_deep_results.json")
OUT_PATH = Path(r"F:\NORTHSTAR_OS\Projects\NSP_MATH_SCIENCE_SPRINT_V2_20261219\math_frontier\wave11_frankl_n8_v5_results.json")
MIRROR_PATH = Path(r"F:\NORTHSTAR_OS\Projects\INNOVATIVE_MATH_PROOFS\receipts\wave11_frankl_n8_v5_20261220.json")


def solve_n8_with_tripleton_cut(m: int, time_limit_s: float = 20.0, workers: int = 4) -> dict:
    t0 = time.perf_counter()
    n = 8
    n_sub = 1 << n
    max_c = (m - 1) // 2
    even = (m % 2 == 0)
    allowed = [k for k in range(n_sub) if k.bit_count() not in (1, 2) and not (even and k == 0)]

    model = cp_model.CpModel()
    x = {k: model.new_bool_var(f"x_{k}") for k in allowed}
    model.add(sum(x.values()) == m)
    model.add(x[n_sub - 1] == 1)

    # Exact union-closure Horn clauses
    n_a = len(allowed)
    for i in range(n_a):
        a = allowed[i]
        if a == 0:
            continue
        for j in range(i + 1, n_a):
            b = allowed[j]
            u = a | b
            if u != a and u != b:
                model.add_bool_or([x[a].negated(), x[b].negated(), x[u]])

    # Element frequencies + S_8 symmetry breaking c_0 >= c_1 >= ... >= c_7 >= 1
    counts = []
    for e in range(n):
        c_e = model.new_int_var(1, max_c, f"c_{e}")
        model.add(c_e == sum(x[k] for k in allowed if (k >> e) & 1))
        counts.append(c_e)
    for e in range(n - 1):
        model.add(counts[e] >= counts[e + 1])

    # Global weight-sum cut
    model.add(sum(k.bit_count() * x[k] for k in allowed) <= 8 * max_c)

    # NEW Wave 11 Lean-4-Verified Tripleton Cut (`frankl_tripleton_frequency_sum_ge_length`):
    # If {a,b,c} ∈ F, then c_a + c_b + c_c >= m!
    for k in allowed:
        if k.bit_count() == 3:
            elems = [e for e in range(n) if (k >> e) & 1]
            model.add(counts[elems[0]] + counts[elems[1]] + counts[elems[2]] >= m).only_enforce_if(x[k])

    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = time_limit_s
    solver.parameters.num_search_workers = workers
    status = solver.solve(model)
    return {
        "n": 8, "m": m, "status": solver.status_name(status),
        "method": "dual_horn_tripleton_cut_cpsat_v5_even" if even else "dual_horn_tripleton_cut_cpsat_v5",
        "wall_time_sec": round(time.perf_counter() - t0, 3),
        "conflicts": int(solver.num_conflicts),
    }


def save_state(data: dict, by_m: dict[int, dict], elapsed_add: float) -> None:
    results = [by_m[k] for k in sorted(by_m)]
    inf_ms = [r["m"] for r in results if r["status"] == "INFEASIBLE"]
    pigeon_cnt = sum(1 for r in results if r["method"].startswith("pigeonhole"))
    cpsat_cnt = sum(1 for r in results if (not r["method"].startswith("pigeonhole")) and r["status"] == "INFEASIBLE")
    payload = {
        "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "n": 8,
        "total_sizes": 255,
        "infeasible_count": len(inf_ms),
        "coverage_pct": round(100.0 * len(inf_ms) / 255.0, 2),
        "pigeonhole_infeasible_count": pigeon_cnt,
        "cpsat_infeasible_count": cpsat_cnt,
        "infeasible_ms": inf_ms,
        "remaining_ms": [m for m in range(2, 257) if m not in set(inf_ms)],
        "wall_time_sec": round(elapsed_add, 3),
        "results": results,
    }
    payload["payload_sha256"] = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    OUT_PATH.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    MIRROR_PATH.write_text(json.dumps(payload, indent=2), encoding="utf-8")


def main() -> None:
    t0 = time.perf_counter()
    base = json.loads(BASE_PATH.read_text(encoding="utf-8"))
    by_m: dict[int, dict] = {int(r["m"]): r for r in base["results"]}

    # Priority waves:
    # 1) Odd upper gap 121, 119, 117, 115, 113 (closes 101..256 100% solid!)
    # 2) Even downward sweep 88, 86, ..., 44 (x[0]=0 + tripleton cut!)
    # 3) Odd downward sweep 99, 97, ..., 79
    # 4) Low frontier 9..20 (small families!)
    batches = [
        ("odd_upper_gap", [121, 119, 117, 115, 113], 22.0, 5),
        ("even_down", list(range(88, 42, -2)), 20.0, 4),
        ("odd_mid_down", list(range(99, 75, -2)), 18.0, 3),
        ("low_frontier", [9, 11, 13, 14, 15, 16, 17, 18, 19, 20], 18.0, 3),
    ]

    for bname, ms, tlim, max_unk in batches:
        unk_streak = 0
        for m in ms:
            if m in by_m and by_m[m]["status"] == "INFEASIBLE":
                continue
            rec = solve_n8_with_tripleton_cut(m, time_limit_s=tlim, workers=4)
            by_m[m] = rec
            inf_now = sum(1 for r in by_m.values() if r["status"] == "INFEASIBLE")
            print(f"[{bname:13s}] m={m:3d}: {rec['status']:10s} ({rec['wall_time_sec']:6.2f}s, conf={rec['conflicts']:6d}) | TOTAL={inf_now}/255 ({100*inf_now/255:.1f}%)", flush=True)
            save_state(base, by_m, time.perf_counter() - t0)
            if rec["status"] == "INFEASIBLE":
                unk_streak = 0
            else:
                unk_streak += 1
                if unk_streak >= max_unk:
                    print(f"  -> stopping {bname} after {max_unk} consecutive UNKNOWNs", flush=True)
                    break

    final = json.loads(OUT_PATH.read_text(encoding="utf-8"))
    print(f"WAVE 11 FRANKL n=8 DONE: {final['infeasible_count']}/255 ({final['coverage_pct']}%) INFEASIBLE in {final['wall_time_sec']}s", flush=True)


if __name__ == "__main__":
    main()
