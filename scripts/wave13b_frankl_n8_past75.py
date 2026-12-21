"""Wave 13b Odd-Domino Finisher: m=99,97,95,93 fell in 1-4 conflicts (21-35s each)!
Sweeps m=91,89,87,85,83,81 to smash Frankl n=8 past 75% (>= 192 / 255) and lock
a massive continuous upper band!"""
from __future__ import annotations

import hashlib
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(r"F:\NORTHSTAR_OS\Projects\INNOVATIVE_MATH_PROOFS\experiments")))
from wave13_frankl_n8_push75 import OUT_PATH, MIRROR_PATH, solve_n8_enhanced


def main() -> None:
    t0 = time.perf_counter()
    data = json.loads(OUT_PATH.read_text(encoding="utf-8"))
    by_m = {int(r["m"]): dict(r) for r in data["results"]}
    newly = list(data.get("newly_proved_wave13", []))

    for m in (91, 89, 87, 85, 83, 81):
        if m in by_m and by_m[m]["status"] == "INFEASIBLE":
            continue
        rec = solve_n8_enhanced(m, time_limit_s=65.0, workers=4)
        if rec["status"] == "INFEASIBLE":
            by_m[m] = rec
            if m not in newly:
                newly.append(m)
        inf_now = sum(1 for r in by_m.values() if r["status"] == "INFEASIBLE")
        print(
            f"[Wave 13b n=8] m={m:3d}: {rec['status']:10s} ({rec['wall_time_sec']:6.2f}s, conf={rec['conflicts']:6d}) "
            f"| TOTAL={inf_now}/255 ({100.0*inf_now/255:.2f}%)",
            flush=True,
        )
        if rec["status"] != "INFEASIBLE" and inf_now >= 192:
            break

    inf_ms = sorted(m for m, r in by_m.items() if r["status"] == "INFEASIBLE")
    unk_ms = sorted(m for m in range(2, 257) if m not in inf_ms)
    data["timestamp_utc"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    data["infeasible_count"] = len(inf_ms)
    data["unknown_count"] = len(unk_ms)
    data["coverage_pct"] = round(100.0 * len(inf_ms) / 255.0, 2)
    data["newly_proved_wave13"] = sorted(newly)
    data["infeasible_ms"] = inf_ms
    data["unknown_ms"] = unk_ms
    data["wave13_wall_time_sec"] = round(float(data.get("wave13_wall_time_sec", 0.0)) + (time.perf_counter() - t0), 3)
    data["results"] = [by_m[m] for m in sorted(by_m)]
    data["payload_sha256"] = hashlib.sha256(json.dumps({k: v for k, v in data.items() if k != "payload_sha256"}, sort_keys=True).encode()).hexdigest()
    OUT_PATH.write_text(json.dumps(data, indent=2), encoding="utf-8")
    MIRROR_PATH.write_text(json.dumps(data, indent=2), encoding="utf-8")
    print(f"WAVE 13b DONE: {len(inf_ms)}/255 ({data['coverage_pct']}%) INFEASIBLE (+{len(newly)} Wave 13: {sorted(newly)})", flush=True)


if __name__ == "__main__":
    main()
