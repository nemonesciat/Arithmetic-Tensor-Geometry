import Mathlib.FieldTheory.Finiteness
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

namespace ATG.ProgressiveRecord
open Module

theorem volume (q n : ℕ) (h : 1 < q) :
    (∑ i ∈ Finset.range n, q^i) < q^n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, pow_succ]
    have e := Nat.mul_le_mul_left (q^n) (show 2 ≤ q by omega)
    omega

variable {F V : Type} [Field F] [Fintype F] [AddCommGroup V] [Module F V]
  [Fintype V] [FiniteDimensional F V]

omit [FiniteDimensional F V] in
theorem outside (n : ℕ) (d : finrank F V = n) (W : ℕ → Submodule F V)
    (h : ∀ i < n, finrank F (W i) ≤ i) : ∃ x : V, ∀ i < n, x ∉ W i := by
  classical
  let S := fun i => (W i : Set V).toFinset
  have hq : 1 < Fintype.card F := Fintype.one_lt_card
  have small : ((Finset.range n).biUnion S).card < Fintype.card V := by
    rw [Module.card_eq_pow_finrank (K := F), d]
    refine lt_of_le_of_lt Finset.card_biUnion_le (lt_of_le_of_lt ?_ (volume _ _ hq))
    apply Finset.sum_le_sum
    intro i hi
    dsimp [S]
    rw [Set.toFinset_card]
    change Fintype.card (W i) ≤ _
    rw [Module.card_eq_pow_finrank (K := F)]
    exact Nat.pow_le_pow_right (by omega) (h i (Finset.mem_range.mp hi))
  obtain ⟨x, _, hx⟩ := Finset.exists_mem_notMem_of_card_lt_card
    (show ((Finset.range n).biUnion S).card < (Finset.univ : Finset V).card by simpa using small)
  exact ⟨x, fun i hi e => hx (Finset.mem_biUnion.mpr
    ⟨i, Finset.mem_range.mpr hi, by simpa [S] using e⟩)⟩

omit [Fintype F] [Fintype V] in
theorem grow (U : Submodule F V) (x : V) (hx : x ∉ U) :
    finrank F (U ⊔ Submodule.span F {x} : Submodule F V) = finrank F U + 1 := by
  have hn : x ≠ 0 := by intro e; exact hx (e.symm ▸ U.zero_mem)
  have lt : U < U ⊔ Submodule.span F {x} := by
    refine lt_of_le_not_ge le_sup_left (fun e => hx (e ?_))
    exact Submodule.mem_sup_right (Submodule.subset_span (by simp))
  have lo := Submodule.finrank_lt_finrank_of_lt lt
  have hi := U.finrank_add_le_finrank_add_finrank (Submodule.span F {x})
  rw [finrank_span_singleton hn] at hi
  omega

