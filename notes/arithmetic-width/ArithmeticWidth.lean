import Mathlib.Combinatorics.Hall.Finite
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Finset.Max
import Mathlib.Data.Fintype.Sum


/-! XCVII. Directed integer distances in two columns of valuation data. -/
namespace ATG.Reorganization

variable {X I : Type} {D : ℕ}

def digit (t i : ℕ) := if i = 0 then t else if i ≤ t then i-1 else i

def insertAtZero (t : Fin (D+1)) : Equiv.Perm (Fin (D+1)) where
  toFun i := ⟨digit t i, by unfold digit; split_ifs <;> omega⟩
  invFun j := ⟨if j.val = t.val then 0 else if j.val < t.val then j.val+1 else j.val,
    by split_ifs <;> omega⟩
  left_inv i := by apply Fin.ext; simp only [digit]; split_ifs <;> omega
  right_inv i := by apply Fin.ext; simp only [digit]; split_ifs <;> simp_all <;> omega

structure Dist (X : Type) (D : ℕ) where
  d : X → X → ℕ
  zero : ∀ x, d x x = 0
  pos : ∀ x y, x ≠ y → 0 < d x y
  tri : ∀ x y z, d x z ≤ d x y + d y z
  bound : ∀ x y, d x y ≤ D

def row (a : Dist X D) (x : X) (i : X × Fin (D+1)) :=
  digit (a.d x i.1) i.2

theorem marginal (a : Dist X D) (x : X) :
    ∃ s : Equiv.Perm (X × Fin (D+1)), ∀ i, row a x i = (s i).2.val := by
  let f := fun z => insertAtZero (D := D) ⟨a.d x z, Nat.lt_succ_of_le (a.bound x z)⟩
  exact ⟨⟨fun i => (i.1, f i.1 i.2), fun i => (i.1, (f i.1).symm i.2),
    by intro i; simp, by intro i; simp⟩, fun _ => rfl⟩

theorem drift (a : Dist X D) (x y : X) (u : ℕ) :
    (∀ i, row a x i ≤ row a y i + u) ↔ a.d x y ≤ u := by
  constructor
  · intro h
    simpa [row,digit,a.zero] using h (y,0)
  · intro h i
    by_cases eq : x = y
    · subst y; omega
    have hp := a.pos x y eq
    have ht := a.tri x y i.1
    unfold row digit
    split_ifs <;> omega

theorem rigid [Fintype I] (c : I → ℕ) (inj : Function.Injective c)
    (s : Equiv.Perm I) (h : ∀ i, c i ≤ c (s i)) : ∀ i, s i = i := by
  classical
  intro i
  apply inj
  by_contra hn
  have lt := Finset.sum_lt_sum (s := Finset.univ) (f := c) (g := fun j => c (s j))
    (fun j _ => h j) ⟨i,Finset.mem_univ _,lt_of_le_of_ne (h i) (Ne.symm hn)⟩
  exact (ne_of_lt lt) (Equiv.sum_comp s c).symm

def Compatible (c f g : I → ℕ) (M u v : ℕ) :=
  ∃ s : Equiv.Perm I, ∀ i, f i ≤ g (s i) + u ∧ c i * M ≤ c (s i) * M + v

theorem threshold [Fintype X] (a : Dist X D) (x y : X)
    (c : X × Fin (D+1) → ℕ) (inj : Function.Injective c)
    (M u v : ℕ) (hv : v < M) :
    Compatible c (row a x) (row a y) M u v ↔ a.d x y ≤ u := by
  rw [← drift]
  constructor
  · rintro ⟨s,h⟩
    have fix := rigid c inj s (by
      intro i
      by_contra! lt
      have le := Nat.mul_le_mul_right M (show c (s i) + 1 ≤ c i by omega)
      rw [Nat.add_mul,one_mul] at le
      have hi := (h i).2
      omega)
    intro i
    simpa only [fix i] using (h i).1
  · intro h
    exact ⟨Equiv.refl _,fun i => ⟨h i,Nat.le_add_right _ _⟩⟩

