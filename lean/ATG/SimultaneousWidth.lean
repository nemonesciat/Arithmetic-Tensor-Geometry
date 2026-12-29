import Mathlib.Data.Finset.Max
import Mathlib.Data.Fintype.Sum
import ATG.Reorganization

/-! XCVIII. Within an equal-label block sort the active column.
Only the elementary valuation comparisons are used here. -/
namespace ATG.SimultaneousWidth
open Finset
variable {I X : Type} {r : ℕ}

theorem fixedColumn [Fintype I] (a b : I → ℕ) (s : Equiv.Perm I)
    (balance : ∑ i, a i = ∑ i, b i) (h : ∀ i, a i ≤ b (s i)) :
    ∀ i, a i = b (s i) := by
  classical
  intro i
  by_contra hn
  have lt := Finset.sum_lt_sum (s := univ) (f := a) (g := fun j => b (s j))
    (fun j _ => h j) ⟨i, mem_univ _,lt_of_le_of_ne (h i) hn⟩
  exact (ne_of_lt lt) (balance.trans (Equiv.sum_comp s b).symm)

theorem sorted (a b : Fin r → ℕ) (ha : Monotone a) (hb : Monotone b)
    (u : ℕ) :
    (∃ s : Equiv.Perm (Fin r), ∀ i, a i ≤ b (s i) + u) ↔
      ∀ i, a i ≤ b i + u := by
  constructor
  · rintro ⟨s,hs⟩ i
    by_contra! bad
    let t := univ.filter (fun j => i ≤ j)
    have sub : t.image s ⊆ t.erase i := by
      intro j hj
      obtain ⟨k,hk,rfl⟩ := mem_image.mp hj
      have le := ha (mem_filter.mp hk).2
      have gt : i < s k := by
        by_contra! no
        have a1 := hb no
        have a2 := hs k
        omega
      exact mem_erase.mpr ⟨gt.ne', mem_filter.mpr ⟨mem_univ _,gt.le⟩⟩
    have h := card_le_card sub
    rw [card_image_of_injective _ s.injective] at h
    exact (not_lt_of_ge h) (card_erase_lt_of_mem (by simp [t]))
  · exact fun h => ⟨Equiv.refl _,h⟩

theorem guard [Fintype I] (c : I → ℕ) (inj : Function.Injective c)
    (f g : I → ℕ) (d D : ℕ) (hd : d ≤ D)
    (fit : ∀ i, f i ≤ g i + d) (tight : ∃ i, f i = g i + d) :
    Reorganization.Compatible c f g D d 0 ∧
    ∀ u v, Reorganization.Compatible c f g D u v → 2^d ≤ 2^u * 3^v := by
  refine ⟨⟨Equiv.refl _, fun i => ⟨fit i, le_rfl⟩⟩,?_⟩
  rintro u v ⟨s,h⟩
  by_cases hv : v < D
  · have fix := Reorganization.rigid c inj s (by
      intro i
      by_contra! lt
      have le := Nat.mul_le_mul_right D (show c (s i) + 1 ≤ c i by omega)
      rw [Nat.add_mul,one_mul] at le
      have hi := (h i).2
      omega)
    obtain ⟨i,hi⟩ := tight
    have le := (h i).1
    rw [fix i] at le
    exact le_trans (Nat.pow_le_pow_right (by decide : 0 < 2) (show d ≤ u by omega))
      (Nat.le_mul_of_pos_right _ (Nat.pow_pos (by decide)))
  · exact le_trans (Nat.pow_le_pow_right (by decide : 0 < 2)
      (le_trans hd (le_of_not_gt hv)))
      (le_trans (Nat.pow_le_pow_left (by decide : 2 ≤ 3) v)
        (Nat.le_mul_of_pos_left _ (Nat.pow_pos (by decide))))

def tops [Fintype X] [Fintype I] (f : X → I → ℕ) (x : X) : Finset I :=
  univ.filter fun i => ∀ y, f y i ≤ f x i

theorem antichain [Fintype X] [Fintype I] (f : X → I → ℕ) (D : ℕ)
    (pos : 0 < D) (bound : ∀ x y i, f x i ≤ f y i + D)
    (hit : ∀ x y, x ≠ y → ∃ i, f x i = f y i + D)
    (x y : X) (ne : x ≠ y) : ¬ tops f x ⊆ tops f y := by
  intro sub
  obtain ⟨i,hi⟩ := hit x y ne
  have hx : i ∈ tops f x := mem_filter.mpr ⟨mem_univ _, fun z => by
    rw [hi]; exact bound z y i⟩
  have hy := (mem_filter.mp (sub hx)).2 x
  omega

/-- A jump forces intermediate values in the histogram. -/
theorem ladder [Fintype I] (b f : I → ℕ) (perm : Equiv.Perm I)
    (same : ∀ j, f j = b (perm j)) (down : ∀ j, b j ≤ f j + 1)
    (i : I) (k : ℕ) (lo : b i < k) (hi : k ≤ f i) : ∃ j, b j = k := by
  classical
  by_contra! miss
  let w := fun j => if k ≤ b j then 1 else (0 : ℕ)
  have le : ∀ j, w j ≤ w (perm j) := by
    intro j
    have hm := miss j
    have hd := down j
    have hs := same j
    unfold w
    split_ifs <;> omega
  have eq := fixedColumn w w perm rfl le i
  have hs := same i
  unfold w at eq
  split_ifs at eq <;> omega

