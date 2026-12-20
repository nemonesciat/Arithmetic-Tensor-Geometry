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
/-- A fixed trace is divided between the weakest direction and excess. -/
theorem budget {ι : Type*} [Fintype ι] (e : ι → ℝ) (c l : ℝ)
    (h : ∑ i, e i = (Fintype.card ι : ℝ)*c) :
    ∑ i, (e i - l) = (Fintype.card ι : ℝ)*(c-l) := by
  rw [Finset.sum_sub_distrib, h]
  simp [mul_sub]

/-- Flatten the three Frobenius-orthogonal components. -/
theorem defect {ι : Type*} [Fintype ι] (x y z : ι → ℝ)
    (a : ∑ i, x i * y i = 0) (b : ∑ i, x i * z i = 0)
    (c : ∑ i, y i * z i = 0) :
    ∑ i, (x i + y i + z i)^2 = (∑ i, (x i)^2) + (∑ i, (y i)^2) + ∑ i, (z i)^2 := by
  have h (i : ι) : (x i + y i + z i)^2 = (x i)^2 + (y i)^2 + (z i)^2 +
      2*(x i*y i + x i*z i + y i*z i) := by ring
  simp_rw [h]
  rw [Finset.sum_add_distrib, ← Finset.mul_sum]
  simp only [Finset.sum_add_distrib, a, b, c]
  ring

theorem periodCost (d r s N : ℕ) (hr : d ≤ r) (hs : d ≤ s)
    (hne : r ≠ s) (h : r*s ≤ N) : d*(d+1) ≤ N := by
  rcases lt_or_gt_of_ne hne with hlt | hgt
  · exact le_trans (Nat.mul_le_mul hr (by omega : d+1 ≤ s)) h
  · rw [Nat.mul_comm d]
    exact le_trans (Nat.mul_le_mul (by omega : d+1 ≤ r) hs) h

theorem pairRemainder (x y : ℝ) (hx : x ≤ 0.495) (hy : y ≤ 0.495) :
    0 < 1 - (x+y) := by linarith

#print axioms budget
#print axioms defect
#print axioms periodCost
#print axioms pairRemainder
end ATG.RotationViews
