/-
  Wave 15 (Sprint v9) — Collatz Mod-4,194,304 (2^22) Witness-Only Zero-Axiom Shard 1/32
  502 strictly sorted newly dropping Mod-4,194,304 witnesses in [159, 129151].
  22 chunks (<=60 elems/chunk) proving drop <=22 steps & disjointness from Mod-2^20 (`rfl`, 0 axioms).
-/
import NorthStarProofs.Campaign4CollatzAndSchur

namespace NorthStarProofs.Campaign4

private def isNewDrop22 (r : Nat) : Bool :=
  let r20 := r % 1048576
  (r < 4194304) && !(symDropsWithin 1048576 r20 20 1048576 r20) && (symDropsWithin 4194304 r 22 4194304 r)

private def countVerified22 (lo hi : Nat) : List Nat → Nat
  | [] => 0
  | [a] => if (lo ≤ a) && (a ≤ hi) && isNewDrop22 a then 1 else 0
  | a :: b :: t =>
    if (lo ≤ a) && (a < b) && isNewDrop22 a then
      let rest := countVerified22 lo hi (b :: t)
      if rest == 0 then 0 else rest + 1
    else 0

private def m4_0Chunk0 : List Nat := [159, 319, 327, 751, 959, 1007, 1503, 1767, 1919, 2463, 3007, 3355, 4423, 4699, 4735, 4847, 5055, 5359, 5403, 5659, 6015, 6427, 6895]
private theorem m4_0_c0_ok : countVerified22 159 6895 m4_0Chunk0 = 23 := rfl
private def m4_0Chunk1 : List Nat := [7151, 7407, 7647, 7807, 7919, 9151, 9243, 9247, 9455, 9695, 10111, 10719, 10843, 10991, 11199, 11295, 11583, 11759, 12123, 12315, 12335, 12891, 13247]
private theorem m4_0_c1_ok : countVerified22 7151 13247 m4_0Chunk1 = 23 := rfl
private def m4_0Chunk2 : List Nat := [13791, 14815, 14951, 15391, 15615, 15663, 15679, 16255, 16879, 16987, 17087, 17343, 17663, 17903, 18023, 18267, 18495, 18791, 18911, 19183, 19391, 19487, 19759]
private theorem m4_0_c2_ok : countVerified22 13791 19759 m4_0Chunk2 = 23 := rfl
private def m4_0Chunk3 : List Nat := [20647, 20959, 20991, 21535, 21759, 21983, 22591, 22619, 23487, 23551, 23855, 23871, 23911, 24315, 24411, 24447, 24667, 24935, 25055, 25179, 25855, 26095, 26215]
private theorem m4_0_c3_ok : countVerified22 20647 26215 m4_0Chunk3 = 23 := rfl
private def m4_0Chunk4 : List Nat := [26715, 26727, 26751, 26791, 28743, 29183, 29339, 29375, 29927, 29951, 29999, 30023, 30367, 30783, 30847, 31387, 31515, 31679, 32287, 32359, 32507, 32839, 32871]
private theorem m4_0_c4_ok : countVerified22 26715 32871 m4_0Chunk4 = 23 := rfl
private def m4_0Chunk5 : List Nat := [33127, 33247, 33563, 33759, 34023, 34175, 34463, 34663, 34975, 35055, 35483, 35519, 35823, 35839, 36047, 36167, 36935, 36975, 37279, 37567, 37659, 37935, 38119]
private theorem m4_0_c5_ok : countVerified22 33127 38119 m4_0Chunk5 = 23 := rfl
private def m4_0Chunk6 : List Nat := [38143, 38191, 38559, 38759, 38823, 39119, 39151, 39167, 39591, 39711, 39903, 40475, 40479, 40607, 40699, 41031, 41375, 41755, 41983, 42311, 42587, 42855, 43079]
private theorem m4_0_c6_ok : countVerified22 38143 43079 m4_0Chunk6 = 23 := rfl
private def m4_0Chunk7 : List Nat := [43247, 43263, 43419, 43675, 43687, 43803, 43807, 43943, 44015, 44263, 44571, 44655, 44703, 44967, 45295, 45471, 45543, 45823, 46303, 46495, 46623, 46951, 47103]
private theorem m4_0_c7_ok : countVerified22 43247 47103 m4_0Chunk7 = 23 := rfl
private def m4_0Chunk8 : List Nat := [47311, 47359, 47823, 47847, 48231, 48239, 48543, 48667, 49223, 49391, 49919, 50159, 50591, 51047, 51111, 51615, 51687, 51879, 51943, 51999, 52135, 52207, 52455]
private theorem m4_0_c8_ok : countVerified22 47311 52455 m4_0Chunk8 = 23 := rfl
private def m4_0Chunk9 : List Nat := [52639, 52895, 53083, 53455, 53503, 53967, 53999, 54555, 54811, 55167, 56047, 56303, 56423, 56447, 56735, 57583, 58095, 58215, 58395, 58783, 59807, 60263, 60575]
private theorem m4_0_c9_ok : countVerified22 52639 60575 m4_0Chunk9 = 23 := rfl
private def m4_0Chunk10 : List Nat := [60735, 61275, 61607, 61691, 61695, 61935, 62311, 62491, 62495, 62555, 62591, 62623, 63003, 63983, 64239, 64359, 64383, 64495, 64543, 65279, 65703, 65787, 65819]
private theorem m4_0_c10_ok : countVerified22 60735 65819 m4_0Chunk10 = 23 := rfl
private def m4_0Chunk11 : List Nat := [66031, 66047, 66651, 67199, 67399, 67419, 67751, 68063, 68455, 68911, 68927, 68967, 69055, 69327, 69467, 69883, 69951, 70111, 70503, 70687, 70983, 71015, 71423]
private theorem m4_0_c11_ok : countVerified22 66031 71423 m4_0Chunk11 = 23 := rfl
private def m4_0Chunk12 : List Nat := [71647, 71847, 71931, 71999, 72159, 72191, 72575, 73063, 73563, 74843, 75071, 75367, 75423, 75519, 75943, 76027, 77519, 77991, 78015, 78303, 78463, 79175, 79591]
private theorem m4_0_c12_ok : countVerified22 71647 79591 m4_0Chunk12 = 23 := rfl
private def m4_0Chunk13 : List Nat := [79615, 80111, 80891, 81511, 81567, 81755, 81903, 81951, 82075, 83327, 83615, 83687, 84219, 84763, 85147, 85319, 86207, 86255, 86503, 86811, 87367, 87423, 87783]
private theorem m4_0_c13_ok : countVerified22 79615 87783 m4_0Chunk13 = 23 := rfl
private def m4_0Chunk14 : List Nat := [88303, 88391, 88687, 88863, 89083, 89255, 89599, 89703, 90139, 90143, 90335, 90599, 91071, 91463, 91647, 91739, 91807, 92487, 92623, 92955, 92991, 93287, 93339]
private theorem m4_0_c14_ok : countVerified22 88303 93339 m4_0Chunk14 = 23 := rfl
private def m4_0Chunk15 : List Nat := [93351, 93695, 93807, 93851, 93927, 94143, 94235, 94399, 94511, 94695, 94831, 95335, 95695, 96027, 96167, 96255, 96287, 96463, 96479, 96495, 96583, 97019, 97055]
private theorem m4_0_c15_ok : countVerified22 93351 97055 m4_0Chunk15 = 23 := rfl
private def m4_0Chunk16 : List Nat := [97087, 97275, 97391, 97407, 97951, 98331, 98631, 99163, 99431, 99483, 99567, 99655, 99839, 99931, 99995, 100263, 100839, 100975, 101183, 101231, 101487, 101503, 101543]
private theorem m4_0_c16_ok : countVerified22 97087 101543 m4_0Chunk16 = 23 := rfl
private def m4_0Chunk17 : List Nat := [101615, 101871, 101999, 102119, 102607, 102639, 102727, 103071, 103199, 103515, 103527, 103551, 103663, 103871, 103887, 104475, 105279, 105711, 105967, 106747, 107055, 107327, 107623]
private theorem m4_0_c17_ok : countVerified22 101615 107623 m4_0Chunk17 = 23 := rfl
private def m4_0Chunk18 : List Nat := [107647, 107759, 107935, 108455, 108903, 109031, 109215, 109659, 109727, 110015, 110031, 110799, 110919, 111151, 111431, 111743, 111775, 111847, 112063, 112667, 112891, 112999, 113471]
private theorem m4_0_c18_ok : countVerified22 107647 113471 m4_0Chunk18 = 23 := rfl
private def m4_0Chunk19 : List Nat := [113791, 113903, 114111, 114159, 114383, 114431, 114939, 114971, 115247, 115355, 115359, 115391, 115615, 115815, 115871, 116431, 116479, 116839, 117575, 117851, 118527, 119067, 119103]
private theorem m4_0_c19_ok : countVerified22 113791 119103 m4_0Chunk19 = 23 := rfl
private def m4_0Chunk20 : List Nat := [119199, 119343, 119487, 119655, 119899, 120255, 120527, 120799, 120923, 120935, 121151, 121191, 121391, 122395, 122399, 122971, 123131, 123519, 123547, 123583, 123871, 123975, 124623]
private theorem m4_0_c20_ok : countVerified22 119199 124623 m4_0Chunk20 = 23 := rfl
private def m4_0Chunk21 : List Nat := [124671, 124775, 125019, 125031, 125055, 125247, 125567, 125631, 126043, 126399, 126511, 127087, 127535, 127615, 127967, 128223, 128543, 128719, 129151]
private theorem m4_0_c21_ok : countVerified22 124671 129151 m4_0Chunk21 = 19 := rfl

