import ATG.Response

open ATG.Response

-- Shifting each mode by its own constant preserves the weighted sum.
example {E V J : Type} [Fintype E] [Fintype J]
    (w : E → ℝ) (a b : E → V) (u : J → V → ℝ) (c : J → ℝ)
    (h : ∀ i, ∑ j, (u j (a i) - u j (b i)) ^ 2 = 2) :
    ∑ j, response w a b (fun x => u j x + c j) = 2 * ∑ i, w i := by
  simp_rw [frame]
  exact modal_sum w a b u h
