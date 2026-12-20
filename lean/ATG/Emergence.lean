import ATG.Coupling

namespace ATG.Emergence

/-- Scale and prefix of a dyadic address. -/
def digit (i : ℤ) (s : ℤ × ℤ) : ℤ × ℤ :=
  (2*s.1 + i, 2*s.2)

theorem wordPair (a b i j : ℤ) :
    digit j (digit i (a,b)) = (4*a+2*i+j, 4*b) := by
  simp only [digit]
  apply Prod.ext <;> dsimp <;> ring

theorem intervalStep (a b t : ℝ) (lo : a ≤ t*b) (hi : t*b < a+1) :
    let i : ℝ := if 2*a+1 ≤ t*(2*b) then 1 else 0
    2*a+i ≤ t*(2*b) ∧ t*(2*b) < (2*a+i)+1 := by
  dsimp
  split <;> constructor <;> linarith

theorem sqrtGuard (a b s : ℝ) (ha : 0 ≤ a) (hb : 0 < b)
    (hs : 0 < s) (sq : s^2 = 2) :
    (2*a + 2*b + 1)^2 ≤ 8*b^2 ↔ 2*a+1 ≤ (s-1)*(2*b) := by
  have e : (s*(2*b))^2 = 8*b^2 := by rw [mul_pow, sq]; ring
  rw [← e, sq_le_sq₀ (by linarith) (by positivity)]
  constructor <;> intro h <;> linarith

theorem phaseSplit (a b : ℝ) (ha : 0 ≤ a) (hb : a < b)
    (i : ℝ) (hi : i = 0 ∨ i = 1) (gap : a+1 ≤ b) :
    0 ≤ 2*a+i ∧ 2*a+i < 2*b := by
  rcases hi with h|h <;> constructor <;> linarith

theorem stableSign (x y : ℝ) (h : |y-x| < |x|) :
    (0 < y ↔ 0 < x) ∧ (y < 0 ↔ x < 0) := by
  rcases le_total 0 x with hx|hx
  · rw [abs_of_nonneg hx, abs_lt] at h
    constructor <;> constructor <;> intro <;> linarith
  · rw [abs_of_nonpos hx, abs_lt] at h
    constructor <;> constructor <;> intro <;> linarith

#print axioms wordPair
#print axioms intervalStep
#print axioms sqrtGuard
#print axioms phaseSplit
#print axioms stableSign
end ATG.Emergence