def collatzMod4194304S0Drops : Nat := countVerified22 159 6895 m4_0Chunk0 + countVerified22 7151 13247 m4_0Chunk1 + countVerified22 13791 19759 m4_0Chunk2 + countVerified22 20647 26215 m4_0Chunk3 + countVerified22 26715 32871 m4_0Chunk4 + countVerified22 33127 38119 m4_0Chunk5 + countVerified22 38143 43079 m4_0Chunk6 + countVerified22 43247 47103 m4_0Chunk7 + countVerified22 47311 52455 m4_0Chunk8 + countVerified22 52639 60575 m4_0Chunk9 + countVerified22 60735 65819 m4_0Chunk10 + countVerified22 66031 71423 m4_0Chunk11 + countVerified22 71647 79591 m4_0Chunk12 + countVerified22 79615 87783 m4_0Chunk13 + countVerified22 88303 93339 m4_0Chunk14 + countVerified22 93351 97055 m4_0Chunk15 + countVerified22 97087 101543 m4_0Chunk16 + countVerified22 101615 107623 m4_0Chunk17 + countVerified22 107647 113471 m4_0Chunk18 + countVerified22 113791 119103 m4_0Chunk19 + countVerified22 119199 124623 m4_0Chunk20 + countVerified22 124671 129151 m4_0Chunk21