theorem optimal [Fintype X] (a : Dist X D) (x y : X)
    (c : X × Fin (D+1) → ℕ) (inj : Function.Injective c) (hd : 0 < D) :
    Compatible c (row a x) (row a y) D (a.d x y) 0 ∧
    ∀ u v, Compatible c (row a x) (row a y) D u v → 2^a.d x y ≤ 2^u * 3^v := by
  refine ⟨(threshold a x y c inj D _ 0 hd).mpr le_rfl, ?_⟩
  intro u v h
  by_cases hv : v < D
  · exact le_trans (Nat.pow_le_pow_right (by decide : 0 < 2)
      ((threshold a x y c inj D u v hv).mp h)) (Nat.le_mul_of_pos_right _ (Nat.pow_pos (by decide)))
  · have b := le_trans (a.bound x y) (le_of_not_gt hv)
    exact le_trans (Nat.pow_le_pow_right (by decide : 0 < 2) b)
      (le_trans (Nat.pow_le_pow_left (by decide : 2 ≤ 3) v)
        (Nat.le_mul_of_pos_left _ (Nat.pow_pos (by decide))))

theorem potential (a : Dist X D) (x y : X) :
    ∃ f : X → ℕ, (∀ i j, f i ≤ a.d i j + f j) ∧ f x = a.d x y + f y :=
  ⟨fun i => a.d i y, fun i j => a.tri i j y, by simp [a.zero]⟩

theorem compose {J : Type} {c f g h : J → ℕ} {M u v w z : ℕ}
    (p : Compatible c f g M u v) (q : Compatible c g h M w z) :
    Compatible c f h M (u+w) (v+z) := by
  obtain ⟨s,hs⟩ := p
  obtain ⟨t,ht⟩ := q
  refine ⟨s.trans t, fun i => ?_⟩
  change f i ≤ h (t (s i)) + (u+w) ∧ c i * M ≤ c (t (s i)) * M + (v+z)
  have a := hs i
  have b := ht (s i)
  omega

theorem reverseBound [Fintype I] [DecidableEq I] (f g : I → ℕ)
    (balance : ∑ i, f i = ∑ i, g i) (u : ℕ) (h : ∀ i, f i ≤ g i + u) (i : I) :
    g i ≤ f i + (Fintype.card I - 1) * u := by
  have le := Finset.sum_le_sum (s := Finset.univ.erase i)
    (f := f) (g := fun j => g j + u) (fun j _ => h j)
  rw [Finset.sum_add_distrib, Finset.sum_const, show ∀ n : ℕ, n • u = n * u from fun n => by induction n with
    | zero => simp
    | succ n ih => rw [succ_nsmul, ih, Nat.succ_mul],
      Finset.card_erase_of_mem (Finset.mem_univ i), Finset.card_univ] at le
  rw [← Finset.add_sum_erase _ f (Finset.mem_univ i),
      ← Finset.add_sum_erase _ g (Finset.mem_univ i)] at balance
  omega

#print axioms reverseBound
#print axioms compose
#print axioms potential
#print axioms marginal
#print axioms optimal
end ATG.Reorganization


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


/-! XCIX. The charged endpoint variation in each column is nonnegative. -/
namespace ATG.OrderWidth
open Finset
variable {I : Type} {N D : ℕ}

theorem charge [Fintype I] (w : Fin (N+1) → I → ℕ)
    (bal : ∑ i, w 0 i = ∑ i, w (Fin.last N) i)
    (le : ∀ i, w 0 i ≤ w (Fin.last N) i + 1) :
    ∑ i, (w (Fin.last N) i + 1 - w 0 i) = Fintype.card I := by
  have eq : ∑ i, (w (Fin.last N) i + 1 - w 0 i) + ∑ i, w 0 i =
      ∑ i, (w (Fin.last N) i + 1) := by
    rw [← sum_add_distrib]
    exact sum_congr rfl (fun i _ => Nat.sub_add_cancel (le i))
  rw [sum_add_distrib] at eq
  simp at eq
  omega

