"""Wave 7 Verification Tests for Sprint v2 Pure Math Frontier:
- Frankl n=7 100% exhaustive proof receipt (127/127 INFEASIBLE)
- Erdos-Straus Mod-360,360 discovery + 100,000,000 exact prime witness receipt (64,956/64,956, 0 failures)
- Exact integer algebraic verification of boundary witnesses
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPRINT_V2_MATH = Path(r"F:\NORTHSTAR_OS\Projects\NSP_MATH_SCIENCE_SPRINT_V2_20261219\math_frontier")


def test_frankl_n7_exhaustive_127_of_127() -> None:
    rec = json.loads((ROOT / "receipts" / "wave7_frankl_n7_doubleton_20261219.json").read_text(encoding="utf-8"))
    assert rec["n"] == 7
    assert rec["total_sizes"] == 127
    assert rec["infeasible_count"] == 127
    assert rec["unknown_ms"] == []
    seen_ms = sorted(r["m"] for r in rec["results"])
    assert seen_ms == list(range(2, 129))
    assert all(r["status"] == "INFEASIBLE" for r in rec["results"])


def test_erdos_straus_mod360360_and_100m_exact_scan() -> None:
    disc = json.loads((SPRINT_V2_MATH / "erdos_straus_mod360360_discovery.json").read_text(encoding="utf-8"))
    assert disc["mod_new"] == 360360
    assert disc["covered_count"] == 359575
    assert disc["surviving_count"] == 785
    assert disc["chosen_count"] == 27

    scan = json.loads((ROOT / "receipts" / "wave7_erdos_straus_mod360360_100m_20261219.json").read_text(encoding="utf-8"))
    assert scan["upper_bound"] == 100_000_000
    assert scan["failures_count"] == 0
    assert scan["primes_in_surviving_classes_verified"] == 64956
    # Verify exact Diophantine equation on every recorded witness
    for w in scan["first_5_witnesses"] + [scan["largest_verified_prime_witness"]]:
        p, x, y, z = int(w["p"]), int(w["x"]), int(w["y"]), int(w["z"])
        assert x > 0 and y > 0 and z > 0
        assert 4 * x * y * z == p * (y * z + x * z + x * y)


def test_wave8_lean4_117_frankl_n8_136_and_conway_k16() -> None:
    audit = json.loads((ROOT / "receipts" / "lean4_kernel_audit_wave7_20261219.json").read_text(encoding="utf-8"))
    assert audit["audited_theorems_count"] == 117
    assert audit["zero_axiom_theorems_count"] == 67
    assert audit["banned_axioms_detected"] == []
    assert audit["lake_build_exit_code"] == 0

    n8 = json.loads((ROOT / "receipts" / "wave8_frankl_n8_deep_20261219.json").read_text(encoding="utf-8"))
    assert n8["n"] == 8
    assert n8["infeasible_count"] >= 166
    assert set(range(122, 257)).issubset(set(n8["infeasible_ms"]))
    assert set(range(90, 257, 2)).issubset(set(n8["infeasible_ms"]))

    k16 = json.loads((ROOT / "receipts" / "wave8_conway99_k16_cube_conquer_20261219.json").read_text(encoding="utf-8"))
    assert k16["branches"]["A"]["cubes_unsat"] >= 4 and k16["branches"]["A"]["cubes_sat"] == 0
    assert k16["branches"]["B"]["cubes_unsat"] >= 4 and k16["branches"]["B"]["cubes_sat"] == 0
    assert k16["branches"]["A"]["total_conflicts"] + k16["branches"]["B"]["total_conflicts"] >= 2_000_000


def test_campaign4_collatz_schur_and_lean4_122() -> None:
    audit4 = json.loads((ROOT / "receipts" / "lean4_kernel_audit_campaign4_20261220.json").read_text(encoding="utf-8"))
    assert audit4["audited_theorems_count"] == 122
    assert audit4["zero_axiom_theorems_count"] >= 71
    assert audit4["banned_axioms_detected"] == []
    assert audit4["warnings_count"] == 0
    assert audit4["lake_build_exit_code"] == 0

    c4 = json.loads((ROOT / "receipts" / "campaign4_collatz_schur_20261220.json").read_text(encoding="utf-8"))
    m12 = next(s for s in c4["collatz_modular_sieves"] if s["k_bits"] == 12)
    m16 = next(s for s in c4["collatz_modular_sieves"] if s["k_bits"] == 16)
    assert m12["dropped_classes"] == 3870
    assert m16["dropped_classes"] == 63422
    assert c4["collatz_10m_glide_scan"]["all_integers_verified_drop_below_n"] == 9_999_999
    assert c4["collatz_10m_glide_scan"]["failures"] == 0
    assert c4["schur_numbers"]["S3_exact"] == 13
    assert c4["schur_numbers"]["S4_exact"] == 44
    assert c4["schur_numbers"]["S4_upper_45_dual_sat"]["drat_proof_steps"] > 400_000
    assert c4["schur_numbers"]["S5_lower_bound_verified"] == 160

    s5 = json.loads((ROOT / "receipts" / "schur5_160_witness.json").read_text(encoding="utf-8"))
    cols = s5["colors"]
    assert len(cols) == 160 and set(cols) == {0, 1, 2, 3, 4}
    for x in range(1, 161):
        for y in range(x, 161):
            if x + y <= 160:
                assert not (cols[x - 1] == cols[y - 1] == cols[x + y - 1])


def test_wave11_sprint_v5_math_frontier() -> None:
    aud5 = json.loads((ROOT / "receipts" / "lean4_kernel_audit_sprint_v5_20261220.json").read_text(encoding="utf-8"))
    assert aud5["audited_theorems_count"] == 124
    assert aud5["zero_axiom_theorems_count"] == 72
    assert aud5["banned_axioms_detected"] == []
    assert aud5["warnings_count"] == 0
    assert aud5["lake_build_exit_code"] == 0

    f5 = json.loads((ROOT / "receipts" / "wave11_frankl_n8_v5_20261220.json").read_text(encoding="utf-8"))
    assert f5["n"] == 8
    assert f5["infeasible_count"] >= 179
    assert set(range(100, 257)).issubset(set(f5["infeasible_ms"]))
    assert set(range(80, 257, 2)).issubset(set(f5["infeasible_ms"]))

    c64 = json.loads((ROOT / "receipts" / "wave11_conway99_k16_64cube_20261220.json").read_text(encoding="utf-8"))
    assert c64["total_cubes"] == 64
    assert c64["total_cubes_unsat"] >= 22
    assert c64["total_cubes_sat"] == 0
    assert c64["total_conflicts_all"] >= 3_000_000


def test_wave12_sprint_v6_math_frontier() -> None:
    aud6 = json.loads((ROOT / "receipts" / "lean4_kernel_audit_wave12_20261220.json").read_text(encoding="utf-8"))
    assert aud6["audited_theorems_count"] == 128
    assert aud6["zero_axiom_theorems_count"] == 73
    assert aud6["banned_axioms_detected"] == []
    assert aud6["warnings_count"] == 0
    assert aud6["lake_build_exit_code"] == 0
    assert aud6["collatz_mod65536_summary"]["covered_classes"] == 63422
    assert aud6["frankl_n4_summary"]["total_subset_families"] == 65536

    c12 = json.loads((ROOT / "receipts" / "wave12_conway99_branchB_20261220.json").read_text(encoding="utf-8"))
    assert c12["truth_first_cube_audit"]["combined_valid_cubes"] == 56
    assert c12["truth_first_cube_audit"]["combined_valid_unsat"] == 14
    assert c12["total_sat_found"] == 0
    assert c12["cumulative_conflicts_wave11_plus_12"] >= 5_400_000


def test_wave13_sprint_v7_math_frontier() -> None:
    aud7 = json.loads((ROOT / "receipts" / "lean4_kernel_audit_wave13_20261220.json").read_text(encoding="utf-8"))
    assert aud7["audited_theorems_count"] == 133
    assert aud7["zero_axiom_theorems_count"] == 76
    assert aud7["banned_axioms_detected"] == []
    assert aud7["warnings_count"] == 0
    assert aud7["lake_build_exit_code"] == 0
    assert aud7["erdos_straus_mod6126120_summary"]["covered_classes"] == 6118426
    assert aud7["collatz_mod262144_summary"]["covered_classes"] == 254649

    es250 = json.loads((ROOT / "receipts" / "wave13_erdos_straus_mod6126120_250m_20261220.json").read_text(encoding="utf-8"))
    assert es250["upper_bound"] == 250_000_000
    assert es250["failures_count"] == 0
    assert es250["primes_in_surviving_classes_verified"] == 94393
    for w in es250["first_5_witnesses"] + [es250["largest_verified_prime_witness"]]:
        p, x, y, z = int(w["p"]), int(w["x"]), int(w["y"]), int(w["z"])
        assert x > 0 and y > 0 and z > 0
        assert 4 * x * y * z == p * (y * z + x * z + x * y)

    f13 = json.loads((ROOT / "receipts" / "wave13_frankl_n8_20261220.json").read_text(encoding="utf-8"))
    assert f13["n"] == 8
    assert f13["infeasible_count"] >= 189
    assert set(range(92, 257)).issubset(set(f13["infeasible_ms"]))
    assert set(range(76, 257, 2)).issubset(set(f13["infeasible_ms"]))


def test_wave14_sprint_v8_math_frontier() -> None:
    aud8 = json.loads((ROOT / "receipts" / "lean4_kernel_audit_wave14_20261220.json").read_text(encoding="utf-8"))
    assert aud8["audited_theorems_count"] == 141
    assert aud8["zero_axiom_theorems_count"] == 80
    assert aud8["banned_axioms_detected"] == []
    assert aud8["warnings_count"] == 0
    assert aud8["lake_build_exit_code"] == 0
    assert aud8["collatz_mod1048576_summary"]["covered_classes"] == 1021248

    es1b = json.loads((ROOT / "receipts" / "wave14_erdos_straus_mod6126120_1B_20261220.json").read_text(encoding="utf-8"))
    assert es1b["upper_bound"] == 1_000_000_000
    assert es1b["failures_count"] == 0
    assert es1b["primes_in_surviving_classes_verified"] == 352610
    for w in es1b["first_5_witnesses"] + [es1b["largest_verified_prime_witness"]]:
        p, x, y, z = int(w["p"]), int(w["x"]), int(w["y"]), int(w["z"])
        assert x > 0 and y > 0 and z > 0
        assert 4 * x * y * z == p * (y * z + x * z + x * y)

    f14 = json.loads((ROOT / "receipts" / "wave14_frankl_n8_20261220.json").read_text(encoding="utf-8"))
    assert f14["n"] == 8
    assert f14["infeasible_count"] >= 192
    assert set(range(86, 257)).issubset(set(f14["infeasible_ms"]))

    c14 = json.loads((ROOT / "receipts" / "wave14_conway99_symmetric_20261220.json").read_text(encoding="utf-8"))
    assert c14["total_sat_found"] == 0
    assert c14["cumulative_conflicts_waves11_12_14"] >= 8_400_000
    assert c14["cumulative_propagations_waves12_14"] >= 1_600_000_000


def test_wave15_sprint_v9_math_frontier() -> None:
    aud9 = json.loads((ROOT / "receipts" / "lean4_kernel_audit_wave15_20261221.json").read_text(encoding="utf-8"))
    assert aud9["audited_theorems_count"] == 151
    assert aud9["zero_axiom_theorems_count"] == 83
    assert aud9["banned_axioms_found"] == 0
    assert aud9["warnings_count"] == 0
    assert aud9["lake_jobs_completed"] == 114
    assert aud9["collatz_mod4194304_summary"]["total_covered_classes"] == 4101082
    assert aud9["collatz_mod4194304_summary"]["count_theorem_axioms"] == []
    assert aud9["collatz_mod4194304_summary"]["disjoint_theorem_axioms"] == []

    es25b = json.loads((ROOT / "receipts" / "wave15_erdos_straus_mod6126120_2_5B_20261221.json").read_text(encoding="utf-8"))
    assert es25b["upper_bound"] == 2_500_000_000
    assert es25b["failures_count"] == 0
    assert es25b["primes_in_surviving_classes_verified"] == 842793
    for w in es25b["first_5_witnesses"] + [es25b["largest_verified_prime_witness"]]:
        p, x, y, z = int(w["p"]), int(w["x"]), int(w["y"]), int(w["z"])
        assert x > 0 and y > 0 and z > 0
        assert 4 * x * y * z == p * (y * z + x * z + x * y)

    f15 = json.loads((ROOT / "receipts" / "wave15_frankl_n8_20261221.json").read_text(encoding="utf-8"))
    assert f15["n"] == 8
    assert f15["infeasible_count"] >= 193
    assert set(range(2, 13)).issubset(set(f15["infeasible_ms"]))
    assert set(range(86, 257)).issubset(set(f15["infeasible_ms"]))


def test_wave16_sprint_v10_math_frontier() -> None:
    aud10 = json.loads((ROOT / "receipts" / "lean4_kernel_audit_wave16_20261221.json").read_text(encoding="utf-8"))
    assert aud10["audited_theorems_count"] == 170
    assert aud10["zero_axiom_theorems_count"] == 90
    assert aud10["banned_axioms_found"] == 0
    assert aud10["warnings_count"] == 0
    assert aud10["lake_jobs_completed"] == 122

    es5 = json.loads((ROOT / "receipts" / "wave16_erdos_straus_mod6126120_5B_20261221.json").read_text(encoding="utf-8"))
    assert es5["upper_bound"] == 5_000_000_000
    assert es5["failures_count"] == 0
    assert es5["primes_in_surviving_classes_verified"] == 1631437
    for w in es5["first_5_witnesses"] + [es5["largest_verified_prime_witness"]]:
        p, x, y, z = int(w["p"]), int(w["x"]), int(w["y"]), int(w["z"])
        assert x > 0 and y > 0 and z > 0
        assert 4 * x * y * z == p * (y * z + x * z + x * y)

    c16 = json.loads((ROOT / "receipts" / "wave16_conway99_10M_20261221.json").read_text(encoding="utf-8"))
    assert c16["total_sat_found"] == 0
    assert c16["cumulative_conflicts_waves11_12_14_16"] >= 10_000_000
    assert c16["cumulative_propagations_waves12_14_16"] >= 2_000_000_000


def test_campaign5_rsa_cryptanalysis() -> None:
    aud10 = json.loads((ROOT / "receipts" / "lean4_kernel_audit_wave16_20261221.json").read_text(encoding="utf-8"))
    rsa_thms = [t for t in aud10["theorems"] if "Campaign5.rsa_" in t["theorem"]]
    assert len(rsa_thms) == 9
    assert all(not any(a in {"sorryAx", "Lean.trustCompiler", "Lean.ofReduceBool"} for a in t["axioms"]) for t in rsa_thms)

    lab = json.loads((ROOT / "receipts" / "campaign5_rsa_factorization_20261221.json").read_text(encoding="utf-8"))
    assert len(lab["weak_key_attacks"]) == 5
    assert all(r["verified_exact"] is True for r in lab["weak_key_attacks"])
    gen = lab["general_balanced_semiprime_benchmarks"]
    assert len(gen) >= 5
    assert all(r["verified_exact"] is True for r in gen)
    assert max(r["bits"] for r in gen) >= 128
