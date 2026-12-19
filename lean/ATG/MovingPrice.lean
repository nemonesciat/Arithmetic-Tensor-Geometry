import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ATG.MovingPrice

/-- First high slot, with ties assigned from left to right. -/
theorem cover (n a b c : ℕ) (h : n ≤ a+b+c) :
    n ≤ 3*a ∨ (3*a < n ∧ n ≤ 3*b) ∨ (3*a < n ∧ 3*b < n ∧ n ≤ 3*c) := by
  omega

/-- A grid cell with two short half-open degree intervals. -/
theorem grid (n a b c i j w : ℕ) (h : n ≤ a+b+c)
    (ha : a < i+w) (hb : b < j+w) :
    n ≤ i+j+c+2*w := by omega

/-- Put x = exp(t/3). This is the comparison after the degree partition. -/
theorem strict_saving (x : ℝ) (h : 3 < x) :
    3 * x^2 < x^3 := by
  rw [show x^3 = x*x^2 by ring]
  exact mul_lt_mul_of_pos_right h (by positivity)

/-- Transfer a relative bound through padding at the same price. -/
theorem pad (a b c q : ℝ) (h : a ≤ b*c) (g : b ≤ q) (hc : 0 ≤ c) :
    a ≤ q*c := h.trans (mul_le_mul_of_nonneg_right g hc)
/-- Once a chain of closed images stabilizes, a nonzero r-th image
certifies survival, given strict dimension drop before stabilization. -/
theorem survives (r : ℕ) (dim : ℕ → ℕ) (bound : dim 0 ≤ r)
    (step : ∀ i, dim (i+1) < dim i ∨ ∀ j, i ≤ j → dim j = dim i)
    (pos : 0 < dim r) (k : ℕ) : 0 < dim k := by
  by_cases hs : ∃ i < r, ∀ j, i ≤ j → dim j = dim i
  · obtain ⟨i,hi,h⟩ := hs
    by_cases hk : i ≤ k
    · rw [h k hk, ← h r hi.le]
      exact pos
    · rcases step k with d|d
      · omega
      · rw [← d r (by omega)]
        exact pos
  push Not at hs
  have drop : ∀ i, i ≤ r → dim i + i ≤ r := by
    intro i
    induction i with
    | zero => simpa using bound
    | succ i ih =>
      intro hi
      have e := ih (by omega)
      rcases step i with d|d
      · omega
      · obtain ⟨j,hj,hne⟩ := hs i hi
        exact (hne (d j hj)).elim
  have := drop r le_rfl
  omega

#print axioms strict_saving
#print axioms survives
end ATG.MovingPrice