theorem ordered [Fintype I] (w : Fin (N+1) → I → ℕ)
    (hn : 2 ≤ N) (hd : 2 ≤ D)
    (bal : ∑ i, w 0 i = ∑ i, w (Fin.last N) i)
    (low : ∀ x y, x ≤ y → ∀ i, w x i ≤ w y i + 1)
    (cap : ∀ x y i, w y i ≤ w x i + D)
    (hit : ∀ x y, x < y → ∃ i, w x i + D = w y i) :
    N*(D-1)+3 ≤ Fintype.card I := by
  classical
  have jumps : ∀ t : Fin N, ∃ i, w t.castSucc i + D = w t.succ i :=
    fun t => hit _ _ (Fin.castSucc_lt_succ t)
  choose p hp using jumps
  have sep : ∀ t u, t < u → p t ≠ p u := by
    intro t u h e
    have a := hp t
    rw [e] at a
    have b := hp u
    have c := low t.succ u.castSucc (by change t.val+1 ≤ u.val; omega) (p u)
    have d := cap t.castSucc u.succ (p u)
    omega
  have inj : Function.Injective p := by
    intro t u e
    rcases lt_trichotomy t u with h|h|h
    · exact (sep t u h e).elim
    · exact h
    · exact (sep u t h e.symm).elim
  let g := fun i => w (Fin.last N) i + 1 - w 0 i
  have eq : ∑ i, g i = Fintype.card I := charge w bal
    (low 0 _ (Fin.zero_le _))
  let l : Fin N := ⟨0,by omega⟩
  let r : Fin N := ⟨N-1,by omega⟩
  have diff : l ≠ r := by intro eq; have h := congrArg Fin.val eq; change 0 = N-1 at h; omega
  let b := fun t => D-1 + (if t=l then 1 else 0) + (if t=r then 1 else 0)
  have costs : ∀ t, b t ≤ g (p t) := by
    intro t
    have a := hp t
    have c := low 0 t.castSucc (Fin.zero_le _) (p t)
    have d := low t.succ (Fin.last N) (Fin.le_last _) (p t)
    unfold b g
    by_cases hl : t=l
    · have h0 : t.castSucc = 0 := by subst t; rfl
      rw [h0] at a
      simp only [if_pos hl, if_neg (show t ≠ r from hl.symm ▸ diff)]
      omega
    · by_cases hr : t=r
      · have h1 : t.succ = Fin.last N := by subst t; apply Fin.ext; change N-1+1 = N; omega
        rw [h1] at a
        simp only [if_neg hl,if_pos hr]
        omega
      · simp only [if_neg hl,if_neg hr]
        omega
  have calcB : ∑ t, b t = N*(D-1)+2 := by
    unfold b
    rw [sum_add_distrib,sum_add_distrib,sum_const]
    have mul : ∀ n : ℕ, n • (D-1) = n * (D-1) := by
      intro n
      induction n with
      | zero => simp
      | succ n ih => rw [succ_nsmul,ih,Nat.succ_mul]
    simp [mul,Nat.add_assoc]
  let S := univ.image p
  have sumS : ∑ i ∈ S, g i = ∑ t, g (p t) := sum_image inj.injOn
  obtain ⟨k,hk⟩ := hit 0 (Fin.last N) (by change 0 < N; omega)
  have big : g k = D+1 := by unfold g; omega
  have strict : (∑ t, b t) < ∑ i, g i := by
    by_cases h : k ∈ S
    · obtain ⟨t,ht,he⟩ := mem_image.mp h
      have lt : b t < g (p t) := by
        rw [he,big]
        unfold b
        split_ifs <;> omega
      apply lt_of_lt_of_le _ (sum_le_sum_of_subset (subset_univ S) (f := g))
      rw [sumS]
      exact sum_lt_sum (fun t _ => costs t) ⟨t,ht,lt⟩
    · have le := sum_le_sum_of_subset (subset_univ (insert k S)) (f := g)
      rw [sum_insert h,sumS,big] at le
      have hsum := sum_le_sum (s := univ) (fun t _ => costs t)
      omega
  omega