theorem collatz_mod4194304_s0_verified : collatzMod4194304S0Drops = 502 := by
  unfold collatzMod4194304S0Drops
  rw [m4_0_c0_ok, m4_0_c1_ok, m4_0_c2_ok, m4_0_c3_ok, m4_0_c4_ok, m4_0_c5_ok, m4_0_c6_ok, m4_0_c7_ok, m4_0_c8_ok, m4_0_c9_ok, m4_0_c10_ok, m4_0_c11_ok, m4_0_c12_ok, m4_0_c13_ok, m4_0_c14_ok, m4_0_c15_ok, m4_0_c16_ok, m4_0_c17_ok, m4_0_c18_ok, m4_0_c19_ok, m4_0_c20_ok, m4_0_c21_ok]

theorem collatz_mod4194304_s0_disjoint :
    ((6895 < 7151) && (13247 < 13791) && (19759 < 20647) && (26215 < 26715) && (32871 < 33127) && (38119 < 38143) && (43079 < 43247) && (47103 < 47311) && (52455 < 52639) && (60575 < 60735) && (65819 < 66031) && (71423 < 71647) && (79591 < 79615) && (87783 < 88303) && (93339 < 93351) && (97055 < 97087) && (101543 < 101615) && (107623 < 107647) && (113471 < 113791) && (119103 < 119199) && (124623 < 124671)) = true ∧ (159 ≤ 129151) ∧ (129151 < 4194304) :=
  ⟨rfl, by decide, by decide⟩

end NorthStarProofs.Campaign4
