"""Wave 11 (Sprint v5) — Conway's 99-Graph Problem (srg(99,14,1,2))
64-Cube Parallel CaDiCaL 1.9.5 Attack on Lone t_2 = 6 Survivor K_{1,6} (32 Cubes/Branch A & B)!
Expands Wave 8's 32-cube sweep (2.16M conflicts, 8/32 UNSAT) to 64 disjoint 5-var cubes
with 75,000 conflicts/cube (~4.8M conflict budget across 4 CPU workers).
"""
from __future__ import annotations

import hashlib
import json
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

sys.path.insert(0, str(Path(r"F:\NORTHSTAR_OS\Projects\INNOVATIVE_MATH_PROOFS\experiments")))
from wave8_conway99_k16_cube_conquer import build_k16_cnf, solve_cube

OUT_PATH = Path(r"F:\NORTHSTAR_OS\Projects\NSP_MATH_SCIENCE_SPRINT_V2_20261219\math_frontier\wave11_conway99_k16_64cube.json")
MIRROR_PATH = Path(r"F:\NORTHSTAR_OS\Projects\INNOVATIVE_MATH_PROOFS\receipts\wave11_conway99_k16_64cube_20261220.json")


def main() -> None:
    t_all = time.perf_counter()
    summary: dict = {
        "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "cube_depth_per_branch": 5,
        "cubes_per_branch": 32,
        "total_cubes": 64,
        "conflict_budget_per_cube": 75_000,
        "branches": {},
    }

    for br in ("A", "B"):
        clauses, nvars, cvars, meta = build_k16_cnf(br)
        c5 = cvars[:5]
        assert len(c5) == 5, f"Need 5 cube vars, got {len(c5)}"
        tasks = []
        for cid in range(32):
            assump = [c5[i] if ((cid >> i) & 1) else -c5[i] for i in range(5)]
            tasks.append((br, cid, assump, clauses, 75_000))

        t_br = time.perf_counter()
        cube_results = []
        with ProcessPoolExecutor(max_workers=4) as ex:
            futs = [ex.submit(solve_cube, t) for t in tasks]
            for fut in as_completed(futs):
                cr = fut.result()
                cube_results.append(cr)
        cube_results.sort(key=lambda x: x["cube_id"])
        unsat_c = sum(1 for x in cube_results if x["status"] == "UNSAT")
        sat_c = sum(1 for x in cube_results if x["status"] == "SAT")
        tot_conf = sum(int(x["conflicts"]) for x in cube_results)
        dt_br = round(time.perf_counter() - t_br, 3)
        print(
            f"Wave 11 K_{{1,6}} Branch {br} (32 cubes, vars={nvars}, clauses={len(clauses)}): "
            f"UNSAT={unsat_c}/32, SAT={sat_c}/32, conflicts={tot_conf:,} in {dt_br}s",
            flush=True,
        )
        summary["branches"][br] = {
            **meta,
            "cubes_total": 32,
            "cubes_unsat": unsat_c,
            "cubes_sat": sat_c,
            "total_conflicts": tot_conf,
            "wall_time_sec": dt_br,
            "cube_results": cube_results,
        }

    tot_unsat = sum(summary["branches"][b]["cubes_unsat"] for b in ("A", "B"))
    tot_sat = sum(summary["branches"][b]["cubes_sat"] for b in ("A", "B"))
    tot_conf_all = sum(summary["branches"][b]["total_conflicts"] for b in ("A", "B"))
    summary["total_cubes_unsat"] = tot_unsat
    summary["total_cubes_sat"] = tot_sat
    summary["total_conflicts_all"] = tot_conf_all
    summary["unsat_pct"] = round(100.0 * tot_unsat / 64.0, 2)
    summary["total_wall_time_sec"] = round(time.perf_counter() - t_all, 3)
    summary["payload_sha256"] = hashlib.sha256(json.dumps(summary, sort_keys=True).encode()).hexdigest()
    OUT_PATH.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    MIRROR_PATH.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(
        f"WAVE 11 CONWAY 99 64-CUBE DONE: {tot_unsat}/64 UNSAT ({summary['unsat_pct']}%), "
        f"SAT={tot_sat}, total_conflicts={tot_conf_all:,} in {summary['total_wall_time_sec']}s",
        flush=True,
    )


if __name__ == "__main__":
    main()
