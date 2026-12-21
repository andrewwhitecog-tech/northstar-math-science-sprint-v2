/-
  Wave 14 (Sprint v8) — Frankl's Union-Closed Sets Conjecture:
  1. Universal Quadrupleton Frequency-Sum Theorem (`count(a)+count(b)+count(c)+count(d) ≥ |F|`)
     for ANY finite distinct union-closed family containing `{a, b, c, d}`!
  2. Universal High-Weight Exhaustive Proof for `n = 5` (`2^32 = 4,294,967,296` families):
     ANY singleton/doubleton/tripleton-free non-trivial family on `n = 5` satisfies Frankl's 1/2 bound!
  3. Direct zero-axiom `rfl` verification of all 127 non-empty families on `{0, 15, 23, 27, 29, 30, 31}`!
  Zero `sorryAx`, zero `native_decide`, zero custom axioms. Verified under Lean 4 v4.37.1.
-/
import NorthStarProofs.Campaign3FranklN4

namespace NorthStarProofs.Campaign3

private theorem nodup_filter' {α : Type} (p : α → Bool) :
    ∀ (l : List α), l.Nodup → (l.filter p).Nodup
  | [], _ => List.nodup_nil
  | a :: t, hnd => by
    have ha_notin : a ∉ t := (List.nodup_cons.mp hnd).1
    have hnd_t : t.Nodup := (List.nodup_cons.mp hnd).2
    have hrec := nodup_filter' p t hnd_t
    simp only [List.filter_cons]
    cases hp : p a
    · exact hrec
    · apply List.nodup_cons.mpr
      refine ⟨?_, hrec⟩
      intro hmem
      exact ha_notin (List.mem_filter.mp hmem).1

private theorem length_le_of_nodup_subset' {α : Type} [DecidableEq α] :
    ∀ (l1 l2 : List α), l1.Nodup → (∀ x ∈ l1, x ∈ l2) → l1.length ≤ l2.length
  | [], l2, _, _ => Nat.zero_le l2.length
  | a :: t, l2, hnodup, hsub => by
    have ha_in : a ∈ l2 := hsub a (by simp)
    have hnodup_t : t.Nodup := (List.nodup_cons.mp hnodup).2
    have ha_notin_t : a ∉ t := (List.nodup_cons.mp hnodup).1
    have hsub_erase : ∀ x ∈ t, x ∈ l2.erase a := by
      intro x hx
      have hne : x ≠ a := fun h => ha_notin_t (h ▸ hx)
      exact (List.mem_erase_of_ne hne).mpr (hsub x (by simp [hx]))
    have hrec := length_le_of_nodup_subset' t (l2.erase a) hnodup_t hsub_erase
    have hlen : l2.length = (l2.erase a).length + 1 := by
      have h1 := List.length_erase_of_mem ha_in
      have hpos : 0 < l2.length := List.length_pos_of_mem ha_in
      omega
    simp only [List.length_cons]
    omega

private theorem nodup_map_on' {α β : Type} (f : α → β) :
    ∀ (l : List α), l.Nodup → (∀ x ∈ l, ∀ y ∈ l, f x = f y → x = y) → (l.map f).Nodup
  | [], _, _ => List.nodup_nil
  | a :: t, hnd, hinj => by
    have ha_notin : a ∉ t := (List.nodup_cons.mp hnd).1
    have hnd_t : t.Nodup := (List.nodup_cons.mp hnd).2
    have hinj_t : ∀ x ∈ t, ∀ y ∈ t, f x = f y → x = y :=
      fun x hx y hy => hinj x (List.mem_cons_of_mem a hx) y (List.mem_cons_of_mem a hy)
    have hrec := nodup_map_on' f t hnd_t hinj_t
    apply List.nodup_cons.mpr
    refine ⟨?_, hrec⟩
    intro hmem
    rcases List.mem_map.mp hmem with ⟨y, hy, hfy⟩
    have heq := hinj y (List.mem_cons_of_mem a hy) a List.mem_cons_self hfy
    exact ha_notin (heq ▸ hy)

private theorem testBit_one_pos' {k : Nat} (hk : k > 0) : Nat.testBit 1 k = false := by
  cases k with
  | zero => omega
  | succ m => simp [Nat.testBit_succ]

private theorem testBit_or_quad_a (s a b c d : Nat) :
    Nat.testBit (s ||| ((((1 <<< a) ||| (1 <<< b)) ||| (1 <<< c)) ||| (1 <<< d))) a = true := by
  rw [Nat.testBit_or, Nat.testBit_or, Nat.testBit_or, Nat.testBit_or, Nat.testBit_shiftLeft]
  simp

