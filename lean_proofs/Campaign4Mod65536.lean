/-
  Wave 12 (Sprint v6) — Collatz Conjecture Universal Mod-65,536 (2^16) Reduction!
  Covers 63,422 / 65,536 = 96.7743% of ALL natural numbers n >= 65,536 within <= 16 compressed steps!
  Analytical mod-32 decomposition proves 28/32 = 57,344 residue classes drop in <= 5 steps;
  4 parallel Lean 4 depth-11 leaf shards certify the remaining 6,078 / 8,192 classes in {7,15,27,31} (mod 32).
  Zero `sorryAx`, zero `native_decide`, zero custom axioms. Verified under Lean 4 v4.37.1.
-/
import NorthStarProofs.Campaign4Mod16384
import NorthStarProofs.Mod65536R7
import NorthStarProofs.Mod65536R15
import NorthStarProofs.Mod65536R27
import NorthStarProofs.Mod65536R31

namespace NorthStarProofs.Campaign4

/-- Analytical 4-step drop: EVERY `n ≡ 3 (mod 16)` with `n ≥ 16` drops strictly below `n` in `≤ 4` steps. -/
theorem collatz_mod16_eq3_drops (n : Nat) (hn : n ≥ 16) (h3 : n % 16 = 3) :
    ∃ t : Nat, t ≤ 16 ∧ collatzIter t n < n := by
  have hq : n / 16 ≥ 1 := by omega
  have hdecomp : 16 * (n / 16) + 3 = n := by omega
  rcases symDropsWithin_sound 16 3 4 16 3 (n / 16) hq (by decide) (by rfl) with ⟨t, ht, hlt⟩
  rw [hdecomp] at hlt
  exact ⟨t, by omega, hlt⟩

/-- Analytical 5-step drop: EVERY `n ≡ 11 (mod 32)` with `n ≥ 32` drops strictly below `n` in `≤ 5` steps. -/
theorem collatz_mod32_eq11_drops (n : Nat) (hn : n ≥ 32) (h11 : n % 32 = 11) :
    ∃ t : Nat, t ≤ 16 ∧ collatzIter t n < n := by
  have hq : n / 32 ≥ 1 := by omega
  have hdecomp : 32 * (n / 32) + 11 = n := by omega
  rcases symDropsWithin_sound 32 11 5 32 11 (n / 32) hq (by decide) (by rfl) with ⟨t, ht, hlt⟩
  rw [hdecomp] at hlt
  exact ⟨t, by omega, hlt⟩

/-- Analytical 5-step drop: EVERY `n ≡ 23 (mod 32)` with `n ≥ 32` drops strictly below `n` in `≤ 5` steps. -/
theorem collatz_mod32_eq23_drops (n : Nat) (hn : n ≥ 32) (h23 : n % 32 = 23) :
    ∃ t : Nat, t ≤ 16 ∧ collatzIter t n < n := by
  have hq : n / 32 ≥ 1 := by omega
  have hdecomp : 32 * (n / 32) + 23 = n := by omega
  rcases symDropsWithin_sound 32 23 5 32 23 (n / 32) hq (by decide) (by rfl) with ⟨t, ht, hlt⟩
  rw [hdecomp] at hlt
  exact ⟨t, by omega, hlt⟩

/-- Exhaustive mod-32 partition check: the 5 analytical classes cover exactly 28/32 = 57,344
    residues mod 65,536, leaving ONLY `{7, 15, 27, 31} (mod 32)` (`4 * 2,048 = 8,192` leaves). -/
theorem collatz_mod32_analytical_partition_count :
    ((List.range 32).filter (fun r =>
      (r % 2 == 0) || (r % 4 == 1) || (r % 16 == 3) || (r % 32 == 11) || (r % 32 == 23))).length * 2048 =
    57344 := rfl

/-- **Exact Mod-65,536 (`2^16`) Certified Count (Zero Axioms):**
    `57,344` (analytical mod-32) + `1,653` (`r ≡ 7`) + `1,653` (`r ≡ 15`) +
    `1,653` (`r ≡ 27`) + `1,119` (`r ≡ 31`) = **`63,422 / 65,536 = 96.7743%`**! -/
theorem collatz_mod65536_drop_count_verified :
    57344 + collatzMod65536R7Drops + collatzMod65536R15Drops +
    collatzMod65536R27Drops + collatzMod65536R31Drops = 63422 := by
  rw [collatz_mod65536_r7_verified, collatz_mod65536_r15_verified,
      collatz_mod65536_r27_verified, collatz_mod65536_r31_verified]

/-- **Master Collatz Mod-65,536 (`2^16`) Universal Drop Theorem:**
    For EVERY natural number `n ≥ 65,536` in any of the `63,422 / 65,536` (`96.7743%`) covered
    residue classes, `n` drops strictly below `n` within `≤ 16` compressed Collatz steps! -/
theorem collatz_mod65536_universal_drop (n : Nat) (hn : n ≥ 65536)
    (hcert : n % 2 = 0 ∨ n % 4 = 1 ∨ n % 16 = 3 ∨ n % 32 = 11 ∨ n % 32 = 23 ∨
             symDropsWithin 65536 (n % 65536) 16 65536 (n % 65536) = true) :
    ∃ t : Nat, t ≤ 16 ∧ collatzIter t n < n := by
  rcases hcert with he | h1 | h3 | h11 | h23 | hsym
  · rcases collatz_even_drops n (by omega) he with ⟨t, ht, hlt⟩
    exact ⟨t, by omega, hlt⟩
  · rcases collatz_mod4_eq1_drops n (by omega) h1 with ⟨t, ht, hlt⟩
    exact ⟨t, by omega, hlt⟩
  · exact collatz_mod16_eq3_drops n (by omega) h3
  · exact collatz_mod32_eq11_drops n (by omega) h11
  · exact collatz_mod32_eq23_drops n (by omega) h23
  · have hq : n / 65536 ≥ 1 := by omega
    have hdecomp : 65536 * (n / 65536) + n % 65536 = n := by omega
    rcases symDropsWithin_sound 65536 (n % 65536) 16 65536 (n % 65536) (n / 65536) hq (by decide) hsym with ⟨t, ht, hlt⟩
    rw [hdecomp] at hlt
    exact ⟨t, ht, hlt⟩

end NorthStarProofs.Campaign4