-- A k is any prescribed codimension k space. No nesting assumption.
theorem progressive (n : ℕ) (d : finrank F V = n) (A : ℕ → Submodule F V)
    (a : ∀ k ≤ n, finrank F (A k) = n-k) :
    ∃ P : ℕ → Submodule F V, P 0 = ⊥ ∧
      (∀ j < n, P j ≤ P (j+1)) ∧
      ∀ k ≤ n, finrank F (P k) = k ∧ P k ⊔ A k = ⊤ := by
  classical
  have build (m : ℕ) (hm : m ≤ n) :
      ∃ P : ℕ → Submodule F V, P 0 = ⊥ ∧
        (∀ j < m, P j ≤ P (j+1)) ∧
        ∀ j ≤ m, ∀ k, j ≤ k → k ≤ n →
          finrank F (P j ⊔ A k : Submodule F V) = n-k+j := by
    induction m with
    | zero =>
      exact ⟨fun _ => ⊥, rfl, by simp, by
        intro j hj k _ hk
        have : j = 0 := by omega
        subst j; rw [show (⊥ : Submodule F V) ⊔ A k = A k from sup_eq_right.mpr bot_le, a k hk, Nat.add_zero]⟩
    | succ m ih =>
      obtain ⟨P,z,chain,r⟩ := ih (by omega)
      let W : ℕ → Submodule F V := fun i =>
        if i < m then ⊥ else P m ⊔ A (n-i+m)
      have bound : ∀ i < n, finrank F (W i) ≤ i := by
        intro i hi
        by_cases e : i < m
        · rw [show W i = ⊥ from if_pos e]; simp
        · rw [show W i = P m ⊔ A (n-i+m) from if_neg e, r m le_rfl _ (by omega) (by omega)]
          omega
      obtain ⟨x,hx⟩ := outside n d W bound
      let Q := fun j => if j ≤ m then P j else P m ⊔ Submodule.span F {x}
      refine ⟨Q, by simp [Q,z], ?_, ?_⟩
      · intro j hj
        by_cases e : j < m
        · simpa [Q, e.le, show j+1 ≤ m by omega] using chain j e
        · have : j=m := by omega
          simp [Q,this]
      · intro j hj k hjk hk
        by_cases e : j ≤ m
        · rw [show Q j = P j from if_pos e, r j e k hjk hk]
        have eq : j = m+1 := by omega
        have avoid := hx (n-k+m) (by omega)
        have he : n-(n-k+m)+m=k := by omega
        have hn : ¬ n-k+m < m := by omega
        simp only [W,if_neg hn,he] at avoid
        dsimp [Q]
        rw [if_neg e, sup_right_comm, grow _ _ avoid, r m le_rfl k (by omega) hk,eq]
        omega
  obtain ⟨P,z,c,r⟩ := build n le_rfl
  refine ⟨P,z,c,fun k hk => ⟨?_, ?_⟩⟩
  · have last := r k hk n hk le_rfl
    have bot : A n = ⊥ := Submodule.finrank_eq_zero.mp (by simp [a n le_rfl])
    rw [bot, show P k ⊔ (⊥ : Submodule F V) = P k from sup_eq_left.mpr bot_le] at last
    simpa using last
  · apply Submodule.eq_top_of_finrank_eq
    rw [r k hk k le_rfl hk,d]
    omega

-- A task can always be answered by first restoring the whole record.
theorem worst_future {X : Type} (cost : X → X → ℕ) (W U : X)
    (id : cost U U = 0)
    (triangle : ∀ T, cost W T ≤ cost W U + cost U T) :
    (∀ T, cost W T - cost U T ≤ cost W U) ∧
    cost W U - cost U U = cost W U := by
  constructor
  · intro T
    have := triangle T
    omega
  · simp [id]

-- Uniform mass: for each advice value a, leaves partition all inputs.
theorem mass {M L : Type} [Fintype M] [Fintype L] (size good : M → L → ℕ)
    (N factor : ℕ) (partition : ∀ a, ∑ l, size a l = N)
    (slice : ∀ a l, factor * good a l ≤ size a l) :
    factor * (∑ a, ∑ l, good a l) ≤ Fintype.card M * N := by
  rw [Finset.mul_sum]
  calc
    _ ≤ ∑ a : M, ∑ l, size a l := by
      apply Finset.sum_le_sum
      intro a _
      rw [Finset.mul_sum]
      exact Finset.sum_le_sum fun l _ => slice a l
    _ = _ := by simp [partition]

-- y + spend = next + rejected + erased at each step.
theorem ledger (n : ℕ) (value spend rejected erased : ℕ → ℕ)
    (step : ∀ i < n, value i + spend i = value (i+1) + rejected i + erased i) :
    value 0 + ∑ i ∈ Finset.range n, spend i =
      value n + ∑ i ∈ Finset.range n, (rejected i + erased i) := by
  induction n with
  | zero => simp
  | succ n ih =>
    have first := ih (fun i h => step i (by omega))
    have last := step n (by omega)
    rw [Finset.sum_range_succ, Finset.sum_range_succ]
    omega

#print axioms progressive
#print axioms mass
#print axioms ledger
end ATG.ProgressiveRecord