/-- The histogram multiplicity at a level pays for all simultaneous crossings. -/
theorem level [Fintype I] [DecidableEq I] (f g : I → ℕ)
    (perm : Equiv.Perm I) (same : ∀ i, g i = f (perm i))
    (down : ∀ i, f i ≤ g i + 1) (k : ℕ)
    (p : Fin N → I) (inj : Function.Injective p)
    (cross : ∀ j, f (p j) ≤ k ∧ k ≤ g (p j)) :
    N ≤ #(univ.filter (fun i => f i = k)) := by
  let z := fun i => if f i = k then 1 else (0:ℕ)
  let a := fun i => if k < f i then 1 else (0:ℕ)
  let b := fun i => if k ≤ f i then 1 else (0:ℕ)
  let c := fun i => b (perm i) - a i
  have id1 : ∀ i, c i + a i = b (perm i) := by
    intro i
    apply Nat.sub_add_cancel
    have h := down i
    rw [same] at h
    unfold a b
    split_ifs <;> omega
  have id2 : ∀ i, b i = z i + a i := by
    intro i
    unfold b z a
    split_ifs <;> omega
  have val : ∑ i, c i = ∑ i, z i := by
    have eq : ∑ i, (c i + a i) = ∑ i, b i := by
      simp_rw [id1]
      exact Equiv.sum_comp perm b
    rw [sum_add_distrib] at eq
    simp_rw [id2] at eq
    rw [sum_add_distrib] at eq
    omega
  have paid : ∀ j, c (p j) = 1 := by
    intro j
    obtain ⟨h1,h2⟩ := cross j
    rw [same] at h2
    unfold c b a
    split_ifs <;> omega
  have le := sum_le_sum_of_subset (subset_univ (univ.image p)) (f := c)
  rw [sum_image inj.injOn,val] at le
  simp_rw [paid] at le
  simpa [z, ← sum_filter] using le

/-- Tail at threshold k after subtracting a fixed set of columns.
The subsequent manuscript step uses the sorted residual lists. -/
theorem residual (s t a b : ℕ) (ht : b ≤ t) :
    s - a ≤ t - b ↔ s + b ≤ t + a := by omega

/-- The two cut directions used in the offset construction. -/
def cutVal (n u D i t : ℕ) :=
  if i ≤ u then
    if t < i then 1 else if t = i then 0 else if t ≤ n-i then D else D-1
  else if t ≤ i then (if t ≥ n-i then 1 else 2) else if t = i+1 then D+1 else D

theorem short (n u i x y : ℕ) (hd : 2 ≤ D) (h : x < y) :
    cutVal n u D i x ≤ cutVal n u D i y + 1 ∧
    cutVal n u D i y ≤ cutVal n u D i x + D := by
  unfold cutVal
  split_ifs <;> omega

