import ATG.Inertia

namespace ATG.SupportCost

def frame : ℕ → ℕ
  | 0 => 0
  | r+1 => frame r + (2*r+1)

theorem frameCost (r : ℕ) : frame r = r^2 := by
  induction r with
  | zero => rfl
  | succ r ih =>
    rw [frame, ih]
    ring

-- The division-with-remainder formula for the first D occupied levels.
theorem filling (r n t : ℕ) :
    r*(r*n^2+t*(2*n+1))+t^2 = (r*n+t)^2+t*r := by
  ring

theorem supportFloor (x k b : ℚ)
    (h : b ≤ 2*x*k) : b ≤ x^2+k^2 := by
  linarith [sq_nonneg (x-k)]

-- If the normalized readout amplitude is at most l+h and the
-- low-energy part is at most l, this is the tail estimate.
theorem tail (p l h : ℚ) (hp : 0 ≤ p) (hs : p ≤ l+h) :
    p^2-2*p*l ≤ h^2 := by
  nlinarith [sq_nonneg (p-h), mul_le_mul_of_nonneg_left hs hp]

theorem quadraticRoot (y : ℚ) (h : y^2+y = 1) :
    (1-y^2)^2 = y^2 := by
  rw [show 1-y^2 = y by linarith]

theorem geometricDrop (x : ℚ) (hx : 0 ≤ x) (hu : x ≤ 1)
    (r : ℕ) (hr : 1 ≤ r) : x^(2*r) ≤ x^2 := by
  exact pow_le_pow_of_le_one hx hu (by omega)

theorem rankStep (x z : ℚ) (hx : 0 ≤ x) (hz : x ≤ z)
    (h : 2*x^2 < 1) :
    2*x^3 ≤ z ∧ (0 < x → 2*x^3 < z) := by
  constructor
  · nlinarith [mul_le_mul_of_nonneg_left h.le hx]
  · intro hp
    nlinarith [mul_lt_mul_of_pos_left h hp]

theorem erased (p e q : ℚ) (he : e < 1)
    (hq : q ≤ (1-e)*p) : q/(1-e) ≤ p := by
  exact (div_le_iff₀ (by linarith : 0 < 1-e)).mpr (by linarith)

#print axioms frameCost
theorem survivalFloor (d q s : ℚ) (hd : 1 < d)
    (h : q*d ≤ s*d + (1-s)) : (q*d-1)/(d-1) ≤ s := by
  apply (div_le_iff₀ (by linarith : 0 < d-1)).mpr
  linarith

#print axioms survivalFloor
#print axioms tail
#print axioms rankStep
end ATG.SupportCost
