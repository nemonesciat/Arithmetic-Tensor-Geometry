import ATG.FrameCost

namespace ATG.RotationViews

theorem split (x y z a b c : ℝ) (h : a^2+b^2+c^2 = 1) :
    let d := a*x+b*y+c*z
    (x-a*d)^2+(y-b*d)^2+(z-c*d)^2+d^2 = x^2+y^2+z^2 := by
  dsimp
  linear_combination (a*x+b*y+c*z)^2 * h

theorem diagonal (x y z : ℝ) (h : x = y) (k : y = z) (last : x = 0) :
    x = 0 ∧ y = 0 ∧ z = 0 := by simp [← k, ← h, last]

theorem periods (a b n : ℕ)
    (ha : a = 3 ∨ a = 4 ∨ a = 6) (hb : b = 3 ∨ b = 4 ∨ b = 6)
    (da : a ∣ n) (db : b ∣ n) (span : 9 ≤ Nat.lcm a b) :
    12 ∣ n := by
  rcases ha with rfl | rfl | rfl <;> rcases hb with rfl | rfl | rfl <;>
    norm_num [Nat.lcm, Nat.gcd] at span <;> omega

theorem cayley (t : ℝ) :
    (1+3*t^2)^3 + 8*(1-3*t^2)^3 - 6*(1-3*t^2)*(1+3*t^2)^2 =
    3*(1-9*t^2-3*t+3*t^3)*(1-9*t^2+3*t-3*t^3) := by ring

theorem traceCubic (x : ℝ) (h : x^3 - 3*x = -1) :
    (x-1)*(x+1) = x^2-1 ∧ x^3-3*x+1 = 0 := by
  constructor
  · ring
  · linarith

#print axioms split
#print axioms diagonal
#print axioms periods
#print axioms cayley
#print axioms traceCubic
end ATG.RotationViews
