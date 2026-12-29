import ATG.HallRepair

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
