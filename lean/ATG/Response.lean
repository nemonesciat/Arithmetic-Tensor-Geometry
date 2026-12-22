import Mathlib.RingTheory.Algebraic.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring

/- Paper XLIX. The comparison law is an input. No adiabatic limit here. -/
namespace ATG.Response
open Polynomial

variable {E V J : Type} [Fintype E] [Fintype J]

def response (w : E → ℝ) (a b : E → V) (v : V → ℝ) : ℝ :=
  ∑ i, w i * (v (a i) - v (b i))^2

theorem frame (w : E → ℝ) (a b : E → V) (v : V → ℝ) (c : ℝ) :
    response w a b (fun x => v x + c) = response w a b v := by
  simp [response]

-- The stated condition is Parseval on each incident difference.
theorem modal_sum (w : E → ℝ) (a b : E → V) (u : J → V → ℝ)
    (h : ∀ i, ∑ j, (u j (a i) - u j (b i))^2 = 2) :
    ∑ j, response w a b (u j) = 2 * ∑ i, w i := by
  unfold response
  rw [Finset.sum_comm, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  rw [← Finset.mul_sum, h i, mul_comm]

theorem two_modes (r s t : ℝ) :
    (r + 2*s + t) + (r - 2*s + t) = 2*(r+t) := by ring

theorem pair_signal (x y d : ℤ) :
    2 * (-2*x) * (-2*y) * d^2 = 8*x*y*d^2 := by ring

theorem triple_signal (x y z a b c : ℤ) :
    6 * (-2*x) * (-2*y) * (-2*z) * (a*b*c) = -48*x*y*z*(a*b*c) := by ring

theorem orientation (a b c r s t : ℤ) (hr : r*r = 1) (hs : s*s = 1)
    (ht : t*t = 1) :
    (r*s*a)*(s*t*b)*(t*r*c) = a*b*c := by
  calc
    _ = (r*r)*(s*s)*(t*t)*(a*b*c) := by ring
    _ = _ := by rw [hr, hs, ht]; simp

-- Clearing the common denominator reduces a one-sample comparison to this.
theorem one_sample {K : Type} [Field K] [Algebra ℚ K] {x : K} (hx : Transcendental ℚ x)
    (p q : ℚ[X]) (d : K) (hd : d ≠ 0)
    (h : aeval x p / d = aeval x q / d) : p = q := by
  apply (transcendental_iff_injective.mp hx)
  exact (div_left_inj' hd).mp h

end ATG.Response
