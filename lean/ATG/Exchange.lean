import ATG.MeshRadix

namespace ATG.Exchange

-- Distinguishability forces an injection into side information and cut traffic.
theorem cut {N P A T q : ℕ}
    (history : Fin N → Fin P × (Fin T → Fin A → Fin q))
    (separates : Function.Injective history) :
    N ≤ P * (q^A)^T := by
  simpa using Fintype.card_le_of_injective history separates

-- Semantic composition through two successive finite interfaces.
theorem route_injective {X Y Z : Type} (send : X → Y) (read : Y → Z)
    (h : Function.Injective (read ∘ send)) : Function.Injective send := by
  intro x y e
  exact h (congrArg read e)

-- Distinct missing positions among two weight-four columns leave three signs.
theorem odd_overlap (a b c : ℤ) (ha : a = 1 ∨ a = -1)
    (hb : b = 1 ∨ b = -1) (hc : c = 1 ∨ c = -1) : a+b+c ≠ 0 := by
  omega

-- Units 1/64. The inactive read is (9/16)*(c/4), plus e/64.
theorem suppressed (c e : ℤ) (hc : -3 ≤ c ∧ c ≤ 3) (he : -2 ≤ e ∧ e ≤ 2) :
    -32 < 9*c + e ∧ 9*c + e < 32 := by omega

theorem transmitted (s e : ℤ) (hs : -1 ≤ s ∧ s ≤ 1) (he : -2 ≤ e ∧ e ≤ 2) :
    -32 < 36*s + e - 64*s ∧ 36*s + e - 64*s < 32 := by omega

-- Two overlapping reflections with common denominator four.
theorem norm_five (a b c d e : ℤ) :
    (2*(a-b-c-d))^2 + (a+3*b-c-d-2*e)^2 + (a-b+3*c-d-2*e)^2 +
    (a-b-c+3*d-2*e)^2 + (3*a+b+c+d+2*e)^2 =
    16*(a^2+b^2+c^2+d^2+e^2) := by ring

def halfUp (numerator denominator : ℤ) : ℤ :=
  (2*numerator+denominator)/(2*denominator)

theorem rounding_order :
    halfUp (5 * halfUp 5 8) 8 = 1 ∧ halfUp 25 64 = 0 := by decide

#print axioms cut
#print axioms norm_five
#print axioms odd_overlap
#print axioms rounding_order
-- a is the number of distinct symbols available to the worst old label.
-- At most t new values can share one symbol when the residual size is t.
theorem residual_lower (m q r a t : ℕ) (rpos : 0 < r)
    (old : a*r ≤ q) (new : m ≤ a*t) : m ≤ (q/r)*t := by
  exact le_trans new (Nat.mul_le_mul_right t ((Nat.le_div_iff_mul_le rpos).mpr old))

def residual (m q r : ℕ) : ℕ :=
  let a := q / r
  if a = 0 then q+1 else (m + a - 1)/a

theorem path_digits :
    residual 10 9 1 = 2 ∧ residual 10 9 2 = 3 ∧
    residual 10 9 3 = 4 ∧ residual 10 9 4 = 5 ∧
    residual 10 9 5 = 10 ∧ (10:ℕ)^5 < 9^6 := by decide

theorem split_digit (x a : ℕ) : x % a + a*(x/a) = x := Nat.mod_add_div x a

theorem slot_limits :
    1*9 ≤ 9 ∧ 2*4 ≤ 9 ∧ 3*3 ≤ 9 ∧ 4*2 ≤ 9 ∧ 5 ≤ 9 := by decide

#print axioms residual_lower
#print axioms path_digits
end ATG.Exchange
