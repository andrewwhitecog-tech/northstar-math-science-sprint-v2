"""Wave 7 — Frankl's Union-Closed Sets Conjecture n = 8 Frontier Probe (2^256 space)
enabled by:
1. Wave 7 100% exhaustive proof of n <= 7 (243/243 sizes UNSAT) => x[255] = 1, c_e >= 1
2. Lean 4 frankl_singleton_membership_theorem => 8 singletons excluded
3. Lean 4 frankl_doubleton_membership_theorem => 28 doubletons excluded
4. Exact arithmetic pigeonhole (min subset weight sum > 8 * ((m-1)//2)) + Dual Horn OR-Tools CP-SAT!
"""
from __future__ import annotations

import hashlib
import json
import time
from pathlib import Path
from ortools.sat.python import cp_model

OUT_PATH = Path(r"F:\NORTHSTAR_OS\Projects\NSP_MATH_SCIENCE_SPRINT_V2_20261219\math_frontier\wave7_frankl_n8_frontier.json")
MIRROR_PATH = Path(r"F:\NORTHSTAR_OS\Projects\INNOVATIVE_MATH_PROOFS\receipts\wave7_frankl_n8_frontier_20261219.json")


def min_weight_sum_n8(m: int) -> int | None:
    if m > 220:
        return None
    rem = m - 1
    total = 8  # x[255] = 1 forced
    pool = [(0, 1), (3, 56), (4, 70), (5, 56), (6, 28), (7, 8)]
    for sz, cnt in pool:
        take = min(rem, cnt)
        total += take * sz
        rem -= take
        if rem == 0:
            break
    return total


def solve_n8_cpsat(m: int, time_limit_s: float = 10.0, workers: int = 4) -> dict:
    t0 = time.perf_counter()
    max_c = (m - 1) // 2
    min_w = min_weight_sum_n8(m)
    if min_w is None:
        return {"n": 8, "m": m, "status": "INFEASIBLE", "method": "pigeonhole_card_gt_220", "wall_time_sec": 0.0}
    if min_w > 8 * max_c:
        return {
            "n": 8, "m": m, "status": "INFEASIBLE",
            "method": "pigeonhole_weight_sum_exceeds_8_max_c",
            "wall_time_sec": 0.0, "min_weight_sum": min_w, "max_freq_sum_bound": 8 * max_c,
        }

    n = 8
    n_sub = 1 << n
    allowed = [k for k in range(n_sub) if k.bit_count() not in (1, 2)]
    model = cp_model.CpModel()
    x = {k: model.new_bool_var(f"x_{k}") for k in allowed}
    model.add(sum(x.values()) == m)
    model.add(x[n_sub - 1] == 1)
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
    counts = []
    for e in range(n):
        c_e = model.new_int_var(1, max_c, f"c_{e}")
        model.add(c_e == sum(x[k] for k in allowed if (k >> e) & 1))
        counts.append(c_e)
    for e in range(n - 1):
        model.add(counts[e] >= counts[e + 1])
    model.add(sum(k.bit_count() * x[k] for k in allowed) <= 8 * max_c)

    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = time_limit_s
    solver.parameters.num_search_workers = workers
    status = solver.solve(model)
    return {
        "n": 8, "m": m, "status": solver.status_name(status),
        "method": "dual_horn_cpsat_singleton_doubleton",
        "wall_time_sec": round(time.perf_counter() - t0, 3),
        "min_weight_sum": min_w, "max_freq_sum_bound": 8 * max_c,
    }


def main() -> None:
    t0 = time.perf_counter()
    pigeonhole_ms = [m for m in range(2, 257) if (min_weight_sum_n8(m) is None or min_weight_sum_n8(m) > 8 * ((m - 1) // 2))]
    rem_ms = [m for m in range(2, 257) if m not in set(pigeonhole_ms)]
    print(f"n=8 total sizes: 255 | Instant arithmetic pigeonhole kills: {len(pigeonhole_ms)} | Remaining: {len(rem_ms)} ({min(rem_ms)}..{max(rem_ms)})", flush=True)

    results = [solve_n8_cpsat(m) for m in pigeonhole_ms]
    # Probe low boundary (ascending) and high boundary (descending) with 6s timeout
    low_probe = rem_ms[:12]
    high_probe = rem_ms[-10:][::-1]
    for label, batch in [("low", low_probe), ("high", high_probe)]:
        for m in batch:
            rec = solve_n8_cpsat(m, time_limit_s=6.0, workers=4)
            results.append(rec)
            print(f"n=8 ({label}) m={m:3d}: {rec['status']:10s} ({rec['wall_time_sec']:6.3f}s)", flush=True)
            if rec["status"] != "INFEASIBLE":
                break

    results.sort(key=lambda r: r["m"])
    inf_cnt = sum(1 for r in results if r["status"] == "INFEASIBLE")
    pigeon_cnt = sum(1 for r in results if r["method"].startswith("pigeonhole"))
    cpsat_cnt = sum(1 for r in results if r["method"].startswith("dual_horn") and r["status"] == "INFEASIBLE")
    payload = {
        "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "n": 8,
        "total_sizes": 255,
        "infeasible_count": inf_cnt,
        "pigeonhole_infeasible_count": pigeon_cnt,
        "cpsat_infeasible_count": cpsat_cnt,
        "pigeonhole_m_min_continuous_upper": min(m for m in pigeonhole_ms if m > 100),
        "pigeonhole_m_max_low": max([m for m in pigeonhole_ms if m < 50], default=None),
        "wall_time_sec": round(time.perf_counter() - t0, 3),
        "results": results,
    }
    payload["payload_sha256"] = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    OUT_PATH.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    MIRROR_PATH.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"DONE n=8: {inf_cnt}/255 INFEASIBLE (pigeonhole={pigeon_cnt}, cpsat={cpsat_cnt}) in {payload['wall_time_sec']}s", flush=True)


if __name__ == "__main__":
    main()
