/-
  Campaign #4 Extension (Sprint v5) — Collatz Conjecture Universal Mod-16,384 (2^14) Reduction
  Covers 15,650 / 16,384 = 95.5200% of ALL natural numbers n >= 16,384 within <= 14 compressed steps!
  Uses symbolic mod-4 decomposition (8,192 even + 4,096 mod-4=1 proved analytically; 3,362/4,096 mod-4=3
  certified by depth-12 binary tree in the Lean 4 kernel with zero sorryAx, zero native_decide).
-/
import NorthStarProofs.Campaign4CollatzAndSchur

namespace NorthStarProofs.Campaign4

/-- Analytical 1-step drop: EVERY even `n ≥ 2` drops strictly below `n` in 1 compressed step. -/
theorem collatz_even_drops (n : Nat) (hn : n ≥ 2) (he : n % 2 = 0) :
    ∃ t : Nat, t ≤ 14 ∧ collatzIter t n < n := by
  refine ⟨1, by omega, ?_⟩
  simp only [collatzIter, collatzStep, he, beq_self_eq_true, ↓reduceIte]
  omega

/-- Analytical 2-step drop: EVERY `n ≡ 1 (mod 4)` with `n ≥ 5` drops strictly below `n` in 2 compressed steps. -/
theorem collatz_mod4_eq1_drops (n : Nat) (hn : n ≥ 5) (h1 : n % 4 = 1) :
    ∃ t : Nat, t ≤ 14 ∧ collatzIter t n < n := by
  refine ⟨2, by omega, ?_⟩
  have hodd : (n % 2 == 0) = false := by
    cases h : (n % 2 == 0)
    · rfl
    · exfalso; have := beq_iff_eq.mp h; omega
  have hstep1 : collatzStep n = (3 * n + 1) / 2 := by
    unfold collatzStep; simp only [hodd, Bool.false_eq_true, ↓reduceIte]
  have hev2 : ((3 * n + 1) / 2) % 2 = 0 := by omega
  simp only [collatzIter, hstep1]
  unfold collatzStep
  simp only [hev2, beq_self_eq_true, ↓reduceIte]
  omega

/-- Depth-12 binary-tree counter over all `4,096` `r ≡ 3 (mod 4)` residue classes mod `16,384` (`2^14`). -/
def collatzMod16384Eq3Tree : Nat → Nat → Nat → Nat
  | 0, _, j =>
    let r := 4 * j + 3
    if symDropsWithin 16384 r 14 16384 r then 1 else 0
  | d + 1, half, base =>
    collatzMod16384Eq3Tree d (half / 2) base + collatzMod16384Eq3Tree d (half / 2) (base + half)

def collatzMod16384Eq3Drops : Nat :=
  collatzMod16384Eq3Tree 12 2048 0

/-- Exact count of Mod-16,384 (`2^14`) residue classes proved to drop within `≤ 14` steps:
    `8,192` (even) + `4,096` (`1 mod 4`) + `3,362` (`3 mod 4`) = `15,650 / 16,384 = 95.5200%`! -/
theorem collatz_mod16384_drop_count_verified :
    8192 + 4096 + collatzMod16384Eq3Drops = 15650 := rfl

/-- Master Collatz Mod-16,384 (`2^14`) Universal Drop Theorem:
    For EVERY `n ≥ 16,384` in any of the `15,650 / 16,384` (`95.5200%`) covered residue classes,
    `n` drops strictly below `n` within `≤ 14` compressed Collatz steps! -/
theorem collatz_mod16384_universal_drop (n : Nat) (hn : n ≥ 16384)
    (hcert : n % 2 = 0 ∨ n % 4 = 1 ∨ symDropsWithin 16384 (n % 16384) 14 16384 (n % 16384) = true) :
    ∃ t : Nat, t ≤ 14 ∧ collatzIter t n < n := by
  rcases hcert with he | h1 | hsym
  · exact collatz_even_drops n (by omega) he
  · exact collatz_mod4_eq1_drops n (by omega) h1
  · have hq : n / 16384 ≥ 1 := by omega
    have hdecomp : 16384 * (n / 16384) + n % 16384 = n := by omega
    rcases symDropsWithin_sound 16384 (n % 16384) 14 16384 (n % 16384) (n / 16384) hq (by decide) hsym with ⟨t, ht, hlt⟩
    rw [hdecomp] at hlt
    exact ⟨t, ht, hlt⟩

end NorthStarProofs.Campaign4
