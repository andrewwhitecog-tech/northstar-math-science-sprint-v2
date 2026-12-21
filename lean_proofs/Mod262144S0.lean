/-
  Wave 13 (Sprint v7) — Collatz Mod-262,144 (2^18) Parallel Lift Shard 1/4
  528 uncovered Mod-65,536 base residues in [27, 16383] × 4 = 2112 leaves.
  8 chunks (<=67 elems/chunk, zero maxRecDepth) certifying +241 new drops & strict disjointness (`rfl`, 0 axioms).
-/
import NorthStarProofs.Campaign4CollatzAndSchur

namespace NorthStarProofs.Campaign4

private def countLift4 (r0 : Nat) : Nat :=
  (if symDropsWithin 262144 r0 18 262144 r0 then 1 else 0) +
  (if symDropsWithin 262144 (65536 + r0) 18 262144 (65536 + r0) then 1 else 0) +
  (if symDropsWithin 262144 (131072 + r0) 18 262144 (131072 + r0) then 1 else 0) +
  (if symDropsWithin 262144 (196608 + r0) 18 262144 (196608 + r0) then 1 else 0)

private def sumLift4 : List Nat → Nat
  | [] => 0
  | r0 :: t => countLift4 r0 + sumLift4 t

private def checkChunkDisjoint (lo hi : Nat) : List Nat → Bool
  | [] => true
  | [a] => (lo ≤ a) && (a ≤ hi) && (a < 65536) && !(symDropsWithin 65536 a 16 65536 a)
  | a :: b :: t =>
    (lo ≤ a) && (a < b) && (a < 65536) && !(symDropsWithin 65536 a 16 65536 a) &&
    checkChunkDisjoint lo hi (b :: t)

