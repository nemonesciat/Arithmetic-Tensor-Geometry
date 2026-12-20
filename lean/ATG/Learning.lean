import ATG.Adaptive
import Mathlib.Tactic.LinearCombination

namespace ATG.Learning

/-- Counts along a history that retains at most half per step.
    Apply also to the adversary's exact halves. -/
theorem halfPath (pop : ℕ → ℕ) (step : ∀ i, 2 * pop (i+1) ≤ pop i)
    (n : ℕ) : 2^n * pop n ≤ pop 0 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ, mul_assoc]
    exact le_trans (Nat.mul_le_mul_left _ (step n)) ih

theorem exactPath (pop : ℕ → ℕ) (n : ℕ)
    (step : ∀ i < n, 2 * pop (i+1) = pop i) :
    2^n * pop n = pop 0 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ, mul_assoc, step n (by omega)]
    exact ih (fun i hi => step i (by omega))

#print axioms halfPath
#print axioms exactPath

/-- A quadratic on a coordinate line has an affine next digit at all primes. -/
theorem digit (p m a b c x j : ℤ) (hm : p ∣ m) :
    p*m ∣ (a*(x+j*m)^2+b*(x+j*m)+c) -
      (a*x^2+b*x+c + j*m*(2*a*x+b)) := by
  obtain ⟨k,hk⟩ := hm
  refine ⟨a*j^2*k, ?_⟩
  rw [hk]
  ring

/-- Smoothness expressed by a Bezout inverse gives a unique next root digit. -/
theorem uniqueDigit (p d inv q k i j : ℤ) (unit : d*inv = 1+p*k)
    (hi : p ∣ q+i*d) (hj : p ∣ q+j*d) : p ∣ i-j := by
  obtain ⟨s,hs⟩ := hi
  obtain ⟨t,ht⟩ := hj
  refine ⟨(s-t)*inv-(i-j)*k, ?_⟩
  linear_combination (j-i)*unit + inv*hs - inv*ht

/-- Three corners suffice for the last bit when the difference is affine
    on a square whose four values are active. -/
theorem square (m a b c d : ℤ) (ha : m ∣ a) (hb : m ∣ b)
    (hc : m ∣ c) (aff : m ∣ a-b-c+d) : m ∣ d := by
  have h := dvd_add (dvd_sub (dvd_add aff hb) ha) hc
  convert h using 1
  ring

/-- Agreement along the other root branch forces equality at the
    missing corner. Twice a tangent step and its Taylor error. -/
theorem tangent (m a b c : ℤ) (ha : m ∣ a) (hb : m ∣ b)
    (relation : m ∣ c - a - 2*(b-a)) : m ∣ c := by
  have h := dvd_add (dvd_add relation ha) (dvd_mul_of_dvd_right (dvd_sub hb ha) 2)
  convert h using 1
  ring

/-- The first-order sample difference on the other branch. -/
theorem otherBranch (u v w : ℤ) (agree : 8 ∣ 2*u)
    (second : 8 ∣ 2*(u+2*v+4*w)) : 2 ∣ v := by omega

theorem scaledSlope (u w v : ℤ) :
    (u*(1+v)+(1+u+u^2)*v^2) - (w*(1+v)+(1+w+w^2)*v^2) =
      (u-w)*(1+v+(1+u+w)*v^2) := by ring

#print axioms digit
#print axioms uniqueDigit
#print axioms square
#print axioms tangent
#print axioms otherBranch
#print axioms scaledSlope
end ATG.Learning
