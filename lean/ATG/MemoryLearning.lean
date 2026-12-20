import ATG.ChangingTensor

namespace ATG.MemoryLearning

/-- Extending a slope by a graph transform with a positive angular denominator. -/
theorem coneMap (a b : ℝ) (ha : 2.8 ≤ a) (hb : b ≤ 1.105) :
    b / a ≤ 1/2 := by
  rw [div_le_iff₀ (by linarith : 0 < a)]
  linarith

theorem coneContraction (d r : ℝ) (hd : 0 ≤ d)
    (hr : 2.8*r ≤ (0.21+0.5*0.09)*d) : r ≤ 0.1*d := by linarith

/-- Transverse defect from a coherent angular bias. -/
theorem transverse (A B C D p q s e : ℝ)
    (inv : C + D*p = q*(A+B*p)) :
    C*s + D*(s*p+e) - q*(A*s+B*(s*p+e)+1) = (D-q*B)*e-q := by
  linear_combination s * inv

theorem residual (e : ℕ → ℝ) (h : e 0 = 0)
    (step : ∀ n, e (n+1) ≤ 0.255 * e n + 0.5) (n : ℕ) : e n ≤ 1 := by
  induction n with
  | zero => linarith
  | succ n ih => linarith [step n]

theorem readout (s a e m bound : ℝ) (hs : 0 ≤ s) (ha : m ≤ |a|)
    (he : |e| ≤ bound) : s*m-bound ≤ |s*a+e| := by
  have t := abs_add_le (s*a+e) (-e)
  rw [add_neg_cancel_right, abs_mul, abs_of_nonneg hs, abs_neg] at t
  linarith [mul_le_mul_of_nonneg_left ha hs]

theorem capacities (x : ℝ) (n : ℕ) :
    (∑ j ∈ Finset.range n, (1-x^2)*(x^2)^j) = 1 - (x^2)^n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, ih, pow_succ]
    ring

theorem gapOptimum (x : ℝ) :
    (1/8:ℝ) - (1-2*x)*x = 2*(x-1/4)^2 := by ring

theorem gapThreshold (k : ℝ) : 3 - 5*k*(13/10) = (13/2)*(6/13-k) := by ring

theorem fixedHistory (x : ℚ) :
    (1-(4/5+x/5))/2 = ((1-x)/2)/5 := by ring

theorem historyValue (n : ℕ) :
    9+(1-2/(5:ℚ)^n) = 2*(5^(n+1)-1)/5^n := by
  rw [pow_succ]
  field_simp <;> ring

#print axioms transverse
#print axioms residual
#print axioms readout
#print axioms capacities
#print axioms gapOptimum
#print axioms historyValue
end ATG.MemoryLearning
