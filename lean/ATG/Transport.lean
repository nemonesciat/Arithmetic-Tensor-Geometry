import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import ATG.Predictive
import Mathlib.Tactic.Ring

namespace ATG.Transport

-- The two equations are the flux sums at opposite ports, up to sign.
theorem ports (even odd : ℤ) :
    even + odd = 0 ∧ even - odd = 0 ↔ even = 0 ∧ odd = 0 := by omega

-- Appending one balancing amplitude per represented parity gives a unique lift.
theorem balance (a b u v : ℤ) :
    (a+u)+(b+v) = 0 ∧ (a+u)-(b+v) = 0 ↔ u = -a ∧ v = -b := by omega

-- At fraction 1/p of the target frequency, the two counts have the same parity.
theorem odd_divisor (p a b : ℕ) (hp : p % 2 = 1)
    (h : (p*a)%2 = (p*b)%2) : a%2 = b%2 := by
  simpa [Nat.mul_mod, hp] using h

theorem half_collision (a b : ℕ) (h : a%4 = b%4) :
    (a/2)%2 = (b/2)%2 := by omega

-- A common divisor of at least three gives the earlier fraction 2/g
-- even without the parity hypothesis.
theorem earlier_pair (g a b : ℕ) (hg : 2 < g) :
    2 < g ∧ (2*a)%2 = (2*b)%2 ∧
    2*(g*a) = g*(2*a) ∧ 2*(g*b) = g*(2*b) := by
  exact ⟨hg, by omega, by ring, by ring⟩

-- The nullity (number of extra columns per parity) after deletions.
def hidden (u v : ℕ) := (u-1)+(v-1)

theorem loss (u v i j : ℕ) :
    hidden u v ≤ hidden (u-i) (v-j) + i+j := by
  unfold hidden
  omega

theorem worst_loss (u v f : ℕ) :
    ∃ i j, i ≤ u ∧ j ≤ v ∧ i+j ≤ f ∧
      hidden (u-i) (v-j) = hidden u v - f := by
  refine ⟨min f (u-1), min (f - min f (u-1)) (v-1), ?_⟩
  unfold hidden
  omega

-- After accounting for 1, 2 and 4 the two design prices differ by p - 6.
theorem crossover (s p : ℕ) :
    7+s < 1+s+p ↔ 6 < p := by omega

-- Exact square after multiplying the scale energy by L.
theorem tension (t L b : ℤ) :
    (t*t*L*L+b*b)-2*t*b*L = (t*L-b)^2 := by ring

#print axioms worst_loss
#print axioms half_collision
#print axioms earlier_pair
-- N2 is total charge squared, D and W are edge and missing-pair weights.
theorem gap (s N2 U D W B C : ℚ) (h : N2 = U + 2*D + 2*W) :
    (B - D - s*U) + s*N2 + (1-2*s)*C =
      B + (1-2*s)*(C-D) + 2*s*W := by
  rw [h]
  ring

-- At a proposed first crossing the same-side nonedges already cost too much.
theorem barrier (s N A W E : ℚ) (hs : 0 < s) (hn : 0 < N)
    (ha : 3*N/8 ≤ A) (hw : N/4*(A-N/4) ≤ W)
    (he : 2*s*W ≤ E) (small : E < s*N^2/16) : False := by
  have h : N^2/32 ≤ W := by nlinarith
  nlinarith [mul_le_mul_of_nonneg_left h hs.le]

theorem leakage (s N W E L : ℚ) (hs : 0 ≤ s)
    (hw : L*N/4 ≤ W) (he : 2*s*W ≤ E) : s*N*L ≤ 2*E := by
  nlinarith [mul_le_mul_of_nonneg_left hw hs]

theorem projection (x y b : ℚ) (hb : 0 ≤ b) (hx : b ≤ x) :
    b^2 ≤ x^2+y^2 := by nlinarith [sq_nonneg y]

theorem halfTurn (a b : ℚ) :
    ((b-a)/2)^2/2 = (a^2-2*a*b+b^2)/8 := by ring

#print axioms barrier
#print axioms leakage
-- Scalar certificates for the moving carrier. The field estimates are analytic.
theorem splitCube (x y : ℚ) :
    (x+y)^3-x^3-y^3 = 3*(x+y)*x*y := by ring

theorem mergeBound (x y : ℚ) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    x^3+y^3 ≤ (x+y)^3 := by
  have h := mul_nonneg (mul_nonneg (add_nonneg hx hy) hx) hy
  linarith [splitCube x y]

theorem halfBarrier (n : ℚ) : n^3 - 2*(n/2)^3 = 3*n^3/4 := by ring

theorem noHalfCrossing (n c excess : ℚ)
    (split : c*(n^3 - 2*(n/2)^3) ≤ excess)
    (small : excess < 3*c*n^3/4) : False := by
  rw [halfBarrier] at split
  linarith

theorem boost (n p v : ℚ) :
    (p+n*v)^2 - p^2 = n*(2*p*v+n*v^2) := by ring

theorem boostDifference (h p d k : ℚ) :
    (h+k*(p+d)^2)+(h+k*(p-d)^2)-2*(h+k*p^2) = 2*k*d^2 := by ring

theorem chargeFloor (c n : ℚ) :
    3*(c*n^3/24)/4 = c*n^3/32 := by ring

theorem massRatio (m g n : ℚ) :
    m*g^2*n^3/32 = (m*n)*(g*n)^2/32 := by ring

#print axioms noHalfCrossing
#print axioms boostDifference
-- Three populations x,y,z with x+y+z=1.  The auxiliary coordinate is z.
theorem corridor (x y z c : ℚ) (h : x+y+z = 1) :
    c*(1-x^3-y^3-z^3) = 3*c*z*(1-z)+3*c*(1-z)*x*y := by
  have hz : z = 1-x-y := by linarith
  rw [hz]
  ring

theorem equalRidge (z c : ℚ) :
    3*c*(1-z)*((1-z)/2)*((1-z)/2) = 3*c*(1-z)^3/4 := by ring

theorem thresholdExpansion (z c j a : ℚ) :
    3*c+j - (3*c*(1-z)+j)*(1+a*z) =
    z*(3*c-a*(3*c+j))+3*c*a*z^2 := by ring

theorem thresholdBound (z c j a : ℚ) (hz : 0 ≤ z) (hc : 0 ≤ c)
    (ha : 0 ≤ a) (h : a*(3*c+j) ≤ 3*c) :
    (3*c*(1-z)+j)*(1+a*z) ≤ 3*c+j := by
  have h₁ := mul_nonneg hz (sub_nonneg.mpr h)
  have h₂ := mul_nonneg (mul_nonneg hc ha) (sq_nonneg z)
  linarith [thresholdExpansion z c j a]

#print axioms thresholdBound
-- Homogeneous cost and the scalar step in the worst-label readout bound.
theorem dilationBudget (x k s : ℚ) (hs : s ≠ 0) :
    (s^2*x)*(k/s^2) = x*k := by
  field_simp

theorem balanceBudget (a b : ℚ) : 2*a*b ≤ a^2+b^2 := by
  linarith [sq_nonneg (a-b)]

theorem readoutStep (q e b : ℚ) (he : 0 < e) (h : q ≤ b*e) :
    q/e ≤ b := (div_le_iff₀ he).mpr h

theorem resolventEquality (a b s : ℚ) (hb : 0 < b) :
    (a/b-s+s)*a*b = a^2 := by
  rw [sub_add_cancel]
  field_simp

#print axioms readoutStep
end ATG.Transport