private def s0Chunk0 : List Nat := [27, 31, 47, 63, 71, 91, 103, 111, 155, 159, 167, 223, 239, 251, 283, 319, 327, 447, 487, 495, 511, 639, 667, 671, 703, 743, 751, 763, 795, 871, 895, 927, 959, 991, 1007, 1023, 1051, 1055, 1115, 1127, 1255, 1263, 1279, 1307, 1343, 1383, 1407, 1439, 1471, 1487, 1503, 1511, 1583, 1639, 1663, 1691, 1695, 1743, 1767, 1791, 1819, 1863, 1883, 1895, 1919, 1951]
private theorem s0_c0_drops : sumLift4 s0Chunk0 = 31 := rfl
private theorem s0_c0_ok : checkChunkDisjoint 27 1951 s0Chunk0 = true := rfl
private def s0Chunk1 : List Nat := [1959, 2043, 2047, 2111, 2139, 2151, 2159, 2175, 2207, 2215, 2255, 2287, 2375, 2459, 2463, 2511, 2527, 2535, 2543, 2559, 2651, 2715, 2751, 2811, 2815, 2843, 2879, 2919, 2943, 3007, 3055, 3071, 3099, 3175, 3183, 3199, 3227, 3231, 3263, 3279, 3311, 3323, 3327, 3355, 3375, 3391, 3399, 3431, 3519, 3567, 3583, 3615, 3631, 3711, 3739, 3751, 3775, 3791, 3823, 3839, 3867, 3871, 3931, 3943, 3951, 3999]
private theorem s0_c1_drops : sumLift4 s0Chunk1 = 32 := rfl
private theorem s0_c1_ok : checkChunkDisjoint 1959 3999 s0Chunk1 = true := rfl
private def s0Chunk2 : List Nat := [4095, 4123, 4127, 4143, 4167, 4207, 4255, 4263, 4303, 4347, 4351, 4399, 4415, 4423, 4511, 4543, 4575, 4583, 4591, 4607, 4639, 4699, 4719, 4735, 4763, 4767, 4839, 4847, 4863, 4891, 4935, 4967, 5055, 5119, 5147, 5151, 5167, 5211, 5223, 5247, 5279, 5287, 5351, 5359, 5403, 5447, 5479, 5503, 5535, 5567, 5659, 5679, 5735, 5759, 5791, 5839, 5887, 5915, 5991, 5999, 6015, 6055, 6079, 6111, 6139, 6143]
private theorem s0_c2_drops : sumLift4 s0Chunk2 = 32 := rfl
private theorem s0_c2_ok : checkChunkDisjoint 4095 6143 s0Chunk2 = true := rfl
private def s0Chunk3 : List Nat := [6171, 6191, 6235, 6271, 6303, 6311, 6351, 6367, 6383, 6395, 6399, 6427, 6463, 6471, 6527, 6591, 6623, 6655, 6767, 6811, 6823, 6847, 6863, 6887, 6895, 6911, 6939, 6943, 7039, 7135, 7151, 7167, 7195, 7271, 7279, 7295, 7323, 7327, 7335, 7359, 7407, 7419, 7423, 7527, 7579, 7583, 7615, 7647, 7663, 7679, 7707, 7727, 7807, 7839, 7887, 7919, 7935, 7963, 7999, 8027, 8039, 8127, 8175, 8191, 8219, 8223]
private theorem s0_c3_drops : sumLift4 s0Chunk3 = 28 := rfl
private theorem s0_c3_ok : checkChunkDisjoint 6171 8223 s0Chunk3 = true := rfl
private def s0Chunk4 : List Nat := [8239, 8255, 8283, 8295, 8303, 8319, 8351, 8359, 8415, 8443, 8475, 8511, 8519, 8603, 8607, 8639, 8679, 8687, 8703, 8751, 8831, 8859, 8895, 8935, 8943, 8955, 8959, 8987, 9023, 9031, 9063, 9151, 9183, 9215, 9243, 9247, 9287, 9307, 9343, 9447, 9455, 9467, 9471, 9499, 9535, 9575, 9631, 9663, 9695, 9703, 9727, 9775, 9831, 9855, 9883, 9887, 9967, 9983, 10011, 10087, 10095, 10111, 10143, 10235, 10239, 10303]
private theorem s0_c4_drops : sumLift4 s0Chunk4 = 29 := rfl
private theorem s0_c4_ok : checkChunkDisjoint 8239 10303 s0Chunk4 = true := rfl
private def s0Chunk5 : List Nat := [10311, 10331, 10343, 10351, 10367, 10399, 10407, 10447, 10471, 10479, 10491, 10495, 10567, 10599, 10651, 10687, 10703, 10719, 10751, 10843, 10879, 10911, 10919, 10943, 10959, 10983, 10991, 11003, 11007, 11039, 11071, 11111, 11135, 11175, 11199, 11263, 11291, 11295, 11355, 11367, 11375, 11391, 11419, 11423, 11455, 11471, 11495, 11503, 11515, 11519, 11547, 11583, 11591, 11623, 11711, 11759, 11775, 11803, 11903, 11931, 11935, 11983, 12015, 12031, 12059, 12123]
private theorem s0_c5_drops : sumLift4 s0Chunk5 = 29 := rfl
private theorem s0_c5_ok : checkChunkDisjoint 10311 12123 s0Chunk5 = true := rfl
private def s0Chunk6 : List Nat := [12135, 12191, 12199, 12223, 12287, 12315, 12335, 12359, 12379, 12399, 12447, 12455, 12479, 12527, 12539, 12591, 12607, 12703, 12735, 12767, 12783, 12831, 12847, 12891, 12911, 12927, 12955, 12959, 12991, 13031, 13039, 13055, 13083, 13127, 13159, 13183, 13247, 13311, 13343, 13359, 13403, 13415, 13423, 13439, 13471, 13479, 13503, 13543, 13551, 13595, 13639, 13727, 13759, 13775, 13791, 13823, 13871, 13983, 14055, 14079, 14107, 14183, 14191, 14247, 14331, 14335]
private theorem s0_c6_drops : sumLift4 s0Chunk6 = 30 := rfl
private theorem s0_c6_ok : checkChunkDisjoint 12135 14335 s0Chunk6 = true := rfl
private def s0Chunk7 : List Nat := [14367, 14427, 14447, 14463, 14495, 14559, 14575, 14587, 14591, 14619, 14655, 14663, 14695, 14719, 14783, 14815, 14831, 14847, 14951, 14959, 14975, 15003, 15015, 15039, 15055, 15079, 15087, 15099, 15131, 15135, 15231, 15327, 15355, 15359, 15387, 15391, 15463, 15471, 15519, 15527, 15551, 15611, 15615, 15663, 15679, 15719, 15775, 15807, 15871, 15899, 15903, 15975, 15999, 16031, 16063, 16079, 16111, 16127, 16155, 16219, 16231, 16255, 16319, 16367, 16379, 16383]
private theorem s0_c7_drops : sumLift4 s0Chunk7 = 30 := rfl
private theorem s0_c7_ok : checkChunkDisjoint 14367 16383 s0Chunk7 = true := rfl

def collatzMod262144S0Drops : Nat := sumLift4 s0Chunk0 + sumLift4 s0Chunk1 + sumLift4 s0Chunk2 + sumLift4 s0Chunk3 + sumLift4 s0Chunk4 + sumLift4 s0Chunk5 + sumLift4 s0Chunk6 + sumLift4 s0Chunk7

theorem collatz_mod262144_s0_verified : collatzMod262144S0Drops = 241 := by
  unfold collatzMod262144S0Drops
  rw [s0_c0_drops, s0_c1_drops, s0_c2_drops, s0_c3_drops, s0_c4_drops, s0_c5_drops, s0_c6_drops, s0_c7_drops]

theorem collatz_mod262144_s0_disjoint :
    ((1951 < 1959) && (3999 < 4095) && (6143 < 6171) && (8223 < 8239) && (10303 < 10311) && (12123 < 12135) && (14335 < 14367)) = true ∧ (27 ≤ 16383) ∧ (16383 < 65536) :=
  ⟨rfl, by decide, by decide⟩

end NorthStarProofs.Campaign4