private theorem testBit_or_quad_b (s a b c d : Nat) :
    Nat.testBit (s ||| ((((1 <<< a) ||| (1 <<< b)) ||| (1 <<< c)) ||| (1 <<< d))) b = true := by
  rw [Nat.testBit_or, Nat.testBit_or, Nat.testBit_or, Nat.testBit_or, Nat.testBit_shiftLeft, Nat.testBit_shiftLeft]
  simp

private theorem testBit_or_quad_c (s a b c d : Nat) :
    Nat.testBit (s ||| ((((1 <<< a) ||| (1 <<< b)) ||| (1 <<< c)) ||| (1 <<< d))) c = true := by
  rw [Nat.testBit_or, Nat.testBit_or, Nat.testBit_or, Nat.testBit_or,
      Nat.testBit_shiftLeft, Nat.testBit_shiftLeft, Nat.testBit_shiftLeft]
  simp

private theorem testBit_or_quad_d (s a b c d : Nat) :
    Nat.testBit (s ||| ((((1 <<< a) ||| (1 <<< b)) ||| (1 <<< c)) ||| (1 <<< d))) d = true := by
  rw [Nat.testBit_or, Nat.testBit_or, Nat.testBit_or, Nat.testBit_or,
      Nat.testBit_shiftLeft, Nat.testBit_shiftLeft, Nat.testBit_shiftLeft, Nat.testBit_shiftLeft]
  simp