theorem uniqueRise [Fintype I] [DecidableEq I] (b f : I → ℕ) (a : ℕ)
    (small : Fintype.card I ≤ 2*a)
    (balance : ∑ i, b i = ∑ i, f i) (down : ∀ j, b j ≤ f j + 1)
    (i j : I) (rise : b i + a = f i) (large : b j + a ≤ f j + 1) : i = j := by
  by_contra ne
  have hj : j ∈ univ.erase i := mem_erase.mpr ⟨Ne.symm ne, mem_univ _⟩
  have le := sum_le_sum (s := (univ.erase i).erase j)
    (f := b) (g := fun k => f k + 1) (fun k _ => down k)
  rw [sum_add_distrib, sum_const, show ∀ n : ℕ, n • (1:ℕ) = n from fun n => by induction n with
    | zero => simp
    | succ n ih => rw [succ_nsmul, ih],
      card_erase_of_mem hj,card_erase_of_mem (mem_univ i),card_univ] at le
  rw [← add_sum_erase _ b (mem_univ i), ← add_sum_erase _ f (mem_univ i),
      ← add_sum_erase _ b hj, ← add_sum_erase _ f hj] at balance
  have two := card_pos.mpr (show (univ.erase i).Nonempty from ⟨j,hj⟩)
  rw [card_erase_of_mem (mem_univ i),card_univ] at two
  omega

/-- Star lower bound for a common-multiset realization in the small regime. -/
theorem star [Fintype I] [Fintype X] [Nonempty X]
    (b : I → ℕ) (f : X → I → ℕ) (a : ℕ) (ha : 2 ≤ a)
    (few : Fintype.card X ≤ a + 1)
    (perm : X → Equiv.Perm I) (same : ∀ x j, f x j = b (perm x j))
    (down : ∀ x j, b j ≤ f x j + 1)
    (rise : ∀ x, ∃ j, b j + a = f x j)
    (apart : ∀ x y, x ≠ y → ∃ j, f x j = f y j + a) :
    Fintype.card X + a ≤ Fintype.card I := by
  classical
  by_cases small : Fintype.card I ≤ 2*a
  · choose p hp using rise
    have inj : Function.Injective p := by
      intro x y eq
      by_contra ne
      obtain ⟨j,hj⟩ := apart x y ne
      have bal : ∑ i, b i = ∑ i, f x i := by
        simp_rw [same x]
        exact (Equiv.sum_comp (perm x) b).symm
      have h := down y j
      have hit := uniqueRise b (f x) a small bal (down x) (p x) j (hp x) (by omega)
      subst j
      have one := hp x
      have two := hp y
      rw [← eq] at two
      omega
    obtain ⟨x,_,hmax⟩ := exists_max_image univ (fun y => b (p y)) univ_nonempty
    have above : ∀ k : Fin a, ∃ i, b i = b (p x) + k.val + 1 := by
      intro k
      have h := hp x
      exact ladder b (f x) (perm x) (same x) (down x) (p x) _ (by omega) (by omega)
    choose q hq using above
    have emb : Function.Injective (Sum.elim p q : X ⊕ Fin a → I) := by
      intro i j eq
      cases i with
      | inl y =>
        cases j with
        | inl z => exact congrArg Sum.inl (inj eq)
        | inr k =>
          change p y = q k at eq
          have h := hmax y (mem_univ _)
          have h1 := hq k
          rw [eq] at h
          omega
      | inr k =>
        cases j with
        | inl y =>
          change q k = p y at eq
          have h := hmax y (mem_univ _)
          have h1 := hq k
          rw [← eq] at h
          omega
        | inr l =>
          change q k = q l at eq
          have h := hq k
          rw [eq,hq] at h
          exact congrArg Sum.inr (Fin.ext (by omega))
    simpa using Fintype.card_le_of_injective _ emb
  · omega

/-- Extremal ordered triple. Even equal sums suffice for the lower bound. -/
theorem orderedTriple [Fintype I] (x y z : I → ℕ) (a : ℕ) (ha : 2 ≤ a)
    (balance : ∑ i, x i = ∑ i, z i)
    (xy : ∀ i, x i ≤ y i + 1) (yz : ∀ i, y i ≤ z i + 1)
    (xz : ∀ i, x i ≤ z i + 1) (cap : ∀ i, z i ≤ x i + a)
    (one : ∃ i, x i + a = y i) (two : ∃ i, y i + a = z i)
    (both : ∃ i, x i + a = z i) : 2*a+1 ≤ Fintype.card I := by
  classical
  by_contra! small
  obtain ⟨i,hi⟩ := one
  obtain ⟨j,hj⟩ := two
  obtain ⟨k,hk⟩ := both
  have u := uniqueRise x z a (by omega) balance xz k i hk (by have := yz i; omega)
  have v := uniqueRise x z a (by omega) balance xz k j hk (by have := xy j; omega)
  subst i
  subst j
  have := cap k
  omega

#print axioms orderedTriple
#print axioms star
#print axioms fixedColumn
#print axioms sorted
#print axioms guard
#print axioms antichain
end ATG.SimultaneousWidth
