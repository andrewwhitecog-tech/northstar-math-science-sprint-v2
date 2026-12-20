"""OR-Tools CP-SAT parallel solver for Schur S(5) = 160 (both palindromic & unrestricted)."""
from __future__ import annotations

import json
import time
from pathlib import Path
from ortools.sat.python import cp_model


def solve_cpsat(n: int = 160, k: int = 5, palindromic: bool = True, max_sec: float = 30.0) -> tuple[list[int] | None, float]:
    t0 = time.perf_counter()
    model = cp_model.CpModel()
    m = (n + 1) // 2 if palindromic else n

    def hid(x: int) -> int:
        return min(x, n + 1 - x) - 1 if palindromic else x - 1

    # Boolean vars x[u][c] = 1 iff element/orbit u has color c
    x = [[model.NewBoolVar(f"x_{u}_{c}") for c in range(k)] for u in range(m)]
    for u in range(m):
        model.AddExactlyOne(x[u])

    # Color-order symmetry breaking (1->0, 2->1, 3 in {0,1,2}, 4 in {0,1,2,3})
    model.Add(x[0][0] == 1)
    model.Add(x[1][1] == 1)
    model.Add(x[2][3] == 0)
    model.Add(x[2][4] == 0)

    seen = set()
    for a in range(1, n + 1):
        for b in range(a, n + 1):
            c_idx = a + b
            if c_idx > n:
                break
            uv = tuple(sorted(set((hid(a), hid(b), hid(c_idx)))))
            if uv not in seen:
                seen.add(uv)
                for col in range(k):
                    model.AddBoolOr([x[u][col].Not() for u in uv])

    solver = cp_model.CpSolver()
    solver.parameters.num_search_workers = 4
    solver.parameters.max_time_in_seconds = max_sec
    status = solver.Solve(model)
    dt = round(time.perf_counter() - t0, 3)
    print(f"CP-SAT n={n} k={k} pal={palindromic}: status={solver.StatusName(status)} dt={dt}s conflicts={solver.NumConflicts()}", flush=True)
    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        half = [next(c for c in range(k) if solver.Value(x[u][c])) for u in range(m)]
        full = [half[hid(i)] for i in range(1, n + 1)]
        for a in range(1, n + 1):
            for b in range(a, n + 1):
                if a + b <= n:
                    assert not (full[a - 1] == full[b - 1] == full[a + b - 1])
        return full, dt
    return None, dt


if __name__ == "__main__":
    # Try palindromic first (80 vars, 2160 triples), then unrestricted (160 vars), then cyclic Z_161!
    for pal, lim in [(True, 25.0), (False, 25.0)]:
        w, dt = solve_cpsat(160, 5, palindromic=pal, max_sec=lim)
        if w is not None:
            out = Path(r"F:\NORTHSTAR_OS\Projects\INNOVATIVE_MATH_PROOFS\receipts\schur5_160_witness.json")
            out.write_text(json.dumps({"n": 160, "k": 5, "palindromic": pal, "solve_sec": dt, "colors": w}), encoding="utf-8")
            print("SAVED VERIFIED S(5)=160 WITNESS ->", out, flush=True)
            raise SystemExit(0)
    print("CP-SAT did not find 160 within budget; trying Exoo modular/template construction...", flush=True)