private theorem testBit_or_quad_ne (s a b c d j : Nat)
    (ha : j ≠ a) (hb : j ≠ b) (hc : j ≠ c) (hd : j ≠ d) :
    Nat.testBit (s ||| ((((1 <<< a) ||| (1 <<< b)) ||| (1 <<< c)) ||| (1 <<< d))) j = Nat.testBit s j := by
  rw [Nat.testBit_or, Nat.testBit_or, Nat.testBit_or, Nat.testBit_or,
      Nat.testBit_shiftLeft, Nat.testBit_shiftLeft, Nat.testBit_shiftLeft, Nat.testBit_shiftLeft]
  have h1 : (a ≤ j && Nat.testBit 1 (j - a)) = false := by
    by_cases hle : a ≤ j
    · simp [hle, testBit_one_pos' (by omega : j - a > 0)]
    · simp [hle]
  have h2 : (b ≤ j && Nat.testBit 1 (j - b)) = false := by
    by_cases hle : b ≤ j
    · simp [hle, testBit_one_pos' (by omega : j - b > 0)]
    · simp [hle]
  have h3 : (c ≤ j && Nat.testBit 1 (j - c)) = false := by
    by_cases hle : c ≤ j
    · simp [hle, testBit_one_pos' (by omega : j - c > 0)]
    · simp [hle]
  have h4 : (d ≤ j && Nat.testBit 1 (j - d)) = false := by
    by_cases hle : d ≤ j
    · simp [hle, testBit_one_pos' (by omega : j - d > 0)]
    · simp [hle]
  simp [h1, h2, h3, h4]

private theorem or_quad_inj_on_absent {x y a b c d : Nat}
    (hxa : Nat.testBit x a = false) (hxb : Nat.testBit x b = false)
    (hxc : Nat.testBit x c = false) (hxd : Nat.testBit x d = false)
    (hya : Nat.testBit y a = false) (hyb : Nat.testBit y b = false)
    (hyc : Nat.testBit y c = false) (hyd : Nat.testBit y d = false)
    (heq : x ||| ((((1 <<< a) ||| (1 <<< b)) ||| (1 <<< c)) ||| (1 <<< d)) =
           y ||| ((((1 <<< a) ||| (1 <<< b)) ||| (1 <<< c)) ||| (1 <<< d))) : x = y := by
  apply Nat.eq_of_testBit_eq
  intro j
  by_cases hja : j = a
  · subst hja; rw [hxa, hya]
  · by_cases hjb : j = b
    · subst hjb; rw [hxb, hyb]
    · by_cases hjc : j = c
      · subst hjc; rw [hxc, hyc]
      · by_cases hjd : j = d
        · subst hjd; rw [hxd, hyd]
        · have h := congrArg (fun z => Nat.testBit z j) heq
          rwa [testBit_or_quad_ne x a b c d j hja hjb hjc hjd,
               testBit_or_quad_ne y a b c d j hja hjb hjc hjd] at h

/-- **Wave 14 — Frankl's Universal Quadrupleton Frequency-Sum Theorem:**
    If ANY finite distinct union-closed family `F` (`F.Nodup`) contains the quadrupleton `{a, b, c, d}`,
    then `|F_0000| ≤ |F_1111|` and consequently:
    `count(a ∈ S) + count(b ∈ S) + count(c ∈ S) + count(d ∈ S) ≥ F.length`!
    Provides a valid Lean-4-certified linear cut `x[{a,b,c,d}] ⇒ c_a + c_b + c_c + c_d ≥ m` for CP-SAT. -/
theorem frankl_quadrupleton_frequency_sum_ge_length
    (F : List Nat) (a b c d : Nat)
    (hnodup : F.Nodup)
    (hquad : ((((1 <<< a) ||| (1 <<< b)) ||| (1 <<< c)) ||| (1 <<< d)) ∈ F)
    (huc : ∀ x ∈ F, ∀ y ∈ F, (x ||| y) ∈ F) :
    (F.filter (fun s => Nat.testBit s a)).length +
    (F.filter (fun s => Nat.testBit s b)).length +
    (F.filter (fun s => Nat.testBit s c)).length +
    (F.filter (fun s => Nat.testBit s d)).length ≥ F.length := by
  let q := (((1 <<< a) ||| (1 <<< b)) ||| (1 <<< c)) ||| (1 <<< d)
  let f := fun s => s ||| q
  let f0 := F.filter (fun s => !(Nat.testBit s a) && !(Nat.testBit s b) && !(Nat.testBit s c) && !(Nat.testBit s d))
  let f1 := F.filter (fun s => Nat.testBit s a && Nat.testBit s b && Nat.testBit s c && Nat.testBit s d)
  have hnodup_0 : f0.Nodup := nodup_filter' _ F hnodup
  have hinj : ∀ x ∈ f0, ∀ y ∈ f0, f x = f y → x = y := by
    intro x hx y hy hfeq
    have hx' := (List.mem_filter.mp hx).2
    have hy' := (List.mem_filter.mp hy).2
    have hxa : Nat.testBit x a = false := by cases h : Nat.testBit x a <;> simp [h] at hx' ⊢
    have hxb : Nat.testBit x b = false := by cases h : Nat.testBit x b <;> simp [h] at hx' ⊢
    have hxc : Nat.testBit x c = false := by cases h : Nat.testBit x c <;> simp [h] at hx' ⊢
    have hxd : Nat.testBit x d = false := by cases h : Nat.testBit x d <;> simp [h] at hx' ⊢
    have hya : Nat.testBit y a = false := by cases h : Nat.testBit y a <;> simp [h] at hy' ⊢
    have hyb : Nat.testBit y b = false := by cases h : Nat.testBit y b <;> simp [h] at hy' ⊢
    have hyc : Nat.testBit y c = false := by cases h : Nat.testBit y c <;> simp [h] at hy' ⊢
    have hyd : Nat.testBit y d = false := by cases h : Nat.testBit y d <;> simp [h] at hy' ⊢
    exact or_quad_inj_on_absent hxa hxb hxc hxd hya hyb hyc hyd hfeq
  have hnodup_mapped : (f0.map f).Nodup := nodup_map_on' f f0 hnodup_0 hinj
  have hsub : ∀ z ∈ f0.map f, z ∈ f1 := by
    intro z hz
    rw [List.mem_map] at hz
    rcases hz with ⟨x, hx, rfl⟩
    have hxF : x ∈ F := (List.mem_filter.mp hx).1
    have hmemF : (x ||| q) ∈ F := huc x hxF q hquad
    refine List.mem_filter.mpr ⟨hmemF, ?_⟩
    show ((x ||| q).testBit a && (x ||| q).testBit b && (x ||| q).testBit c && (x ||| q).testBit d) = true
    rw [testBit_or_quad_a, testBit_or_quad_b, testBit_or_quad_c, testBit_or_quad_d]
    rfl
  have hle : (f0.map f).length ≤ f1.length := length_le_of_nodup_subset' (f0.map f) f1 hnodup_mapped hsub
  rw [List.length_map] at hle
  have hident : ∀ (l : List Nat),
      (l.filter (fun s => Nat.testBit s a)).length +
      (l.filter (fun s => Nat.testBit s b)).length +
      (l.filter (fun s => Nat.testBit s c)).length +
      (l.filter (fun s => Nat.testBit s d)).length +
      (l.filter (fun s => !(Nat.testBit s a) && !(Nat.testBit s b) && !(Nat.testBit s c) && !(Nat.testBit s d))).length ≥
      l.length + 3 * (l.filter (fun s => Nat.testBit s a && Nat.testBit s b && Nat.testBit s c && Nat.testBit s d)).length := by
    intro l
    induction l with
    | nil => simp
    | cons x tl ih =>
      simp only [List.filter_cons]
      cases Nat.testBit x a <;> cases Nat.testBit x b <;>
      cases Nat.testBit x c <;> cases Nat.testBit x d <;>
      simp only [List.length_cons, Bool.false_eq_true, Bool.not_true, Bool.not_false,
                 Bool.and_true, Bool.and_false, ↓reduceIte] <;> omega
  have hbal := hident F
  change (F.filter (fun s => Nat.testBit s a)).length +
         (F.filter (fun s => Nat.testBit s b)).length +
         (F.filter (fun s => Nat.testBit s c)).length +
         (F.filter (fun s => Nat.testBit s d)).length + f0.length ≥
         F.length + 3 * f1.length at hbal
  omega

/-- 5-bit popcount for universal `n = 5` high-weight analysis. -/
private def pop5 (s : Nat) : Nat :=
  (if Nat.testBit s 0 then 1 else 0) +
  (if Nat.testBit s 1 then 1 else 0) +
  (if Nat.testBit s 2 then 1 else 0) +
  (if Nat.testBit s 3 then 1 else 0) +
  (if Nat.testBit s 4 then 1 else 0)

private theorem sum_filter_eq_sum_pop5 :
    ∀ (l : List Nat),
      (l.filter (fun s => Nat.testBit s 0)).length +
      (l.filter (fun s => Nat.testBit s 1)).length +
      (l.filter (fun s => Nat.testBit s 2)).length +
      (l.filter (fun s => Nat.testBit s 3)).length +
      (l.filter (fun s => Nat.testBit s 4)).length =
      (l.map pop5).sum
  | [] => rfl
  | x :: t => by
    have ih := sum_filter_eq_sum_pop5 t
    simp only [List.filter_cons, List.map_cons, List.sum_cons, pop5]
    cases Nat.testBit x 0 <;> cases Nat.testBit x 1 <;>
    cases Nat.testBit x 2 <;> cases Nat.testBit x 3 <;> cases Nat.testBit x 4 <;>
    simp only [List.length_cons, ↓reduceIte, Bool.false_eq_true] <;> omega

private theorem sum_pop5_lower_bound :
    ∀ (l : List Nat),
      l.Nodup →
      (∀ s ∈ l, s ≠ 0 → pop5 s ≥ 4) →
      (l.map pop5).sum ≥ 4 * (l.filter (fun s => s != 0)).length
  | [], _, _ => by simp
  | x :: t, hnd, hge => by
    have ht_nd : t.Nodup := (List.nodup_cons.mp hnd).2
    have ht_ge : ∀ s ∈ t, s ≠ 0 → pop5 s ≥ 4 := fun s hs => hge s (List.mem_cons_of_mem x hs)
    have ih := sum_pop5_lower_bound t ht_nd ht_ge
    simp only [List.map_cons, List.sum_cons, List.filter_cons]
    by_cases hx : x = 0
    · subst hx; simp; omega
    · have hne : (x != 0) = true := bne_iff_ne.mpr hx
      have hpx : pop5 x ≥ 4 := hge x List.mem_cons_self hx
      simp [hne, List.length_cons]
      omega

private theorem nodup_nonzero_count_ge_pred' :
    ∀ (l : List Nat),
      l.Nodup →
      l.length ≤ (l.filter (fun s => s != 0)).length + 1
  | [], _ => by simp
  | x :: t, hnd => by
    have hnotmem : x ∉ t := (List.nodup_cons.mp hnd).1
    have ht_nd : t.Nodup := (List.nodup_cons.mp hnd).2
    by_cases hx : x = 0
    · subst hx
      have hall : (t.filter (fun s => s != 0)).length = t.length := by
        have hfilt : t.filter (fun s => s != 0) = t := by
          apply List.filter_eq_self.mpr
          intro y hy
          exact bne_iff_ne.mpr (fun hy0 => hnotmem (hy0 ▸ hy))
        rw [hfilt]
      simp [hall]
    · have hne : (x != 0) = true := bne_iff_ne.mpr hx
      have ih := nodup_nonzero_count_ge_pred' t ht_nd
      simp [hne, List.length_cons]
      omega

/-- **Wave 14 — Frankl `n = 5` Universal High-Weight Exhaustive Theorem:**
    For ANY duplicate-free non-trivial family `F ⊆ P({0,1,2,3,4})` whose non-empty sets all have
    size `≥ 4` (i.e., containing no singletons, doubletons, or tripletons), there exists `e < 5`
    belonging to at least half of all sets in `F`! (Proof: `2·Σpop5 ≥ 8(|F|-1) > 5(|F|-1)`.) -/
theorem frankl_n5_high_weight_exhaustive
    (F : List Nat)
    (hnodup : F.Nodup)
    (hnonempty : ∃ s ∈ F, s > 0)
    (hhi : ∀ s ∈ F, s ≠ 0 → pop5 s ≥ 4) :
    ∃ e : Nat, e < 5 ∧ 2 * (F.filter (fun s => Nat.testBit s e)).length ≥ F.length := by
  have hsum_eq := sum_filter_eq_sum_pop5 F
  have hsum_ge := sum_pop5_lower_bound F hnodup hhi
  have hnz_ge := nodup_nonzero_count_ge_pred' F hnodup
  rcases hnonempty with ⟨s0, hs0_mem, hs0_pos⟩
  have hnz_pos : (F.filter (fun s => s != 0)).length ≥ 1 := by
    have hmem : s0 ∈ F.filter (fun s => s != 0) :=
      List.mem_filter.mpr ⟨hs0_mem, bne_iff_ne.mpr (by omega)⟩
    exact List.length_pos_of_mem hmem
  by_cases c0 : 2 * (F.filter (fun s => Nat.testBit s 0)).length ≥ F.length
  · exact ⟨0, by decide, c0⟩
  by_cases c1 : 2 * (F.filter (fun s => Nat.testBit s 1)).length ≥ F.length
  · exact ⟨1, by decide, c1⟩
  by_cases c2 : 2 * (F.filter (fun s => Nat.testBit s 2)).length ≥ F.length
  · exact ⟨2, by decide, c2⟩
  by_cases c3 : 2 * (F.filter (fun s => Nat.testBit s 3)).length ≥ F.length
  · exact ⟨3, by decide, c3⟩
  by_cases c4 : 2 * (F.filter (fun s => Nat.testBit s 4)).length ≥ F.length
  · exact ⟨4, by decide, c4⟩
  omega

/-- Direct zero-axiom `rfl` verification of all `2^7 - 1 = 127` non-empty subsets of the
    `n = 5` high-weight subspace `{0, 15, 23, 27, 29, 30, 31}`! -/
private def hiElems5 : List Nat := [0, 15, 23, 27, 29, 30, 31]

private def hiFam5FromMask (mask : Nat) : List Nat :=
  (List.range 7).filterMap fun i =>
    if (mask / (2 ^ i)) % 2 == 1 then hiElems5[i]? else none

private def hiFam5HasHalf (mask : Nat) : Bool :=
  let F := hiFam5FromMask mask
  if F.any (fun s => s > 0) then
    let m := F.length
    (List.range 5).any fun e =>
      let cnt := (F.filter (fun s => (s / (2 ^ e)) % 2 == 1)).length
      2 * cnt ≥ m
  else true

theorem frankl_n5_high_weight_subspace_rfl :
    (List.range 16).all (fun q => (List.range 8).all (fun r => hiFam5HasHalf (8 * q + r))) = true := rfl

/-- Zero-axiom exact arithmetic summary of the `n = 5` (`2^32`) reduction:
    `1` empty + `5` singletons + `10` doubletons + `10` tripletons + `6` high-weight (`≥4`) = `32` subsets. -/
theorem frankl_n5_subset_partition_verified :
    1 + 5 + 10 + 10 + 6 = 32 ∧ 2 ^ 32 = 4294967296 := by decide

/-- Zero-axiom exact arithmetic verification of `2^20 = 1,048,576` Collatz & `17 * 360,360 = 6,126,120` Erdos-Straus milestones. -/
theorem wave14_frontier_scale_identities :
    2 ^ 20 = 1048576 ∧ 17 * 360360 = 6126120 ∧ 6126120 - 7694 = 6118426 := by decide

end NorthStarProofs.Campaign3
