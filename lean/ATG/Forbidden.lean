import Mathlib.Algebra.BigOperators.Group.Finset.Basic

namespace ATG.Forbidden

variable {I B : Type} [DecidableEq I] [AddCommGroup B]

/-- T is any set of permitted offsets, with no linearity assumption. -/
def Covers (T : Set (I → B)) (M N : I → I → B) (s : Finset I) : Prop :=
  ∀ t ∈ T, ∃ u ∈ T, ∀ i ∉ s, t i + ∑ j ∈ s, M j i = u i + ∑ j ∈ s, N j i

theorem from_singletons (T : Set (I → B)) (M N : I → I → B)
    (h : ∀ j, Covers T M N {j}) (s : Finset I) : Covers T M N s := by
  induction s using Finset.induction_on with
  | empty =>
    intro t ht
    exact ⟨t, ht, fun _ _ => by simp⟩
  | @insert j s hj ih =>
    intro t ht
    obtain ⟨u, hu, e⟩ := h j t ht
    obtain ⟨v, hv, f⟩ := ih u hu
    refine ⟨v, hv, ?_⟩
    intro i hi
    simp only [Finset.mem_insert, not_or] at hi
    have one := e i (by simpa using hi.1)
    simp only [Finset.sum_singleton] at one
    rw [Finset.sum_insert hj, Finset.sum_insert hj, ← add_assoc, one,
      add_assoc, add_comm (N j i), ← add_assoc, f i hi.2, add_assoc, add_comm _ (N j i)]

theorem reconstruction (T : Set (I → B)) (M N : I → I → B) :
    (∀ s, Covers T M N s ∧ Covers T N M s) ↔
    (∀ j, Covers T M N {j} ∧ Covers T N M {j}) := by
  constructor
  · exact fun h j => h {j}
  · exact fun h s => ⟨from_singletons T M N (fun j => (h j).1) s,
      from_singletons T N M (fun j => (h j).2) s⟩

end ATG.Forbidden
