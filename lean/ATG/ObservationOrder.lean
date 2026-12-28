import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pigeonhole
import Mathlib.Data.Fintype.Pi
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Field.Basic
import Mathlib.Tactic.Ring

namespace ATG.ObservationOrder

variable {K : Type} [Field K] {d k : ℕ}

abbrev Mat (K : Type) (d : ℕ) := Fin d → Fin d → K
def act (A : Mat K d) (x : Fin d → K) (i : Fin d) := ∑ j, A i j * x j
def tr (A : Mat K d) := ∑ i, A i i
def Upper (A : Mat K d) := ∀ i j, j < i → A i j = 0

/-- Pigeonhole on evaluations, followed by a single nonzero row. -/
theorem hidden [Fintype K] (x : Fin k → Fin d → K) (hk : k < d) :
    ∃ A : Mat K d, Upper A ∧ tr A = 1 ∧ ∀ t, act A (x t) = 0 := by
  classical
  let f : (Fin d → K) → Fin k → K := fun a t => ∑ i, a i * x t i
  have h : Fintype.card (Fin k → K) < Fintype.card (Fin d → K) := by
    simp only [Fintype.card_fun, Fintype.card_fin]
    exact Nat.pow_lt_pow_right (Fintype.one_lt_card) hk
  obtain ⟨a,b,hab,he⟩ := Fintype.exists_ne_map_eq_of_card_lt f h
  let l := fun i => a i - b i
  have nz : ∃ i, l i ≠ 0 := by
    by_contra! hn
    exact hab (funext fun i => sub_eq_zero.mp (hn i))
  let s := Finset.univ.filter fun i => l i ≠ 0
  have hs : s.Nonempty := by simpa [s,Finset.Nonempty] using nz
  let r := s.min' hs
  have hr : l r ≠ 0 := (Finset.mem_filter.mp (s.min'_mem hs)).2
  let A : Mat K d := fun i j => if i = r then (l r)⁻¹ * l j else 0
  refine ⟨A, ?_, ?_, ?_⟩
  · intro i j hj
    by_cases hi : i = r
    · subst i
      have hl : l j = 0 := by
        by_contra hne
        exact (not_le_of_gt hj) (Finset.min'_le s j (Finset.mem_filter.mpr ⟨Finset.mem_univ _,hne⟩))
      simp [A,hl]
    · simp [A,hi]
  · simp [tr,A,hr]
  · intro t
    have hz : ∑ j, l j * x t j = 0 := by
      simp only [l, sub_mul, Finset.sum_sub_distrib]
      exact sub_eq_zero.mpr (congrFun he t)
    funext i
    by_cases hi : i = r
    · simp only [act,A,hi,if_true,mul_assoc,← Finset.mul_sum,hz,mul_zero,Pi.zero_apply]
    · simp [act,A,hi]

/-- Full coordinate probes eliminate every nonzero trace difference. -/
theorem visible (A : Mat K d) (h : ∀ j : Fin d,
    act A (fun i => if i = j then 1 else 0) = 0) : tr A = 0 := by
  apply Finset.sum_eq_zero
  intro i _
  simpa [act] using congrFun (h i) i

/-- An invisible correction commutes with the sampled shear updates. -/
theorem align (A D B : Mat K d) (x z w : Fin d → K) (h : act A x = 0) :
    (D + A + B, w + z + act (D + A) x) =
    (D + B + A, w + z + act D x) := by
  have e : act (D + A) x = act D x := by
    funext i
    simp only [act,Pi.add_apply,add_mul,Finset.sum_add_distrib]
    rw [show ∑ j, A i j * x j = 0 from congrFun h i,add_zero]
  rw [e,add_right_comm D A B]

/-- One bijection of the two trace slices for the entire tuple.
The vector register is untouched. -/
theorem commonFrame [Fintype K] (x : Fin k → Fin d → K) (hk : k < d) :
    ∃ f : {D : Mat K d // Upper D ∧ tr D = 0} ≃
          {D : Mat K d // Upper D ∧ tr D = 1},
      ∀ D t, act (f D).val (x t) = act D.val (x t) := by
  obtain ⟨A,hu,ht,hx⟩ := hidden x hk
  let f : {D : Mat K d // Upper D ∧ tr D = 0} ≃
          {D : Mat K d // Upper D ∧ tr D = 1} := {
    toFun := fun D => ⟨D.val + A, by
      constructor
      · intro i j h
        simp [D.property.1 i j h, hu i j h]
      · have e : tr (D.val + A) = tr D.val + tr A := by
          simp [tr,Finset.sum_add_distrib]
        rw [e,D.property.2,ht,zero_add]⟩
    invFun := fun D => ⟨D.val - A, by
      constructor
      · intro i j h
        simp [D.property.1 i j h, hu i j h]
      · have e : tr (D.val - A) = tr D.val - tr A := by
          simp [tr,Finset.sum_sub_distrib]
        rw [e,D.property.2,ht,sub_self]⟩
    left_inv := fun D => Subtype.ext (add_sub_cancel_right D.val A)
    right_inv := fun D => Subtype.ext (sub_add_cancel D.val A) }
  refine ⟨f, ?_⟩
  intro D t
  change act (D.val + A) (x t) = act D.val (x t)
  simpa using congrArg Prod.snd (align A D.val 0 (x t) 0 0 (hx t))

end ATG.ObservationOrder
