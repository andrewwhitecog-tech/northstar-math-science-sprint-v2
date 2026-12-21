/-
  Wave 12 (Sprint v6) — Collatz Mod-65,536 (2^16) Parallel Leaf Shard 3/4: r ≡ 27 (mod 32)
  2,048 residue classes checked via depth-11 binary tree in the Lean 4 kernel (0 axioms, rfl).
-/
import NorthStarProofs.Campaign4CollatzAndSchur

namespace NorthStarProofs.Campaign4

def collatzMod65536R27Tree : Nat → Nat → Nat → Nat
  | 0, _, j =>
    let r := 32 * j + 27
    if symDropsWithin 65536 r 16 65536 r then 1 else 0
  | d + 1, half, base =>
    collatzMod65536R27Tree d (half / 2) base + collatzMod65536R27Tree d (half / 2) (base + half)

def collatzMod65536R27Drops : Nat :=
  collatzMod65536R27Tree 11 1024 0

theorem collatz_mod65536_r27_verified :
    collatzMod65536R27Drops = 1653 := rfl

end NorthStarProofs.Campaign4
