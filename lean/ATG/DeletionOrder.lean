import Mathlib.Data.Finset.Card
import Mathlib.Algebra.BigOperators.Group.Finset.Powerset
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Ring

namespace ATG.DeletionOrder
open Finset

variable {I V R : Type} [DecidableEq V] [AddCommGroup R]

-- Row i survives deleting D when every deleted label lies in its allowed mask.
def readAt (w : I → R) (mask : I → Finset V) (s : Finset I) (D : Finset V) : R :=
  ∑ i ∈ s, if D ⊆ mask i then w i else 0

theorem support_bound (w : I → R) (mask : I → Finset V)
    (D : Finset V) (s : Finset I)
    (hit : readAt w mask s D ≠ 0)
    (low : ∀ E : Finset V, E ⊂ D → readAt w mask s E = 0) :
    2 ^ D.card ≤ s.card := by
  classical
  induction D using Finset.induction_on generalizing s with
  | empty =>
    have h : s.Nonempty := by
      by_contra hn
      apply hit
      simp [readAt, Finset.not_nonempty_iff_eq_empty.mp hn]
    simpa using Finset.card_pos.mpr h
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
    have eq : a.card + b.card = s.card := by
      simpa [a,b] using sum_filter_add_sum_filter_not s (fun i => x ∈ mask i) (fun _ => (1:ℕ))
    rw [card_insert_of_notMem hx, pow_succ, mul_two, ← eq]
    exact Nat.add_le_add ca cb

-- If no affordable deletion distinguishes two systems, no deletion does.
-- Use a signed list of at most 2s rows for the difference.
theorem small_witness (w : I → R) (mask : I → Finset V) (s : Finset I)
    (D : Finset V) (hit : readAt w mask s D ≠ 0) :
    ∃ E ⊆ D, readAt w mask s E ≠ 0 ∧ 2 ^ E.card ≤ s.card := by
  classical
  induction D using Finset.strongInductionOn with
  | _ D ih =>
    by_cases h : ∀ E : Finset V, E ⊂ D → readAt w mask s E = 0
    · exact ⟨D, Subset.rfl, hit, support_bound w mask D s hit h⟩
    · simp only [not_forall] at h
      obtain ⟨E, he, hn⟩ := h
      obtain ⟨F, hf, wF⟩ := ih E he hn
      exact ⟨F, hf.trans he.1, wF⟩

-- Signed table supported on all submasks of D has exactly one nonzero answer.
theorem spike (D E : Finset V) :
    (∑ M ∈ D.powerset, if E ⊆ M then (-1 : ℤ)^M.card else 0) =
      if E = D then (-1 : ℤ)^D.card else 0 := by
  classical
  split
  next he =>
    subst E
    rw [Finset.sum_eq_single D]
    · simp
    · intro M hM hne
      exact if_neg (fun h => hne (Subset.antisymm (mem_powerset.mp hM) h))
    · simp
  next hne =>
    by_cases sub : E ⊆ D
    · have h : ¬ D ⊆ E := fun p => hne (Subset.antisymm sub p)
      obtain ⟨x, hx, hxe⟩ := Finset.not_subset.mp h
      rw [← insert_erase hx, sum_powerset_insert (notMem_erase x D), ← Finset.sum_add_distrib]
      apply Finset.sum_eq_zero
      intro M hm
      have nx : x ∉ M := fun t => notMem_erase x D (mem_powerset.mp hm t)
      have iff : E ⊆ insert x M ↔ E ⊆ M := by
        constructor
        · intro p y hy
          rcases mem_insert.mp (p hy) with e|e
          · exact (hxe (e ▸ hy)).elim
          · exact e
        · intro p y hy
          exact mem_insert_of_mem (p hy)
      simp only [iff, card_insert_of_notMem nx, pow_succ]
      split <;> ring
    · apply Finset.sum_eq_zero
      intro M hm
      exact if_neg (fun h => sub (h.trans (mem_powerset.mp hm)))

#print axioms spike

theorem threshold (w : I → R) (mask : I → Finset V) (s : Finset I)
    (budget : ℕ) (cap : s.card ≤ budget)
    (low : ∀ E : Finset V, 2 ^ E.card ≤ budget → readAt w mask s E = 0) :
    ∀ D : Finset V, readAt w mask s D = 0 := by
  intro D
  by_contra h
  obtain ⟨E, _, hn, he⟩ := small_witness w mask s D h
  exact hn (low E (he.trans cap))

#print axioms threshold

theorem ordered_pair (c u v e : ℤ) :
    c - (c - 2*u + 1) - (c - 2*v + 1) +
      (c - 2*u - 2*v + 2 + 2*e) = 2*e := by ring

theorem one_bit (c n : ℤ) : c - (c - 2*n + 1) + 1 = 2*n := by ring

#print axioms small_witness
#print axioms support_bound
#print axioms ordered_pair
#print axioms one_bit
end ATG.DeletionOrder
