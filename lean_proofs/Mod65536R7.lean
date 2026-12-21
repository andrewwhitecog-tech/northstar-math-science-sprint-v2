/-
  Wave 12 (Sprint v6) — Collatz Mod-65,536 (2^16) Parallel Leaf Shard 1/4: r ≡ 7 (mod 32)
  2,048 residue classes checked via depth-11 binary tree in the Lean 4 kernel (0 axioms, rfl).
-/
import NorthStarProofs.Campaign4CollatzAndSchur

namespace NorthStarProofs.Campaign4

def collatzMod65536R7Tree : Nat → Nat → Nat → Nat
  | 0, _, j =>
    let r := 32 * j + 7
    if symDropsWithin 65536 r 16 65536 r then 1 else 0
  | d + 1, half, base =>
    collatzMod65536R7Tree d (half / 2) base + collatzMod65536R7Tree d (half / 2) (base + half)

def collatzMod65536R7Drops : Nat :=
  collatzMod65536R7Tree 11 1024 0

theorem collatz_mod65536_r7_verified :
    collatzMod65536R7Drops = 1653 := rfl

end NorthStarProofs.Campaign4
