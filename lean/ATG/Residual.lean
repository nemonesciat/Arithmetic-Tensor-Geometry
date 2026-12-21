import Mathlib.Tactic.Linarith
import Mathlib.Data.Real.Basic

namespace ATG.Residual

/-- The eigenvalue inequality for a symmetric positive contraction. -/
theorem mix (a u p : ℝ) (ha : 0 ≤ a) (hb : a ≤ 1) :
    (a*u+(1-a)*p)^2 ≤ a*u^2+(1-a)*p^2 := by
  nlinarith [mul_nonneg (mul_nonneg ha (sub_nonneg.mpr hb)) (sq_nonneg (u-p))]

/-- Uniform squared-radius invariant after summing the coordinate bounds.
The real matrix spectral step remains in the paper. -/
theorem uniform {E : ℕ → ℝ} {mu L eta D : ℝ}
    (hm : 0 < mu) (hl : 0 ≤ L) (hd : 0 ≤ D) (hq : 0 ≤ 1-eta*mu)
    (start : E 0 = 0)
    (step : ∀ n, E (n+1) ≤ (1-eta*mu)*E n + eta*L*D)
    (n : ℕ) : mu*E n ≤ L*D := by
  induction n with
  | zero => rw [start, mul_zero]; exact mul_nonneg hl hd
  | succ n ih =>
    have a := mul_le_mul_of_nonneg_left ih hq
    have b := mul_le_mul_of_nonneg_left (step n) hm.le
    linarith only [a,b]

end ATG.Residual
#print axioms ATG.Residual.mix
#print axioms ATG.Residual.uniform
