import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/- Paper LI. Scalar gain, tariff exchange and fixed frame arithmetic. -/
namespace ATG.FeedbackPrice

noncomputable def gain (g h u : ℝ) := g*u - h*u^2/2

theorem threshold (g h u : ℝ) (hu : 0 < u) :
    0 < gain g h u ↔ h*u < 2*g := by
  unfold gain
  have e : g*u - h*u^2/2 = (2*g-h*u)*u/2 := by ring
  rw [e, div_pos_iff_of_pos_right (by norm_num : (0:ℝ) < 2),
    mul_pos_iff_of_pos_right hu, sub_pos]

theorem marginal (g h u d : ℝ) :
    gain g h (u+d) - gain g h u = d*(g-h*u-h*d/2) := by
  unfold gain
  ring

-- Increasing the expensive count by one displaces two cheap slots.
theorem exchange (old cheap₁ cheap₂ expensive : ℝ) :
    old < old - cheap₁ - cheap₂ + expensive ↔ cheap₁ + cheap₂ < expensive := by
  constructor <;> intro h <;> linarith

theorem falling (a b c d e f : ℝ) (h₁ : b ≤ a) (h₂ : c ≤ e) (h₃ : d ≤ f) :
    b - e - f ≤ a - c - d := by linarith

theorem slots (m j : ℕ) (hj : 2*j ≤ m) :
    4*(m-2*j) + 8*j = 4*m := by omega

theorem frames (b : ℕ) : 2368*b = (12+4)*(148*b) := by omega

-- A positive off-diagonal interaction can undo both individual gains.
theorem interaction (g h k l a u v : ℝ) :
    g*u + k*v - (h*u^2 + 2*a*u*v + l*v^2)/2 =
      gain g h u + gain k l v - a*u*v := by
  unfold gain
  ring

-- A cut on any odd-sized subset of the one-hop bank.
theorem odd_cut (m s a b : ℕ) (part : a ≤ 2*s+1) (cap : a+2*b ≤ 2*m) :
    a+b ≤ m+s := by omega

-- The single truncated row in the balanced two-tariff construction.
theorem split_capacity (m j r t a : ℕ) (hj : j < m) (hr : r ≤ t)
    (cut : a + (t*j + r) ≤ t*(m+(m-j-1))) :
    a ≤ (t-r)*(2*(m-j)-1) + r*(2*(m-j)-2) := by
  obtain ⟨k,hk⟩ := Nat.exists_eq_add_of_le (show j+1 ≤ m by omega)
  obtain ⟨l,hl⟩ := Nat.exists_eq_add_of_le hr
  subst m
  subst t
  rw [show j+1+k-j-1 = k by omega] at cut
  rw [show j+1+k-j = k+1 by omega, show r+l-r = l by omega,
      show 2*(k+1)-1 = 2*k+1 by omega, show 2*(k+1)-2 = 2*k by omega]
  nlinarith

theorem residual (g u r : ℕ → ℝ) (step : ∀ i, r (i+1) = r i + g i - u i)
    (n : ℕ) : (∑ i ∈ Finset.range n, u i) + r n = r 0 + ∑ i ∈ Finset.range n, g i := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, Finset.sum_range_succ, step n]
    linarith

end ATG.FeedbackPrice
