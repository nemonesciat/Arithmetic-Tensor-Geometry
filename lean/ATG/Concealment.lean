import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.BigOperators.Group.Finset.Powerset
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Ring

namespace ATG.Concealment
open Finset

variable {I V R : Type} [DecidableEq V] [AddCommGroup R]

-- Row i survives deleting D when every deleted label lies in its allowed mask.
def readAt (w : I → R) (mask : I → Finset V) (s : Finset I) (D : Finset V) : R :=
  ∑ i ∈ s, if D ⊆ mask i then w i else 0

theorem mass_bound (w : I → ℝ) (mask : I → Finset V)
    (D : Finset V) (s : Finset I)
    (hit : readAt w mask s D ≠ 0)
    (low : ∀ E : Finset V, E ⊂ D → readAt w mask s E = 0) :
    2 ^ D.card * |readAt w mask s D| ≤ ∑ i ∈ s, |w i| := by
  classical
  induction D using Finset.induction_on generalizing s with
  | empty =>
    simpa [readAt] using Finset.abs_sum_le_sum_abs w s
  | @insert x D hx ih =>
    let a := s.filter (fun i => x ∈ mask i)
    let b := s.filter (fun i => x ∉ mask i)
    have ha (E : Finset V) : readAt w mask a E = readAt w mask s (insert x E) := by
      simp only [readAt, a, sum_filter, insert_subset_iff]
      apply sum_congr rfl
      intro i _
      by_cases h : x ∈ mask i <;> simp [h]
    have hab (E : Finset V) :
        readAt w mask a E + readAt w mask b E = readAt w mask s E := by
      exact Finset.sum_filter_add_sum_filter_not s (fun i => x ∈ mask i) _
    have strict : D ⊂ insert x D := Finset.ssubset_insert hx
    have az (E : Finset V) (he : E ⊂ D) : readAt w mask a E = 0 := by
      rw [ha]
      apply low
      refine ⟨insert_subset_insert x he.1, ?_⟩
      intro bad
      apply he.2
      intro v hv
      rcases mem_insert.mp (bad (mem_insert_of_mem hv)) with h|h
      · exact (hx (h ▸ hv)).elim
      · exact h
    have an : readAt w mask a D ≠ 0 := by rwa [ha]
    have bn : readAt w mask b D ≠ 0 := by
      intro h
      apply an
      simpa [h, low D strict] using hab D
    have bz (E : Finset V) (he : E ⊂ D) : readAt w mask b E = 0 := by
      have he' : E ⊂ insert x D := ⟨fun _ hv => mem_insert_of_mem (he.1 hv),
        fun h => hx (he.1 (h (mem_insert_self x D)))⟩
      simpa [az E he, low E he'] using hab E
    have ca := ih a an az
    have cb := ih b bn bz
    have eq : (∑ i ∈ a, |w i|) + (∑ i ∈ b, |w i|) = ∑ i ∈ s, |w i| :=
      sum_filter_add_sum_filter_not s (fun i => x ∈ mask i) (fun i => |w i|)
    have neg : readAt w mask b D = -readAt w mask a D := by
      exact eq_neg_of_add_eq_zero_left ((add_comm _ _).trans ((hab D).trans (low D strict)))
    rw [neg, abs_neg] at cb
    rw [card_insert_of_notMem hx, pow_succ, mul_two, add_mul, ← eq, ← ha D]
    exact add_le_add ca cb

-- When one query pulls back into the span of affordable old queries.
theorem simulation {J : Type} (s : Finset J) (a y : J → ℝ) (d k q : ℕ)
    (order : J → ℕ) (silent : ∀ i ∈ s, order i < d → y i = 0)
    (degree : ∀ i ∈ s, order i ≤ k * q)
    (hit : ∑ i ∈ s, a i * y i ≠ 0) : d ≤ k * q := by
  by_contra! h
  apply hit
  apply sum_eq_zero
  intro i hi
  rw [silent i hi (lt_of_le_of_lt (degree i hi) h), mul_zero]

#print axioms mass_bound
#print axioms simulation
end ATG.Concealment