theorem exactJump (n u x y : ℕ) (hu : 2*u ≤ n-1) (hu' : n-1 ≤ 2*u+1)
    (hx : 1 ≤ x) (h : x < y) (hy : y ≤ n) :
    ∃ i, 1 ≤ i ∧ i < n ∧ cutVal n u D i y = cutVal n u D i x + D := by
  by_cases e : x ≤ u ∧ y ≤ n-x
  · refine ⟨x,hx,by omega,?_⟩
    unfold cutVal
    split_ifs <;> omega
  · refine ⟨y-1,by omega,by omega,?_⟩
    unfold cutVal
    split_ifs <;> omega

#print axioms short
#print axioms exactJump
#print axioms residual
#print axioms level
#print axioms ordered
end ATG.OrderWidth


/-! Arithmetic width. Equal inventories imply equal counts at every threshold.
A selected active set A leaves its complement to pay the residual charge. -/
namespace ATG.InventoryExchange
open Finset
variable {I : Type} [Fintype I] [DecidableEq I]

theorem thresholdFall (z x : I → ℕ) (s : Equiv.Perm I) (perm : ∀ i, x i = z (s i))
    (A : Finset I) (K : ℕ) (upper : ∀ i ∈ A, z i ≤ K)
    (high : ∃ i ∈ A, K < x i) : ∃ i ∉ A, x i ≤ K ∧ K < z i := by
  classical
  obtain ⟨j,hj,gj⟩ := high
  by_contra miss
  let f := fun i => if K < z i then 1 else (0 : ℕ)
  have le : ∀ i, f i ≤ f (s i) := by
    intro i
    by_cases h : K < z i
    · have out : i ∉ A := fun ha => Nat.not_le_of_lt h (upper i ha)
      have g : K < x i := Nat.lt_of_not_ge (fun e => miss ⟨i,out,e,h⟩)
      rw [perm] at g
      simp [f,h,g]
    · simp [f,h]
  have e := SimultaneousWidth.fixedColumn f f s rfl le j
  rw [perm] at gj
  simp [f,gj,not_lt.mpr (upper j hj)] at e

theorem compensation (A : Finset I) (z x : I → ℕ) (k : ℕ)
    (balance : ∑ i, z i = ∑ i, x i)
    (bill : (∑ i ∈ A, z i) + 1 = (∑ i ∈ A, x i) + k)
    (step : ∀ i ∉ A, x i ≤ z i + 1) :
    k ≤ #(Aᶜ) + 1 := by
  have le := sum_le_sum (s := Aᶜ) (fun i h => step i (mem_compl.mp h))
  rw [sum_add_distrib] at le
  have a := sum_add_sum_compl A z
  have b := sum_add_sum_compl A x
  simp at le
  omega

theorem extra (A : Finset I) (z x : I → ℕ) (k K : ℕ)
    (s : Equiv.Perm I) (perm : ∀ i, x i = z (s i))
    (upper : ∀ i ∈ A, z i ≤ K) (high : ∃ i ∈ A, K < x i)
    (bill : (∑ i ∈ A, z i) + 1 = (∑ i ∈ A, x i) + k)
    (step : ∀ i ∉ A, x i ≤ z i + 1) :
    k + 1 ≤ #(Aᶜ) := by
  obtain ⟨j,out,lo,hi⟩ := thresholdFall z x s perm A K upper high
  have hj : j ∈ Aᶜ := mem_compl.mpr out
  have le := sum_le_sum (s := (Aᶜ).erase j) (fun i h =>
    step i (mem_compl.mp (mem_erase.mp h).2))
  rw [sum_add_distrib] at le
  simp [card_erase_of_mem hj] at le
  have a := sum_add_sum_compl A z
  have b := sum_add_sum_compl A x
  rw [← add_sum_erase _ z hj] at a
  rw [← add_sum_erase _ x hj] at b
  have balance : ∑ i, x i = ∑ i, z i := by
    simp_rw [perm]
    exact Equiv.sum_comp s z
  have pos := card_pos.mpr (show (Aᶜ : Finset I).Nonempty from ⟨j,hj⟩)
  omega

theorem twoBlocks (k m a b t : ℕ) (ak : m ≤ a) (bk : m ≤ b)
    (base : k ≤ t+1)
    (sharp : a = m ∨ b = m → k+1 ≤ t) :
    2*m+k+1 ≤ a+b+t := by
  by_cases h : a = m ∨ b = m
  · have := sharp h
    omega
  · omega

theorem crossing (bot top x y k D : ℕ)
    (lo : 1 ≤ k) (hi : k < D) (small : bot ≤ y+1) (large : x ≤ top+1)
    (jump : x = y + D) (span : x ≤ D) : bot ≤ k ∧ k ≤ top := by omega

/-- A rectangular witness written at the two extreme levels. U is the
upward closure of H. L and H are the low and high sets. -/
def label (D : ℕ) (L H U : Bool) :=
  if L then 0 else if H then D else if U then D-1 else 1

theorem comparable (D : ℕ) (hd : 2 ≤ D) (l h u l' h' u' : Bool)
    (lower : h = true → u = true) (upper : l' = true → u' = false)
    (closed : u = true → u' = true) :
    label D l h u ≤ label D l' h' u' + 1 := by
  unfold label
  split_ifs <;> simp_all <;> omega

omit [DecidableEq I] in
theorem posetCharge (b t : I → ℕ) (A : Finset I) (D : ℕ)
    (bal : ∑ i, b i = ∑ i, t i)
    (down : ∀ i, b i ≤ t i + 1)
    (cost : ∀ i ∈ A, D-1 ≤ t i + 1 - b i) :
    #A * (D-1) ≤ Fintype.card I := by
  let q := fun i => t i + 1 - b i
  have eq : ∑ i, q i + ∑ i, b i = ∑ i, (t i + 1) := by
    rw [← sum_add_distrib]
    exact sum_congr rfl (fun i _ => Nat.sub_add_cancel (down i))
  rw [sum_add_distrib] at eq
  simp at eq
  have le := sum_le_sum (s := A) (f := fun _ => D-1) (g := q) cost
  have le2 := sum_le_sum_of_subset (subset_univ A) (f := q)
  have mul : ∀ n : ℕ, n • (D-1) = n*(D-1) := by
    intro n
    induction n with
    | zero => simp
    | succ n ih => rw [succ_nsmul, ih, Nat.succ_mul]
  rw [sum_const,mul] at le
  omega

/-- Counting point and line centres if an uncovered point and line
remain after selecting the centres. -/
theorem mixed (m k p l a b : ℕ) (hm : k+1 ≤ m)
    (pencil : k+a ≤ l) (onLine : k+b ≤ p)
    (residual : m-k-1 ≤ a+b) : m+k-1 ≤ l+p := by omega

/- A tight subfamily lying in one interval suffices. Clip all rows with
the same map to retain both the common inventory and every exact price. -/
omit [Fintype I] [DecidableEq I] in
theorem clipWitness {X : Type} (w : X → I → ℕ) (d : X → X → ℕ) (L B : ℕ)
    (same : ∀ x y, ∃ σ : Equiv.Perm I, ∀ i, w x i = w y (σ i))
    (bound : ∀ x y i, w x i ≤ w y i + d x y)
    (hit : ∀ x y, x ≠ y → ∃ i, L ≤ w y i ∧ w x i ≤ L + B ∧ w x i = w y i + d x y) :
    ∃ v : X → I → ℕ, (∀ x i, v x i ≤ B) ∧
      (∀ x y, ∃ σ : Equiv.Perm I, ∀ i, v x i = v y (σ i)) ∧
      (∀ x y i, v x i ≤ v y i + d x y) ∧
      (∀ x y, x ≠ y → ∃ i, v x i = v y i + d x y) := by
  refine ⟨fun x i => min B (w x i - L), ?_, ?_, ?_, ?_⟩
  · exact fun _ _ => min_le_left _ _
  · intro x y
    obtain ⟨σ,hσ⟩ := same x y
    exact ⟨σ, fun i => by dsimp only; rw [hσ i]⟩
  · intro x y i
    dsimp only
    have := bound x y i
    omega
  · intro x y h
    obtain ⟨i,lo,hi,e⟩ := hit x y h
    exact ⟨i, by dsimp only; omega⟩

#print axioms clipWitness
#print axioms comparable
#print axioms posetCharge
#print axioms mixed
#print axioms compensation
#print axioms extra
#print axioms twoBlocks
#print axioms crossing
end ATG.InventoryExchange
