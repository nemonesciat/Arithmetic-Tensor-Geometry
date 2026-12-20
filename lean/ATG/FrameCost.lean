import ATG.MemoryResources

namespace ATG.FrameCost

/-- The original denominator is recovered by the adjugate. -/
theorem recover (a b c d x y : ℤ) :
    d*(a*x+b*y) - b*(c*x+d*y) = (a*d-b*c)*x := by ring

/-- A primitive change of basis cannot make both costs small. -/
theorem price (a b c d x y M R : ℝ)
    (unit : |a*d-b*c| = 1) (hb : |b| ≤ M) (hd : |d| ≤ M)
    (hx : |a*x+b*y| ≤ R) (hy : |c*x+d*y| ≤ R) :
    |x| ≤ 2*M*R := by
  have h := ATG.MemoryResources.detBox d b (c*x+d*y) (a*x+b*y) M R hd hb hy hx
  rw [show d*(a*x+b*y)-(c*x+d*y)*b = (a*d-b*c)*x by ring,
      abs_mul, unit, one_mul] at h
  exact h

/-- Determinant pairing of a candidate row and an approximant. -/
theorem pairIdentity (a b p q H y : ℝ) :
    (a*q+b*p)*H = q*(a*H+b*y) - b*(q*y-p*H) := by ring

theorem gapBound (H q R M E : ℝ) (hq : 0 < q)
    (h : H ≤ q*R + M*E) (small : M*E ≤ H/2) :
    H / (2*q) ≤ R := by
  rw [div_le_iff₀ (by positivity : 0 < 2*q)]
  nlinarith

/-- The balancing price is the distance from a feasible fraction. -/
theorem balancing (t u : ℝ) :
    max (u-t) ((1-u)-(1-t)) = |u-t| := by
  rw [show (1-u)-(1-t) = -(u-t) by ring]
  rcases le_total 0 (u-t) with h|h
  · rw [abs_of_nonneg h, max_eq_left (by linarith)]
  · rw [abs_of_nonpos h, max_eq_right (by linarith)]

/-- An additive invariant cannot distinguish a catalytic equality. -/
theorem catalyst (x y c : ℝ) (eq : x+c = y+c) : x=y := by linarith

#print axioms recover
#print axioms price
#print axioms pairIdentity
#print axioms gapBound
#print axioms balancing
#print axioms catalyst
/-- The exact critical form in the orbit example. -/
theorem jacobian (x y : ℤ) :
    2*y*x - (2*x+8*y)*(y-2*x) = 4*(x^2+4*x*y-2*y^2) := by ring

theorem criticalImage (r : ℝ) (h : 1+4*r-2*r^2 = 0) :
    (10*r+2)^2 + 4*(r-1)*(10*r+2) - 2*(r-1)^2 = 288*r+63 := by
  linear_combination -69*h

theorem noDoubleCritical (r : ℝ) (h : 1+4*r-2*r^2 = 0) :
    288*r+63 ≠ 0 := by
  intro e
  have v : r = -7/32 := by linarith
  rw [v] at h
  norm_num at h

#print axioms jacobian
#print axioms criticalImage
#print axioms noDoubleCritical
end ATG.FrameCost
