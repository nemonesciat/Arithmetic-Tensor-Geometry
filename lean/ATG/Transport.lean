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
end ATG.Transport
